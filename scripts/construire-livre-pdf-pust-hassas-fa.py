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
TOP, BOTTOM = 44, 792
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


def shorten_title(t: str) -> str:
    """Titre de sommaire : conserve le numéro, abrège les titres trop longs."""
    m = re.match(r"^\s*([۰-۹]+)\s*\.\s*(.+)$", t)
    num, rest = (m.group(1), m.group(2)) if m else ("", t)
    rest = rest.replace("\u200c", "\u200c")
    if len(rest) > 62:
        cut = rest[:62]
        if " " in cut[-18:]:
            cut = cut[:cut.rfind(" ")]
        rest = cut + " …"
    return f"{num}. {rest}" if num else rest


MISSING_IN_VAZIR = "\u2014\u2013\u00b7\u2022|«»%"


def fix_punct(html: str) -> str:
    """Rend en DejaVu les signes absents de Vazirmatn (tiret, point médian…).

    Sans cela MuPDF les dessine avec le glyphe .notdef et le texte disparaît
    (tiret cadratin, barre verticale des séparateurs, guillemets français).
    """
    def repl(m):
        txt = m.group(0)
        out = []
        for ch in txt:
            out.append(ch)
        # regroupe les caractères à confier à DejaVu
        res, buf = [], ""
        for ch in txt:
            if ch in MISSING_IN_VAZIR:
                if buf:
                    res.append(buf)
                    buf = ""
                res.append(f'<span class="vbar">{htmlmod.escape(ch)}</span>')
            else:
                buf += ch
        if buf:
            res.append(buf)
        return "".join(res)

    return re.sub(r">([^<>]+)<", lambda m: ">" + repl_text(m.group(1)) + "<", html)


def repl_text(txt: str) -> str:
    res, buf = [], ""
    for ch in txt:
        if ch in MISSING_IN_VAZIR:
            if buf:
                res.append(buf)
                buf = ""
            res.append(f'<span class="vbar">{htmlmod.escape(ch)}</span>')
        else:
            buf += ch
    if buf:
        res.append(buf)
    return "".join(res)


def md_to_blocks(md: str) -> list[dict]:
    lines = md.split("\n")
    blocks: list[dict] = []
    i = 0
    list_buf: list[str] = []
    list_items: list[tuple[str, str]] = []   # (numéro, html de l'item)
    list_tag: str | None = None

    def flush_list():
        nonlocal list_buf, list_tag
        if list_tag:
            joined = "".join(list_buf)
            plain_all = re.sub(r"<[^>]+>", "", joined)
            fa_chars = sum(1 for ch in plain_all
                           if "\u0600" <= ch <= "\u06ff" and not "\u06f0" <= ch <= "\u06f9"
                           and ch not in "\u066b\u066c\u060c\u061b\u061f\u0640\u200c")
            latin = sum(1 for ch in plain_all if "a" <= ch.lower() <= "z")
            if list_tag == "ol" and fa_chars == 0 and latin > 10:
                for _num, _item in list_items:
                    body = htmlmod.unescape(re.sub(r"<[^>]+>", "", _item)).strip()
                    _lat = _num.translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789"))
                    label = int(_lat) if _lat.isdigit() else 0
                    blocks.append({"kind": "ref", "num": label,
                                   "html": f'<p class="ref">{body}</p>'})
            else:
                blocks.append({"kind": "list",
                               "html": '<table class="lt">' + joined + "</table>"})
        list_buf = []
        list_items.clear()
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
            list_buf.append(f'<tr><td class="txt">{inline(item)}</td><td class="num">•</td></tr>')
            list_items.append(("0", inline(item)))
            i += 1
            continue

        if re.match(r"^\s*[\u06F0-\u06F9\d]+[.)]\s+", line):
            if list_tag != "ol":
                flush_list()
                list_tag = "ol"
            mnum = re.match(r"^\s*([\u06F0-\u06F9\d]+)[.)]\s+", line)
            item = re.sub(r"^\s*[\u06F0-\u06F9\d]+[.)]\s+", "", line)
            num = mnum.group(1).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))
            list_buf.append(f'<tr><td class="txt">{inline(item)}</td><td class="num">{num}.</td></tr>')
            list_items.append((num, inline(item)))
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
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||>|\s*[-*]\s|\s*[\u06F0-\u06F9\d]+[.)]\s)", lines[i]):
            para.append(lines[i].rstrip())
            i += 1
        text_para = " ".join(para)
        fa_chars = sum(1 for ch in text_para
                       if "\u0600" <= ch <= "\u06ff" and not "\u06f0" <= ch <= "\u06f9"
                       and ch not in "\u066b\u066c\u060c\u061b\u061f\u0640\u200c")
        latin = sum(1 for ch in text_para if "a" <= ch.lower() <= "z")
        if fa_chars == 0 and latin > 10 and re.match(
                r"^[A-Z][A-Za-z\u2019'.-]+\s+[A-Z]{1,3}[,.]", text_para):
            blocks.append({"kind": "ref", "html": f"<p>{inline(text_para)}</p>"})
        else:
            blocks.append({"kind": "p", "html": f"<p>{inline(text_para)}</p>"})

    flush_list()
    for b in blocks:
        if b.get("html"):
            b["html"] = fix_punct(b["html"])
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
@font-face{font-family:D;src:url(dejavu-sans.ttf);font-weight:400}
@font-face{font-family:D;src:url(dejavu-sans.ttf);font-weight:800}
@page{size:A4;margin:0}
html,body{margin:0;padding:0}
/* Vazirmatn n'a pas la barre verticale : on la rend en DejaVu */
.vbar{font-family:D}
body{font-family:V,D;font-size:11.2pt;line-height:1.76;color:#1c2b25;direction:rtl;

  text-align:justify;hyphens:none;margin:0}
h1.chapter-title{margin:0;font-size:17.4pt;font-weight:800;line-height:1.4;color:#12261f;
  margin:0 0 4.6mm;padding:0 0 3mm;border-bottom:2.4pt solid #8a5a12}
h2{font-size:13.6pt;font-weight:800;color:#12261f;margin:5.4mm 0 1.9mm;line-height:1.5}
h3{font-size:11pt;font-weight:800;color:#24463a;margin:3.8mm 0 1.4mm;line-height:1.4}
p{margin:0 0 2.0mm}
table.lt{width:100%;border-collapse:collapse;margin:1.2mm 0 2.2mm}
table.lt td{border:0;padding:0 0 1.0mm 0;vertical-align:top;text-align:right}
table.lt td.num{width:8mm;color:#8a5a12;font-weight:800;text-align:right;padding-left:0.5mm}
table.lt td.txt{text-align:justify}

strong{font-weight:800}
em{font-style:normal;color:#3d5a4d}
.tw{margin:2.4mm 0 3.0mm}
p.ref{direction:ltr;text-align:left;font-size:8.9pt;line-height:1.45;
  margin:0 0 1.3mm;white-space:normal}
table{width:100%;border-collapse:collapse;font-size:8.7pt;line-height:1.5}
table,tr,td,th{direction:rtl}
th{background:#eef2ee;font-weight:800;text-align:right;padding:1.2mm 1.6mm;border:0.5pt solid #b9c6bd}
td{padding:1.0mm 1.6mm;border:0.5pt solid #cfd8d1;vertical-align:top;text-align:right}
blockquote{margin:2.6mm 0;padding:2.2mm 3.2mm;border-right:2.6pt solid #8a5a12;
  background:#f7f5ee;font-size:10.3pt;line-height:1.62}
code{font-family:V,D;font-size:9.2pt;background:#eef2ee}
figure{margin:2.4mm 0;text-align:center}
img{max-width:100%}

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
        self._ref_n = 0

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
        if h > self.room():
            # le bloc dépasse la zone de texte : on tourne la page, et s'il est
            # encore trop haut (tableau, paragraphe long) on le répartit.
            if self.y > TOP:
                self.new_page()
            if h > self.room() and self.place_flowing(html, h):
                return
        rect = pymupdf.Rect(MARGIN_X0, self.y, MARGIN_X1, min(self.y + h + 1.2, BOTTOM + 2))
        self.page.insert_htmlbox(rect, html, css=CSS, archive=self.archive, scale_low=1)
        self.y += h

    def place_table(self, html: str, h: float) -> bool:
        """Table plus haute qu'une page : on la coupe en tranches de lignes."""
        if h <= self.room():
            self.place(html, h)
            return True
        rows = re.findall(r"<tr>.*?</tr>", html, flags=re.S)
        if len(rows) < 3:
            return False
        head = rows[0]
        body = list(rows[1:])

        def build(part_rows):
            return ('<div class="tw"><table><thead>' + head + '</thead><tbody>'
                    + "".join(part_rows) + '</tbody></table></div>')

        # découpe en tranches : on simule la hauteur disponible sans tourner
        # de page, sinon on créerait des pages vides pendant la mesure.
        slices: list[list[str]] = []
        buf: list[str] = []
        avail = self.room()
        page_h = BOTTOM - TOP - 8
        while body:
            trial = buf + [body[0]]
            th = self.measure(build(trial))
            if th <= avail or not buf:
                buf = trial
                body.pop(0)
                continue
            slices.append(buf)
            buf = [body.pop(0)]
            avail = page_h
        if buf:
            slices.append(buf)
        # rééquilibrage : une dernière tranche d'une seule ligne est orpheline
        if len(slices) > 1 and len(slices[-1]) == 1 and len(slices[-2]) > 2:
            slices[-1].insert(0, slices[-2].pop())
        for idx, part_rows in enumerate(slices):
            part = build(part_rows)
            if idx:
                self.new_page()
            self.place(part, self.measure(part))
        return True

    def place_flowing(self, html: str, h: float) -> bool:
        """Pose un paragraphe ; s'il ne tient pas, le répartit page après page."""
        if h <= self.room():
            self.place(html, h)
            return True
        if html.startswith('<div class="tw">'):
            return self.place_table(html, h)
        if html.startswith('<table class="lt">'):
            items = re.findall(r"<tr>.*?</tr>", html, flags=re.S)
            if not items:
                return False
            return self._flow_parts(
                items,
                lambda part: '<table class="lt">' + "".join(part) + "</table>",
                stub=48)
        chunks = _para_chunks(html)
        if not chunks:
            return False
        return self._flow_parts(chunks, lambda part: "<p>" + " ".join(part) + "</p>",
                                stub=58)

    def _flow_parts(self, parts: list[str], build, stub: float) -> bool:
        """Répartit des fragments (phrases, lignes de liste) sur plusieurs pages.

        La dernière page ne doit pas rester avec une seule ligne : on remonte
        alors des fragments de la page précédente.
        """
        # s'il ne reste presque rien sur la page, on tourne d'abord : sinon le
        # premier fragment se retrouve seul en haut d'une page.
        if self.room() < 110 and self.y > TOP:
            self.new_page()
        pages: list[list[str]] = []
        buf: list[str] = []
        avail = self.room()
        full = BOTTOM - TOP - 8
        rest = list(parts)
        while rest:
            trial = buf + [rest[0]]
            th = self.measure(build(trial))
            if th <= avail or not buf:
                buf = trial
                rest.pop(0)
                continue
            pages.append(buf)
            buf = [rest.pop(0)]
            avail = full
        if buf:
            pages.append(buf)
        if len(pages) > 1:
            guard = 0
            while (len(pages[-2]) > 1 and guard < 24
                   and self.measure(build(pages[-1])) < stub):
                pages[-1].insert(0, pages[-2].pop())
                guard += 1
        for idx, part in enumerate(pages):
            if idx:
                self.new_page()
            body = build(part)
            self.place(body, self.measure(body))
        return True

    def place_list_flowing(self, html: str) -> None:
        """Liste longue : la page n'est pas laissée avec une seule ligne."""
        items = re.findall(r"<tr>.*?</tr>", html, flags=re.S)
        if not items:
            self.place(html, self.measure(html))
            return
        self._flow_parts(items,
                         lambda part: '<table class="lt">' + "".join(part) + "</table>",
                         stub=48)

    REF_SIZE, REF_LEAD = 8.6, 1.42

    def _ref_text(self, html: str, explicit: int | None = None) -> str:
        txt = re.sub(r"<[^>]+>", "", html)
        txt = htmlmod.unescape(txt).strip()
        m = re.match(r"^\s*([۰-۹\d]+)\.\s*", txt)
        if m:
            num = str(int(m.group(1).translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789"))))
            txt = txt[m.end():]
            if not txt.strip():
                txt = ""
        else:
            num = str(explicit) if explicit else str(getattr(self, "_ref_n", 0) + 1)
        return f"{num}. " + re.sub(r"\s+", " ", txt)

    def measure_ref(self, full: str) -> float:
        w = MARGIN_X1 - MARGIN_X0
        probe = pymupdf.open()
        pp = probe.new_page(width=w, height=2000)
        used = pp.insert_textbox(pymupdf.Rect(0, 0, w, 2000), full,
                                 fontname="dejavu", fontfile=str(FONTS / "dejavu-sans.ttf"),
                                 fontsize=self.REF_SIZE, lineheight=self.REF_LEAD, align=0)
        probe.close()
        return (2000 - used) + 3 if isinstance(used, float) and used >= 0 else self.REF_SIZE * 3

    def place_ref(self, html: str, explicit: int | None = None) -> float:
        """Bibliographie latine : composition native LTR (aucun mélange bidi)."""
        return self._place_ref_text(self._ref_text(html, explicit))

    def _place_ref_text(self, full: str) -> float:
        h = self.measure_ref(full)
        if h > self.room() and self.y > TOP:
            self.new_page()
        self.page.insert_textbox(
            pymupdf.Rect(MARGIN_X0, self.y, MARGIN_X1, self.y + h + 1),
            full, fontname="dejavu", fontfile=str(FONTS / "dejavu-sans.ttf"),
            fontsize=self.REF_SIZE, lineheight=self.REF_LEAD, align=0,
            color=(0.13, 0.16, 0.15))
        self.y += h + 1.4
        return h

    def place_refs(self, items: list[str], allow_break: bool = True) -> None:
        """Pile de références répartie sur les pages, sans page orpheline."""
        if not items:
            return
        heights = [self.measure_ref(t) + 1.4 for t in items]
        full = BOTTOM - TOP - 8
        total = sum(heights)
        if not allow_break:
            # bibliographie d'un chapitre : si elle n'entre pas, on la pose
            # entière sur la page suivante — sauf s'il reste assez de place
            # pour commencer ici sans laisser une page à moitié vide.
            if self.y > TOP and total > self.room():
                if self.room() < 0.45 * full:
                    self.new_page()
                    for t in items:
                        self._place_ref_text(t)
                    return
            if total <= self.room():
                for t in items:
                    self._place_ref_text(t)
                return
        if (allow_break and self.y > TOP and total > self.room()
                and self.room() < 0.5 * full):
            # le bas de page est trop avancé : la bibliographie commence sur
            # une page neuve plutôt que d'y laisser deux lignes.
            self.new_page()
        caps = [self.room()]
        rest = total - caps[0]
        while rest > 1:
            caps.append(full)
            rest -= full
        pages: list[list[str]] = []
        i = 0
        for ci, cap in enumerate(caps):
            pages_left = len(caps) - ci
            desired = sum(heights[i:]) / pages_left
            part: list[str] = []
            acc = 0.0
            while i < len(items) and acc + heights[i] <= cap \
                    and (acc < desired or not part):
                acc += heights[i]
                part.append(items[i])
                i += 1
            if part:
                pages.append(part)
        for idx, part in enumerate(pages):
            if idx:
                self.new_page()
            for t in part:
                self._place_ref_text(t)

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

    title_page.insert_htmlbox(
        pymupdf.Rect(60, 186, 535, 226),
        fix_punct('<div class="t-series">مجموعهٔ فرمولاسیون و بهداشت · دفتر پوست</div>'),
        css=CSS + ".t-series{font-size:10pt;color:#7a6a58}", archive=archive, scale_low=1)
    title_page.insert_htmlbox(
        pymupdf.Rect(60, 244, 535, 388),
        f'<div class="t-title">{htmlmod.escape(titre)}</div>',
        css=CSS + ".t-title{font-size:34pt;font-weight:800;line-height:1.42;color:#12261f}",
        archive=archive, scale_low=1)
    title_page.insert_htmlbox(
        pymupdf.Rect(60, 408, 535, 488),
        f'<div class="t-sub">{htmlmod.escape(sous)}</div>',
        css=CSS + ".t-sub{font-size:11.4pt;line-height:1.9;color:#3d5a4d}",
        archive=archive, scale_low=1)
    title_page.draw_rect(pymupdf.Rect(PAGE_W - 96, 520, PAGE_W - 60, 522.2), color=None,
                         fill=(0.54, 0.35, 0.07))
    title_page.insert_htmlbox(
        pymupdf.Rect(60, 542, 535, 614),
        fix_punct(f'<div class="t-author">{htmlmod.escape(auteur)}'
                  '<small>دکترای داروسازی، دانشگاه تهران · متخصص فرمولاسیون آرایشی و بهداشتی</small></div>'),
        css=CSS + ".t-author{font-size:13pt;font-weight:800;color:#12261f}"
                   ".t-author small{display:block;font-weight:400;font-size:9.4pt;"
                   "color:#5b6b63;margin-top:2.4mm}", archive=archive, scale_low=1)
    title_page.insert_htmlbox(
        pymupdf.Rect(60, 634, 535, 678),
        fix_punct(f'<div style="font-size:8.8pt;color:#7b8b84;text-align:center">'
        f'{htmlmod.escape(meta.get("edition", "نسخهٔ اول"))} · ۱۴۰۵ · '
        f'مجموعهٔ فرمولاسیون و بهداشت</div>'), css=CSS, archive=archive, scale_low=1)

    # motif de coupe de peau, discret, en pied de page de titre
    _x0, _x1 = 78, PAGE_W - 78
    _layers = [(0.972, 0.905, 0.868), (0.952, 0.845, 0.796), (0.918, 0.780, 0.735)]
    for i, col in enumerate(_layers):
        title_page.draw_rect(pymupdf.Rect(_x0, 728 + i * 14, _x1, 728 + i * 14 + 14),
                             color=None, fill=col, fill_opacity=0.9)
    title_page.draw_rect(pymupdf.Rect(_x0, 726, _x1, 727.2), color=None,
                         fill=(0.76, 0.58, 0.51))
    for k in range(14):
        title_page.draw_rect(
            pymupdf.Rect(_x0 + 5 + k * 30, 731, _x0 + 30 + k * 30, 741),
            color=(0.88, 0.76, 0.70), width=0.25, fill=(0.995, 0.97, 0.95))

    # ---- page de droits ----------------------------------------------
    rights = doc.new_page(width=PAGE_W, height=PAGE_H)
    rights_rows = [
        ("عنوان", "پوست حساس و قرمزی: شناخت سد دفاعی، مکانیسم التهاب و اصول فرمولاسیون ملایم"),
        ("نویسنده", "دکتر آریا مرادخانی (Dr. Aria Moradkhani)، دکترای داروسازی، دانشگاه تهران"),
        ("ویراستار علمی", "گروه ویرایش مجموعهٔ فرمولاسیون و بهداشت"),
        ("ناشر", "مجموعهٔ فرمولاسیون و بهداشت — زیوولوژی"),
        ("نوبت چاپ", "نسخهٔ دوم، ۱۴۰۵"),
        ("شمارهٔ شناسه", "pust-hassas-fa"),
        ("زبان", "فارسی"),
        ("قالب", "A4، دیجیتال (PDF) و نسخهٔ وب (HTML)"),
    ]
    rights_html = (
        '<div class="rpage">'
        '<div class="r-h">شناسنامهٔ کتاب</div>'
        + "".join(f'<div class="r-row"><span class="rk">{k}</span>'
                  f'<span class="rv">{v}</span></div>' for k, v in rights_rows)
        + """
      <div class="r-txt">
        <p><b>© ۱۴۰۵ — همهٔ حقوق برای نویسنده و ناشر محفوظ است.</b> بازتولید کامل یا جزئی این اثر،
        ترجمه، یا انتشار آن در هر قالب، بدون اجازهٔ کتبی ناشر ممنوع است.</p>
        <p><b>سلب مسئولیت:</b> این کتاب یک اثر آموزشی و فنی است و جایگزین معاینه، تشخیص و درمان پزشکی
        نیست. هیچ محصول یا فرمول این کتاب به‌عنوان درمان بیماری پوستی معرفی نشده است. خواننده باید در
        صورت وجود درد، تورم، ترشح، تاول، درگیری چشم یا قرمزی پایدار، به متخصص پوست مراجعه کند.</p>
        <p><b>دربارهٔ فرمول‌ها:</b> همهٔ فرمول‌ها آموزشی‌اند؛ پیش از تولید یا عرضه، آزمون پایداری،
        آزمون چالش میکروبی، ارزیابی ایمنی و آزمون تحمل الزامی است. مجموع درصدهای هر فرمول دقیقاً
        ۱۰۰٫۰۰ است و با اسکریپت بازبینی کنترل شده است.</p>
        <p><b>دربارهٔ منابع:</b> منابع هر فصل در پایان همان فصل آمده است و شامل مقالهٔ داوری‌شده،
        مرور نظام‌مند، کتاب مرجع و استاندارد بین‌المللی است. شمارهٔ DOI، در صورت وجود، ذکر شده است.</p>
      </div>
      <div class="r-foot">چاپ دوم · ۱۴۰۵ · نسخهٔ بازبینی‌شدهٔ علمی</div>
    </div>""")

    rcss = CSS + """
    .rpage{padding-top:26mm}
    .r-row{display:block;padding:1.3mm 0;border-bottom:0.4pt solid #dde4de}
    .r-row .rk{display:inline-block;width:30mm;font-size:9pt;font-weight:800;color:#243f36}
    .r-row .rv{display:inline;font-size:9pt;color:#2c4038;line-height:1.5}
    .r-h{font-size:15pt;font-weight:800;color:#12261f;margin-bottom:5mm;padding-bottom:3mm;
      border-bottom:2pt solid #8a5a12}
    .rtab{width:100%;border-collapse:collapse;margin-bottom:7mm}
    .rtab td{padding:1.6mm 2mm;border:0.4pt solid #d5ddd7;font-size:9.2pt;line-height:1.55}
    .rtab td.rk{width:26%;background:#f2f5f2;font-weight:800;color:#243f36}
    .r-txt p{font-size:9.2pt;line-height:1.75;color:#26382f;margin-bottom:3mm;text-align:justify}
    .r-foot{margin-top:8mm;font-size:8.6pt;color:#7a8a82;text-align:center}
    """
    rights.insert_htmlbox(pymupdf.Rect(48, 40, 547, 800), fix_punct(rights_html), css=rcss,
                          archive=archive, scale_low=1)

    # ---- présentation de l'auteur (avant-propos) ----------------------
    photo = REPO / "public/images/auteur/dr-aria-moradkhani.jpg"
    author = doc.new_page(width=PAGE_W, height=PAGE_H)
    if photo.exists():
        author.insert_image(pymupdf.Rect(196, 44, 400, 300), filename=str(photo),
                            keep_proportion=True)
    author_html = """
    <div class="apage">
      <div class="a-rule"></div>
      <div class="a-h">دربارهٔ نویسنده</div>
      <div class="a-name">دکتر آریا مرادخانی</div>
      <div class="a-en">Dr. Aria Moradkhani · PharmD, University of Tehran</div>
      <div class="a-role">متخصص فرمولاسیون محصولات آرایشی و بهداشتی</div>
      <p>دکتر آریا مرادخانی داروساز و متخصص علوم و فناوری محصولات آرایشی و بهداشتی است.
      کار حرفه‌ای او در مرز میان دو دنیا قرار دارد: فرمولاسیونی که باید از نظر
      فیزیکوشیمیایی و میکروبیولوژیک استوار بماند، و تجربهٔ حسی‌ای که مصرف‌کننده با پوست
      واکنش‌پذیر از آن انتظار آرامش دارد. بیشتر سال‌های فعالیت او صرف طراحی محصولاتی شده
      است که در همان حال که تحریک نمی‌کنند، ادعای درمان بیماری هم نمی‌کنند.</p>
      <p>حوزهٔ تمرکز او چهار محور دارد: <b>فرمولاسیون محصولات ملایم</b> (شوینده‌های
      کم‌تحریک، امولسیون‌های ترمیم‌کنندهٔ سد، سرم‌های آبرسان و آرام‌کننده)؛ <b>پایداری،
      سازگاری و ایمنی میکروبی</b> (انتخاب سیستم نگهدارنده متناسب با pH و فاز روغنی،
      آزمون چالش، طراحی بسته‌بندی کم‌نفوذ و ارزیابی پایداری در اقلیم گرم و خشک)؛
      <b>ارزیابی تحمل و مستندسازی ادعا</b> (طراحی پنل پوست حساس، خواندن درست TEWL و
      کورنئومتری، آزمون‌های حسی مانند لاکتیک‌استینگ، پچ تست و آزمون مصرف باز)؛ و
      <b>آموزش حرفه‌ای</b> فرمولاتورها، کارشناسان کنترل کیفیت و مشاوران فروش تخصصی.</p>
      <p>او در این مجموعه، کتاب‌های تخصصی را با یک اصل مشترک نوشته است: هر عدد و هر
      توصیه باید به منبعی قابل پیگیری یا آزمونی قابل تکرار متصل باشد؛ و هرجا شواهد
      ناکافی است، همین ناکافی بودن باید صریح گفته شود.</p>
      <div class="a-list-h">از همان نویسنده در مجموعهٔ فرمولاسیون و بهداشت</div>
      <div class="a-list">
        نیاسین‌آمید در مراقبت از پوست · ویتامین C پایدار · ضدآفتاب و فرمولاسیون SPF برای اقلیم ایران ·
        رتینول و رتینوئیدها · پوست چرب و آکنه · پوست حساس و قرمزی (همین کتاب)
      </div>
    </div>"""
    acss = CSS + """
    .apage{padding-top:0}
    .a-rule{width:26mm;height:2.2pt;background:#8a5a12;margin:0 0 6mm}
    .a-h{font-size:9.4pt;color:#8a5a12;font-weight:800;letter-spacing:.4pt;margin-bottom:2mm}
    .a-name{font-size:19pt;font-weight:800;color:#12261f}
    .a-en{font-size:9.6pt;color:#5b6b63;margin-top:1.6mm;direction:ltr;text-align:right}
    .a-role{font-size:10.4pt;color:#3d5a4d;margin:2.4mm 0 5mm;padding-bottom:3mm;
      border-bottom:0.6pt solid #d5ddd7}
    .apage p{font-size:9.5pt;line-height:1.78;text-align:justify;margin-bottom:2.6mm}
    .a-list-h{font-size:9.4pt;font-weight:800;color:#12261f;margin:4mm 0 1.6mm}
    .a-list{font-size:8.9pt;line-height:1.7;color:#3d5a4d;padding-right:3mm;
      border-right:2pt solid #e3e9e4}
    """
    try:
        _res = author.insert_htmlbox(pymupdf.Rect(48, 312, 547, 800), fix_punct(author_html), css=acss,
                                     archive=archive, scale_low=0.7)
        print("INFO author page insert:", _res)
    except Exception as _e:
        print("WARN author page:", _e)

    # ---- sommaire (rempli après pagination) ---------------------------
    doc.new_page(width=PAGE_W, height=PAGE_H)

    # ---- corps --------------------------------------------------------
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
                # la hauteur d'une figure SVG n'est pas donnée par insert_htmlbox :
                # on reprend celle de la page SVG réellement insérée.
                svg_path = (root / "chapitres" / b["src"]).resolve()
                if svg_path.exists():
                    b["h"] = svg_page(svg_path, BODY_W)[0].rect.height
                    continue
            b["h"] = pag.measure(b["html"])

        i = 0
        while i < len(blocks):
            b = blocks[i]
            if b["kind"] == "ref":
                # toutes les références consécutives forment une pile composée
                # ensemble : on évite ainsi les pages avec une seule ligne.
                j = i
                pile: list[str] = []
                while j < len(blocks) and blocks[j]["kind"] == "ref":
                    pile.append(pag._ref_text(blocks[j]["html"], blocks[j].get("num")))
                    j += 1
                pag.place_refs(pile)
                i = j
                continue
            if b["kind"] in ("h1", "h2", "h3") and i + 1 < len(blocks) \
                    and blocks[i + 1]["kind"] == "ref":
                # le titre de bibliographie ne doit pas rester seul en bas de
                # page : on l'envoie sur la page suivante avec ses références.
                j = i + 1
                pile = []
                while j < len(blocks) and blocks[j]["kind"] == "ref":
                    pile.append(pag._ref_text(blocks[j]["html"], blocks[j].get("num")))
                    j += 1
                total = sum(pag.measure_ref(t) + 1.4 for t in pile)
                page_cap = BOTTOM - TOP - 8
                if total + b["h"] <= page_cap:
                    # la bibliographie tient sur une page : le titre reste avec
                    if b["h"] + total > pag.room() and pag.y > TOP:
                        pag.new_page()
                    pag.place(b["html"], b["h"])
                    pag.place_refs(pile, allow_break=False)
                else:
                    # bibliographie plus longue qu'une page : le titre part
                    # avec au moins trois références
                    head_h = b["h"] + sum(pag.measure_ref(t) + 1.4 for t in pile[:3])
                    if head_h > pag.room() and pag.y > TOP:
                        pag.new_page()
                    pag.place(b["html"], b["h"])
                    pag.place_refs(pile)
                i = j
                continue
            group = [b]
            full_page = BOTTOM - TOP - 8
            # un titre reste avec le bloc qu'il introduit ; une figure reste
            # avec sa légende d'une ligne (y compris quand un titre la précède).
            if b["kind"] in ("h1", "h2", "h3") and i + 1 < len(blocks) \
                    and blocks[i + 1]["kind"] != "ref":
                group.append(blocks[i + 1])
            while i + len(group) < len(blocks) and sum(g["h"] for g in group) <= full_page:
                nxt = blocks[i + len(group)]
                prev = group[-1]
                if prev["kind"] == "figure" and nxt["kind"] == "p" and nxt["h"] < 46:
                    group.append(nxt)          # légende
                    continue
                break
            gh = sum(g["h"] for g in group)
            if gh > pag.room() and pag.y > TOP:
                # le groupe ne tient pas dans ce qui reste : nouveau chapitre
                # ou titre orphelin → page suivante. Un bloc isolé trop long
                # est réparti au lieu d'être rogné.
                if len(group) == 1 and b["kind"] == "list":
                    pag.place_list_flowing(b["html"])
                    i += 1
                    continue
                if len(group) == 1 and b["kind"] in ("p", "quote") \
                        and pag.place_flowing(b["html"], b["h"]):
                    i += 1
                    continue
                pag.new_page()
            for g in group:
                if g["kind"] == "ref":
                    pag.place_ref(g["html"], g.get("num"))
                    continue
                if g["h"] > pag.room() and g["kind"] in ("p", "list", "quote"):
                    if g["kind"] == "list":
                        pag.place_list_flowing(g["html"])
                    else:
                        pag.place_flowing(g["html"], g["h"])
                    continue
                if g["kind"] == "figure" and g.get("src", "").lower().endswith(".svg"):
                    pag.place_figure(g["src"], g.get("alt", ""), root / "chapitres", BODY_W)
                else:
                    pag.place(g["html"], g["h"])
            i += len(group)
    pag.close()
    # compact() peut avoir remplacé l'objet Document : on récupère la référence
    doc = pag.doc

    # ---- sommaire paginé ----------------------------------------------
    # فهرست با شمارهٔ صفحهٔ واقعی هر فصل، با ساختار بخش‌ها.
    PARTS = [
        ("بخش یک: شناخت علمی پوست حساس", [1, 2, 3, 4, 5]),
        ("بخش دو: قرمزی و مکانیسم‌های التهاب", [6, 7, 8, 9, 10]),
        ("بخش سه: تمایز مشکلات پوستی", [11, 12, 13, 14]),
        ("بخش چهار: ارزیابی و مدیریت محرک", [15, 16]),
        ("بخش پنج: مواد مؤثره و ترکیبات مراقبتی", [17]),
        ("بخش شش: فرمولاسیون، تولید و کنترل کیفیت", [18, 19]),
    ]
    def _toc_css(fs_body, fs_part, pad, lh):
        return CSS + f"""
        .toc h1{{font-size:16pt;font-weight:800;margin:0 0 7mm;color:#12261f;
          padding-bottom:3mm;border-bottom:2pt solid #8a5a12}}
        .toctab{{width:100%;border-collapse:collapse}}
        .toctab td{{border:0;border-bottom:0.4pt dotted #c9d4cc;
          font-size:{fs_body}pt;line-height:{lh};vertical-align:bottom;padding:{pad} 0}}
        .toctab td.tn{{text-align:right;width:87%;padding-left:1mm}}
        .toctab td.tp{{text-align:left;width:13%;color:#8a5a12;font-weight:800;
          white-space:nowrap;padding-right:0}}
        .toctab tr.part td{{border-bottom:none;padding-top:3.4mm;
          font-size:{fs_part}pt;font-weight:800;color:#24463a;background:#f2f5f2}}
        """
    toc_rows = []
    by_num = {}
    for t, pg in starts:
        mnum = re.match(r"^\s*([۰-۹]+)\s*\.\s*", t)
        if mnum:
            by_num[int(mnum.group(1).translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")))] = (t, pg)
    ordered = []
    used = set()
    for ptitle, nums in PARTS:
        toc_rows.append(f'<tr class="part"><td class="tn" colspan="2">{htmlmod.escape(ptitle)}</td></tr>')
        for n in nums:
            if n in by_num and n not in used:
                t, pg = by_num[n]
                toc_rows.append(f'<tr><td class="tn">{shorten_title(t)}</td><td class="tp">{fa_num(pg)}</td></tr>')
                used.add(n)
    pref_rows, back_rows = [], []
    first_num = next((i for i, (t, _) in enumerate(starts)
                      if re.match(r"^\s*[۰-۹]+\s*\.\s*", t)), len(starts))
    for i, (t, pg) in enumerate(starts):
        if re.match(r"^\s*[۰-۹]+\s*\.\s*", t):
            continue
        row = f'<tr><td class="tn">{shorten_title(t)}</td><td class="tp">{fa_num(pg)}</td></tr>'
        (pref_rows if i < first_num else back_rows).append(row)
    toc_rows = pref_rows + toc_rows + back_rows
    for idx, (t, pg) in enumerate(starts):
        if re.match(r"^\s*[۰-۹]+\s*\.\s*", t):
            n = int(re.match(r"^\s*([۰-۹]+)", t).group(1).translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")))
        else:
            continue
        if n not in used:
            toc_rows.append(f'<tr><td class="tn">{shorten_title(t)}</td><td class="tp">{fa_num(pg)}</td></tr>')
    toc_html = (
        '<div class="toc"><h1>فهرست مطالب</h1>'
        '<table class="toctab"><tbody>' + "".join(toc_rows) + '</tbody></table></div>'
    )
    toc_html = fix_punct(toc_html)
    toc_box = pymupdf.Rect(56, 50, 539, 806)
    toc_page = doc[4]
    _toc_done = False
    for _fb, _fp, _pad, _lh, _low in ((8.6, 9.4, "1.5mm", "1.5", 1.0),
                                      (8.0, 8.8, "1.2mm", "1.42", 0.92),
                                      (7.5, 8.2, "0.9mm", "1.34", 0.84)):
        _res = toc_page.insert_htmlbox(
            toc_box, toc_html, css=_toc_css(_fb, _fp, _pad, _lh),
            archive=archive, scale_low=_low,
        )
        _spare = _res[0] if isinstance(_res, tuple) else _res
        if isinstance(_spare, (int, float)) and _spare >= 0:
            _toc_done = True
            break
    if not _toc_done:
        print("WARN: فهرست مطالب درج نشد (سرریز محتوا)")

    # ---- folios --------------------------------------------------------
    total = doc.page_count
    for n, page in enumerate(doc, start=1):
        if n <= 4:
            continue
        page.insert_htmlbox(
            pymupdf.Rect(40, 806, 555, 824),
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
