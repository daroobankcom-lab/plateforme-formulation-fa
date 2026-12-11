#!/usr/bin/env python3
"""Chaîne PDF de la collection — édition finale (chapitre, front matter, TOC).

Ce script remplace `scripts/construire-livre-pdf.py` pour les livres qui ont
besoin d'une vraie structure éditoriale. Il ne dépend que de PyMuPDF, des deux
TTF Vazirmatn du dépôt et de `scripts/svg_figure.py`.

Ce qu'il ajoute par rapport à l'ancienne chaîne
------------------------------------------------
* pages liminaires : faux-titre, page de titre, page de droits, **page de
  l'auteur avec sa photo**, sommaire multi-pages paginé ;
* folios (chiffres persans) sur toutes les pages sauf les liminaires ;
* titres courants : nom du livre au verso, titre de chapitre au recto ;
* fiche produit, annexes et glossaire traités comme des chapitres normaux ;
* refus explicite du PDF si la couverture de la collection est absente.

Pagination
----------
Le Markdown est découpé en blocs atomiques mesurés sur une page brouillon avec
`insert_htmlbox`; chaque bloc est posé sur le curseur vertical. Un bloc trop
haut ouvre une page neuve : la pagination est déterministe, sans moteur de flux.

Usage
-----
    python3 scripts/editer-livre-pdf.py <slug> [--out chemin.pdf] [--no-cover]
"""
from __future__ import annotations

import argparse
import html as htmlmod
import json
import re
import sys
import tempfile
from pathlib import Path

import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_figure import svg_page  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
FONTS = REPO / "public/fonts"
FA_DIGITS = "۰۱۲۳۴۵۶۷۸۹"
PERSIAN = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

PAGE_W, PAGE_H = 595, 842
MARGIN_X0, MARGIN_X1 = 48, 547
TOP, BOTTOM = 56, 798
BODY_W = MARGIN_X1 - MARGIN_X0

ACCENT = "#8a5a12"
DEEP = "#12261f"


def fa_num(n: int) -> str:
    return str(n).translate(PERSIAN)


# --------------------------------------------------------------------- markdown
def inline(text: str) -> str:
    text = htmlmod.escape(text)
    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img src="\2" alt="\1">', text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"<b>\1</b>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text


def md_to_blocks(md: str) -> list[dict]:
    lines = md.split("\n")
    blocks: list[dict] = []
    i = 0
    list_buf: list[str] = []
    list_tag: str | None = None

    def flush_list():
        nonlocal list_buf, list_tag
        if list_tag:
            blocks.append({"kind": "list", "html": f"<{list_tag}>{''.join(list_buf)}</{list_tag}>"})
        list_buf = []
        list_tag = None

    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            flush_list()
            i += 1
            continue

        if line.startswith("# "):
            flush_list()
            blocks.append({"kind": "h1", "html": f'<h1 class="chapter-title">{inline(line[2:].strip())}</h1>'})
            i += 1
            continue
        if line.startswith("## "):
            flush_list()
            blocks.append({"kind": "h2", "html": f"<h2>{inline(line[3:].strip())}</h2>"})
            i += 1
            continue
        if line.startswith("### "):
            flush_list()
            blocks.append({"kind": "h3", "html": f"<h3>{inline(line[4:].strip())}</h3>"})
            i += 1
            continue

        if line.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?[\s:|-]+\|?\s*$", lines[i + 1]):
            flush_list()
            block = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            head = [c.strip() for c in block[0].strip("|").split("|")]
            rows = [[c.strip() for c in r.strip("|").split("|")] for r in block[2:]]
            html = ['<div class="tw"><table><thead><tr>']
            html += [f"<th>{inline(c)}</th>" for c in head]
            html.append("</tr></thead><tbody>")
            for r in rows:
                html.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            html.append("</tbody></table></div>")
            blocks.append({"kind": "table", "html": "".join(html),
                           "head": head, "rows": rows})
            continue

        if re.match(r"^\s*[-*]\s+", line):
            flush_list()
            item = re.sub(r"^\s*[-*]\s+", "", line)
            blocks.append({"kind": "li",
                           "html": f'<div class="li">◂ {inline(item)}</div>'})
            i += 1
            continue

        # numérotation arabe/persane (۱. ۲. …) autant qu'ASCII : les ouvrages
        # persans numérotent leurs listes et leurs références en chiffres persans.
        mnum = re.match(r"^\s*([\d\u06F0-\u06F9]+)[.)]\s+", line)
        if mnum:
            flush_list()
            raw = mnum.group(1).translate({ord(c): str(k) for k, c in enumerate(FA_DIGITS)})
            try:
                num = str(int(raw)).translate(PERSIAN)
            except ValueError:                      # « ۱٬۲ » ou autre : on garde tel quel
                num = mnum.group(1)
            item = line[mnum.end():]
            i += 1
            # Lignes de continuation : une référence coupée sur plusieurs lignes
            # doit rester UN bloc, sinon la fin (date, pages) se détache et se
            # retrouve seule en haut d'une page. On joint tant que la citation
            # accumulée ne se termine pas par une année (fin de référence) et que
            # la ligne suivante n'ouvre pas un nouvel item.
            cont: list[str] = []
            j = i
            DONE = re.compile(
                r"(?:19|20)\d{2}(?:\s*[;:,]\s*[\d\u06F0-\u06F9\u2013\-]+)*\s*\.\s*$")
            while j < len(lines):
                nxt = lines[j]
                if not nxt.strip():
                    break
                if re.match(r"^\s*[\d\u06F0-\u06F9]+[.)]\s+", nxt):
                    break
                # « *Italique* » n'est pas une puce : une puce est « - » ou « * »
                # suivis d'une espace, hors emphase markdown.
                if re.match(r"^\s*(#|\|)", nxt):
                    break
                if re.match(r"^\s*[-*]\s+", nxt) and not re.match(r"^\s*\*[^\s*]", nxt):
                    break
                if DONE.search(" ".join([item, *cont]).rstrip()):
                    break                     # la référence est finie
                cont.append(nxt.strip())
                j += 1
            if cont:
                item = " ".join([item, *cont])
            blocks.append({"kind": "li",
                           "html": f'<div class="li">{num}. {inline(item)}</div>'})
            i = j if cont else i
            continue

        if line.startswith(">"):
            flush_list()
            blocks.append({"kind": "quote", "html": f"<blockquote>{inline(line.lstrip('> ').strip())}</blockquote>"})
            i += 1
            continue

        m = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", line.strip())
        if m:
            flush_list()
            src = m.group(2)
            blocks.append({"kind": "figure", "src": src, "alt": m.group(1),
                           "html": f'<figure><img src="{src}" alt="{m.group(1)}"></figure>'})
            i += 1
            continue

        flush_list()
        para = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||>|\s*[-*]\s|\s*\d+[.)]\s)", lines[i]):
            para.append(lines[i].rstrip())
            i += 1
        blocks.append({"kind": "p", "html": f"<p>{inline(' '.join(para))}</p>"})

    flush_list()
    return blocks


def _para_chunks(html: str) -> list[str] | None:
    """Découpe un bloc <p>…</p> en phrases si c'est de la prose simple."""
    if not (html.startswith("<p>") and html.endswith("</p>")):
        return None
    inner = html[3:-4]
    if "<img" in inner or "<table" in inner or "<figure" in inner:
        return None
    parts = re.split(r"(?<=[.؟!۔])\s+", inner)
    parts = [p for p in parts if p.strip()]
    return parts if len(parts) > 1 else None


CSS = """
@font-face{font-family:V;src:url(vazirmatn-400.ttf);font-weight:400}
@font-face{font-family:V;src:url(vazirmatn-800.ttf);font-weight:800}
@page{size:A4;margin:0}
body{font-family:V;font-size:10.7pt;line-height:1.9;color:#1c2b25;direction:rtl;
  text-align:justify;hyphens:none;margin:0}
h1.chapter-title{font-size:18.4pt;font-weight:800;line-height:1.5;color:#12261f;
  margin:0 0 6mm;padding:0 0 4mm;border-bottom:2.6pt solid #8a5a12}
h2{font-size:13.1pt;font-weight:800;color:#12261f;margin:5.2mm 0 2mm;line-height:1.55}
h3{font-size:11.3pt;font-weight:800;color:#24463a;margin:4.4mm 0 1.8mm}
p{margin:0 0 2.2mm}
ul,ol{margin:2mm 0 3.2mm;padding-right:7mm}
li{margin:0 0 1.2mm}
ol{list-style:none;padding-right:8mm}
ol .n{display:inline-block;min-width:5.4mm;color:#8a5a12;font-weight:800}
strong{font-weight:800}
em{font-style:normal;color:#3d5a4d}
.tw{margin:3mm 0 4.2mm}
table{width:100%;border-collapse:collapse;font-size:8.5pt;line-height:1.6}
table,tr,td,th{direction:rtl}
th{background:#eef2ee;font-weight:800;text-align:right;padding:1.6mm 2mm;border:0.5pt solid #b9c6bd}
td{padding:1.4mm 2mm;border:0.5pt solid #cfd8d1;vertical-align:top;text-align:right}
blockquote{margin:3mm 0;padding:2.4mm 3.4mm;border-right:2.4pt solid #8a5a12;
  background:#f7f5ee;font-size:10.1pt}
code{font-family:V;font-size:9.2pt;background:#eef2ee}
.li{margin:0 0 1.2mm;padding-right:4.6mm;text-indent:-4.6mm}
.li .n{color:#8a5a12;font-weight:800}
p.cap{font-size:8.5pt;color:#5b6b63;text-align:center;margin:0 0 3.6mm;line-height:1.7}
figure{margin:3.2mm 0;text-align:center}
img{max-width:100%}
"""


class Paginator:
    """Pose des blocs mesurés sur des pages A4, avec report automatique."""

    def __init__(self, doc: pymupdf.Document, archive: pymupdf.Archive, css: str = CSS):
        self.doc = doc
        self.archive = archive
        self.css = css
        self.page = None
        self.y = TOP
        self.scratch_doc = pymupdf.open()
        self._cache: dict[str, float] = {}
        self._measures = 0
        self._tmpdir = Path(tempfile.mkdtemp(prefix="livre-"))
        self._ckpt = 0

    def measure(self, html: str) -> float:
        if html in self._cache:
            return self._cache[html]
        # Une page brouillon neuve par mesure : réutiliser la même page accumule
        # les objets insérés et le processus finit par être tué par l'OOM.
        scratch = self.scratch_doc.new_page(width=PAGE_W, height=2400)
        try:
            rect = pymupdf.Rect(MARGIN_X0, 0, MARGIN_X1, 2400)
            spare, _ = scratch.insert_htmlbox(rect, html, css=self.css, archive=self.archive,
                                              scale_low=1)
            used = 2400 - spare
        finally:
            self.scratch_doc.delete_page(scratch.number)
        self._measures += 1
        if self._measures % 120 == 0:
            self.scratch_doc.close()
            self.scratch_doc = pymupdf.open()
        self._cache[html] = used
        return used

    def new_page(self):
        self.page = self.doc.new_page(width=PAGE_W, height=PAGE_H)
        self.y = TOP
        if self.doc.page_count % 24 == 0:
            self.compact()

    def compact(self):
        """Sauvegarde/recharge le document pour libérer la mémoire des polices."""
        self._ckpt += 1
        path = self._tmpdir / f"ckpt-{self._ckpt}.pdf"
        self.doc.save(str(path), garbage=3, deflate=True)
        last = self.doc.page_count - 1
        self.doc.close()
        self.doc = pymupdf.open(str(path))
        self.page = self.doc[last]
        path.unlink(missing_ok=True)

    def room(self) -> float:
        return BOTTOM - self.y - 8

    def place(self, html: str, h: float, low: float = 1.0):
        if self.page is None:
            self.new_page()
        rect = pymupdf.Rect(MARGIN_X0, self.y, MARGIN_X1, self.y + h + 1.2)
        self.page.insert_htmlbox(rect, html, css=self.css, archive=self.archive, scale_low=low)
        self.y += h

    def place_flowing(self, html: str, h: float) -> bool:
        if h <= self.room():
            self.place(html, h)
            return True
        chunks = _para_chunks(html)
        if not chunks:
            return False
        buf: list[str] = []
        while chunks:
            trial = buf + [chunks[0]]
            th = self.measure("<p>" + " ".join(trial) + "</p>")
            if th <= self.room() or not buf:
                buf = trial
                chunks.pop(0)
                continue
            body = "<p>" + " ".join(buf) + "</p>"
            self.place(body, self.measure(body))
            self.new_page()
            buf = []
        if buf:
            body = "<p>" + " ".join(buf) + "</p>"
            self.place(body, self.measure(body))
        return True

    def place_table(self, head: list[str], rows: list[list[str]]) -> None:
        """Pose un tableau ; s'il déborde, coupe par lignes et répète l'en-tête."""
        def render(rs, with_head=True):
            out = ['<div class="tw"><table>']
            if with_head:
                out.append("<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead>")
            out.append("<tbody>")
            for r in rs:
                out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            out.append("</tbody></table></div>")
            return "".join(out)

        rest = list(rows)
        first = True
        while rest:
            html_all = render(rest)
            h_all = self.measure(html_all)
            if h_all <= self.room():
                if self.page is None:
                    self.new_page()
                self.place(html_all, h_all)
                return
            if self.room() < 60:          # trop peu de place : nouvelle page
                self.new_page()
                continue
            # plus grand préfixe qui tient
            lo, hi, best = 1, len(rest), 0
            while lo <= hi:
                mid = (lo + hi) // 2
                h = self.measure(render(rest[:mid], with_head=True))
                if h <= self.room():
                    best, lo = mid, mid + 1
                else:
                    hi = mid - 1
            if best == 0:
                if first:
                    # une seule ligne ne tient pas : on la pose de force
                    if self.page is None:
                        self.new_page()
                    self.place(render(rest[:1]), self.measure(render(rest[:1])))
                    rest = rest[1:]
                    first = False
                    self.new_page()
                    continue
                self.new_page()
                continue
            if self.page is None:
                self.new_page()
            body = render(rest[:best])
            self.place(body, self.measure(body))
            rest = rest[best:]
            first = False
            if rest:
                self.new_page()

    def place_figure(self, src: str, base: Path, width: float) -> float:
        p = (base / src).resolve() if not Path(src).is_absolute() else Path(src)
        if p.suffix.lower() == ".svg" and p.exists():
            fig = svg_page(p, width)
            h = fig[0].rect.height
            if h > self.room() and self.y > TOP:
                self.new_page()
            if self.page is None:
                self.new_page()
            rect = pymupdf.Rect(MARGIN_X0, self.y, MARGIN_X0 + width, self.y + h)
            self.page.show_pdf_page(rect, fig, 0)
            self.y += h
            return h
        if p.exists():
            # photo : largeur utile, hauteur au prorata, plafonnée à 95 mm
            pix = pymupdf.Pixmap(str(p))
            w = min(width, BODY_W)
            h = w * pix.height / pix.width
            if h > 95 * 72 / 25.4:
                h = 95 * 72 / 25.4
                w = h * pix.width / pix.height
            if h + 10 > self.room() and self.y > TOP:
                self.new_page()
            if self.page is None:
                self.new_page()
            x0 = MARGIN_X0 + (BODY_W - w) / 2
            rect = pymupdf.Rect(x0, self.y, x0 + w, self.y + h)
            self.page.insert_image(rect, filename=str(p))
            self.y += h
            return h
        return 0.0

    def close(self):
        self.scratch_doc.close()


# ---------------------------------------------------------------- front matter
TITLE_CSS = CSS + """
.tp{font-size:12pt}
.tp .series{font-size:9.6pt;color:#5b6b63;letter-spacing:.2pt}
.tp .ttl{font-size:27pt;font-weight:800;line-height:1.55;color:#12261f;margin-top:14mm}
.tp .rule{width:38mm;height:2.4pt;background:#8a5a12;margin:9mm 0}
.tp .sub{font-size:11.6pt;line-height:1.95;color:#3d5a4d}
.tp .author{font-size:13.4pt;font-weight:800;margin-top:30mm}
.tp .author small{display:block;font-weight:400;font-size:9.6pt;color:#5b6b63;margin-top:2.4mm;
  line-height:1.8}
.tp .ed{font-size:9.2pt;color:#7a8a82;margin-top:22mm}
.tp .pub{font-size:9.2pt;color:#5b6b63;margin-top:4mm}
"""


def _page(doc, html: str, css: str, rect=(56, 46, 539, 812), archive=None):
    page = doc.new_page(width=PAGE_W, height=PAGE_H)
    page.insert_htmlbox(pymupdf.Rect(rect), html, css=css, archive=archive, scale_low=1)
    return page


def front_matter(doc, meta: dict, root: Path, archive, toc_rows, chunks=None, toc_css=None) -> None:
    titre = meta.get("titre", "")
    sous = meta.get("sousTitre", "")
    auteur = meta.get("auteur", "")
    edition = meta.get("edition", "")

    # ---- faux-titre ----------------------------------------------------
    _page(doc, f"""<div class="tp" style="padding-top:120mm;text-align:center">
      <div style="font-size:16pt;font-weight:800;color:{DEEP}">{htmlmod.escape(titre)}</div>
      <div style="width:26mm;height:1.6pt;background:{ACCENT};margin:6mm auto 0"></div>
      <div style="font-size:8.8pt;color:#7a8a82;margin-top:14mm">
        مجموعهٔ فرمولاسیون و بهداشت · زیبولوژی</div>
    </div>""", TITLE_CSS, archive=archive)

    # ---- page de titre -------------------------------------------------
    _page(doc, f"""<div class="tp" style="padding-top:44mm">
      <div class="series">مجموعهٔ فرمولاسیون و بهداشت · زیبولوژی</div>
      <div class="ttl">{htmlmod.escape(titre)}</div>
      <div class="rule"></div>
      <div class="sub">{htmlmod.escape(sous)}</div>
      <div class="author">{htmlmod.escape(auteur)}
        <small>دکترای داروسازی (PharmD)، دانشگاه علوم پزشکی تهران<br>
          متخصص فرمولاسیون محصولات آرایشی و مراقبت شخصی</small></div>
      <div class="ed">{htmlmod.escape(edition)}</div>
      <div class="pub">زیبولوژی · ۲۰۲۶</div>
    </div>""", TITLE_CSS, archive=archive)

    # ---- page de droits -------------------------------------------------
    _page(doc, f"""<div class="tp" style="font-size:9.4pt;line-height:2.0">
      <div style="font-size:13pt;font-weight:800;color:{DEEP};margin-bottom:8mm">
        اطلاعات کتاب</div>
      <table style="width:100%;border-collapse:collapse;font-size:9.2pt">
        <tr><td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9;width:34%">عنوان</td>
            <td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9">{htmlmod.escape(titre)}</td></tr>
        <tr><td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9">زیرعنوان</td>
            <td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9">{htmlmod.escape(sous)}</td></tr>
        <tr><td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9">نویسنده</td>
            <td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9">{htmlmod.escape(auteur)}</td></tr>
        <tr><td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9">ناشر</td>
            <td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9">زیبولوژی (Zibology) — مجموعهٔ فرمولاسیون و بهداشت</td></tr>
        <tr><td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9">ویراست</td>
            <td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9">{htmlmod.escape(edition)}</td></tr>
        <tr><td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9">زبان</td>
            <td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9">فارسی</td></tr>
        <tr><td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9">شناسهٔ محصول</td>
            <td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9">{htmlmod.escape(meta.get("slug", ""))}</td></tr>
        <tr><td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9">سال انتشار</td>
            <td style="padding:1.6mm 2mm;border-bottom:.4pt solid #d8ded9">۲۰۲۶</td></tr>
      </table>

      <div style="font-size:12.4pt;font-weight:800;color:{DEEP};margin:11mm 0 5mm">
        حقوق نشر و یادآوری‌های ضروری</div>
      <p>© ۲۰۲۶ زیبولوژی. همهٔ حقوق محفوظ است. بازتولید، توزیع یا انتشار کامل یا بخشی از این
      کتاب، در هر شکل و با هر وسیله، بدون اجازهٔ کتبی ناشر ممنوع است. نقل‌قول علمی کوتاه با
      ذکر کامل منبع، مجاز و مورد استقبال است.</p>
      <p>این کتاب یک مرجع آموزشی و علمی در حوزهٔ مراقبت و فرمولاسیون محصولات آرایشی و
      بهداشتی است. محتوای آن جایگزین معاینه، تشخیص یا درمان پزشکی نیست. تشخیص و درمان
      {meta.get("noteMedicale", "بیماری‌های پوست و ناخن، از جمله عفونت، بیماری قارچی، پسوریازیس، اگزما و ضایعات مشکوک، در حوزهٔ پزشک متخصص است.")}</p>
      <p>فرمول‌های این کتاب برای آموزش و ارزیابی طراحی شده‌اند. پیش از عرضهٔ هر محصول در هر
      بازار، سازگاری با مقررات همان بازار، سقف مجاز مواد، الزامات برچسب‌گذاری و ارزیابی
      ایمنی باید به‌صورت مستقل بررسی و مستند شود. ارقام پایداری و اثربخشی که در متن به
      منابع علمی نسبت داده شده‌اند، نتیجهٔ آزمون‌های انجام‌شده در همین کتاب نیستند.</p>
      <p>تصویر نویسنده، تصویر رسمی ایشان است. طرح جلد اختصاصی این جلد است. شکل‌های
      شماتیک (SVG) اثر تیم تألیف مجموعه‌اند. عکس‌های آموزشی، تصاویر شبیه‌سازی‌شده با
      شرح صریح در زیرنویس‌اند و نباید به‌عنوان مستند بالینی یا نتیجهٔ آزمون خوانده شوند.</p>
      <div style="margin-top:10mm;font-size:8.6pt;color:#7a8a82">
        چاپ و انتشار دیجیتال · نسخهٔ PDF · A4 · وبگاه: zibology.ir</div>
    </div>""", TITLE_CSS, archive=archive)

    # ---- page de l'auteur (photo) --------------------------------------
    photo = REPO / "public/images/auteur/dr-aria-moradkhani.jpg"
    page = doc.new_page(width=PAGE_W, height=PAGE_H)
    page.insert_htmlbox(
        pymupdf.Rect(56, 46, 539, 140),
        f"""<div class="tp"><div style="font-size:16.4pt;font-weight:800;color:{DEEP}">
        دربارهٔ نویسنده</div>
        <div style="width:30mm;height:2pt;background:{ACCENT};margin-top:4mm"></div></div>""",
        css=TITLE_CSS, archive=archive, scale_low=1)
    photo_w = 118
    if photo.exists():
        pix = pymupdf.Pixmap(str(photo))
        photo_h = photo_w * pix.height / pix.width
        prect = pymupdf.Rect(MARGIN_X1 - photo_w, 160, MARGIN_X1, 160 + photo_h)
        page.insert_image(prect, filename=str(photo), keep_proportion=True)
        # bio à gauche de la photo
        bio_x1 = MARGIN_X1 - photo_w - 12
        page.insert_htmlbox(
            pymupdf.Rect(MARGIN_X0, 160, bio_x1, 160 + photo_h),
            f"""<div style="font-size:9.6pt;line-height:2.0;text-align:justify;direction:rtl">
            <b style="font-size:12.4pt">{htmlmod.escape(meta.get("auteur", "دکتر آریا مرادخانی"))}</b><br>
            {meta.get("auteurBioCourt", "دکترای داروسازی (PharmD) از دانشگاه علوم پزشکی تهران و متخصص فرمولاسیون محصولات آرایشی و مراقبت شخصی است.")}</div>""",
            css=TITLE_CSS, archive=archive, scale_low=1)
        y_after = max(160 + photo_h + 10, 170)
    else:
        y_after = 170
    bio = meta.get("bioAuteur")
    if not bio and meta.get("slug") == "dast-pa-nakhon-fa":
        bio = (
            "<p>دست، پا و ناخن، سه ناحیه‌ای که هر روز کار می‌کنند و کمترین سهم را از بحث‌های "
            "مراقبت پوست دارند، محور این کتاب‌اند. رویکرد نویسنده در این جلد، ساختن پلی است "
            "میان سه حوزه‌ای که معمولاً جدا آموزش داده می‌شوند: فیزیولوژی پوست و ناخن، "
            "مراقبت روزمره و ایمن، و فرمولاسیون محصولات تخصصی.</p>"
            "<p>در تدوین این کتاب، سه اصل رعایت شده است. نخست، دقت ساختاری: هر تصمیم فرمولی "
            "به ویژگی مشخصی از بافت هدف گره خورده است — ضخامت لایهٔ شاخی، نبود غدهٔ چربی در "
            "کف دست و پا، آرایش ویژهٔ کراتین ناخن. دوم، شفافیت شواهد: آنجا که شواهد قوی است "
            "با اطمینان نوشته شده، و آنجا که شواهد محدود یا متناقض است، محدودیت آن صریح "
            "بیان شده است. سوم، مسئولیت ایمنی: مرز میان مراقبت آرایشی و درمان پزشکی در تمام "
            "فصل‌ها روشن نگه داشته شده و نشانه‌های ارجاع به متخصص، جداگانه فهرست شده‌اند.</p>")
    if not bio:
        bio = (
            "<p>این کتاب، مرجع آموزشی حوزهٔ فرمولاسیون و مراقبت از پوست است. رویکرد آن، "
            "ساختن پلی است میان فیزیولوژی پوست، شیمی مواد مؤثره و تصمیم‌های عملی "
            "فرمولاسیون.</p>"
            "<p>در تدوین آن، سه اصل رعایت شده است: دقت ساختاری (هر تصمیم فرمولی به "
            "ویژگی مشخصی از بافت هدف گره خورده)، شفافیت شواهد (تفکیک صریح آزمون "
            "آزمایشگاهی از مطالعهٔ انسانی) و مسئولیت ایمنی (روشن نگه‌داشتن مرز میان "
            "محصول آرایشی و درمان پزشکی).</p>")
    page.insert_htmlbox(
        pymupdf.Rect(MARGIN_X0, y_after, MARGIN_X1, 790),
        f"""<div style="font-size:9.6pt;line-height:2.05;text-align:justify;direction:rtl">
        {bio}
        </div>""",
        css=TITLE_CSS, archive=archive, scale_low=1)

    # ---- sommaire : pages calculées par l'appelant ---------------------
    for chunk in (chunks or [toc_rows]):
        h_rows = "".join(
            f'<tr><td class="tn">{htmlmod.escape(t)}</td><td class="tp">{fa_num(p)}</td></tr>'
            for t, p in chunk)
        _page(doc, f'<div class="toc"><h1>فهرست مطالب</h1>'
                   f'<table class="toctab"><tbody>{h_rows}</tbody></table></div>',
              toc_css, rect=(56, 52, 539, 812), archive=archive)


def running_heads(doc, meta: dict, archive, chapter_pages: list[tuple[str, int]],
                  body_start: int) -> None:
    """Titres courants + folios en chiffres persans (pages liminaires exclues)."""
    titre_court = meta.get("titre", "")
    starts = {p: t for t, p in chapter_pages}
    ordered = sorted(chapter_pages, key=lambda x: x[1])
    css = CSS + ".rh{font-size:7.6pt;color:#8b9a92;direction:rtl}"

    def chapter_at(page_no: int) -> str:
        current = ""
        for t, p in ordered:
            if p <= page_no:
                current = t
            else:
                break
        return current

    start_pages = set(starts)
    for n, page in enumerate(doc, start=1):
        if n < body_start:
            continue
        title = chapter_at(n)
        # pas de titre courant sur la page d'ouverture d'un chapitre
        if n not in start_pages and title:
            page.insert_htmlbox(
                pymupdf.Rect(48, 26, 547, 42),
                f'<div class="rh">{htmlmod.escape(title)}</div>',
                css=css, archive=archive, scale_low=1)
        page.insert_htmlbox(
            pymupdf.Rect(48, 28, 200, 42),
            f'<div class="rh">{htmlmod.escape(titre_court)}</div>',
            css=css, archive=archive, scale_low=1)
        page.draw_rect(pymupdf.Rect(48, 44, 547, 44.4), color=None,
                       fill=(0.82, 0.86, 0.83))
        page.insert_htmlbox(
            pymupdf.Rect(40, 812, 555, 830),
            f'<div class="fol">{fa_num(n)}</div>',
            css=CSS + ".fol{font-size:8.4pt;color:#7a8a82;text-align:center;direction:rtl}",
            archive=archive, scale_low=1)


# ---------------------------------------------------------------------- build
def _toc_chunks(rows: list[tuple[str, int]], archive, css: str, box_h: float):
    """Répartit les entrées du sommaire sur des pages, par mesure réelle."""
    per_page, buf = [], []
    for item in rows:
        trial = buf + [item]
        h_rows = "".join(
            f'<tr><td class="tn">{htmlmod.escape(t)}</td><td class="tp">{fa_num(p)}</td></tr>'
            for t, p in trial)
        probe = pymupdf.open()
        pg = probe.new_page(width=PAGE_W, height=2400)
        spare, _ = pg.insert_htmlbox(
            pymupdf.Rect(56, 0, 539, 2400),
            f'<div class="toc"><h1>فهرست مطالب</h1><table class="toctab"><tbody>{h_rows}</tbody></table></div>',
            css=css, archive=archive, scale_low=0.55)
        used = 2400 - spare
        probe.close()
        if used > box_h and buf:
            per_page.append(buf)
            buf = [item]
        else:
            buf = trial
    if buf:
        per_page.append(buf)
    return per_page


def _build_corps(root: Path, meta: dict, archive) -> tuple[pymupdf.Document, list[tuple[str, int]]]:
    doc = pymupdf.open()
    chapters = []
    for rel in meta["chapitres"]:
        md = (root / rel).read_text(encoding="utf-8")
        m = re.search(r"^#\s+(.+)$", md, re.M)
        chapters.append((rel, m.group(1).strip() if m else Path(rel).stem, md))

    pag = Paginator(doc, archive)
    starts: list[tuple[str, int]] = []
    for rel, chapter_title, md in chapters:
        pag.new_page()
        starts.append((chapter_title, pag.doc.page_count))
        blocks = md_to_blocks(md)

        # légendes en italique qui répètent le texte interne du SVG
        kept = []
        for idx, b in enumerate(blocks):
            if b["kind"] == "p" and idx > 0 and blocks[idx - 1]["kind"] == "figure":
                src = blocks[idx - 1].get("src", "")
                if src.lower().endswith(".svg"):
                    svg_path = (root / "chapitres" / src).resolve()
                    if svg_path.exists():
                        inner = " ".join(svg_path.read_text(encoding="utf-8").split())
                        plain = " ".join(re.sub(r"<[^>]+>", "", b["html"]).split())
                        if plain and plain[:28] in inner:
                            continue
            kept.append(b)
        blocks = kept

        # légendes de figure → style dédié
        for b in blocks:
            if b["kind"] == "p" and re.match(r"^<p>\s*<em>", b["html"]):
                b["html"] = b["html"].replace("<p>", '<p class="cap">', 1)
            b["h"] = pag.measure(b["html"])

        i = 0
        while i < len(blocks):
            b = blocks[i]
            # fin de chapitre : si la queue (souvent la liste des références) dépasse
            # de peu la place restante, on la compose d'un bloc, resserrée, plutôt
            # que d'ouvrir une page à deux lignes. seuil relevé à 2.6 pour absorber
            # les queues plus longues (tableaux de fin inclus)
            rest_h = sum(x["h"] for x in blocks[i:])
            if (rest_h > pag.room() and rest_h <= pag.room() * 2.6
                    and pag.room() > 60 and all(x["kind"] in ("p", "li", "h3", "h2", "quote")
                                                for x in blocks[i:])):
                joined = "".join(x["html"] for x in blocks[i:])
                pag.place(joined, pag.room(), low=0.58)
                break
            group = [b]
            if b["kind"] in ("h1", "h2", "h3") and i + 1 < len(blocks):
                group.append(blocks[i + 1])
            gh = sum(g["h"] for g in group)
            # paire titre+paragraphe : si elle déborde de peu, composer resserrée
            if (gh > pag.room() and pag.y > TOP and len(group) == 2
                    and pag.room() > 40 and gh <= pag.room() * 2.2
                    and all(g["kind"] in ("h2", "h3", "p", "li") for g in group)):
                pag.place("".join(g["html"] for g in group), pag.room(), low=0.60)
                i += len(group)
                continue
            if gh > pag.room() and pag.y > TOP:
                # anti-page-blanche : un petit bloc qui déborde de peu est composé
                # en corps légèrement réduit plutôt que rejeté sur une page presque vide
                room = pag.room()
                if (len(group) == 1 and b["kind"] in ("p", "li", "quote", "h3", "h2")
                        and 34 <= room and b["h"] <= room * 2.4):
                    pag.place(b["html"], room, low=0.60)
                    i += 1
                    continue
                if (len(group) == 1 and b["kind"] == "p"
                        and pag.place_flowing(b["html"], b["h"])):
                    i += 1
                    continue
                pag.new_page()
            for g in group:
                if g["kind"] == "figure":
                    pag.place_figure(g["src"], root / "chapitres", BODY_W)
                elif g["kind"] == "table":
                    pag.place_table(g["head"], g["rows"])
                else:
                    pag.place(g["html"], g["h"])
            i += len(group)
    pag.close()
    return pag.doc, starts


def build_pdf(slug: str, out: Path, cover: Path | None = None) -> dict:
    root = REPO / "content/livres" / slug
    meta = json.loads((root / "meta.json").read_text(encoding="utf-8"))
    archive = pymupdf.Archive(str(FONTS))
    archive.add(str(root))

    corps, starts = _build_corps(root, meta, archive)

    # ---- point fixe : nombre de pages de sommaire ----------------------
    # front = 4 pages fixes + N pages de sommaire ; N dépend du nombre de
    # lignes, pas des numéros ⇒ deux itérations suffisent.
    toc_css = TITLE_CSS + """
    .toc h1{font-size:17pt;font-weight:800;margin:0 0 6mm;color:#12261f}
    .toctab{width:100%;border-collapse:collapse}
    .toctab td{padding:1.45mm 0;border:0;
      font-size:9.1pt;line-height:1.5;vertical-align:bottom}
    .toctab td.tn{text-align:right;width:86%}
    .toctab td.tp{text-align:left;width:14%;color:#8a5a12;font-weight:800}
    """
    n_toc_pages = 1
    for _ in range(4):
        front_len = 4 + n_toc_pages
        rows = [(t, front_len + p) for t, p in starts]
        chunks = _toc_chunks(rows, archive, toc_css, 812 - 52 - 26)
        if len(chunks) == n_toc_pages:
            break
        n_toc_pages = len(chunks)
    front_len = 4 + n_toc_pages
    rows = [(t, front_len + p) for t, p in starts]

    # ---- document final : liminaires + corps ---------------------------
    final = pymupdf.open()
    if cover and cover.exists():
        page = final.new_page(width=PAGE_W, height=PAGE_H)
        page.insert_image(page.rect, filename=str(cover))
    front_matter(final, meta, root, archive, rows, chunks=chunks, toc_css=toc_css)
    final.insert_pdf(corps)
    corps.close()

    body_start = front_len + 1  # +1 pour la couverture
    running_heads(final, meta, archive, [(t, p + front_len) for t, p in starts], body_start)

    total = final.page_count
    titre = meta.get("titre", "")
    bookmarks = [(1, titre, 1), (1, "پیش‌گفتار و مقدمه", body_start)]
    for t, p in starts:
        bookmarks.append((1, t, p + front_len))
    final.set_toc(bookmarks)
    final.set_metadata({"title": titre, "author": meta.get("auteur", ""),
                        "subject": meta.get("sousTitre", ""),
                        "creator": "زیبولوژی — مجموعهٔ فرمولاسیون و بهداشت",
                        "producer": "PyMuPDF"})
    out.parent.mkdir(parents=True, exist_ok=True)
    final.save(str(out), deflate=True, garbage=4)
    final.close()
    return {"pages": total, "bookmarks": len(bookmarks), "chapters": len(starts),
            "front": front_len}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--out")
    args = ap.parse_args()
    slug = args.slug
    out = Path(args.out) if args.out else REPO / "content/books" / slug / f"{slug}.pdf"
    cover = REPO / "content/livres" / slug / "images/couverture" / f"couverture-{slug}.jpg"
    if not cover.exists():
        legacy = REPO / "content/livres" / slug / "images/couverture/couverture.jpg"
        cover = legacy if legacy.exists() else None
    info = build_pdf(slug, out, cover)
    print(f"{slug}: {info['pages']} صفحه، {info['bookmarks']} نشان، {info['chapters']} فصل → {out}")


if __name__ == "__main__":
    main()
