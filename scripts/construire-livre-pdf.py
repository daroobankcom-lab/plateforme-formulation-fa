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
            html = ['<div class="tw"><table><thead><tr>']
            html += [f"<th>{inline(c)}</th>" for c in head]
            html.append("</tr></thead><tbody>")
            for r in rows:
                html.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            html.append("</tbody></table></div>")
            blocks.append({"kind": "table", "html": "".join(html)})
            continue

        if re.match(r"^\s*[-*]\s+", line):
            if list_tag != "ul":
                flush_list()
                list_tag = "ul"
            item = re.sub(r"^\s*[-*]\s+", "", line)
            list_buf.append(f"<li>{inline(item)}</li>")
            i += 1
            continue

        if re.match(r"^\s*\d+[.)]\s+", line):
            if list_tag != "ol":
                flush_list()
                list_tag = "ol"
            mnum = re.match(r"^\s*(\d+)[.)]\s+", line)
            item = re.sub(r"^\s*\d+[.)]\s+", "", line)
            list_buf.append(f'<li><span class="n">{mnum.group(1)}.</span> {inline(item)}</li>')
            i += 1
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
ul,ol{margin:2mm 0 3.4mm;padding-right:7mm}
li{margin:0 0 1.2mm}
ol{list-style:none;padding-right:8mm}
ol .n{display:inline-block;min-width:5.4mm;color:#8a5a12;font-weight:800}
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
        return BOTTOM - self.y - 8

    def place(self, html: str, h: float):
        if self.page is None:
            self.new_page()
        rect = pymupdf.Rect(MARGIN_X0, self.y, MARGIN_X1, self.y + h + 1.2)
        self.page.insert_htmlbox(rect, html, css=CSS, archive=self.archive, scale_low=1)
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

    def close(self):
        self.scratch_doc.close()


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

    # ---- pages liminaires optionnelles (droits + auteur) --------------
    # Ordre imposé : couverture, titre, droits, auteur, préface, sommaire, corps.
    pd = meta.get("pageDroits")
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

    pa = meta.get("pageAuteur")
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

    # ---- corps --------------------------------------------------------
    chapters = []
    for rel in meta["chapitres"]:
        md = (root / rel).read_text(encoding="utf-8")
        m = re.search(r"^#\s+(.+)$", md, re.M)
        chapters.append((rel, m.group(1).strip() if m else Path(rel).stem, md))

    pag = Paginator(doc, archive)
    starts: list[tuple[str, int]] = []
    for ci, (rel, chapter_title, md) in enumerate(chapters):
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
            b["h"] = pag.measure(b["html"])

        i = 0
        while i < len(blocks):
            b = blocks[i]
            group = [b]
            if b["kind"] in ("h1", "h2", "h3") and i + 1 < len(blocks):
                group.append(blocks[i + 1])
            gh = sum(g["h"] for g in group)
            if gh > pag.room() and pag.y > TOP:
                if (len(group) == 1 and b["kind"] == "p"
                        and pag.place_flowing(b["html"], b["h"])):
                    i += 1
                    continue
                pag.new_page()
            for g in group:
                if g["kind"] == "figure" and g.get("src", "").lower().endswith(".svg"):
                    pag.place_figure(g["src"], g.get("alt", ""), root / "chapitres", BODY_W)
                else:
                    pag.place(g["html"], g["h"])
            i += len(group)
        if toc_after_preface and ci == 0:
            # place de sommaire juste après la préface (ordre imposé)
            pag.new_page()
            toc_idx = pag.doc.page_count - 1
    pag.close()
    # compact() peut avoir remplacé l'objet Document : on récupère la référence
    doc = pag.doc

    # ---- sommaire paginé ----------------------------------------------
    rows = "".join(
        f'<tr><td class="tn">{htmlmod.escape(t)}</td><td class="tp">{fa_num(p)}</td></tr>'
        for t, p in starts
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

    toc_html = (
        f'<div class="toc"><h1>فهرست مطالب</h1>'
        f'<table class="toctab"><tbody>{rows}</tbody></table></div>'
    )
    toc_box = pymupdf.Rect(56, 52, 539, 800)
    toc_page = doc[toc_idx if toc_idx is not None else 2]
    # درج فهرست: اگر محتوا جا نشود، insert_htmlbox بی‌صدا انجام نمی‌شود؛
    # بنابراین با چیدمان‌های تدریجاً جمع‌وجورتر و مقیاس مجاز دوباره تلاش می‌شود.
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

    # liens cliquables : chaque entrée pointe vers le début du chapitre
    if toc_idx is not None:
        for t, pgo in starts:
            for rect in toc_page.search_for(t):
                try:
                    toc_page.insert_link({"kind": pymupdf.LINK_GOTO,
                                          "from": rect, "page": pgo - 1})
                except Exception:
                    pass

    # ---- folios --------------------------------------------------------
    total = doc.page_count
    for n, page in enumerate(doc, start=1):
        if n <= front_end:
            continue
        if toc_idx is not None and n - 1 == toc_idx:
            continue
        page.insert_htmlbox(
            pymupdf.Rect(40, 816, 555, 834),
            f'<div class="fol">{fa_num(n)}</div>',
            css=CSS + ".fol{font-size:8.4pt;color:#7a8a82;text-align:center;direction:rtl}",
            archive=archive, scale_low=1,
        )

    # ---- signets + métadonnées ----------------------------------------
    bookmarks = [(1, titre, 1)] + [(1, t, p) for t, p in starts]
    doc.set_toc(bookmarks)
    doc.set_metadata({"title": titre, "author": auteur, "subject": sous,
                      "creator": "مجموعهٔ فرمولاسیون و بهداشت", "producer": "PyMuPDF"})
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out), deflate=True, garbage=4)
    doc.close()
    return {"pages": total, "bookmarks": len(bookmarks), "chapters": len(chapters)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--out")
    args = ap.parse_args()
    slug = args.slug
    out = Path(args.out) if args.out else REPO / "content/books" / slug / f"{slug}.pdf"
    cover = REPO / "content/livres" / slug / "images/couverture" / f"couverture-{slug}.jpg"
    info = build_pdf(slug, out, cover if cover.exists() else None)
    print(f"{slug}: {info['pages']} صفحه، {info['bookmarks']} نشان، {info['chapters']} فصل → {out}")


if __name__ == "__main__":
    main()
