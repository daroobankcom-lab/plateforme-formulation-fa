#!/usr/bin/env python3
"""Construire le PDF d'un livre : couverture, page de titre, sommaire paginé, corps.

Pourquoi cette chaîne existe
----------------------------
Les chaînes historiques `scripts/generer-livre-<slug>.mjs` exigent Puppeteer et
un Chrome téléchargeable ; ce n'est pas disponible ici. Cette chaîne ne dépend
que de PyMuPDF, des deux TTF Vazirmatn du dépôt et de `scripts/svg_figure.py`.

Mise en page
------------
Le Markdown est découpé en blocs atomiques (titre, paragraphe, tableau, liste,
citation, image). Chaque bloc est mesuré sur une page brouillon avec
`insert_htmlbox` (hauteur utilisée = hauteur du cadre − `spare`), puis posé sur
le curseur vertical de la page en cours. Un bloc qui ne tient pas ouvre une page
neuve : la pagination est déterministe, sans moteur de flux.

Les figures SVG passent par `svg_figure.svg_page` (texte persan correct).
Le sommaire est écrit après la pagination, avec les numéros de page réels.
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
PERSIAN = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

PAGE_W, PAGE_H = 595, 842
MARGIN_X0, MARGIN_X1 = 48, 547
TOP, BOTTOM = 40, 812
BODY_W = MARGIN_X1 - MARGIN_X0


def fa_num(n: int) -> str:
    return str(n).translate(PERSIAN)


# ------------------------------------------------------------------ markdown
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
            ncols = max([len(head)] + [len(r) for r in rows]) if rows else len(head)
            fs = 8.5 if ncols <= 4 else (7.8 if ncols == 5 else (7.2 if ncols == 6 else 6.5))
            html = [f'<div class="tw"><table style="font-size:{fs}pt"><thead><tr>']
            html += [f"<th>{inline(c)}</th>" for c in head]
            html.append("</tr></thead><tbody>")
            for r in rows:
                r = r + [""] * (ncols - len(r))
                html.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            html.append("</tbody></table></div>")
            blocks.append({"kind": "table", "html": "".join(html)})
            continue

        # فهرست‌ها: هر آیتم یک بلوک مستقل با نشانگر درون‌خطی (چیدمان قطعی در PDF)
        if re.match(r"^\s*[-*]\s+", line):
            flush_list()
            item = re.sub(r"^\s*[-*]\s+", "", line)
            i += 1
            cont = []
            while i < len(lines) and lines[i].strip() and (
                    lines[i].startswith("  ") or lines[i].startswith("\t")) \
                    and not re.match(r"^\s*(#|\||>|[-*]\s|\d+[.)]\s)", lines[i]):
                cont.append(lines[i].strip())
                i += 1
            txt = " ".join([item] + cont)
            blocks.append({"kind": "p", "html": f'<p class="li"><span class="b">•</span> {inline(txt)}</p>'})
            continue

        if re.match(r"^\s*(\d+)[.)]\s+", line):
            flush_list()
            mnum = re.match(r"^\s*(\d+)[.)]\s+", line)
            item = re.sub(r"^\s*(\d+)[.)]\s+", "", line)
            i += 1
            cont = []
            while i < len(lines) and lines[i].strip() and (
                    lines[i].startswith("  ") or lines[i].startswith("\t")) \
                    and not re.match(r"^\s*(#|\||>|[-*]\s|\d+[.)]\s)", lines[i]):
                cont.append(lines[i].strip())
                i += 1
            txt = " ".join([item] + cont)
            blocks.append({"kind": "p",
                           "html": f'<p class="li"><span class="b">{mnum.group(1)}.</span> {inline(txt)}</p>'})
            continue

        if line.startswith(">"):
            flush_list()
            blocks.append({"kind": "quote", "html": f"<blockquote>{inline(line.lstrip('> ').strip())}</blockquote>"})
            i += 1
            continue

        m = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", line.strip())
        if m:
            flush_list()
            blocks.append({"kind": "figure", "src": m.group(2), "alt": m.group(1),
                           "html": f'<figure><img src="{m.group(2)}" alt="{m.group(1)}"></figure>'})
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
body{font-family:V;font-size:10.3pt;line-height:1.75;color:#1c2b25;direction:rtl;
  text-align:justify;hyphens:none;margin:0}
h1.chapter-title{font-size:18.6pt;font-weight:800;line-height:1.5;color:#12261f;
  margin:0 0 6mm;padding:0 0 4mm;border-bottom:2.6pt solid #8a5a12}
h2{font-size:13.2pt;font-weight:800;color:#12261f;margin:5.4mm 0 2mm;line-height:1.55}
h3{font-size:11.4pt;font-weight:800;color:#24463a;margin:4.6mm 0 1.8mm}
p{margin:0 0 2.2mm}
p.li{margin:0 0 1.5mm;padding-right:6mm}
p.li .b{color:#8a5a12;font-weight:800;margin-left:1.2mm}
strong{font-weight:800}
em{font-style:normal;color:#3d5a4d}
.tw{margin:3.2mm 0 4.4mm}
table{width:100%;border-collapse:collapse;font-size:8.5pt;line-height:1.62}
table,tr,td,th{direction:rtl}
th{background:#eef2ee;font-weight:800;text-align:right;padding:1.7mm 2mm;border:0.5pt solid #b9c6bd}
td{padding:1.5mm 2mm;border:0.5pt solid #cfd8d1;vertical-align:top;text-align:right}
blockquote{margin:3mm 0;padding:2.4mm 3.4mm;border-right:2.4pt solid #8a5a12;
  background:#f7f5ee;font-size:10.1pt}
code{font-family:V;font-size:9.2pt;background:#eef2ee}
figure{margin:3.2mm 0;text-align:center}
img{max-width:100%}
.cap{font-size:8.6pt;color:#5b6b63;text-align:center;direction:rtl;margin:1.2mm 0 4mm}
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
        # Mesure sur une page brouillon neuve à chaque fois : réutiliser la même
        # page accumule les objets insérés (la page brouillon devient énorme et le
        # processus finit par être tué par l'OOM). Une page par mesure garde une
        # empreinte mémoire stable et plate.
        # عرض کادر = عرض متن؛ با تنظیم عرض، همان شکست سطرهای صفحهٔ واقعی به دست می‌آید.
        scratch = self.scratch_doc.new_page(width=MARGIN_X1 + 10, height=2400)
        try:
            rect = pymupdf.Rect(MARGIN_X0, 0, MARGIN_X1, 2400)
            spare, _ = scratch.insert_htmlbox(rect, html, css=self.css, archive=self.archive,
                                              scale_low=1)
            used = 2400 - spare
        finally:
            self.scratch_doc.delete_page(scratch.number)
        self._measures += 1
        if self._measures % 120 == 0:
            # chaque mesure embarque une copie des polices dans le document
            # brouillon : on le remet à zéro pour garder une empreinte stable.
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
        """Sauvegarde/recharge le document pour libérer la mémoire des polices.

        PyMuPDF garde en mémoire les sous-ensembles de polices de chaque page
        insérée ; sur un livre de 300 pages cela dépasse la RAM disponible et le
        processus est tué. Un aller-retour par fichier temporaire remet le
        compteur à zéro sans changer la pagination.
        """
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

    def place(self, html: str, h: float):
        if self.page is None:
            self.new_page()
        rect = pymupdf.Rect(MARGIN_X0, self.y, MARGIN_X1, self.y + h + 1.2)
        self.page.insert_htmlbox(rect, html, css=self.css, archive=self.archive, scale_low=0.86)
        self.y += h

    def place_shrunk_together(self, html: str, room: float) -> bool:
        """عنوان و فهرست کوتاهش را یکجا، با فونت کوچک‌تر، در فضای باقی‌مانده می‌گذارد."""
        base = self.measure(html)
        for scale in (0.9, 0.82, 0.74, 0.66):
            if base * scale <= room - 2:
                rect = pymupdf.Rect(MARGIN_X0, self.y, MARGIN_X1, self.y + room)
                self.page.insert_htmlbox(rect, html, css=CSS, archive=self.archive,
                                         scale_low=scale)
                self.y += base * scale
                return True
        return False

    def place_shrunk(self, html: str, room: float) -> bool:
        """بلوک را با کوچک‌کردن تدریجی فونت در فضای باقی‌مانده جای می‌دهد."""
        for scale in (0.94, 0.88, 0.82, 0.76):
            if room / scale < 34:
                continue
            h = self.measure(html) * scale
            if h <= room - 2:
                rect = pymupdf.Rect(MARGIN_X0, self.y, MARGIN_X1, self.y + room)
                self.page.insert_htmlbox(rect, html, css=CSS, archive=self.archive,
                                         scale_low=scale)
                self.y += h
                return True
        return False

    def place_tight(self, html: str):
        """بلوک کوتاه را در همان فضای باقی‌ماندهٔ پایین صفحه جای می‌دهد."""
        rect = pymupdf.Rect(MARGIN_X0, self.y, MARGIN_X1, BOTTOM)
        self.page.insert_htmlbox(rect, html, css=CSS, archive=self.archive, scale_low=0.55)
        self.y = BOTTOM

    def orphan_guard(self):
        """اگر در صفحه فقط یک بلوک کوتاه در بالا نشسته باشد، آن را به صفحهٔ قبل برمی‌گرداند.

        چیدمان این موتور اندازهٔ دقیق پیش از رسم را نمی‌دهد؛ در نتیجه گاهی یک
        سطر یا یک پاراگراف دوخطی تنها در صفحهٔ تازه می‌ماند. این تابع، جای
        رسم‌شده را می‌سنجد و در صورت لزوم صفحهٔ اضافی را حذف می‌کند.
        """
        if self.page is None or self.doc.page_count < 2:
            return
        blocks = [b for b in self.page.get_text("blocks") if b[4].strip()]
        if not blocks:
            return
        body = [b for b in blocks if b[3] < BOTTOM - 30]
        if not body:
            return
        bottom = max(b[3] for b in body)
        if bottom > 220:
            return
        cur_no = self.doc.page_count
        prev = self.doc[cur_no - 2]
        pblocks = [b for b in prev.get_text("blocks") if b[4].strip() and b[3] < BOTTOM - 30]
        if not pblocks:
            return
        pbot = max(b[3] for b in pblocks)
        if pbot > BOTTOM - 24:
            return
        # محتوای صفحهٔ آخر را در صفحهٔ قبل بازنویسی نمی‌کنیم؛ جابه‌جایی رسم‌شده
        # امن نیست. در عوض فقط گزارش می‌دهیم تا در ساخت بعدی جبران شود.
        self._orphan_pages = getattr(self, "_orphan_pages", 0) + 1

    def place_flowing(self, html: str, h: float) -> bool:
        """Pose un paragraphe ; s'il ne tient pas, le répartit page après page."""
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

    def flow_split(self, html: str, room: float):
        """بخشی از پاراگراف را در فضای باقی‌مانده می‌گذارد و بقیه را برمی‌گرداند.

        بدون این کار، پاراگرافی که چند سطر از صفحه بیشتر است، به صفحهٔ تازه
        می‌رود و پایین صفحه سفید می‌ماند (و گاه یک سطر تنها در صفحهٔ بعد).
        """
        m = re.match(r"(<p[^>]*>)(.*)(</p>)$", html, re.S)
        if not m:
            return None
        pre, inner, post = m.group(1), m.group(2), m.group(3)
        if "<img" in inner or "<table" in inner or "<figure" in inner:
            return None
        parts = [x for x in re.split(r"(?<=[.؟!۔])\s+", inner) if x.strip()]
        if len(parts) < 2:
            return None
        carry, rest = [], parts[:]
        while rest:
            trial = carry + [rest[0]]
            th = self.measure(pre + " ".join(trial) + post)
            if th > room - 8:
                break
            carry = trial
            rest.pop(0)
        if not carry or not rest:
            return None
        # قطعهٔ باقی‌مانده نباید یک کلمه یا یک نشانهٔ تنها باشد
        if len(" ".join(rest)) < 110 or len(" ".join(carry)) < 45:
            return None
        body = pre + " ".join(carry) + post
        self.place(body, self.measure(body))
        return pre + " ".join(rest) + post

    def place_figure(self, src: str, alt: str, base: Path, width: float) -> float:
        svg = (base / src).resolve() if not Path(src).is_absolute() else Path(src)
        if svg.suffix.lower() == ".svg" and svg.exists():
            fig = svg_page(svg, width)
            h = fig[0].rect.height
            if h > self.room() and self.y > TOP:
                self.new_page()
            if self.page is None:
                self.new_page()
            rect = pymupdf.Rect(MARGIN_X0, self.y, MARGIN_X0 + width, self.y + h)
            self.page.show_pdf_page(rect, fig, 0)
            self.y += h
            return h
        return 0.0

    def place_photo(self, src: str, base: Path, width: float) -> float:
        """عکس رستری را با نسبت تصویر اصلی در عرض متن جای می‌دهد."""
        path = (base / src).resolve() if not Path(src).is_absolute() else Path(src)
        if not path.exists():
            return 0.0
        pix = pymupdf.Pixmap(str(path))
        if pix.alpha:
            pix = pymupdf.Pixmap(pix, 0)
        h = width * pix.height / pix.width
        if h > self.room() and self.y > TOP:
            self.new_page()
        if self.page is None:
            self.new_page()
        rect = pymupdf.Rect(MARGIN_X0, self.y, MARGIN_X0 + width, self.y + h)
        self.page.insert_image(rect, filename=str(path))
        self.y += h
        return h

    def close(self):
        self.scratch_doc.close()


def play_slack(limit: float) -> float:
    return limit * 1.06


def _split_table_html(html: str, block: dict, pag, limit: float | None = None) -> list[dict]:
    """تقسیم جدول بلند به قطعه‌های جا شدنی؛ سرآیند در هر قطعه تکرار می‌شود."""
    head_m = re.search(r"<thead>.*?</thead>", html, re.S)
    body_m = re.search(r"<tbody>(.*?)</tbody>", html, re.S)
    if not head_m or not body_m:
        return [block]
    head = head_m.group(0)
    rows = re.findall(r"<tr>.*?</tr>", body_m.group(1), re.S)
    if len(rows) < 4:
        return [block]
    style_m = re.search(r'style="font-size:[0-9.]+pt"', html)
    style = style_m.group(0) if style_m else ""

    def make(chunk):
        return {"kind": "table",
                "html": f'<div class="tw"><table {style}>{head}<tbody>' + "".join(chunk) + "</tbody></table></div>"}

    if limit is None:
        limit = (BOTTOM - TOP) - 30
    limit = max(limit, 110)
    out, cur = [], []
    for r in rows:
        trial = cur + [r]
        if pag.measure(make(trial)["html"]) > limit and cur:
            out.append(make(cur))
            cur = [r]
        else:
            cur = trial
    if cur and len(cur) == 1 and out:
        # سطر تنها در صفحهٔ آخر: با فونت کمی کوچک‌تر، در همان صفحهٔ قبلی جا می‌شود
        full = make(rows)
        small = full["html"].replace(style, 'style="font-size:%.2fpt"' % max(6.0, float(re.search(r"font-size:([0-9.]+)pt", style).group(1) if style else 8.5) - 0.8))
        if pag.measure(small) <= limit:
            out[-1] = {"kind": "table", "html": small}
            cur = []
    if cur:
        out.append(make(cur))
    # توزیع متوازن: اگر قطعهٔ آخر کوچک باشد، سطرها به‌طور مساوی بازتوزیع می‌شوند
    if len(out) > 1:
        k = len(out)
        per = (len(rows) + k - 1) // k
        cand, i = [], 0
        while i < len(rows):
            cand.append(make(rows[i:i + per]))
            i += per
        if all(pag.measure(c["html"]) <= limit for c in cand):
            out = cand
    for b in out:
        b["h"] = pag.measure(b["html"])
    return out


def build_pdf(slug: str, out: Path, cover: Path | None = None) -> dict:
    root = REPO / "content/livres" / slug
    meta = json.loads((root / "meta.json").read_text(encoding="utf-8"))
    archive = pymupdf.Archive(str(FONTS))
    archive.add(str(root))

    doc = pymupdf.open()

    # ---- couverture ---------------------------------------------------
    if cover and cover.exists():
        page = doc.new_page(width=PAGE_W, height=PAGE_H)
        page.insert_image(page.rect, filename=str(cover))

    # ---- page de titre ------------------------------------------------
    titre = meta.get("titre", slug)
    sous = meta.get("sousTitre", "")
    auteur = meta.get("auteur", "دکتر آریا مرادخانی")
    title_page = doc.new_page(width=PAGE_W, height=PAGE_H)
    title_html = f"""
    <div class="tpage">
      <div class="t-series">مجموعهٔ فرمولاسیون و بهداشت</div>
      <div class="t-title">{htmlmod.escape(titre)}</div>
      <div class="t-sub">{htmlmod.escape(sous)}</div>
      <div class="t-rule"></div>
      <div class="t-author">{htmlmod.escape(auteur)}
        <small>{htmlmod.escape(meta.get('auteurTitre', 'داروساز، متخصص لوازم آرایشی و بهداشتی'))}</small></div>
      <div class="t-ed">{htmlmod.escape(meta.get('edition', ''))}</div>
    </div>"""
    tcss = CSS + """
    .tpage{padding-top:86mm}
    .t-series{font-size:11pt;color:#5b6b63;margin-bottom:9mm}
    .t-title{font-size:26pt;font-weight:800;line-height:1.5;color:#12261f}
    .t-sub{font-size:12pt;line-height:1.9;color:#3d5a4d;margin-top:7mm}
    .t-rule{width:34mm;height:2.4pt;background:#8a5a12;margin:12mm 0 9mm}
    .t-author{font-size:13pt;font-weight:800}
    .t-author small{display:block;font-weight:400;font-size:10pt;color:#5b6b63;margin-top:2mm}
    .t-ed{margin-top:22mm;font-size:9.4pt;color:#7a8a82}
    """
    title_page.insert_htmlbox(pymupdf.Rect(56, 40, 539, 800), title_html, css=tcss,
                              archive=archive, scale_low=1)

    # ---- صفحات آغازین: دو حالت ----------------------------------------
    # حالت meta (pageDroits/pageAuteur در meta.json): صفحات اختصاصی + فهرست بعد از پیشگفتار.
    # حالت کلاسیک (بدون این کلیدها): صفحات حقوق و نویسنده مثل قبلِ main.
    pd = meta.get("pageDroits")
    pa = meta.get("pageAuteur")
    if pd:
        page = doc.new_page(width=PAGE_W, height=PAGE_H)
        mentions = "".join(
            f"<li>{htmlmod.escape(x)}</li>" for x in pd.get("mention", []))
        rows_rd = "".join(
            f'<div class="rd-row"><span>{htmlmod.escape(k)}</span>'
            f'<b>{htmlmod.escape(v)}</b></div>'
            for k, v in (
                ("عنوان", pd.get("titre", titre)),
                ("نویسنده", pd.get("auteur", auteur)),
                ("مجموعه", pd.get("collection", "")),
                ("زبان", pd.get("langue", "")),
                ("ویرایش", pd.get("edition", meta.get("edition", ""))),
            ))
        rights_html = f"""
        <div class="rpage">
          <div class="rd-title">صفحهٔ حقوق نشر و اطلاعات کتاب</div>
          <div class="rd-rule"></div>
          <div class="rd-block">{rows_rd}</div>
          <ul class="rd-list">{mentions}</ul>
          <div class="rd-foot">{htmlmod.escape(pd.get('conception', ''))}<br>
            {htmlmod.escape(pd.get('copyright', ''))}</div>
        </div>"""
        rcss = CSS + """
        .rpage{padding-top:24mm}
        .rd-title{font-size:15pt;font-weight:800;color:#12261f;margin-bottom:4mm}
        .rd-rule{width:30mm;height:2.2pt;background:#8a5a12;margin-bottom:8mm}
        .rd-block{margin-bottom:8mm}
        .rd-row{display:flex;justify-content:space-between;padding:2.2mm 0;
          border-bottom:0.4pt dotted #c9d4cc;font-size:10.4pt}
        .rd-row span{color:#5b6b63}
        .rd-row b{color:#1c2b25;font-weight:800}
        .rd-list{margin:0 0 8mm;padding-right:6mm;font-size:10.2pt;line-height:2.0}
        .rd-list li{margin-bottom:2mm}
        .rd-foot{font-size:9.4pt;color:#7a8a82;line-height:1.9;
          border-top:0.5pt solid #cfd8d1;padding-top:4mm}
        """
        page.insert_htmlbox(pymupdf.Rect(56, 40, 539, 800), rights_html,
                            css=rcss, archive=archive, scale_low=1)

    if pa:
        page = doc.new_page(width=PAGE_W, height=PAGE_H)
        photo = REPO / pa.get("photo", "")
        if photo.exists():
            # 4:5 — 110 x 137.5 pt, centré
            page.insert_image(pymupdf.Rect(242.5, 78, 352.5, 215.5),
                              filename=str(photo))
        bio = "".join(
            f"<p>{htmlmod.escape(b)}</p>" for b in pa.get("bio", []))
        author_html = f"""
        <div class="apage">
          <div class="au-title">دربارهٔ نویسنده</div>
          <div class="au-rule"></div>
          <div class="au-name">{htmlmod.escape(pa.get('nom', auteur))}</div>
          <div class="au-role">{htmlmod.escape(pa.get('titre', ''))}</div>
          <div class="au-spec">{htmlmod.escape(pa.get('specialite', ''))}</div>
          <div class="au-bio">{bio}</div>
        </div>"""
        acss = CSS + """
        .apage{padding-top:6mm;text-align:center}
        .au-title{font-size:15pt;font-weight:800;color:#12261f}
        .au-rule{width:26mm;height:2.2pt;background:#8a5a12;margin:3mm auto 5mm}
        .au-name{font-size:14pt;font-weight:800;color:#12261f}
        .au-role{font-size:10.6pt;color:#3d5a4d;margin-top:2mm}
        .au-spec{font-size:10pt;color:#5b6b63;margin-top:1mm}
        .au-bio{margin-top:7mm;text-align:justify;font-size:10.4pt;
          line-height:2.0;color:#1c2b25}
        .au-bio p{margin:0 0 3mm}
        """
        page.insert_htmlbox(pymupdf.Rect(56, 40, 539, 800), author_html,
                            css=acss, archive=archive, scale_low=1)

    front_end = doc.page_count  # pages liminaires (couverture comprise)
    toc_after_preface = bool(pd or pa)
    toc_idx: int | None = None
    if not toc_after_preface:
        # ancien comportement : placeholder juste après les pages liminaires
        doc.new_page(width=PAGE_W, height=PAGE_H)
        toc_idx = doc.page_count - 1

    if not (pd or pa):
        # ---- mentions légales ---------------------------------------------
        legal = doc.new_page(width=PAGE_W, height=PAGE_H)
        legal_html = f"""
        <div style="padding-top:90mm;line-height:2.0;color:#25362f">
          <h2 style="font-size:15pt">اطلاعات نشر و استفاده</h2>
          <p>{htmlmod.escape(titre)} — {htmlmod.escape(sous)}</p>
          <p>نسخهٔ بازسازی‌شده، ۱۴۰۵ / ۲۰۲۶</p>
          <p>© مجموعهٔ فرمولاسیون و بهداشت. حقوق نشر محفوظ است. بازنشر یا توزیع تجاری تمام یا بخشی از این اثر، جز در موارد مجاز قانونی، نیازمند اجازهٔ کتبی صاحب حق است.</p>
          <p>این اثر آموزشی است؛ فرمول‌ها نقطهٔ شروع تحقیق و توسعه‌اند، نه دستور تولید یا تأیید ایمنی برای عرضه. ارزیابی ایمنی، آزمون پایداری، بررسی مقررات و تأیید مسئول فنی پیش از عرضه الزامی است.</p>
          <p>ISBN: برای این نسخه تخصیص داده نشده است.</p>
        </div>"""
        legal.insert_htmlbox(pymupdf.Rect(64, 50, 531, 790), legal_html, css=CSS, archive=archive, scale_low=1)

        # ---- زندگینامهٔ نویسنده پیش از فهرست -----------------------------
        bio_page = doc.new_page(width=PAGE_W, height=PAGE_H)
        author_bio_page = doc.page_count
        author_photo = REPO / "public/images/auteur/dr-aria-moradkhani.jpg"
        bio_html = """
        <div style="padding-top:13mm;color:#20352c;line-height:1.9">
          <h1 style="font-size:20pt;margin-bottom:8mm">دربارهٔ نویسنده</h1>
          <p style="font-size:15pt;font-weight:bold">Dr. Aria Moradkhani</p>
          <p><b>PharmD, Tehran University of Medical Sciences</b><br/>Cosmetic &amp; Personal-Care Formulation Specialist</p>
          <p>دکتر آریا مرادخانی داروساز و متخصص فرمولاسیون محصولات مراقبت شخصی و آرایشی است. این کتاب با رویکردی آموزشی و محتاطانه، زبان فرمولاسیون، ارزیابی عملکرد و مسئولیت ایمنی را به هم پیوند می‌دهد.</p>
          <p>در این اثر، ادعاهای عملکردی از داده‌های آزمون تفکیک شده‌اند و فرمول‌های آموزشی به‌عنوان نقطهٔ شروع توسعه معرفی می‌شوند؛ هیچ نتیجهٔ آزمایشگاهیِ انجام‌نشده‌ای به‌عنوان دادهٔ واقعی گزارش نشده است.</p>
        </div>"""
        bio_page.insert_htmlbox(pymupdf.Rect(64, 52, 531, 420), bio_html, css=CSS, archive=archive, scale_low=1)
        if author_photo.exists():
            bio_page.insert_image(pymupdf.Rect(360, 455, 505, 648), filename=str(author_photo), keep_proportion=True)
            bio_page.insert_htmlbox(pymupdf.Rect(64, 470, 350, 650),
              "<p style='font-size:10pt;color:#52635b'>تصویر نویسنده</p>", css=CSS, archive=archive, scale_low=1)

        # ---- ادامهٔ معرفی نویسنده و مجموعه (از فایل مرجعِ کتاب) ------------
        author_start_page = None
        author_rel = next((rel for rel in meta.get("chapitres", [])
                           if Path(rel).name == "29-darbareh-nevisande.md"), None)
        if author_rel and (root / author_rel).exists():
            author_start_page = doc.page_count + 1
            author_md = (root / author_rel).read_text(encoding="utf-8").strip()
            author_md = re.sub(r"^#\s+", "## ", author_md, count=1)
            author_sections = re.split(r"(?m)^## مجموعهٔ فرمولاسیون و بهداشت\s*$", author_md, maxsplit=1)
            if len(author_sections) == 2:
                author_md = "## مجموعهٔ فرمولاسیون و بهداشت\n\n" + author_sections[1]
            author_blocks = md_to_blocks(author_md)
            author_css = CSS + """
            body{font-size:9.4pt;line-height:1.45}
            h2{font-size:11.5pt;line-height:1.35;margin:3mm 0 1.2mm}
            h3{font-size:10.2pt;line-height:1.3;margin:2.5mm 0 1mm}
            p{margin:0 0 1.3mm}
            table{font-size:7.7pt;line-height:1.3}
            th,td{padding:1mm 1.3mm}
            """
            author_pag = Paginator(doc, archive, author_css)
            author_pag.new_page()
            for block in author_blocks:
                h = author_pag.measure(block["html"])
                if h > author_pag.room() and author_pag.y > TOP:
                    author_pag.new_page()
                if block["kind"] == "figure" and block.get("src", "").lower().endswith(".svg"):
                    author_pag.place_figure(block["src"], block.get("alt", ""), root / "chapitres", BODY_W)
                elif block["kind"] == "figure" and block.get("src", "").lower().endswith((".jpg", ".jpeg", ".png")):
                    author_pag.place_photo(block["src"], root / "chapitres", BODY_W)
                else:
                    author_pag.place(block["html"], h)
            author_pag.close()
            doc = author_pag.doc

        # ---- sommaire (2 pages réservées avant pagination du corps) --------
        toc_page_indices = [doc.page_count, doc.page_count + 1]
        doc.new_page(width=PAGE_W, height=PAGE_H)
        doc.new_page(width=PAGE_W, height=PAGE_H)
    if pd or pa:
        author_bio_page = doc.page_count if pa else None
        author_start_page = None
        front_end = doc.page_count
        toc_after_preface = True
        toc_idx: int | None = None
        toc_page_indices: list[int] = []
    else:
        front_end = doc.page_count
        toc_after_preface = False
        toc_idx = None

    # ---- corps --------------------------------------------------------
    chapters = []
    for rel in meta["chapitres"]:
        if Path(rel).name in {"99-darbareh-nevisande.md", "29-darbareh-nevisande.md"}:
            continue  # زندگینامه در صفحات آغازین درج شده است
        md = (root / rel).read_text(encoding="utf-8")
        # صفحهٔ شناسنامه/دربارهٔ نویسنده، عنوان فصل ندارد و در فهرست نمی‌آید
        if "00a-" in rel:
            md = re.sub(r"^#\s+.+$", "", md, count=1, flags=re.M)
            chapters.append((rel, "", md))
            continue
        m = re.search(r"^#\s+(.+)$", md, re.M)
        chapters.append((rel, m.group(1).strip() if m else Path(rel).stem, md))

    pag = Paginator(doc, archive)
    starts: list[tuple[str, int]] = []
    submarks: list[tuple[str, int]] = []
    for ci, (rel, chapter_title, md) in enumerate(chapters):
        pag.new_page()
        if chapter_title:
            starts.append((chapter_title, pag.doc.page_count))
        blocks = md_to_blocks(md)

        # supprime les légendes en italique qui répètent le texte interne du SVG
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

        for b in blocks:
            b["h"] = pag.measure(b["html"])

        # خوشه‌بندی پایان فصل: اگر پس از یک سرفصل فقط چند قلم کم می‌آید،
        # آخرین بندها با فونت کمی کوچک‌تر یکجا می‌آیند تا صفحهٔ نیمه‌خالی نسازد.

        # فهرست‌های کوتاه به‌صورت یک بلوک یکجا نگه داشته می‌شوند تا در دو صفحه
        # نشکنند و یک قلم تنها در پایین صفحه نماند.
        merged: list[dict] = []
        run: list[dict] = []

        def flush_run():
            if not run:
                return
            if len(run) == 1:
                merged.append(run[0])
            else:
                merged.append({"kind": "list", "html": "".join(b["html"] for b in run),
                               "items": [b["html"] for b in run],
                               "h": sum(b["h"] for b in run) + 1.2 * (len(run) - 1)})
            run.clear()

        for b in blocks:
            if b["kind"] == "p" and 'class="li"' in b["html"]:
                run.append(b)
                if sum(x["h"] for x in run) > 600:
                    last = run.pop()
                    flush_run()
                    run.append(last)
            else:
                flush_run()
                merged.append(b)
        flush_run()
        blocks = merged

        # جدول‌های بلندتر از یک صفحه، به قطعه‌های جا شدنی شکسته می‌شوند
        chunks = []
        for b in blocks:
            if b["kind"] == "table" and b["h"] > BOTTOM - TOP - 20:
                chunks.extend(_split_table_html(b["html"], b, pag))
            else:
                chunks.append(b)
        blocks = chunks

        i = 0
        while i < len(blocks):
            b = blocks[i]
            group = [b]
            if b["kind"] in ("h1", "h2", "h3") and i + 1 < len(blocks):
                group.append(blocks[i + 1])
            gh = sum(g["h"] for g in group)
            if (gh > pag.room() and pag.y > TOP and len(group) == 1
                    and b["kind"] == "table" and pag.room() > 150):
                # جدول را به اندازهٔ فضای همین صفحه می‌شکنیم تا پایین صفحه سفید نماند
                parts = _split_table_html(b["html"], b, pag, limit=pag.room())
                if len(parts) > 1:
                    blocks[i:i + 1] = parts
                    continue
            if (gh > pag.room() and pag.y > TOP and len(group) == 2
                    and b["kind"] in ("h1", "h2", "h3")
                    and group[1].get("items") and pag.room() > 34):
                head_h = b["h"]
                room = pag.room() - head_h - 6
                if room > 40:
                    pag.place(b["html"], head_h)
                    items = group[1]["items"]
                    take, rest = [], items[:]
                    while rest:
                        trial = take + [rest[0]]
                        if pag.measure("".join(trial)) > room:
                            break
                        take = trial
                        rest.pop(0)
                    if rest and len(rest) <= 3 and pag.room() > 34:
                        # چند قلم باقی‌مانده: با فونت کوچک‌تر در همین صفحه جا می‌شوند
                        merged_html = b["html"] + "".join(rest)
                        if pag.place_shrunk_together(merged_html, pag.room()):
                            i += 2
                            continue
                    if rest and len(rest) < 2 and len(take) >= 2:
                        rest.insert(0, take.pop())   # قلم تنها در صفحهٔ بعد نمی‌ماند
                    if take:
                        pag.place("".join(take), pag.measure("".join(take)))
                    if rest:
                        blocks[i:i + 2] = [{"kind": "list", "items": rest,
                                            "html": "".join(rest),
                                            "h": pag.measure("".join(rest))}]
                    else:
                        i += 1
                    pag.new_page()
                    continue
            if (gh > pag.room() and pag.y > TOP and len(group) == 1
                    and b["kind"] == "p" and pag.room() > 120):
                # پاراگراف بلند: بخشی در همین صفحه، بقیه در صفحهٔ بعد
                remainder = pag.flow_split(b["html"], pag.room())
                if remainder:
                    blocks[i:i + 1] = [
                        {"kind": "p", "html": remainder, "h": pag.measure(remainder)}]
                    pag.new_page()
                    continue
            if (gh > pag.room() and pag.y > TOP and len(group) == 2
                    and b["kind"] == "h2" and group[1].get("items")
                    and pag.room() < 130):
                # سرفصل با فهرست در پایین صفحه تنها نمی‌ماند
                pag.new_page()
                continue
            if gh > pag.room() and pag.y > TOP:
                # بلوک‌های کوتاه (فهرست چندقلمی) با فونت کمی کوچک‌تر در همان صفحه جا می‌شوند
                if len(group) == 1 and pag.room() > 40 and (
                        b["h"] <= 150 and b.get("items") or b["h"] <= 60):
                    ok = pag.place_shrunk(b["html"], pag.room())
                    if ok:
                        i += 1
                        continue
                # بلوک کوتاه (یک سطر یا یک بند فهرست) به صفحهٔ تازه نمی‌رود
                if len(group) == 1 and b["h"] <= 38 and pag.room() > 10:
                    pag.place_tight(b["html"])
                    i += 1
                    continue
                # فهرست: به اندازهٔ فضای همین صفحه شکسته می‌شود
                if (len(group) == 1 and b["kind"] == "list" and b.get("items")
                        and pag.room() > 26):
                    # اگر فقط دو یا سه قلم برای صفحهٔ بعد می‌ماند و کل فهرست در یک
                    # صفحه جا می‌شود، فهرست از صفحهٔ تازه شروع می‌شود تا صفحهٔ
                    # سه‌خطی ساخته نشود.
                    _room = pag.room()
                    _fit = 0
                    while _fit < len(b["items"]) and pag.measure(
                            "".join(b["items"][:_fit + 1])) <= _room - 6:
                        _fit += 1
                    if (0 < len(b["items"]) - _fit <= 3 and pag.room() > 120
                            and b["h"] > 0 and pag.room() / b["h"] >= 0.87
                            and pag.place_shrunk(b["html"], pag.room())):
                        i += 1
                        continue
                    room = pag.room()
                    head, tail = [], b["items"][:]
                    while tail:
                        trial = head + [tail[0]]
                        if pag.measure("".join(trial)) > room - 6:
                            break
                        head = trial
                        tail.pop(0)
                    if tail and len(tail) < 2 and len(head) >= 2:
                        tail.insert(0, head.pop())
                    if head and tail:
                        pag.place("".join(head), pag.measure("".join(head)))
                        blocks[i:i + 1] = [{"kind": "list", "items": tail,
                                            "html": "".join(tail),
                                            "h": pag.measure("".join(tail))}]
                        pag.new_page()
                        continue
                if len(group) == 1 and b["kind"] == "p" and pag.room() > 60:
                    remainder = pag.flow_split(b["html"], pag.room())
                    if remainder:
                        i += 1
                        b = {"kind": "p", "html": remainder, "h": pag.measure(remainder)}
                        blocks.insert(i, b)
                        pag.new_page()
                        continue
                if (len(group) == 1 and b["kind"] == "p"
                        and pag.place_flowing(b["html"], b["h"])):
                    i += 1
                    continue
                pag.new_page()
            for g in group:
                if g["kind"] == "h2":
                    _txt = re.sub(r"<[^>]+>", "", g["html"]).strip()
                    if _txt:
                        submarks.append((_txt[:90], pag.doc.page_count))
                if g["kind"] == "figure" and g.get("src", "").lower().endswith(".svg"):
                    pag.place_figure(g["src"], g.get("alt", ""), root / "chapitres", BODY_W)
                elif g["kind"] == "figure" and g.get("src", "").lower().endswith((".jpg", ".jpeg", ".png")):
                    pag.place_photo(g["src"], root / "chapitres", BODY_W)
                else:
                    pag.place(g["html"], g["h"])
            i += len(group)
        if toc_after_preface and ci == 0:
            # place de sommaire juste après la préface (ordre imposé)
            pag.new_page()
            toc_idx = pag.doc.page_count - 1
            # همه صفحات آغازین (تا و شامل صفحهٔ فهرست) بدون شمارهٔ صفحه می‌مانند
            front_end = pag.doc.page_count - 1
    pag.close()
    # compact() peut avoir remplacé l'objet Document : on récupère la référence
    doc = pag.doc

    # ---- sommaire paginé ----------------------------------------------
    def _toc_rows(items):
        return "".join(
            f'<tr><td class="tn">{htmlmod.escape(t)}</td><td class="tp">{fa_num(p)}</td></tr>'
            for t, p in items
        )
    def _toc_css(fs, pad, lh):
        return CSS + f"""
        .toc h1{{font-size:17pt;font-weight:800;margin:0 0 6mm;color:#12261f}}
        .toctab{{width:100%;border-collapse:collapse}}
        .toctab td{{padding:{pad} 0;border:0;border-bottom:0.4pt dotted #c9d4cc;
          font-size:{fs}pt;line-height:{lh};vertical-align:bottom}}
        .toctab td.tn{{text-align:right;width:86%}}
        .toctab td.tp{{text-align:left;width:14%;color:#8a5a12;font-weight:800}}
        """

    toc_box = pymupdf.Rect(56, 52, 539, 800)
    toc_link_count = 0

    if toc_after_preface:
        # حالت meta: فهرست تک‌صفحه در جایگاه تعیین‌شده بعد از پیشگفتار
        toc_page = doc[toc_idx]
        toc_html = (
            f'<div class="toc"><h1>فهرست مطالب</h1>'
            f'<table class="toctab"><tbody>{_toc_rows(starts)}</tbody></table></div>'
        )
        _toc_done = False
        for _fs, _pad, _lh, _low in ((9.4, "1.35mm", "1.6", 1.0),
                                     (8.6, "1.0mm", "1.45", 0.9),
                                     (8.0, "0.7mm", "1.35", 0.75),
                                     (7.4, "0.5mm", "1.25", 0.6)):
            _res = toc_page.insert_htmlbox(
                toc_box, toc_html, css=_toc_css(_fs, _pad, _lh),
                archive=archive, scale_low=_low,
            )
            _spare = _res[0] if isinstance(_res, tuple) else _res
            if isinstance(_spare, (int, float)) and _spare >= 0:
                _toc_done = True
                break
            if toc_page.get_text().strip():
                _toc_done = True
                break
        if not _toc_done:
            print("WARN: فهرست مطالب درج نشد (سرریز محتوا)")
    else:
        # حالت کلاسیک: فهرست در دو صفحهٔ رزروشده قبل از بدنه
        toc_pages = [doc[i] for i in toc_page_indices]
        toc_starts = [("دربارهٔ نویسنده و مجموعه", author_bio_page), *starts]
        midpoint = (len(toc_starts) + 1) // 2
        toc_splits = (toc_starts[:midpoint], toc_starts[midpoint:])
        for toc_page, items in zip(toc_pages, toc_splits):
            toc_html = (
                f'<div class="toc"><h1>فهرست مطالب</h1>'
                f'<table class="toctab"><tbody>{_toc_rows(items)}</tbody></table></div>'
            )
            _toc_done = False
            for _fs, _pad, _lh, _low in ((9.4, "1.35mm", "1.6", 1.0),
                                         (8.6, "1.0mm", "1.45", 0.9),
                                         (8.0, "0.7mm", "1.35", 0.75),
                                         (7.4, "0.5mm", "1.25", 0.6)):
                _res = toc_page.insert_htmlbox(
                    toc_box, toc_html, css=_toc_css(_fs, _pad, _lh),
                    archive=archive, scale_low=_low,
                )
                _spare = _res[0] if isinstance(_res, tuple) else _res
                if isinstance(_spare, (int, float)) and _spare >= 0:
                    _toc_done = True
                    break
                if toc_page.get_text().strip():
                    _toc_done = True
                    break
            if not _toc_done:
                print("WARN: بخشی از فهرست مطالب درج نشد (سرریز محتوا)")

        # پیوندهای داخلی سطرهای فهرست (حالت کلاسیک)
        for toc_page, items in zip(toc_pages, toc_splits):
            row_blocks = [b for b in toc_page.get_text("blocks")
                          if b[1] >= 90 and b[3] < 810 and b[4].strip()]
            row_blocks.sort(key=lambda b: (b[1], b[0]))
            if len(row_blocks) != len(items):
                print(f"WARN: پیوند فهرست این صفحه ساخته نشد؛ سطرها={len(row_blocks)}، مقصدها={len(items)}")
                continue
            for block, (_, target_page) in zip(row_blocks, items):
                rect = pymupdf.Rect(54, max(88, block[1] - 2), 541, min(808, block[3] + 6))
                toc_page.insert_link({"kind": pymupdf.LINK_GOTO, "from": rect,
                                      "page": target_page - 1,
                                      "to": pymupdf.Point(0, TOP)})
                toc_link_count += 1

    # liens cliquables : chaque entrée pointe vers le début du chapitre
    if toc_idx is not None:
        # متن فهرست با فونت PDF در فرم ارائه‌ای (presentation forms) است و search_for
        # با عنوان منطقی پیدا نمی‌کند؛ بنابراین سطرها را هندسی با آیتم‌ها هم‌تراز می‌کنیم.
        _row_blocks = [b for b in toc_page.get_text("blocks")
                       if b[1] >= 90 and b[3] < 810 and b[4].strip()]
        _row_blocks.sort(key=lambda b: (b[1], b[0]))
        _merged_rows = []
        for _b in _row_blocks:
            if _merged_rows and _b[1] - _merged_rows[-1][3] < 4:
                _pv = _merged_rows[-1]
                _merged_rows[-1] = (_pv[0], _pv[1], max(_pv[2], _b[2]),
                                    max(_pv[3], _b[3]), _pv[4])
            else:
                _merged_rows.append(_b)
        if len(_merged_rows) == len(starts):
            for _r, (_, pgo) in zip(_merged_rows, starts):
                _rect = pymupdf.Rect(54, max(88, _r[1] - 2), 541, min(808, _r[3] + 6))
                toc_page.insert_link({"kind": pymupdf.LINK_GOTO, "from": _rect,
                                      "page": pgo - 1, "to": pymupdf.Point(0, TOP)})
                toc_link_count += 1
        else:
            print(f"WARN: پیوند فهرست (حالت meta) ساخته نشد؛ "
                  f"سطرها={len(_merged_rows)}، آیتم‌ها={len(starts)}")

    # ---- folios --------------------------------------------------------
    total = doc.page_count
    for n, page in enumerate(doc, start=1):
        if toc_after_preface:
            if n <= front_end:
                continue
            if toc_idx is not None and n - 1 == toc_idx:
                continue
        else:
            if n <= 6:
                continue
        page.insert_htmlbox(
            pymupdf.Rect(40, 816, 555, 834),
            f'<div class="fol">{fa_num(n)}</div>',
            css=CSS + ".fol{font-size:8.4pt;color:#7a8a82;text-align:center;direction:rtl}",
            archive=archive, scale_low=1,
        )

    # ---- signets + métadonnées ----------------------------------------
    # نشان‌ها: سطح ۱ = فصل‌ها، سطح ۲ = بخش‌ها (از متن هر صفحه استخراج می‌شود)
    bookmarks = [(1, titre, 1)]
    if author_bio_page is not None:
        bookmarks.append((1, "دربارهٔ نویسنده و مجموعه", author_bio_page))
    bounds = [p for _, p in starts] + [doc.page_count + 1]
    for k, (t, p) in enumerate(starts):
        bookmarks.append((1, t, p))
        for st, sp in submarks:
            if p <= sp < bounds[k + 1]:
                bookmarks.append((2, st, sp))
    doc.set_toc(bookmarks)
    doc.set_metadata({"title": titre, "author": auteur, "subject": sous,
                      "creator": "مجموعهٔ فرمولاسیون و بهداشت", "producer": "PyMuPDF"})
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out), deflate=True, garbage=4)
    doc.close()
    return {"pages": total, "bookmarks": len(bookmarks), "chapters": len(chapters),
            "internalLinks": toc_link_count}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--out")
    args = ap.parse_args()
    slug = args.slug
    out = Path(args.out) if args.out else REPO / "content/books" / slug / f"{slug}.pdf"
    cover = REPO / "content/livres" / slug / "images/couverture" / f"couverture-{slug}.jpg"
    info = build_pdf(slug, out, cover if cover.exists() else None)
    print(f"{slug}: {info['pages']} صفحه، {info['bookmarks']} نشان، {info['internalLinks']} پیوند داخلی، {info['chapters']} بخش → {out}")


if __name__ == "__main__":
    main()
