#!/usr/bin/env python3
"""Chaîne de production isolée du livre « هیالورونیک اسید و آب‌رسانی پوست » (slug : hyaluronic-fa).

Cette chaîne ne touche aucun autre livre et n'écrit pas `data/books.json` : la
mise à jour du catalogue est faite par un script distinct, après contrôle.

Deux sorties, à partir des mêmes sources (chapitres Markdown + meta.json) :

  • `content/livres/pust-charb-akne-fa/livre.html` — HTML autonome (polices,
    couverture et figures encodées en base64, RTL, sommaire cliquable, CSS
    d'impression).
  • `content/livres/pust-charb-akne-fa/pust-charb-akne-fa.pdf` — PDF A4 avec
    couverture, page de titre, page de mentions légales, page de l'auteur,
    préface, sommaire paginé (numéros réels), corps, en-têtes courants, folios
    et signets.

Pourquoi PyMuPDF : les chaînes historiques exigent Puppeteer et un Chrome
téléchargeable, indisponible ici. Tout repose donc sur PyMuPDF, les deux TTF
Vazirmatn du dépôt et `scripts/svg_figure.py` (figures SVG à libellés persans).

Pagination : chaque bloc Markdown (titre, paragraphe, tableau, liste, citation,
figure) est mesuré sur une page brouillon, puis posé au curseur vertical de la
page courante. Un bloc qui ne tient pas ouvre une page neuve ; un tableau trop
haut est scindé en tronçons qui répètent l'en-tête ; un paragraphe trop haut est
réparti phrase par phrase. La pagination est déterministe, sans moteur de flux.
"""
from __future__ import annotations

import argparse
import base64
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
SLUG = "hyaluronic-fa"
ROOT = REPO / "content" / "livres" / SLUG
FONTS = REPO / "public" / "fonts"
AUTEUR_PHOTO = REPO / "public" / "images" / "auteur" / "dr-aria-moradkhani.jpg"

PAGE_W, PAGE_H = 595, 842
M_LEFT, M_RIGHT = 52, 543
TOP, BOTTOM = 70, 788
BODY_W = M_RIGHT - M_LEFT
BODY_H = BOTTOM - TOP

PERSIAN = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

# Palette : marine, turquoise profond, argent — sobre et scientifique.
INK = "#1b2836"
NAVY = "#132a45"
TEAL = "#1a6b72"
SILVER = "#8b9aa8"
RULE = "#ccd6dd"
PALE = "#f2f5f7"

CSS = f"""
@font-face{{font-family:V;src:url(vazirmatn-400.ttf);font-weight:400}}
@font-face{{font-family:V;src:url(vazirmatn-800.ttf);font-weight:800}}
@page{{size:A4;margin:0}}
body{{font-family:V;font-size:11.1pt;line-height:1.92;color:{INK};direction:rtl;
  text-align:justify;hyphens:none;margin:0}}
p{{margin:0 0 3mm}}
h1.chapter-title{{font-size:20pt;font-weight:800;line-height:1.5;color:{NAVY};
  margin:0 0 6mm;padding:0 0 3.6mm;border-bottom:2.2pt solid {TEAL}}}
h2{{font-size:14.2pt;font-weight:800;color:{NAVY};margin:6.4mm 0 2.6mm;line-height:1.6}}
h3{{font-size:11.9pt;font-weight:800;color:{TEAL};margin:5mm 0 1.8mm}}
ul,ol{{margin:2mm 0 3.4mm;padding-right:6mm;list-style:none}}
li{{margin:0 0 1.1mm;padding-right:3.6mm;text-indent:-3.6mm}}
ol{{padding-right:6mm}}
ol .n{{color:{TEAL};font-weight:800;margin-left:1.8mm}}
.b{{color:{TEAL};font-weight:800;margin-left:1.6mm}}
strong{{font-weight:800}}
em{{font-style:normal;color:#3f5566}}
.tw{{margin:3mm 0 4.2mm}}
table{{width:100%;border-collapse:collapse;font-size:8.4pt;line-height:1.6}}
table,tr,td,th{{direction:rtl}}
th{{background:{PALE};font-weight:800;text-align:right;padding:1.6mm 2mm;
  border:0.5pt solid #b6c4cc;color:{NAVY}}}
td{{padding:1.4mm 2mm;border:0.5pt solid #d2dbe1;vertical-align:top;text-align:right}}
blockquote{{margin:3.6mm 0;padding:2.8mm 3.6mm;border-right:2.6pt solid {TEAL};
  background:{PALE};font-size:10.4pt}}
code{{font-family:V;font-size:9.2pt;background:{PALE}}}
.cap{{font-size:8.9pt;color:#5d6d7a;text-align:center;direction:rtl;margin:1mm 0 4.4mm;
  line-height:1.6}}
"""


# --------------------------------------------------------------------- utils
def fa(n: int | str) -> str:
    return str(n).translate(PERSIAN)


def esc(s: str) -> str:
    return htmlmod.escape(s, quote=False)


def inline(text: str) -> str:
    """Micro-syntaxe Markdown → HTML (gras, italique, code)."""
    text = htmlmod.escape(text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*\s][^*]*)\*(?!\*)", r"<em>\1</em>", text)
    return text


# ------------------------------------------------------------------ markdown
def plain_heading(s: str) -> str:
    """Titre sans balisage Markdown (utilisé pour le sommaire et les signets)."""
    s = re.sub(r"\*+([^*]+)\*+", r"\1", s)
    return s.replace("`", "").strip()


def md_to_blocks(md: str) -> list[dict]:
    lines = md.split("\n")
    blocks: list[dict] = []
    i, n = 0, len(lines)
    list_buf: list[str] = []
    list_tag: str | None = None

    def flush_list() -> None:
        nonlocal list_buf, list_tag
        if list_tag:
            blocks.append({"kind": "list", "html": f"<{list_tag}>{''.join(list_buf)}</{list_tag}>"})
        list_buf, list_tag = [], None

    while i < n:
        line = lines[i].rstrip()
        if not line.strip():
            flush_list()
            i += 1
            continue

        if line.startswith("# "):
            flush_list()
            blocks.append({"kind": "h1", "text": plain_heading(line[2:].strip()),
                           "html": f'<h1 class="chapter-title">{inline(line[2:].strip())}</h1>'})
            i += 1
            continue
        if line.startswith("## "):
            flush_list()
            blocks.append({"kind": "h2", "text": plain_heading(line[3:].strip()),
                           "html": f"<h2>{inline(line[3:].strip())}</h2>"})
            i += 1
            continue
        if line.startswith("### "):
            flush_list()
            blocks.append({"kind": "h3", "html": f"<h3>{inline(line[4:].strip())}</h3>"})
            i += 1
            continue

        # tableau GFM : | … | puis ligne de séparation
        if line.lstrip().startswith("|") and i + 1 < n and re.match(r"^\s*\|?[\s:|-]+\|?\s*$", lines[i + 1]):
            flush_list()
            raw = []
            while i < n and lines[i].lstrip().startswith("|"):
                raw.append(lines[i].strip())
                i += 1
            head = [c.strip() for c in raw[0].strip("|").split("|")]
            rows = [[c.strip() for c in r.strip("|").split("|")] for r in raw[2:]]
            blocks.append({"kind": "table", "head": head, "rows": rows})
            continue

        # figure : image seule sur sa ligne ; légende = ligne suivante en italique
        m = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", line.strip())
        if m:
            flush_list()
            alt, src = m.group(1), m.group(2)
            i += 1
            caption = ""
            j = i
            while j < n and not lines[j].strip():
                j += 1
            if j < n and re.fullmatch(r"\*[^*].*\*", lines[j].strip()):
                caption = lines[j].strip()[1:-1].strip()
                i = j + 1
            blocks.append({"kind": "figure", "src": src, "alt": alt, "caption": caption})
            continue

        if re.match(r"^\s*[-*]\s+", line):
            if list_tag != "ul":
                flush_list()
                list_tag = "ul"
            item = re.sub(r"^\s*[-*]\s+", "", line)
            list_buf.append(f'<li><span class="b">•</span> {inline(item)}</li>')
            i += 1
            continue

        if re.match(r"^\s*\d+[.)]\s+", line):
            if list_tag != "ol":
                flush_list()
                list_tag = "ol"
            num = re.match(r"^\s*(\d+)[.)]", line).group(1)
            item = re.sub(r"^\s*\d+[.)]\s+", "", line)
            list_buf.append(f'<li><span class="n">{fa(num)}.</span> {inline(item)}</li>')
            i += 1
            continue

        if line.startswith(">"):
            flush_list()
            quote: list[str] = []
            while i < n and lines[i].startswith(">"):
                quote.append(lines[i].lstrip(">").strip())
                i += 1
            blocks.append({"kind": "quote", "html": f"<blockquote>{inline(' '.join(quote))}</blockquote>"})
            continue

        flush_list()
        para = [line]
        i += 1
        while i < n and lines[i].strip() and not re.match(
                r"^(#|\||>|\s*[-*]\s|\s*\d+[.)]\s|!\[)", lines[i]):
            para.append(lines[i].rstrip())
            i += 1
        blocks.append({"kind": "p", "html": f"<p>{inline(' '.join(para))}</p>"})

    flush_list()
    return blocks


def table_html(head: list[str], rows: list[list[str]]) -> str:
    out = ['<div class="tw"><table><thead><tr>']
    out += [f"<th>{inline(c)}</th>" for c in head]
    out.append("</tr></thead><tbody>")
    for r in rows:
        out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def _para_chunks(html: str) -> list[str] | None:
    """Découpe un <p>…</p> en phrases (pour répartir un paragraphe trop haut)."""
    if not (html.startswith("<p>") and html.endswith("</p>")):
        return None
    inner = html[3:-4]
    parts = [p for p in re.split(r"(?<=[.؟!؛۔])\s+", inner) if p.strip()]
    return parts if len(parts) > 1 else None


# ----------------------------------------------------------------- paginateur
class Paginator:
    """Pose des blocs mesurés sur des pages A4, avec report automatique."""

    def __init__(self, archive: pymupdf.Archive):
        self.doc = pymupdf.open()
        self.archive = archive
        self.page: pymupdf.Page | None = None
        self.y = TOP
        self._cache: dict[str, float] = {}
        self._measures = 0
        self._scratch = pymupdf.open()
        self._tmpdir = Path(tempfile.mkdtemp(prefix="pca-"))
        self._ckpt = 0
        self.headers: dict[int, str] = {}   # index de page (0-based) → en-tête courant
        self.header = ""

    # -- mesure ---------------------------------------------------------
    def measure(self, html: str) -> float:
        if html in self._cache:
            return self._cache[html]
        scratch = self._scratch.new_page(width=PAGE_W, height=2600)
        try:
            rect = pymupdf.Rect(M_LEFT, 0, M_RIGHT, 2600)
            spare, _ = scratch.insert_htmlbox(rect, html, css=CSS, archive=self.archive, scale_low=1)
            used = 2600 - spare
        finally:
            self._scratch.delete_page(scratch.number)
        self._measures += 1
        if self._measures % 120 == 0:
            # chaque mesure embarque une copie des polices : on remet le brouillon à zéro
            self._scratch.close()
            self._scratch = pymupdf.open()
        self._cache[html] = used
        return used

    # -- pages ----------------------------------------------------------
    def new_page(self) -> None:
        self.page = self.doc.new_page(width=PAGE_W, height=PAGE_H)
        self.y = TOP
        self.headers[self.doc.page_count - 1] = self.header
        if self.doc.page_count % 20 == 0:
            self._compact()

    def _compact(self) -> None:
        """Sauvegarde/recharge le document pour libérer la mémoire des polices.

        PyMuPDF conserve les sous-ensembles de polices de chaque page : sur un
        livre de 300 pages, l'empreinte dépasse la RAM disponible. Un aller-retour
        par fichier temporaire la remet à zéro sans changer la pagination.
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
        return BOTTOM - self.y - 6

    def place(self, html: str, h: float) -> None:
        if self.page is None:
            self.new_page()
        rect = pymupdf.Rect(M_LEFT, self.y, M_RIGHT, self.y + h + 1.2)
        self.page.insert_htmlbox(rect, html, css=CSS, archive=self.archive, scale_low=1)
        self.y += h

    # -- figures --------------------------------------------------------
    def place_svg(self, path: Path, max_h: float | None = None) -> float:
        width = BODY_W
        fig = svg_page(path, width, rtl_align=True)
        h = fig[0].rect.height
        limit = min(self.room(), max_h) if max_h else self.room()
        if h > limit and self.y > TOP + 4:
            self.new_page()
            limit = min(self.room(), max_h) if max_h else self.room()
        scale = 1.0
        if h > limit:
            scale = max(0.5, limit / h)
        w = width * scale
        h = h * scale
        x0 = M_LEFT + (BODY_W - w) / 2
        rect = pymupdf.Rect(x0, self.y, x0 + w, self.y + h)
        self.page.show_pdf_page(rect, fig, 0)
        self.y += h
        return h

    def place_raster(self, path: Path, max_h: float = 330) -> float:
        pix = pymupdf.Pixmap(str(path))
        ratio = pix.height / pix.width
        w = BODY_W
        h = w * ratio
        if h > max_h:
            h = max_h
            w = h / ratio
        if h > self.room() and self.y > TOP + 4:
            self.new_page()
        x0 = M_LEFT + (BODY_W - w) / 2
        rect = pymupdf.Rect(x0, self.y, x0 + w, self.y + h)
        self.page.insert_image(rect, filename=str(path), keep_proportion=True)
        self.y += h
        return h

    def close(self) -> None:
        self._scratch.close()


# ------------------------------------------------------------------- builder
def load_meta() -> dict:
    return json.loads((ROOT / "meta.json").read_text(encoding="utf-8"))


def chapter_entries(meta: dict) -> list[tuple[str, str]]:
    out = []
    for rel in meta["chapitres"]:
        md = (ROOT / rel).read_text(encoding="utf-8")
        m = re.search(r"^#\s+(.+)$", md, re.M)
        out.append((rel, plain_heading(m.group(1)) if m else Path(rel).stem))
    return out


class BookBuilder:
    """Compose les liminaires, le corps et le sommaire, puis fusionne le tout."""

    def __init__(self, meta: dict):
        self.meta = meta
        self.archive = pymupdf.Archive(str(FONTS))
        self.archive.add(str(ROOT))
        self.archive.add(str(REPO / "public"))
        self.entries = chapter_entries(meta)
        self.starts: list[tuple[str, str, int]] = []      # (fichier, titre, page corps 1-based)
        self.toc_rows: list[tuple[str, str, int]] = []    # (niveau, titre, page corps 1-based)

    # ------------------------------------------------------------- couverture
    def cover_path(self) -> Path | None:
        name = self.meta.get("couverture") or f"images/couverture/couverture-{SLUG}.jpg"
        path = ROOT / name
        if path.exists():
            return path
        legacy = ROOT / "images/couverture/couverture.jpg"
        return legacy if legacy.exists() else None

    # ------------------------------------------------------------- liminaires
    def front_pages(self) -> pymupdf.Document:
        doc = pymupdf.open()
        meta = self.meta

        # 1 — couverture pleine page
        page = doc.new_page(width=PAGE_W, height=PAGE_H)
        cover = self.cover_path()
        if cover:
            page.insert_image(page.rect, filename=str(cover))

        # 2 — page de titre
        page = doc.new_page(width=PAGE_W, height=PAGE_H)
        page.draw_rect(pymupdf.Rect(0, 0, PAGE_W, 9), color=None, fill=(0.075, 0.165, 0.27))
        tcss = CSS + f"""
        .series{{font-size:9.6pt;color:{TEAL};margin-bottom:26mm}}
        .ttl{{font-size:29pt;font-weight:800;line-height:1.48;color:{NAVY}}}
        .sub{{font-size:12.4pt;line-height:1.95;color:#3f5566;margin-top:8mm}}
        .rule{{width:36mm;height:2pt;background:{TEAL};margin:11mm 0 8mm}}
        .auth{{font-size:14pt;font-weight:800;color:{NAVY}}}
        .auth small{{display:block;font-weight:400;font-size:10pt;color:#5d6d7a;margin-top:2mm}}
        .ed{{margin-top:26mm;font-size:9.4pt;color:#7d8b98}}
        .ed b{{color:{NAVY};font-weight:800}}
        """
        html = f"""<div class="series">{esc(meta.get('collection', ''))}</div>
        <div class="ttl">{esc(meta['titre'])}</div>
        <div class="sub">{esc(meta.get('sousTitre', ''))}</div>
        <div class="rule"></div>
        <div class="auth">{esc(meta['auteur'])}<small>{esc(meta.get('auteurTitreFa', ''))}</small></div>
        <div class="ed"><b>{esc(meta.get('edition', ''))}</b><br>{esc(meta.get('editeur', ''))} · {esc(meta.get('annee', ''))}</div>"""
        page.insert_htmlbox(pymupdf.Rect(56, 150, 539, 800), html, css=tcss, archive=self.archive, scale_low=1)

        # 3 — page de mentions légales
        page = doc.new_page(width=PAGE_W, height=PAGE_H)
        imp = f"""<div class="imp">
        <h2>شناسنامهٔ کتاب</h2>
        <table>
        <tr><th>عنوان</th><td>{esc(meta['titre'])}</td></tr>
        <tr><th>زیرعنوان</th><td>{esc(meta.get('sousTitre', ''))}</td></tr>
        <tr><th>نویسنده</th><td>{esc(meta['auteur'])} — {esc(meta.get('auteurTitreFa', ''))}</td></tr>
        <tr><th>ویراست</th><td>{esc(meta.get('edition', ''))} · {esc(meta.get('annee', ''))}</td></tr>
        <tr><th>ناشر</th><td>{esc(meta.get('editeur', ''))}</td></tr>
        <tr><th>زبان</th><td>فارسی</td></tr>
        <tr><th>گروه مخاطب</th><td>{esc(meta.get('cible', ''))}</td></tr>
        <tr><th>شمارهٔ استاندارد کتاب</th><td>در انتظار تخصیص (ISBN)</td></tr>
        </table>
        <h3>حق نشر و شرایط استفاده</h3>
        <p>© {esc(meta.get('annee', ''))} — {esc(meta['auteur'])}. همهٔ حقوق برای نویسنده محفوظ است. بازنشر کامل یا
        جزئی متن، جدول‌ها و شکل‌ها در هر قالب و رسانه‌ای تنها با اجازهٔ کتبی ناشر مجاز است؛ نقل مطالب با ذکر منبع بلامانع است.</p>
        <h3>مرز آموزشی، آرایشی و درمانی</h3>
        <p>این کتاب برای آموزش زیست‌شناسی آب‌رسانی پوست، شیمی هیالورونان، فرمولاسیون و ارزیابی محصولات
        مرطوب‌کننده نوشته شده است. هیچ فرمول، محصول یا روتین این کتاب نسخهٔ پزشکی نیست و جایگزین تشخیص و درمان
        پزشک متخصص پوست نمی‌شود. خشکی شدید، اگزما، درماتیت، پسوریازیس، زخم و ضایعات التهابی نیازمند ارزیابی
        پزشکی است؛ فرآوردهٔ آرایشی مرطوب‌کننده، درمان این بیماری‌ها نیست.</p>
        <h3>دربارهٔ داده‌ها و آزمون‌ها</h3>
        <p>فرمول‌ها، محاسبات و مطالعات موردی این کتاب طرح‌های آموزشی‌اند. هیچ آزمون پایداری، میکروبی، بالینی یا کارایی
        برای این نسخه انجام نشده و هیچ نتیجهٔ آزمایشگاهی به‌عنوان دادهٔ سنجیده‌شده گزارش نمی‌شود. پیش از عرضهٔ هر فرآورده،
        الزامات مقرراتی بازار هدف، ارزیابی ایمنی و مستندسازی مطابق استانداردهای جاری باید جداگانه انجام شود.</p>
        <p class="small">مشخصات کتاب‌شناختی منابع (نویسنده، سال، مجله) در بخش «منابع» آمده است. در این نسخه هیچ DOI
        درج نشده، مگر آنکه پیش از چاپ با نسخهٔ ناشر راستی‌آزمایی شود؛ خواننده باید پیش از استناد، داده‌های هر منبع را با
        نسخهٔ رسمی ناشر تطبیق دهد.</p>
        </div>"""
        icss = CSS + f"""
        .imp h2{{font-size:16pt;color:{NAVY};margin:0 0 5mm;padding-bottom:2.6mm;
          border-bottom:1.6pt solid {TEAL}}}
        .imp h3{{font-size:10.8pt;color:{TEAL};margin:5mm 0 1.6mm}}
        .imp p{{font-size:9.3pt;line-height:1.72;color:#2c3b4a;margin:0 0 2mm}}
        .imp table{{font-size:8.9pt}}
        .imp th{{width:34mm;background:{PALE}}}
        .imp .small{{font-size:8.1pt;color:#5d6d7a;margin-top:4mm}}
        """
        page.insert_htmlbox(pymupdf.Rect(56, 58, 539, 800), imp, css=icss, archive=self.archive, scale_low=1)

        # 4 — page de l'auteur
        doc.insert_pdf(self.author_page())
        return doc

    def author_page(self) -> pymupdf.Document:
        doc = pymupdf.open()
        page = doc.new_page(width=PAGE_W, height=PAGE_H)
        meta = self.meta
        acss = CSS + f"""
        .ah{{font-size:9.4pt;color:{TEAL};margin-bottom:3mm}}
        .at{{font-size:19pt;font-weight:800;color:{NAVY};margin:0 0 6mm;
          padding-bottom:2.6mm;border-bottom:1.6pt solid {TEAL}}}
        .ab{{font-size:9.9pt;line-height:1.9;color:#26343f}}
        .ab p{{margin:0 0 2.5mm}}
        .credentials{{margin-top:4.5mm;padding:3mm 3.6mm;background:{PALE};
          border-right:2.4pt solid {TEAL};font-size:9.1pt;line-height:1.8}}
        .credentials b{{color:{NAVY}}}
        .cap{{font-size:8.1pt;color:#6b7a87;text-align:center;margin-top:2mm}}
        """
        html = f"""<div class="ah">دربارهٔ نویسنده</div>
        <div class="at">{esc(meta['auteur'])}</div>
        <div class="ab">
        <p>{esc(meta.get('auteurBio1', ''))}</p>
        <p>{esc(meta.get('auteurBio2', ''))}</p>
        <p>{esc(meta.get('auteurBio3', ''))}</p>
        <div class="credentials"><b>تخصص و زمینهٔ فعالیت</b><br>{esc(meta.get('auteurTitreFa', ''))}<br>
        {esc(meta.get('auteurBio4', ''))}</div>
        </div>"""
        page.insert_htmlbox(pymupdf.Rect(56, 58, 539, 408), html, css=acss, archive=self.archive, scale_low=1)
        if AUTEUR_PHOTO.exists():
            pix = pymupdf.Pixmap(str(AUTEUR_PHOTO))
            ratio = pix.height / pix.width
            w, h = 228, 0
            h = w * ratio
            if h > 300:
                h = 300
                w = h / ratio
            x0 = (PAGE_W - w) / 2
            y0 = 452
            page.insert_image(pymupdf.Rect(x0, y0, x0 + w, y0 + h),
                              filename=str(AUTEUR_PHOTO), keep_proportion=True)
            page.insert_htmlbox(pymupdf.Rect(56, y0 + h + 3, 539, y0 + h + 24),
                                '<div class="cap">دکتر آریا مرادخانی — عکس نویسنده (فایل اصلی پروژه)</div>',
                                css=acss, archive=self.archive, scale_low=1)
        return doc

    # -------------------------------------------------------------- le corps
    def build_body(self) -> Paginator:
        meta = self.meta
        pag = Paginator(self.archive)
        part_of = {rel: p for p in (meta.get("parties") or []) for rel in p.get("chapitres", [])}
        current_part = None

        for rel, title in self.entries[1:]:
            part = part_of.get(rel)
            if part is not None and part is not current_part:
                current_part = part
                self._part_divider(pag, part)
            pag.header = title
            pag.new_page()
            self.starts.append((rel, title, pag.doc.page_count))
            self.toc_rows.append(("chap", title, pag.doc.page_count))
            md = (ROOT / rel).read_text(encoding="utf-8")
            self._flow(pag, md_to_blocks(md))
        pag.close()
        return pag

    def _part_divider(self, pag: Paginator, part: dict) -> None:
        pag.header = ""
        pag.new_page()
        page = pag.page
        page.draw_rect(pymupdf.Rect(0, 0, PAGE_W, 6), color=None, fill=(0.075, 0.165, 0.27))
        pnum = part.get("numero", "")
        css = CSS + f"""
        .pk{{font-size:9.6pt;color:{TEAL}}}
        .pt{{font-size:26pt;font-weight:800;color:{NAVY};line-height:1.5;margin:6mm 0 0}}
        .pd{{font-size:10.4pt;line-height:1.95;color:#3f5566;margin-top:9mm}}
        .pl{{margin-top:11mm;font-size:9.4pt;color:#5d6d7a;line-height:2.1}}
        .pl b{{color:{NAVY};font-weight:800}}
        .prule{{width:44mm;height:2pt;background:{TEAL};margin:7mm 0}}
        """
        chaps = "".join(f"<div><b>{esc(t)}</b></div>"
                        for rel, t in self.entries if rel in part.get("chapitres", []))
        html = f"""<div class="pk">بخش {esc(pnum)}</div>
        <div class="pt">{esc(part['titre'])}</div>
        <div class="prule"></div>
        <div class="pd">{esc(part.get('description', ''))}</div>
        <div class="pl">{chaps}</div>"""
        page.insert_htmlbox(pymupdf.Rect(64, 190, 531, 745), html, css=css, archive=self.archive, scale_low=1)
        self.toc_rows.append(("part", f"بخش {pnum} — {part['titre']}", pag.doc.page_count))
        pag.y = BOTTOM  # force une page neuve pour le chapitre suivant

    # ------------------------------------------------------------ flux blocs
    def _flow(self, pag: Paginator, blocks: list[dict]) -> None:
        for b in blocks:
            if b["kind"] == "table":
                b["html"] = table_html(b["head"], b["rows"])
            b["h"] = None if b["kind"] == "figure" else pag.measure(b["html"])

        i = 0
        while i < len(blocks):
            b = blocks[i]
            kind = b["kind"]

            if kind == "figure":
                self._place_figure(pag, b)
                i += 1
                continue

            if kind in ("h1", "h2", "h3"):
                group = [b]
                j = i + 1
                while j < len(blocks) and blocks[j]["kind"] in ("h2", "h3") and len(group) < 2:
                    group.append(blocks[j])
                    j += 1
                gh = sum((g["h"] or 0) for g in group)
                # un titre ne doit pas rester seul en bas de page
                if gh + 14 > pag.room() and pag.y > TOP + 2:
                    pag.new_page()
                for g in group:
                    pag.place(g["html"], g["h"])
                i = j
                continue

            h = b["h"] or 0
            if h <= pag.room():
                pag.place(b["html"], h)
                i += 1
                continue

            if kind == "p" and self._flow_paragraph(pag, b["html"]):
                i += 1
                continue

            if kind == "table" and self._place_table_split(pag, b):
                i += 1
                continue

            if kind == "quote":
                # citation longue : on la répartit en gardant le cadre
                if self._flow_paragraph(pag, b["html"], tag="blockquote"):
                    i += 1
                    continue

            if pag.y > TOP + 2:
                pag.new_page()
                continue

            pag.place(b["html"], min(h, pag.room()))
            i += 1

    def _flow_paragraph(self, pag: Paginator, html: str, tag: str = "p") -> bool:
        chunks = _para_chunks(html if tag == "p" else html.replace("</blockquote>", "</p>").replace("<blockquote>", "<p>"))
        if not chunks:
            return False
        buf: list[str] = []
        while chunks:
            trial = buf + [chunks[0]]
            th = pag.measure(f"<{tag}>" + " ".join(trial) + f"</{tag}>")
            if th <= pag.room() or not buf:
                buf = trial
                chunks.pop(0)
                continue
            body = f"<{tag}>" + " ".join(buf) + f"</{tag}>"
            pag.place(body, pag.measure(body))
            pag.new_page()
            buf = []
        if buf:
            body = f"<{tag}>" + " ".join(buf) + f"</{tag}>"
            pag.place(body, pag.measure(body))
        return True

    def _place_table_split(self, pag: Paginator, b: dict) -> bool:
        """Scinde un tableau trop haut en tronçons qui répètent l'en-tête."""
        head, rows = b["head"], b["rows"]
        if not rows:
            return False
        if pag.y > TOP + 2:
            pag.new_page()
        chunk: list[list[str]] = []
        idx = 0
        while idx < len(rows):
            trial = chunk + [rows[idx]]
            th = pag.measure(table_html(head, trial))
            if th <= pag.room() or not chunk:
                chunk = trial
                idx += 1
                continue
            body = table_html(head, chunk)
            pag.place(body, pag.measure(body))
            pag.new_page()
            chunk = []
        if chunk:
            body = table_html(head, chunk)
            pag.place(body, pag.measure(body))
        return True

    def _place_figure(self, pag: Paginator, b: dict) -> float:
        src = b.get("src", "")
        path = (ROOT / "chapitres" / src).resolve()
        if not path.exists():
            path = (ROOT / src).resolve()
        if not path.exists():
            print(f"WARN figure absente : {src}")
            return 0.0
        max_h = BODY_H * 0.60
        if path.suffix.lower() == ".svg":
            h = pag.place_svg(path, max_h=max_h)
        else:
            h = pag.place_raster(path, max_h=318)
        if b.get("caption"):
            cap_html = f'<div class="cap">{inline(b["caption"])}</div>'
            ch = pag.measure(cap_html)
            if ch > pag.room():
                pag.new_page()
            pag.place(cap_html, ch)
        return h

    # --------------------------------------------------------------- sommaire
    def toc_doc(self, skip: int, preface_page: int) -> pymupdf.Document:
        """Sommaire paginé : les numéros portent sur le PDF final (offset `skip`)."""
        css = CSS + f"""
        .toch{{font-size:18pt;font-weight:800;color:{NAVY};margin:0 0 3mm}}
        .tosub{{font-size:9pt;color:#5d6d7a;margin-bottom:8mm}}
        table{{width:100%;border-collapse:collapse}}
        td{{border:0;padding:0;vertical-align:bottom}}
        tr.p td{{font-size:11pt;font-weight:800;color:{NAVY};background:{PALE};
          padding:3mm 2.4mm 2.4mm;border-top:1.2pt solid {TEAL}}}
        tr.c td{{font-size:9.7pt;color:#26343f;padding:1.9mm 2.4mm;
          border-bottom:0.4pt dotted #c3ced5}}
        td.tn{{text-align:right;width:86%}}
        td.tp{{text-align:left;width:14%;color:{TEAL};font-weight:800}}
        """
        rows = [f'<tr class="c"><td class="tn">{esc(self.entries[0][1])}</td>'
                f'<td class="tp">{fa(preface_page)}</td></tr>']
        for level, title, rel in self.toc_rows:
            page_no = fa(rel + skip)
            cssclass = "p" if level == "part" else "c"
            rows.append(f'<tr class="{cssclass}"><td class="tn">{esc(title)}</td><td class="tp">{page_no}</td></tr>')

        def page_html(chunk: list[str], first: bool) -> str:
            head = ('<div class="toch">فهرست مطالب</div>'
                    '<div class="tosub">شماره‌های این فهرست، شمارهٔ صفحهٔ واقعی در همین PDF است.</div>'
                    if first else
                    '<div class="toch" style="font-size:13.5pt">فهرست مطالب (ادامه)</div>'
                    '<div class="tosub"> </div>')
            return head + '<table><tbody>' + "".join(chunk) + "</tbody></table>"

        pages: list[list[str]] = []
        current: list[str] = []
        probe = pymupdf.open()
        for r in rows:
            pg = probe.new_page(width=PAGE_W, height=PAGE_H)
            spare, _ = pg.insert_htmlbox(pymupdf.Rect(56, 56, 539, 792),
                                         page_html(current + [r], not pages),
                                         css=css, archive=self.archive, scale_low=1)
            probe.delete_page(pg.number)
            if spare < 0 and current:
                pages.append(current)
                current = [r]
            else:
                current = current + [r]
        if current:
            pages.append(current)
        probe.close()

        doc = pymupdf.open()
        for k, chunk in enumerate(pages):
            page = doc.new_page(width=PAGE_W, height=PAGE_H)
            page.insert_htmlbox(pymupdf.Rect(56, 56, 539, 792), page_html(chunk, k == 0),
                                css=css, archive=self.archive, scale_low=1)
        return doc

    # ------------------------------------------------------------- assemblage
    def build(self, out_pdf: Path) -> dict:
        front = self.front_pages()

        # préface (premier fichier de la liste) composée avant le sommaire
        preface_rel, preface_title = self.entries[0]
        pag_pre = Paginator(self.archive)
        pag_pre.header = preface_title
        pag_pre.new_page()
        self._flow(pag_pre, md_to_blocks((ROOT / preface_rel).read_text(encoding="utf-8")))
        pag_pre.close()
        preface = pag_pre.doc

        body_pag = self.build_body()
        body = body_pag.doc

        base = front.page_count + preface.page_count
        toc_pages = 1
        toc = None
        for _ in range(6):
            skip = base + toc_pages
            toc = self.toc_doc(skip, front.page_count + 1)
            if toc.page_count == toc_pages:
                break
            toc_pages = toc.page_count

        skip = base + toc_pages
        doc = pymupdf.open()
        doc.insert_pdf(front)
        doc.insert_pdf(preface)
        doc.insert_pdf(toc)
        doc.insert_pdf(body)

        self._decorate(doc, skip, body_pag.headers, pag_pre.headers, preface.page_count)

        bookmarks: list[list] = [[1, self.meta["titre"], 1]]
        for level, title, rel in self.toc_rows:
            bookmarks.append([1 if level == "part" else 2, title, rel + skip])
        doc.set_toc(bookmarks)
        doc.set_metadata({
            "title": self.meta["titre"],
            "author": self.meta["auteur"],
            "subject": self.meta.get("sousTitre", ""),
            "keywords": self.meta.get("motsCles", ""),
            "creator": self.meta.get("editeur", ""),
            "producer": "PyMuPDF — chaîne pust-charb-akne-fa",
        })
        out_pdf.parent.mkdir(parents=True, exist_ok=True)
        doc.save(str(out_pdf), deflate=True, garbage=4)
        info = {"pages": doc.page_count, "front": front.page_count,
                "preface": preface.page_count, "toc": toc_pages,
                "body": body.page_count, "bookmarks": len(bookmarks),
                "skip": skip}
        doc.close()
        return info

    def _decorate(self, doc: pymupdf.Document, skip: int,
                  body_headers: dict[int, str], pre_headers: dict[int, str],
                  preface_pages: int) -> None:
        """En-têtes courants (titre du chapitre) et folios."""
        meta = self.meta
        short = meta.get("titreCourt", meta["titre"])
        hcss = CSS + f"""
        .rh{{font-size:8.2pt;color:{TEAL};direction:rtl;text-align:right}}
        .lh{{font-size:8pt;color:#7d8b98;direction:rtl;text-align:right}}
        .fol{{font-size:8.4pt;color:#6b7a87;text-align:center;direction:rtl}}
        """
        front_pages = skip - preface_pages - (doc.page_count - skip)
        for idx in range(doc.page_count):
            page = doc[idx]
            number = idx + 1

            header = body_headers.get(idx - skip, "") if idx >= skip else None

            if header:
                page.insert_htmlbox(pymupdf.Rect(320, 34, 543, 52),
                                    f'<div class="rh">{esc(header)}</div>',
                                    css=hcss, archive=self.archive, scale_low=1)
                page.insert_htmlbox(pymupdf.Rect(52, 34, 310, 52),
                                    f'<div class="lh">{esc(short)}</div>',
                                    css=hcss, archive=self.archive, scale_low=1)
                page.draw_line(pymupdf.Point(52, 55), pymupdf.Point(543, 55),
                               color=(0.80, 0.85, 0.88), width=0.5)
            if idx >= 4:
                page.insert_htmlbox(pymupdf.Rect(40, 806, 555, 826),
                                    f'<div class="fol">{fa(number)}</div>',
                                    css=hcss, archive=self.archive, scale_low=1)


# ---------------------------------------------------------------------- HTML
def build_html(meta: dict) -> Path:
    """HTML autonome : polices, couverture et figures en base64, sommaire cliquable."""
    font4 = base64.b64encode((FONTS / "vazirmatn-400.woff2").read_bytes()).decode()
    font8 = base64.b64encode((FONTS / "vazirmatn-800.woff2").read_bytes()).decode()
    cover = BookBuilder(meta).cover_path()
    cover_b64 = base64.b64encode(cover.read_bytes()).decode() if cover else ""
    author_b64 = base64.b64encode(AUTEUR_PHOTO.read_bytes()).decode() if AUTEUR_PHOTO.exists() else ""

    def img_src(rel: str) -> str:
        path = (ROOT / "chapitres" / rel).resolve()
        if not path.exists():
            path = (ROOT / rel).resolve()
        if not path.exists():
            return ""
        mime = "image/svg+xml" if path.suffix.lower() == ".svg" else "image/jpeg"
        return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"

    parts = meta.get("parties") or []
    part_of = {rel: p for p in parts for rel in p.get("chapitres", [])}

    chapters_html: list[str] = []
    toc_rows: list[str] = []
    entries = chapter_entries(meta)
    for idx, (rel, title) in enumerate(entries):
        blocks = md_to_blocks((ROOT / rel).read_text(encoding="utf-8"))
        body: list[str] = []
        skipped_h1 = False
        for b in blocks:
            if b["kind"] == "h1" and not skipped_h1:
                skipped_h1 = True
                continue
            if b["kind"] == "table":
                body.append(table_html(b["head"], b["rows"]))
            elif b["kind"] == "figure":
                src = img_src(b["src"])
                cap = f"<figcaption>{inline(b['caption'])}</figcaption>" if b.get("caption") else ""
                body.append(f'<figure><img src="{src}" alt="{esc(b["alt"])}" loading="lazy">{cap}</figure>')
            else:
                body.append(b["html"])
        sid = f"chap-{idx:02d}"
        part = part_of.get(rel)
        previous = part_of.get(entries[idx - 1][0]) if idx else None
        if part and part is not previous:
            toc_rows.append(f'<li class="toc-part"><a href="#part-{idx:02d}"><span>بخش {esc(part["numero"])} — {esc(part["titre"])}</span></a></li>')
            chapters_html.append(
                f'<section class="part-page" id="part-{idx:02d}"><div class="part-kicker">بخش {esc(part["numero"])}</div>'
                f'<h2>{esc(part["titre"])}</h2><p>{esc(part.get("description", ""))}</p></section>')
        toc_rows.append(f'<li><a href="#{sid}"><span>{esc(title)}</span><span>{fa(idx + 1)}</span></a></li>')
        chapters_html.append(f'<section class="chapter" id="{sid}">{"".join(body)}</section>')

    css = f"""
    @font-face{{font-family:Vazirmatn;src:url(data:font/woff2;base64,{font4}) format('woff2');font-weight:400}}
    @font-face{{font-family:Vazirmatn;src:url(data:font/woff2;base64,{font8}) format('woff2');font-weight:800}}
    :root{{--navy:{NAVY};--teal:{TEAL};--silver:{SILVER};--ink:{INK};--rule:{RULE};--pale:{PALE}}}
    *{{box-sizing:border-box}}
    body{{margin:0;background:#e8edf0;color:var(--ink);font-family:Vazirmatn,Tahoma,sans-serif;
      font-size:16px;line-height:1.95}}
    .toolbar{{position:sticky;top:0;z-index:9;display:flex;gap:14px;align-items:center;
      justify-content:space-between;padding:10px 22px;background:var(--navy);color:#fff;font-size:13px}}
    .toolbar a{{color:#fff;text-decoration:none;opacity:.9}}
    .toolbar button{{font:inherit;background:#eef3f6;color:var(--navy);border:0;border-radius:5px;
      padding:6px 16px;cursor:pointer}}
    .cover{{width:min(760px,100%);margin:26px auto;box-shadow:0 14px 44px #132a4533}}
    .cover img{{display:block;width:100%;height:auto}}
    .paper{{width:min(920px,100%);margin:26px auto;padding:52px 62px 64px;background:#fff;
      box-shadow:0 8px 30px #132a4519}}
    .title-page{{min-height:620px;display:flex;flex-direction:column;justify-content:center;
      border-top:7px solid var(--navy);padding:24px 4px}}
    .series{{font-size:13px;color:var(--teal);font-weight:700}}
    .title-page h1{{font-size:36px;line-height:1.5;color:var(--navy);margin:22px 0 14px}}
    .title-page .sub{{font-size:18px;line-height:1.95;color:#3f5566}}
    .byline{{margin-top:28px;font-size:19px;font-weight:800;color:var(--navy);
      border-right:4px solid var(--teal);padding-right:16px}}
    .byline small{{display:block;font-size:13px;font-weight:400;color:#5d6d7a}}
    .imprint{{margin-top:40px;font-size:14px;color:#33424f}}
    .imprint h2,.author h2,.toc h2{{font-size:24px;color:var(--navy);
      border-bottom:2px solid var(--teal);padding-bottom:10px;margin:0 0 18px}}
    .imprint table{{width:100%;border-collapse:collapse;font-size:13px;margin-bottom:18px}}
    .imprint th{{text-align:right;width:170px;background:var(--pale);padding:7px 10px;
      border:1px solid #d2dbe1;font-weight:800;color:var(--navy)}}
    .imprint td{{padding:7px 10px;border:1px solid #d2dbe1}}
    .imprint h3{{font-size:16px;color:var(--teal);margin:22px 0 6px}}
    .author{{margin-top:44px;display:grid;grid-template-columns:1fr 240px;gap:30px;align-items:start}}
    .author img{{width:100%;border-radius:6px;border:1px solid var(--rule)}}
    .author .cred{{margin-top:16px;padding:12px 16px;background:var(--pale);
      border-right:3px solid var(--teal);font-size:14px}}
    .toc{{margin-top:44px;padding-top:6px}}
    .toc ul{{list-style:none;padding:0;margin:0}}
    .toc li{{border-bottom:1px dotted #c3ced5}}
    .toc a{{display:flex;justify-content:space-between;gap:12px;padding:8px 2px;
      color:var(--ink);text-decoration:none;font-size:15px}}
    .toc a:hover{{color:var(--teal)}}
    .toc li.toc-part{{border:0;margin-top:14px}}
    .toc li.toc-part a{{background:var(--pale);color:var(--navy);font-weight:800;
      padding:10px 12px;border-top:2px solid var(--teal);font-size:16px}}
    .part-page{{margin:52px 0 0;padding:44px 40px;background:linear-gradient(180deg,#132a45,#1a3c5c);
      color:#fff;border-radius:6px}}
    .part-page .part-kicker{{font-size:13px;letter-spacing:.06em;color:#9fd3d6}}
    .part-page h2{{font-size:27px;margin:12px 0 14px;line-height:1.55}}
    .part-page p{{font-size:15px;line-height:2;color:#dbe6ec;margin:0}}
    .chapter{{margin-top:46px}}
    .chapter>h1{{font-size:28px;line-height:1.55;color:var(--navy);margin:0 0 22px;
      padding:14px 18px;border-right:6px solid var(--teal);background:var(--pale);border-radius:5px}}
    .chapter h2{{font-size:20px;color:var(--navy);margin:30px 0 10px;padding-bottom:5px;
      border-bottom:1px solid var(--rule)}}
    .chapter h3{{font-size:17px;color:var(--teal);margin:22px 0 8px}}
    .chapter p{{margin:0 0 12px;text-align:justify}}
    .chapter ul,.chapter ol{{padding-right:24px}}
    .chapter ol{{list-style:none}}
    .chapter ol .n{{display:inline-block;min-width:22px;color:var(--teal);font-weight:800}}
    .chapter blockquote{{margin:18px 0;padding:12px 18px;border-right:5px solid var(--teal);
      background:var(--pale);border-radius:0 4px 4px 0}}
    .chapter blockquote p:last-child{{margin-bottom:0}}
    .tw{{margin:16px 0 22px;overflow-x:auto}}
    table{{width:100%;border-collapse:collapse;font-size:12.6px;line-height:1.7;background:#fff}}
    thead{{display:table-header-group}}
    th{{background:var(--pale);color:var(--navy);font-weight:800;text-align:right;
      padding:7px 9px;border:1px solid #b6c4cc}}
    td{{padding:6px 9px;border:1px solid #d2dbe1;vertical-align:top;text-align:right}}
    figure{{margin:22px 0 26px;text-align:center}}
    figure img{{max-width:100%;height:auto;border:1px solid var(--rule);border-radius:4px;background:#fff}}
    figcaption{{font-size:12.6px;color:#5d6d7a;margin-top:8px;text-align:right;line-height:1.8}}
    .colophon{{margin-top:46px;padding-top:16px;border-top:2px solid var(--teal);
      font-size:13px;color:#5d6d7a}}
    @page{{size:A4;margin:15mm 15mm 18mm}}
    @media print{{
      body{{background:#fff;font-size:10.6pt;line-height:1.8}}
      .toolbar,.cover,.colophon{{display:none!important}}
      .paper{{width:auto;margin:0;padding:0;box-shadow:none}}
      .title-page{{height:250mm;border-top:0;break-after:page}}
      .title-page h1{{font-size:26pt}} .title-page .sub{{font-size:13pt}}
      .toc{{break-after:page}} .toc a{{font-size:9.6pt;padding:2.2mm 0}}
      .part-page{{break-before:page;background:#fff;color:var(--navy);border:0;
        border-top:6px solid var(--navy);border-radius:0;padding:40mm 0 0}}
      .part-page .part-kicker{{color:var(--teal)}} .part-page p{{color:#3f5566}}
      .chapter{{break-before:page;margin:0}}
      .chapter>h1{{font-size:19pt;margin-bottom:8mm}}
      .chapter h2{{font-size:13.4pt;break-after:avoid}}
      .chapter h3{{font-size:11.4pt;break-after:avoid}}
      .chapter p{{font-size:10.6pt;margin-bottom:2.6mm;orphans:3;widows:3}}
      table{{font-size:8.4pt}}
      figure{{break-inside:avoid}}
    }}
    """
    doc = f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(meta['titre'])}</title>
<meta name="author" content="{esc(meta['auteur'])}">
<meta name="description" content="{esc(meta.get('sousTitre', ''))}">
<meta property="og:type" content="book"><meta property="og:title" content="{esc(meta['titre'])}">
<style>{css}</style></head><body>
<div class="toolbar"><a href="#sommaire">فهرست مطالب</a><span>نسخهٔ خودکفا — فونت و تصاویر درون فایل</span>
<button type="button" onclick="window.print()">چاپ / PDF</button></div>
<section class="cover"><img src="data:image/jpeg;base64,{cover_b64}" alt="جلد کتاب {esc(meta['titre'])}"></section>
<main class="paper">
<section class="title-page" id="titre"><div class="series">{esc(meta.get('collection', ''))}</div>
<h1>{esc(meta['titre'])}</h1><p class="sub">{esc(meta.get('sousTitre', ''))}</p>
<div class="byline">{esc(meta['auteur'])}<small>{esc(meta.get('auteurTitreFa', ''))}</small></div>
<p style="font-size:13px;color:#5d6d7a;margin-top:24px">{esc(meta.get('edition', ''))} · {esc(meta.get('editeur', ''))} · {esc(meta.get('annee', ''))}</p></section>
<section class="imprint" id="imprint"><h2>شناسنامهٔ کتاب</h2>
<table><tr><th>عنوان</th><td>{esc(meta['titre'])}</td></tr>
<tr><th>زیرعنوان</th><td>{esc(meta.get('sousTitre', ''))}</td></tr>
<tr><th>نویسنده</th><td>{esc(meta['auteur'])} — {esc(meta.get('auteurTitreFa', ''))}</td></tr>
<tr><th>ویراست</th><td>{esc(meta.get('edition', ''))} · {esc(meta.get('annee', ''))}</td></tr>
<tr><th>ناشر</th><td>{esc(meta.get('editeur', ''))}</td></tr>
<tr><th>شمارهٔ استاندارد کتاب</th><td>در انتظار تخصیص (ISBN)</td></tr></table>
<h3>مرز آموزشی، آرایشی و درمانی</h3>
<p>هیچ فرمول یا محصول این کتاب نسخهٔ پزشکی نیست. آکنهٔ متوسط تا شدید، ضایعات ندولی و کیستیک، اسکار و موارد مقاوم نیازمند ارزیابی پزشک متخصص پوست است. فرآورده‌های آرایشی درمان قطعی آکنه نیستند.</p>
<h3>دربارهٔ داده‌ها</h3>
<p>فرمول‌ها و مطالعات موردی، طرح‌های آموزشی‌اند؛ هیچ آزمون پایداری، میکروبی یا بالینی برای این نسخه انجام نشده و هیچ نتیجهٔ آزمایشگاهی جعل نمی‌شود.</p></section>
<section class="author" id="auteur"><div><h2>دربارهٔ نویسنده</h2>
<p>{esc(meta.get('auteurBio1', ''))}</p><p>{esc(meta.get('auteurBio2', ''))}</p>
<div class="cred"><b>تخصص:</b> {esc(meta.get('auteurTitreFa', ''))}<br>{esc(meta.get('auteurBio4', ''))}</div></div>
<div>{f'<img src="data:image/jpeg;base64,{author_b64}" alt="عکس نویسنده">' if author_b64 else ''}</div></section>
<nav class="toc" id="sommaire"><h2>فهرست مطالب</h2><ul>{"".join(toc_rows)}</ul></nav>
{"".join(chapters_html)}
<footer class="colophon">{esc(meta['titre'])} · {esc(meta['auteur'])} · {esc(meta.get('annee', ''))} · {esc(meta.get('editeur', ''))}</footer>
</main></body></html>"""
    out = ROOT / "livre.html"
    out.write_text(doc, encoding="utf-8")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--html-only", action="store_true")
    ap.add_argument("--pdf-only", action="store_true")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    meta = load_meta()
    if not args.pdf_only:
        path = build_html(meta)
        print(f"HTML : {path.relative_to(REPO)} ({path.stat().st_size / 1024:.0f} Ko)")
    if not args.html_only:
        out = Path(args.out) if args.out else ROOT / f"{SLUG}.pdf"
        info = BookBuilder(meta).build(out)
        shown = out.relative_to(REPO) if REPO in out.parents else out
        print(f"PDF  : {shown} — {info['pages']} صفحه "
              f"(جلد و شناسنامه: {info['front']}، پیشگفتار: {info['preface']}، "
              f"فهرست: {info['toc']}، متن: {info['body']})")
        print(f"       skip={info['skip']} bookmarks={info['bookmarks']}")


if __name__ == "__main__":
    main()
