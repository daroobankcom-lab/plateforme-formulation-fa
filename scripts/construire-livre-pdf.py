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
# marges de livre standard (20 mm), alignées sur livre-style.css (22 mm)
MARGIN_X0, MARGIN_X1 = 56, 539
TOP, BOTTOM = 56, 795
BODY_W = MARGIN_X1 - MARGIN_X0
# Tolérance de bas de page : le folio est posé vers y=818 ; on accepte un
# débordement de quelques points plutôt que de laisser une puce seule sur une
# page neuve (« checklist » de fin de chapitre).
SLACK = 22.0


def fa_num(n: int) -> str:
    return str(n).translate(PERSIAN)


# ------------------------------------------------------------------ markdown
def _img_repl(m) -> str:
    src = m.group(2).strip()
    w = ""
    if " =" in src:
        s2, wpart = src.rsplit(" =", 1)
        if wpart.strip().isdigit():
            src, w = s2.strip(), f' width="{wpart.strip()}"'
    return f'<img src="{src}" alt="{m.group(1)}"{w}>'


def inline(text: str) -> str:
    text = htmlmod.escape(text)
    # Le moteur HTML de PyMuPDF (fonte Vazirmatn) ne sait pas composer les
    # tirets cadratin/demi-cadratin : ils sortent en blanc et en \x00 dans le
    # texte. On les ramène au trait d'union simple, qui s'affiche.
    text = (text.replace("\u2014", "-").replace("\u2013", "-")
            .replace("\u2012", "-").replace("\u00b7", "،"))
    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", _img_repl, text)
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
        for marker, text in list_buf:
            # Une entrée surtout latine (référence bibliographique) doit être
            # composée de gauche à droite, sinon le moteur rogne la fin de ligne.
            plain = re.sub(r"<[^>]+>", "", text)
            latin = len(re.findall(r"[A-Za-z]", plain))
            rtl = len(re.findall(r"[\u0600-\u06ff]", plain))
            if latin > rtl:
                blocks.append({"kind": "list", "html": (
                    f'<p class="li ltr" dir="ltr"><b>{marker}</b> {text}</p>')})
            else:
                blocks.append({"kind": "list", "html": (
                    f'<p class="li"><b>{marker}</b> {text}</p>')})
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
        if line.startswith("#### "):
            flush_list()
            blocks.append({"kind": "h4", "html": f"<h4>{inline(line[5:].strip())}</h4>"})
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
            # head/rows نگه داشته میشوند تا جدول بلند در چند صفحه پخش شود
            blocks.append({"kind": "table", "html": "".join(html),
                           "head": head, "rows": rows})
            continue

        if re.match(r"^\s*[-*]\s+", line):
            if list_tag != "ul":
                flush_list()
                list_tag = "ul"
            item = re.sub(r"^\s*[-*]\s+", "", line)
            list_buf.append(("\u2022", inline(item)))
            i += 1
            continue

        if re.match(r"^\s*\d+[.)]\s+", line):
            if list_tag != "ol":
                flush_list()
                list_tag = "ol"
            mnum = re.match(r"^\s*(\d+)[.)]\s+", line)
            item = re.sub(r"^\s*\d+[.)]\s+", "", line)
            list_buf.append((mnum.group(1).translate(PERSIAN) + ".", inline(item)))
            i += 1
            continue

        if line.startswith(">"):
            flush_list()
            # lignes ">" consécutives => une seule citation (sinon chaque
            # ligne devient un bloc isolé et la dernière part seule en haut
            # d'une page)
            qlines = [line.lstrip("> ").strip()]
            i += 1
            while i < len(lines) and lines[i].startswith(">"):
                qlines.append(lines[i].lstrip("> ").strip())
                i += 1
            blocks.append({"kind": "quote",
                           "html": f"<blockquote>{inline(' '.join(qlines))}</blockquote>"})
            continue

        m = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", line.strip())
        if m:
            flush_list()
            src = m.group(2).strip()
            # Marqueur de largeur « …jpg =240 » (syntaxe partagée avec le
            # build HTML) : sans ce détachement, le chemin contient « =240 »,
            # l'image ne se trouve pas et la page d'auteur sort sans photo.
            w_m = re.match(r"^(.*?)\s+=(\d+)$", src)
            width = None
            if w_m:
                src, width = w_m.group(1).strip(), w_m.group(2)
            wattr = f' width="{width}"' if width else ""
            blocks.append({"kind": "figure", "src": src, "alt": m.group(1),
                           "width": width, "html": f'<figure><img src="{src}" alt="{m.group(1)}"{wattr}></figure>'})
            i += 1
            continue

        flush_list()
        para = [line]
        i += 1
        while (i < len(lines) and lines[i].strip()
               and not re.match(r"^(#|\||>|!\[|\s*[-*]\s|\s*\d+[.)]\s)", lines[i])):
            para.append(lines[i].rstrip())
            i += 1
        blocks.append({"kind": "p", "html": f"<p>{inline(' '.join(para))}</p>"})

    flush_list()
    return blocks


def _svg_height(path: Path, width: float) -> float:
    """Hauteur réelle d'un SVG à largeur donnée.

    insert_htmlbox ne sait pas embedder un <img> SVG : la mesure rendait
    2401 pt pour chaque figure, ce qui forçait une page neuve avant TOUTE
    figure SVG et laissait des queues orphelines (pages quasi vides) avant
    elle. On calcule la hauteur depuis le viewBox.
    """
    try:
        head = path.read_text(encoding="utf-8")[:600]
    except OSError:
        return 0.0
    m = re.search(
        r'viewBox="([\d.eE+-]+)[\s,]+([\d.eE+-]+)[\s,]+([\d.eE+-]+)[\s,]+([\d.eE+-]+)"',
        head,
    )
    if not m:
        return 0.0
    vw, vh = float(m.group(3)), float(m.group(4))
    return width * vh / vw if vw > 0 else 0.0


def _raster_height(path: Path, width: float) -> float:
    """Hauteur réelle d'une image matricielle à largeur donnée.

    insert_htmlbox n'embarque pas les JPEG du disque : sans ce calcul, les
    figures raster étaient mesurées à 2401 pt puis jamais posées. On lit les
    dimensions réelles et on pose l'image avec ``insert_image``.
    """
    try:
        pix = pymupdf.Pixmap(str(path))
        vw, vh = pix.width, pix.height
    except Exception:
        return 0.0
    return width * vh / vw if vw else 0.0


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


CSS_BASE = """
@font-face{font-family:V;src:url(vazirmatn-400.ttf);font-weight:400}
@font-face{font-family:V;src:url(vazirmatn-800.ttf);font-weight:800}
@page{size:A4;margin:0}
body{font-family:V;font-size:11pt;line-height:1.9;color:#1c2b25;direction:rtl;
  text-align:justify;hyphens:none;margin:0}
h1.chapter-title{font-size:19.5pt;font-weight:800;line-height:1.5;color:#12261f;
  margin:0 0 6mm;padding:0 0 4mm;border-bottom:2.6pt solid #8a5a12}
h2{font-size:14pt;font-weight:800;color:#12261f;margin:5.8mm 0 2.2mm;line-height:1.55;
  break-inside:avoid;page-break-after:avoid}
h3{font-size:12pt;font-weight:800;color:#24463a;margin:4.8mm 0 2mm;
  break-inside:avoid;page-break-after:avoid}
h4{font-size:11pt;font-weight:800;color:#5b6b63;margin:4mm 0 1.6mm; line-height:1.55}
p{margin:0 0 2.4mm}
p.li{margin:0 0 1.15mm;text-align:right;padding-right:1.2mm}
p.li.ltr{text-align:left;direction:ltr;padding-right:0;padding-left:1.2mm}
p.li b{color:#8a5a12;font-weight:800}
strong{font-weight:800}
em{font-style:normal;color:#3d5a4d}
.tw{margin:3.2mm 0 4.4mm}
table{width:100%;border-collapse:collapse;font-size:9pt;line-height:1.66}
table,tr,td,th{direction:rtl}
th{background:#eef2ee;font-weight:800;text-align:right;padding:1.8mm 2.1mm;border:0.5pt solid #b9c6bd}
td{padding:1.6mm 2.1mm;border:0.5pt solid #cfd8d1;vertical-align:top;text-align:right}
blockquote{margin:3.2mm 0;padding:2.6mm 3.6mm;border-right:2.4pt solid #8a5a12;
  background:#f7f5ee;font-size:10.8pt}
code{font-family:V;font-size:9.2pt;background:#eef2ee}
figure{margin:3.2mm 0;text-align:center}
img{max-width:100%}
.cap{font-size:9pt;color:#5b6b63;text-align:center;direction:rtl;margin:1.2mm 0 4mm}
"""

# نسخهٔ پایه؛ هر کتاب میتواند با «cssPdf» در meta.json تیپ‌آرایی خودش را داشته باشد
CSS = CSS_BASE


class Paginator:
    """Pose des blocs mesurés sur des pages A4, avec report automatique."""

    def __init__(self, doc: pymupdf.Document, archive: pymupdf.Archive):
        self.doc = doc
        self.archive = archive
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
        scratch = self.scratch_doc.new_page(width=PAGE_W, height=2400)
        try:
            rect = pymupdf.Rect(MARGIN_X0, 0, MARGIN_X1, 2400)
            spare, _ = scratch.insert_htmlbox(rect, html, css=CSS, archive=self.archive,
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
        # Réserve de pied de page : les numéros de page sont posés vers
        # PAGE_H-24 ; sans cette marge le texte venait buter sur le folio.
        return BOTTOM - self.y - 16

    def place(self, html: str, h: float):
        # محافظ: محتوایی که از کف صفحه رد میشود به صفحهٔ تازه میرود
        if self.y + h > 830 and self.y > TOP:
            self.new_page()
        if self.page is None:
            self.new_page()
        rect = pymupdf.Rect(MARGIN_X0, self.y, MARGIN_X1,
                            min(self.y + h + 1.2, PAGE_H))
        res = self.page.insert_htmlbox(rect, html, css=CSS, archive=self.archive,
                                       scale_low=1)
        spare = res[0] if isinstance(res, tuple) else res
        if isinstance(spare, (int, float)) and spare < 0:
            print(f"  ! رندر ناموفق در صفحه {self.doc.page_count} (h={h:.0f})",
                  flush=True)
        self.y += h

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
            # Pas de queue orpheline : si le reste à reporter ferait moins
            # d'environ trois lignes en haut de la page suivante, on remonte
            # la fin du morceau actuel pour équilibrer (sinon on obtient des
            # pages quasi vides d'une ligne avant un changement de chapitre).
            while len(buf) > 1 and self.measure("<p>" + " ".join(chunks) + "</p>") < 72:
                chunks.insert(0, buf.pop())
            if buf and self.measure("<p>" + " ".join(chunks) + "</p>") < 72:
                # même un seul morceau ne suffirait pas à remplir la suite :
                # on emmène tout le paragraphe vers la page suivante.
                chunks.insert(0, buf.pop())
            if buf:
                body = "<p>" + " ".join(buf) + "</p>"
                self.place(body, self.measure(body))
            self.new_page()
            buf = []
        if buf:
            body = "<p>" + " ".join(buf) + "</p>"
            self.place(body, self.measure(body))
        return True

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

    def place_raster(self, src: str, base: Path, width: float) -> float:
        """Pose une image matricielle (JPEG/PNG) centrée, à largeur fixe."""
        path = (base / src).resolve() if not Path(src).is_absolute() else Path(src)
        if not path.exists() or path.suffix.lower() not in (".jpg", ".jpeg", ".png"):
            return 0.0
        h = _raster_height(path, width)
        if h <= 0:
            return 0.0
        if h > self.room() and self.y > TOP:
            self.new_page()
        if self.page is None:
            self.new_page()
        x0 = MARGIN_X0 + (BODY_W - width) / 2
        rect = pymupdf.Rect(x0, self.y, x0 + width, self.y + h)
        try:
            self.page.insert_image(rect, filename=str(path), keep_proportion=True)
        except Exception:
            return 0.0
        self.y += h
        return h

    def close(self):
        self.scratch_doc.close()


def build_pdf(slug: str, out: Path, cover: Path | None = None) -> dict:
    global CSS
    root = REPO / "content/livres" / slug
    meta = json.loads((root / "meta.json").read_text(encoding="utf-8"))
    # تیپ‌آرایی اختصاصی کتاب (بدون اثر بر کتابهای دیگر)
    CSS = CSS_BASE + "\n" + (meta.get("cssPdf") or "")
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

    # Pages de garde supplémentaires (copyright + auteur) : uniquement si
    # meta.json définit « pageAuteur ». Les autres livres gardent leur
    # pagination d'origine.
    pa = meta.get("pageAuteur") or {}

    # ---- page de copyright -------------------------------------------
    ed = htmlmod.escape(meta.get("edition", ""))
    droit_auteur = htmlmod.escape(
        "تمامی حقوق مادی و معنوی این اثر متعلق به نویسنده است. هیچ بخشی از این کتاب "
        "بدون اجازهٔ کتبی نویسنده، به هر شکلی قابل بازتولید یا توزیع نیست.")
    mention = htmlmod.escape(
        "فرمول‌ها و روش‌های این کتاب جنبهٔ آموزشی دارند و پیش از عرضهٔ تجاری، باید از نظر "
        "ایمنی، پایداری و انطباق با مقررات بازار هدف ارزیابی شوند. این کتاب جایگزین مشورت "
        "پزشکی نیست.")
    copy_html = f"""
    <div class="cpage">
      <div class="c-rule"></div>
      <div class="c-title">{htmlmod.escape(titre)}</div>
      <div class="c-sub">{htmlmod.escape(sous)}</div>
      <div class="c-author">{htmlmod.escape(auteur)}</div>
      <div class="c-col">{ed}</div>
      <div class="c-body">{droit_auteur}</div>
      <div class="c-body">{mention}</div>
      <div class="c-foot">مجموعهٔ فرمولاسیون و بهداشت</div>
    </div>"""
    ccss = CSS + """
    .cpage{padding-top:30mm}
    .c-rule{width:34mm;height:2.4pt;background:#8a5a12;margin:0 0 8mm}
    .c-title{font-size:15pt;font-weight:800;color:#12261f;line-height:1.6}
    .c-sub{font-size:10.4pt;color:#3d5a4d;margin-top:3mm;line-height:1.9}
    .c-author{font-size:11pt;font-weight:800;margin-top:6mm}
    .c-col{font-size:9.4pt;color:#7a8a82;margin-top:2mm}
    .c-body{font-size:9.6pt;line-height:2.1;color:#33443c;margin-top:9mm;max-width:120mm}
    .c-foot{font-size:9.4pt;color:#7a8a82;margin-top:26mm}
    """
    if pa:
        copy_page = doc.new_page(width=PAGE_W, height=PAGE_H)
        copy_page.insert_htmlbox(pymupdf.Rect(56, 40, 539, 800), copy_html, css=ccss,
                                 archive=archive, scale_low=1)

    # ---- page de l'auteur (photo + biographie) ------------------------
    photo_rel = pa.get("photo", "")
    photo_path = (REPO / photo_rel) if photo_rel else None
    bio = pa.get("bio") or []
    bio_html = "".join(
        f'<p class="a-bio">{htmlmod.escape(b)}</p>' for b in bio)
    photo_html = ""
    if photo_path and photo_path.exists():
        import base64
        b64 = base64.b64encode(photo_path.read_bytes()).decode("ascii")
        photo_html = (f'<div class="a-photo"><img src="data:image/jpeg;base64,{b64}"'
                      f' width="184"/></div>')
    author_html = f"""
    <div class="apage">
      <div class="a-series">{htmlmod.escape(pa.get("collection", ""))}</div>
      <div class="a-label">دربارهٔ نویسنده</div>
      {photo_html}
      <div class="a-name">{htmlmod.escape(auteur)}</div>
      <div class="a-role">{htmlmod.escape(meta.get("auteurTitre", ""))}</div>
      <div class="a-rule"></div>
      {bio_html}
    </div>"""
    acss = CSS + """
    .apage{padding-top:16mm}
    .a-series{font-size:10pt;color:#5b6b63}
    .a-label{font-size:16pt;font-weight:800;color:#12261f;margin-top:5mm}
    .a-photo{margin-top:9mm;text-align:center}
    .a-photo img{width:184px;height:230px;object-fit:cover;border:0.6pt solid #d8c39a}
    .a-name{font-size:15pt;font-weight:800;text-align:center;margin-top:7mm;color:#12261f}
    .a-role{font-size:9.8pt;text-align:center;color:#5b6b63;margin-top:2mm;line-height:1.9}
    .a-rule{width:26mm;height:2pt;background:#8a5a12;margin:7mm auto 6mm}
    .a-bio{font-size:10.4pt;line-height:2.15;color:#33443c;text-align:justify;
      margin:0 0 4mm;max-width:130mm;margin-inline:auto}
    """
    if pa:
        author_page = doc.new_page(width=PAGE_W, height=PAGE_H)
        author_page.insert_htmlbox(pymupdf.Rect(56, 40, 539, 800), author_html, css=acss,
                                   archive=archive, scale_low=1)

    # pages de garde : couverture, titre, copyright, auteur
    front_pages = doc.page_count

    # ---- corps --------------------------------------------------------
    # «frontMatter» (pages liminaires éditoriales) précède les chapitres.
    front = list(meta.get("frontMatter") or [])
    chapters = []
    for rel in front + list(meta["chapitres"]):
        md = (root / rel).read_text(encoding="utf-8")
        m = re.search(r"^#\s+(.+)$", md, re.M)
        chapters.append((rel, m.group(1).strip() if m else Path(rel).stem, md))

    pag = Paginator(doc, archive)
    starts: list[tuple[str, int]] = []
    for rel, chapter_title, md in chapters:
        pag.new_page()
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
            if b["kind"] == "figure" and b.get("src", "").lower().endswith(".svg"):
                b["h"] = _svg_height((root / "chapitres" / b["src"]).resolve(), BODY_W)
            elif b["kind"] == "figure":
                b["h"] = _raster_height(
                    (root / "chapitres" / b["src"]).resolve(),
                    float(b.get("width") or BODY_W * 0.62))
            else:
                b["h"] = pag.measure(b["html"])

        def _table_html(head, rows):
            out = ['<div class="tw"><table><thead><tr>']
            out += [f"<th>{inline(c)}</th>" for c in head]
            out.append("</tr></thead><tbody>")
            for r in rows:
                out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r)
                           + "</tr>")
            out.append("</tbody></table></div>")
            return "".join(out)

        def place_block(bb: dict) -> None:
            """قرار دادن یک بلوک؛ فهرست و جدول بلند را در چند صفحه میشکند."""
            if bb["kind"] == "list":
                items = re.findall(r"<li>.*?</li>", bb["html"], flags=re.S)
                if not items:
                    # md_to_blocks pose une puce comme un <p class="li"> : sans
                    # ce cas, chaque puce d'une liste à puces était mesurée à
                    # 24 pt puis, trop haute pour la page, expédiée seule sur
                    # une page neuve (pages blanches en fin de chapitre).
                    items = [bb["html"]]
                    tag = "p"
                else:
                    tag = "ol" if "<ol>" in bb["html"] else "ul"
                # Tolérance : une puce de fin de page (24 pt) est posée dans la
                # réserve de pied de page plutôt que seule sur une page neuve.
                tol = SLACK if tag == "p" else 0.0
                while items:
                    if (pag.y > TOP
                            and pag.measure(f"<{tag}>{items[0]}</{tag}>") > pag.room() + tol):
                        pag.new_page()
                    take = 1
                    for k in range(2, len(items) + 1):
                        cand = f"<{tag}>" + "".join(items[:k]) + f"</{tag}>"
                        if pag.measure(cand) <= pag.room():
                            take = k
                        else:
                            break
                    # Pas de reliquat orphelin : si ce qui reste tiendrait en une
                    # ou deux lignes, on essaie d'en absorber un item de plus
                    # (pages blanches en fin de chapitre), sinon on laisse tel quel.
                    if take < len(items):
                        rest = pag.measure(f"<{tag}>" + "".join(items[take:]) + f"</{tag}>")
                        if rest < 200:
                            while take < len(items):
                                cand = f"<{tag}>" + "".join(items[:take + 1]) + f"</{tag}>"
                                if pag.measure(cand) <= pag.room() + SLACK:
                                    take += 1
                                else:
                                    break
                    if tag == "p":
                        chunk = items[0]
                    else:
                        chunk = f"<{tag}>" + "".join(items[:take]) + f"</{tag}>"
                    pag.place(chunk, pag.measure(chunk))
                    items = items[take:]
                    if items:
                        pag.new_page()
                return
            if bb["kind"] == "table" and bb.get("head") and bb.get("rows"):
                rows = list(bb["rows"])
                head = bb["head"]
                while rows:
                    th1 = pag.measure(_table_html(head, rows[:1]))
                    if th1 > pag.room() and pag.y > TOP:
                        pag.new_page()
                    take = 1
                    for k in range(2, len(rows) + 1):
                        if pag.measure(_table_html(head, rows[:k])) <= pag.room():
                            take = k
                        else:
                            break
                    pag.place(_table_html(head, rows[:take]),
                              pag.measure(_table_html(head, rows[:take])))
                    rows = rows[take:]
                    if rows:
                        pag.new_page()
                return
            if bb["kind"] == "figure" and bb.get("src", "").lower().endswith(".svg"):
                pag.place_figure(bb["src"], bb.get("alt", ""), root / "chapitres",
                                 BODY_W)
            elif bb["kind"] == "figure":
                fig_w = float(bb.get("width") or BODY_W * 0.62)
                pag.place_raster(bb["src"], root / "chapitres", fig_w)
            else:
                pag.place(bb["html"], bb["h"])

        i = 0
        while i < len(blocks):
            b = blocks[i]
            group = [b]
            if b["kind"] in ("h1", "h2", "h3", "h4") and i + 1 < len(blocks):
                group.append(blocks[i + 1])
            elif (b["kind"] == "figure" and i + 1 < len(blocks)
                  and blocks[i + 1]["kind"] == "list" and blocks[i + 1]["h"] <= 64):
                # legende collée à sa figure (sinon elle peut partir seule
                # en haut d'une page suivante)
                group.append(blocks[i + 1])
            elif (b["kind"] == "list" and i + 1 < len(blocks)
                  and blocks[i + 1]["kind"] == "p" and blocks[i + 1]["h"] <= 64):
                # numéro de référence collé à sa continuation (sinon la
                # dernière ligne d'une référence part seule sur une page)
                group.append(blocks[i + 1])
            # Le groupe titre + suite est mesuré avant découpe ; pour un tableau
            # ou une liste, seul le titre compte ici : place_block découpe
            # lui-même le contenu et remplit la page courante.
            gh = sum(g["h"] for g in group)
            if b["kind"] in ("table", "list"):
                gh = b["h"] if b["kind"] == "table" else group[0]["h"]
            if gh > pag.room() and pag.y > TOP and b["kind"] not in ("table", "list"):
                if (len(group) == 1 and b["kind"] == "p"
                        and pag.place_flowing(b["html"], b["h"])):
                    i += 1
                    continue
                pag.new_page()
            for g in group:
                place_block(g)
            i += len(group)
    pag.close()
    # compact() peut avoir remplacé l'objet Document : on récupère la référence
    doc = pag.doc

    # ---- sommaire paginé (après la préface) ---------------------------
    def _toc_css(fs, pad, lh):
        return CSS + f"""
        .toc h1{{font-size:17pt;font-weight:800;margin:0 0 6mm;color:#12261f}}
        .toctab{{width:100%;border-collapse:collapse}}
        .toctab td{{padding:{pad} 0;border:0;border-bottom:0.4pt dotted #c9d4cc;
          font-size:{fs}pt;line-height:{lh};vertical-align:bottom}}
        .toctab td.tn{{text-align:right;width:86%}}
        .toctab td.tp{{text-align:left;width:14%;color:#8a5a12;font-weight:800}}
        """

    def _toc_rows(entries):
        return "".join(
            f'<tr><td class="tn">{htmlmod.escape(t)}</td>'
            f'<td class="tp">{fa_num(p)}</td></tr>' for t, p in entries)

    _toc_settings = ((9.4, "1.35mm", "1.6", 1.0), (8.6, "1.0mm", "1.45", 0.9),
                     (8.0, "0.7mm", "1.35", 0.75), (7.4, "0.5mm", "1.25", 0.6))

    def _toc_fits(entries, st, title=True):
        fs, pad, lh, low = st
        head = '<div class="toc"><h1>فهرست مطالب</h1>' if title else '<div class="toc">'
        html = (head + f'<table class="toctab"><tbody>{_toc_rows(entries)}</tbody>'
                f'</table></div>')
        tmp = pymupdf.open()
        pg = tmp.new_page(width=PAGE_W, height=PAGE_H)
        res = pg.insert_htmlbox(pymupdf.Rect(56, 52, 539, 800), html,
                                css=_toc_css(fs, pad, lh), archive=archive,
                                scale_low=low)
        spare = res[0] if isinstance(res, tuple) else res
        tmp.close()
        return isinstance(spare, (int, float)) and spare >= 0

    def _toc_chunks(entries, st):
        if _toc_fits(entries, st):
            return [entries]
        if len(entries) <= 1:
            return [entries]
        mid = len(entries) // 2
        return (_toc_chunks(entries[:mid], st) + _toc_chunks(entries[mid:], st))

    # la préface (chapitre 00) reste devant le sommaire
    # Le sommaire vient après les pages liminaires (frontMatter) puis, à défaut,
    # après le premier chapitre (préface) : la table des matières n'est jamais en tête.
    _toc_after = max(len(front), 1)
    ins0 = (starts[_toc_after][1] - 1) if len(starts) > _toc_after else doc.page_count
    chosen = None
    for st in _toc_settings:
        if _toc_fits(starts, st):
            chosen = ([starts], st)
            break
    if chosen is None:
        chosen = (_toc_chunks(starts, _toc_settings[-1]), _toc_settings[-1])
    chunks, st = chosen
    n_toc = len(chunks)
    ins_index = min(ins0, doc.page_count)

    for i in range(n_toc):
        doc.new_page(pno=ins_index + i)

    # les pages du sommaire déplacent tout ce qui suit
    shifted = []
    for idx, (t, p) in enumerate(starts):
        # seules les pages à partir du point d'insertion du sommaire
        # sont décalées (les pages liminaires avant le sommaire ne bougent pas)
        shifted.append((t, p + n_toc if idx >= _toc_after else p))

    # les numéros affichés dans le sommaire doivent être les numéros RÉELS
    # (après décalage) : on remappe les fragments sur la liste décalée.
    _off, _remapped = 0, []
    for _c in chunks:
        _remapped.append(shifted[_off:_off + len(_c)])
        _off += len(_c)
    chunks = _remapped

    for i, chunk in enumerate(chunks):
        fs, pad, lh, low = st
        head = '<div class="toc"><h1>فهرست مطالب</h1>' if i == 0 else '<div class="toc">'
        html = (head + f'<table class="toctab"><tbody>{_toc_rows(chunk)}</tbody>'
                f'</table></div>')
        pg = doc[ins_index + i]
        res = pg.insert_htmlbox(pymupdf.Rect(56, 52, 539, 800), html,
                                css=_toc_css(fs, pad, lh), archive=archive,
                                scale_low=low)
        spare = res[0] if isinstance(res, tuple) else res
        if not (isinstance(spare, (int, float)) and spare >= 0):
            print("WARN: فهرست مطالب سرریز کرد")
    toc_pages = set(range(ins_index, ins_index + n_toc))
    starts = shifted

    # پیوندهای داخلی سطرهای فهرست (متن PDF در فرم ارائه‌ای است و search_for
    # با عنوان منطقی کار نمی‌کند؛ سطرها را هندسی با آیتم‌ها هم‌تراز می‌کنیم).
    toc_link_count = 0
    try:
      _offset = 0
      for ci, chunk in enumerate(chunks):
        toc_page = doc[ins_index + ci]
        _row_blocks = [b for b in toc_page.get_text("blocks")
                       if b[1] >= 90 and b[3] < 810 and b[4].strip()]
        _row_blocks.sort(key=lambda b: (b[1], b[0]))
        _merged_rows = []
        for _b in _row_blocks:
          if _merged_rows and _b[1] - _merged_rows[-1][3] < 1:
              _pv = _merged_rows[-1]
              _merged_rows[-1] = (_pv[0], _pv[1], max(_pv[2], _b[2]),
                                  max(_pv[3], _b[3]), _pv[4])
          else:
              _merged_rows.append(_b)
        # pages APRÈS décalage : cibles réelles des lignes de ce fragment
        _targets = starts[_offset:_offset + len(chunk)]
        _offset += len(chunk)
        if len(_merged_rows) == len(_targets):
          for _r, (_, pgo) in zip(_merged_rows, _targets):
            _rect = pymupdf.Rect(54, max(88, _r[1] - 2), 541, min(808, _r[3] + 6))
            toc_page.insert_link({"kind": pymupdf.LINK_GOTO, "from": _rect,
                                  "page": pgo - 1, "to": pymupdf.Point(0, 60)})
            toc_link_count += 1
        else:
          print(f"WARN: پیوند فهرست ساخته نشد؛ سطرها={len(_merged_rows)}، آیتم‌ها={len(_targets)}")
    except Exception as exc:  # پیوند فهرست هرگز نباید ساخت PDF را متوقف کند
        print(f"WARN: پیوند فهرست ساخته نشد ({exc})")

    # ---- folios --------------------------------------------------------
    total = doc.page_count
    for n, page in enumerate(doc, start=1):
        if n - 1 < front_pages or (n - 1) in toc_pages:
            continue
        page.insert_htmlbox(
            pymupdf.Rect(40, 816, 555, 834),
            f'<div class="fol">{fa_num(n)}</div>',
            css=CSS + ".fol{font-size:8.4pt;color:#7a8a82;text-align:center;direction:rtl}",
            archive=archive, scale_low=1,
        )

    # ---- signets + métadonnées ----------------------------------------
    bookmarks = [(1, titre, 1)] + [(1, t, p) for t, p in starts]
    # le signet du sommaire juste après les pages liminaires (ordre des pages)
    bookmarks.insert(1 + len(front), (1, "فهرست مطالب", ins_index + 1))
    doc.set_toc(bookmarks)
    doc.set_metadata({"title": titre, "author": auteur, "subject": sous,
                      "keywords": meta.get("keywordsPdf")
                      or "روغن زیتون؛ روغن آرگان؛ جوجوبا؛ فرمولاسیون آرایشی؛ شیمی لیپیدها",
                      "creator": "مجموعهٔ فرمولاسیون و بهداشت",
                      "producer": "PyMuPDF"})
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out), deflate=True, garbage=4)
    doc.close()
    return {"pages": total, "bookmarks": len(bookmarks), "chapters": len(chapters),
            "links": toc_link_count}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--out")
    args = ap.parse_args()
    slug = args.slug
    out = Path(args.out) if args.out else REPO / "content/books" / slug / f"{slug}.pdf"
    cover = REPO / "content/livres" / slug / "images/couverture" / f"couverture-{slug}.jpg"
    info = build_pdf(slug, out, cover if cover.exists() else None)
    print(f"{slug}: {info['pages']} صفحه، {info['bookmarks']} نشان، "
          f"{info.get('links', 0)} پیوند، {info['chapters']} فصل → {out}")


if __name__ == "__main__":
    main()
