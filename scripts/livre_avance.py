#!/usr/bin/env python3
"""Mise en page avancée (opt-in) pour les livres de la collection.

Pourquoi ce module
------------------
`scripts/construire-livre-pdf.py` couvre les livres « historiques » : couverture,
page de titre, sommaire paginé, corps. Ce module ajoute, *sans modifier* le
comportement des autres livres, les éléments qu'exige une monographie lourde :

* page de droits d'auteur, page d'identification (colophon), page « à propos de
  l'auteur » avec photo officielle ;
* préface en page liminaire (avant le sommaire) ;
* pages de partie (divider) et sommaire hiérarchique (parties → chapitres) ;
* légendes de figures numérotées (شکل <chap>-<n>) et renvoi automatique ;
* en-têtes courants discrets et folios sur toutes les pages paginées ;
* signets PDF hiérarchiques (partie → chapitre).

Activation : `meta.json` doit contenir la clé `miseEnPage: "avancee"`. Les autres
livres continuent d'utiliser la chaîne historique, octet pour octet.
"""
from __future__ import annotations

import html as htmlmod
import importlib.util
import json
import os
import re
import sys
import tempfile
from pathlib import Path

import pymupdf

SCRIPTS = Path(__file__).resolve().parent
REPO = Path(os.environ.get("LIVRE_REPO", SCRIPTS.parent))
FONTS = REPO / "public/fonts"


def _charger_historique():
    spec = importlib.util.spec_from_file_location(
        "construire_livre_pdf", SCRIPTS / "construire-livre-pdf.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


H = _charger_historique()
sys.path.insert(0, str(SCRIPTS))
from svg_figure import svg_page  # noqa: E402

PAGE_W, PAGE_H = H.PAGE_W, H.PAGE_H
MARGIN_X0, MARGIN_X1 = 68, 528
BODY_W = MARGIN_X1 - MARGIN_X0
TOP, BOTTOM = 66, 800
PERSIAN = H.PERSIAN
fa_num = H.fa_num
inline = H.inline
md_to_blocks = H.md_to_blocks

CSS = H.CSS + """
@page{size:A4;margin:0}
body{font-size:10.4pt;line-height:1.95;color:#20211f}
h1.chapter-title{font-size:17.2pt;margin:0 0 5mm}
h2{font-size:12.4pt;margin:4.8mm 0 1.8mm}
h3{font-size:11pt;margin:4mm 0 1.6mm}
p{margin:0 0 2.9mm}
table{font-size:8.4pt;line-height:1.6}
td{padding:1.3mm 1.9mm} th{padding:1.5mm 1.9mm}
.cap{margin:1.6mm 0 4.6mm;font-size:8.8pt;color:#5b6b63;text-align:center;direction:rtl}
.cap b{color:#8a5a12;font-weight:800}
"""


class Paginator:
    """Pose des blocs mesurés sur des pages A4 (sans moteur de flux)."""

    def __init__(self, doc: pymupdf.Document, archive: pymupdf.Archive):
        self.doc = doc
        self.archive = archive
        self.page = None
        self.y = TOP
        self.scratch = pymupdf.open()
        self.cache: dict[str, float] = {}
        self.n = 0
        self.tmp = Path(tempfile.mkdtemp(prefix="livre-av-"))
        self.ckpt = 0

    def measure(self, html: str) -> float:
        if html in self.cache:
            return self.cache[html]
        scratch = self.scratch.new_page(width=PAGE_W, height=2400)
        try:
            spare, _ = scratch.insert_htmlbox(pymupdf.Rect(MARGIN_X0, 0, MARGIN_X1, 2400),
                                              html, css=CSS, archive=self.archive, scale_low=1)
            used = 2400 - spare
        finally:
            self.scratch.delete_page(scratch.number)
        self.n += 1
        if self.n % 120 == 0:
            self.scratch.close()
            self.scratch = pymupdf.open()
        self.cache[html] = used
        return used

    def room(self) -> float:
        return BOTTOM - self.y - 6

    def new_page(self):
        self.page = self.doc.new_page(width=PAGE_W, height=PAGE_H)
        self.y = TOP
        if self.doc.page_count % 20 == 0:
            self.compact()

    def compact(self):
        self.ckpt += 1
        p = self.tmp / f"ck-{self.ckpt}.pdf"
        self.doc.save(str(p), garbage=3, deflate=True)
        last = self.doc.page_count - 1
        self.doc.close()
        self.doc = pymupdf.open(str(p))
        self.page = self.doc[last]
        p.unlink(missing_ok=True)

    def place(self, html: str, h: float):
        if self.page is None:
            self.new_page()
        self.page.insert_htmlbox(pymupdf.Rect(MARGIN_X0, self.y, MARGIN_X1, self.y + h + 1.4),
                                 html, css=CSS, archive=self.archive, scale_low=1)
        self.y += h

    def flowing(self, html: str, h: float) -> bool:
        """Pose un paragraphe, en le coupant aux phrases sur plusieurs pages.

        La découpe se fait sur le texte réellement mesuré : on ajoute une
        phrase tant que la hauteur reste dans la place disponible, sinon on
        change de page. C'est ce qui évite tout débordement sous la marge.
        """
        if h <= self.room():
            self.place(html, h)
            return True
        chunks = H._para_chunks(html)
        if not chunks:
            return False
        buf: list[str] = []
        while chunks:
            trial = buf + [chunks[0]]
            th = self.measure("<p>" + " ".join(trial) + "</p>")
            if th <= self.room() or not buf:
                if not buf and th > self.room() and self.room() < 40:
                    # pas même une phrase ne tient : page suivante
                    self.new_page()
                    continue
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

    def close(self):
        try:
            self.scratch.close()
        except Exception:
            pass

    def table_flow(self, html: str, h: float) -> bool:
        """Pose une table ; la coupe entre deux pages si elle ne tient pas."""
        if h <= self.room():
            self.place(html, h)
            return True
        head, rows = _table_parts(html)
        if not rows:
            return False
        # Pas de place pour l'entête + la première ligne : on change de page
        # avant de commencer, sinon la première ligne est posée hors marge.
        if self.measure(_table_html(head, rows[:1])) > self.room():
            if self.y > TOP:
                self.new_page()
            else:
                return False
        buf: list[str] = []
        while rows:
            trial = buf + [rows[0]]
            th = self.measure(_table_html(head, trial))
            if th <= self.room() or not buf:
                buf = trial
                rows.pop(0)
                continue
            body = _table_html(head, buf)
            self.place(body, self.measure(body))
            self.new_page()
            buf = []
        if buf:
            body = _table_html(head, buf)
            self.place(body, self.measure(body))
        return True

    def figure(self, src: str, base: Path, width: float = BODY_W) -> float:
        path = (base / src).resolve()
        if path.suffix.lower() == ".svg" and path.exists():
            fig = svg_page(path, width)
            h = fig[0].rect.height
            if h > self.room() and self.y > TOP:
                self.new_page()
            x0 = MARGIN_X0 + (BODY_W - width) / 2
            self.page.show_pdf_page(pymupdf.Rect(x0, self.y, x0 + width, self.y + h), fig, 0)
            self.y += h
            return h
        return 0.0


# ────────────────────────────────────────────────────────── helpers
def esc(s: str) -> str:
    # Tirets cadratin/demi-cadratin : non composés par le moteur (sortent blancs).
    txt = (s or "").replace("\u2014", "-").replace("\u2013", "-")
    txt = txt.replace("\u2012", "-").replace("\u00b7", "،")
    return htmlmod.escape(txt)


def texte_md(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def blocs_chapitre(md: str) -> list[dict]:
    """Blocs markdown avec légende de figure normalisée (alt → légende)."""
    blocks = md_to_blocks(md)
    for b in blocks:
        if b["kind"] == "figure":
            b["caption"] = re.sub(r"\s+", " ", b.get("alt", "")).strip()
    return blocks


def _table_parts(html: str):
    """Sépare une table en (entête, [lignes]) pour la couper entre deux pages."""
    m = re.search(r"<thead>(.*?)</thead>", html, re.S)
    if not m:
        return None, []
    head = m.group(1)
    body = re.search(r"<tbody>(.*?)</tbody>", html, re.S)
    rows = re.findall(r"<tr>.*?</tr>", body.group(1), re.S) if body else []
    return head, rows


def _table_html(head: str, rows: list[str]) -> str:
    return ('<div class="tw"><table><thead>' + head + "</thead><tbody>"
            + "".join(rows) + "</tbody></table></div>")


def page_pleine(doc, html: str, css_extra: str = "", rect=None, archive=None):
    page = doc.new_page(width=PAGE_W, height=PAGE_H)
    page.insert_htmlbox(rect or pymupdf.Rect(56, 54, 539, 800), html,
                        css=CSS + css_extra, archive=archive, scale_low=0.6)
    return page


def titre_css() -> str:
    return """
@font-face{font-family:V;src:url(vazirmatn-400.ttf);font-weight:400}
@font-face{font-family:V;src:url(vazirmatn-800.ttf);font-weight:800}
*{font-family:V;direction:rtl;margin:0;padding:0;text-align:center}
.kick{font-size:10.5pt;color:#8a8a80;letter-spacing:.4pt}
.ttl{font-size:25pt;font-weight:800;line-height:1.55;color:#12261f}
.sub{font-size:11.5pt;line-height:2.0;color:#3d5a4d}
.aut{font-size:13pt;font-weight:800;color:#12261f}
.cr{font-size:9.6pt;line-height:1.9;color:#5b6b63}
.ed{font-size:9.4pt;color:#7a8a82}
"""


def titre_page(doc, meta: dict, archive) -> None:
    titre, sous = meta.get("titre", ""), meta.get("sousTitre", "")
    auteur = meta.get("auteur", "")
    vol = esc(str(meta.get("numeroVolume", "")))
    page = page_pleine(doc, '<div style="height:1mm"></div>', archive=archive)
    lignes = [
        (f'<div class="kick">مجموعهٔ علمی «فرمولاسیون و بهداشت»، جلد {vol}</div>', 150.0, 40),
        (f'<div class="ttl">{esc(titre)}</div>', 196.0, 70),
        (f'<div class="sub">{esc(sous)}</div>', 268.0, 620),
        (f'<div class="aut">{esc(auteur)}</div>', 560.0, 40),
        ('<div class="cr">PharmD, University of Tehran<br>'
         'Cosmetic &amp; Personal-Care Formulation Specialist</div>', 584.0, 60),
        (f'<div class="ed">{esc(meta.get("edition", ""))}</div>', 700.0, 30),
    ]
    for html, top, h in lignes:
        page.insert_htmlbox(pymupdf.Rect(60, top, 535, top + h), html,
                            css=titre_css(), archive=archive, scale_low=0.6)
    page.draw_line(pymupdf.Point(270, 170), pymupdf.Point(325, 170),
                   color=(0.54, 0.35, 0.07), width=1.6)
    page.draw_line(pymupdf.Point(238, 542), pymupdf.Point(357, 542),
                   color=(0.79, 0.75, 0.68), width=0.8)


def page_droits(doc, meta: dict, archive) -> None:
    fm = meta.get("frontMatter", {})
    lignes = fm.get("copyright", [])
    corps = "".join(f"<p>{esc(l)}</p>" for l in lignes)
    html = f"""
    <div style="direction:rtl;text-align:right;font-size:9.6pt;line-height:1.95;padding-top:120mm">
      <div style="font-size:11pt;font-weight:800;color:#12261f;margin-bottom:5mm">
        {esc(meta.get('titre',''))}</div>
      {corps}
    </div>"""
    page_pleine(doc, html, archive=archive)


def page_identification(doc, meta: dict, archive) -> None:
    lignes = meta.get("frontMatter", {}).get("identification", [])
    rows = "".join(
        f'<tr><td class="k">{esc(k)}</td><td class="v">{esc(v)}</td></tr>' for k, v in lignes
    )
    html = f"""
    <div style="direction:rtl;text-align:right;padding-top:24mm">
      <div style="font-size:15pt;font-weight:800;color:#12261f;margin-bottom:2mm">شناسنامهٔ کتاب</div>
      <div style="width:24mm;height:2pt;background:#8a5a12;margin-bottom:7mm"></div>
      <table style="width:100%;border-collapse:collapse;font-size:9.7pt">
        <style>td{{padding:2.1mm 2.6mm;border-bottom:.4pt solid #d8d1c4;vertical-align:top}}
               td.k{{width:33%;color:#5b6b63}} td.v{{color:#1c2b25}}</style>
        {rows}
      </table>
      <div style="margin-top:10mm;font-size:8.6pt;color:#7a8a82;line-height:1.8">
        این شناسنامه برای فهرست‌نویسی کتابخانه‌ای و ارجاع دقیق به نسخهٔ چاپی/دیجیتال تدوین شده است.
        شمارهٔ استاندارد بین‌المللی کتاب (ISBN) تنها پس از تخصیص رسمی توسط ناشر درج می‌شود و
        در این نسخه، عددی جایگزین آن نشده است.
      </div>
    </div>"""
    page_pleine(doc, html, archive=archive)


def page_auteur(doc, meta: dict, root: Path, archive) -> None:
    fm = meta.get("frontMatter", {})
    rel = fm.get("about")
    photo_rel = fm.get("photo")
    photo = (REPO / photo_rel) if photo_rel else None
    md = texte_md(root / rel) if rel else ""
    md = re.sub(r"^#\s+.+\n", "", md.strip(), count=1)
    blocks = md_to_blocks(md)
    body = "".join(b["html"] for b in blocks if b["kind"] in ("p", "list"))
    has_photo = bool(photo and photo.exists())
    img = ('<div style="height:64mm"></div>' if has_photo else "")
    html = f"""
    <div style="direction:rtl;text-align:right;padding-top:16mm">
      <div style="font-size:16pt;font-weight:800;color:#12261f">دربارهٔ نویسنده</div>
      <div style="width:24mm;height:2pt;background:#8a5a12;margin:3mm 0 8mm"></div>
      {img}
      <div style="font-size:12.5pt;font-weight:800;color:#12261f;margin-bottom:1mm">
        {esc(meta.get('auteur',''))}</div>
      <div style="font-size:9.4pt;color:#5b6b63;margin-bottom:6mm">
        PharmD, University of Tehran - Cosmetic &amp; Personal-Care Formulation Specialist</div>
      <div style="font-size:10.1pt;line-height:1.86;color:#1c2b25">{body}</div>
    </div>"""
    page = page_pleine(doc, html, archive=archive)
    if has_photo:
        w = 104.0
        x0 = (PAGE_W - w) / 2
        y0 = 138.0
        ph = w * 1200 / 960
        page.insert_image(pymupdf.Rect(x0, y0, x0 + w, y0 + ph), filename=str(photo))


def page_partie(doc, part: dict, archive) -> None:
    html = f"""
    <div style="direction:rtl;text-align:right;padding-top:150mm">
      <div style="font-size:9.6pt;color:#8a5a12;letter-spacing:.3pt">بخش</div>
      <div style="font-size:22pt;font-weight:800;color:#12261f;line-height:1.5;margin-top:4mm">
        {esc(part['title'])}</div>
      <div style="width:32mm;height:2pt;background:#8a5a12;margin:8mm 0 7mm"></div>
      <div style="font-size:11pt;color:#3d5a4d;line-height:1.9">{esc(part.get('subtitle',''))}</div>
      <div style="font-size:9pt;color:#7a8a82;margin-top:10mm">
        {esc(part.get('chapters',''))}</div>
    </div>"""
    page_pleine(doc, html, archive=archive)


def build_avance(slug: str, out: Path, cover: Path | None = None) -> dict:
    root = REPO / "content/livres" / slug
    meta = json.loads((root / "meta.json").read_text(encoding="utf-8"))
    fm = meta.get("frontMatter", {})
    archive = pymupdf.Archive(str(FONTS))
    archive.add(str(root))
    doc = pymupdf.open()

    # ۱ جلد
    if cover and cover.exists():
        p = doc.new_page(width=PAGE_W, height=PAGE_H)
        p.insert_image(p.rect, filename=str(cover))
    # ۲ عنوان، ۳ حقوق، ۴ شناسنامه، ۵ دربارهٔ نویسنده
    titre_page(doc, meta, archive)
    page_droits(doc, meta, archive)
    page_identification(doc, meta, archive)
    if fm.get("about"):
        page_auteur(doc, meta, root, archive)

    # ۶ پیش‌گفتار (صفحهٔ جدید، پیش از فهرست)
    pag = Paginator(doc, archive)
    front_entries: list[tuple[str, int]] = []
    if fm.get("preface"):
        md = texte_md(root / fm["preface"])
        m = re.search(r"^#\s+(.+)$", md, re.M)
        premier = doc.page_count
        pag.new_page()
        front_entries.append((m.group(1).strip() if m else "پیش‌گفتار", premier + 1))
        for b in blocs_chapitre(md):
            b["h"] = pag.measure(b["html"])
            # la préface doit se répartir sur plusieurs pages : sans ce test
            # les derniers paragraphes sortaient sous la marge basse
            if b["h"] > pag.room():
                if b["kind"] == "p" and pag.flowing(b["html"], b["h"]):
                    continue
                if pag.y > TOP:
                    pag.new_page()
                if b["h"] > pag.room() and b["kind"] == "table" \
                        and pag.table_flow(b["html"], b["h"]):
                    continue
            pag.place(b["html"], b["h"])

    # ۷ جای فهرست مطالب (پر می‌شود در پایان)
    # on repère cette page par un marqueur : son index change dès que la
    # préface ou un chapitre insère des pages avant elle.
    # Les pages suivantes sont toujours ajoutées en fin de document : cet
    # index reste donc valable pendant toute la composition.
    doc.new_page(width=PAGE_W, height=PAGE_H)
    toc_index = doc.page_count - 1

    # ۸ متن اصلی
    parts = meta.get("parts", [])
    debut_partie = {p["chapter"]: p for p in parts}
    entries: list[tuple[str, int, bool]] = []  # (titre, page, estPartie)
    bookmarks: list[list] = []
    figures = 0
    tables = 0
    for idx, rel in enumerate(meta["chapitres"], start=1):
        if Path(rel).stem.startswith("99"):
            continue
        if rel in debut_partie:
            page_partie(pag.doc, debut_partie[rel], archive)
            entries.append((debut_partie[rel]["title"], pag.doc.page_count, True))
            bookmarks.append([1, debut_partie[rel]["title"], pag.doc.page_count])
        md = texte_md(root / rel)
        m = re.search(r"^#\s+(.+)$", md, re.M)
        titre = m.group(1).strip() if m else Path(rel).stem
        numero = None
        mn = re.match(r"(\d+)", Path(rel).name)
        if mn:
            numero = int(mn.group(1))
        pag.new_page()
        entries.append((titre, pag.doc.page_count, False))
        bookmarks.append([2, titre, pag.doc.page_count])
        blocks = blocs_chapitre(md)
        # légendes de figures : numérotation chapitre-figure
        nfig = 0
        for b in blocks:
            if b["kind"] == "figure" and b.get("src", "").lower().endswith(".svg"):
                nfig += 1
                cap = b.get("caption", "")
                label = (f"شکل {fa_num(numero)}-{fa_num(nfig)}" if numero
                         else f"شکل {fa_num(nfig)}")
                b["html"] = (b["html"] + f'<div class="cap"><b>{label}</b> - {esc(cap)}</div>'
                             if cap else b["html"])
                figures += 1
        # numérotation des tableaux (compteur de chapitre)
        ntab = 0
        for b in blocks:
            if b["kind"] != "table":
                continue
            ntab += 1
            tables += 1
        for b in blocks:
            b["h"] = pag.measure(b["html"])
        i = 0
        while i < len(blocks):
            b = blocks[i]
            group = [b]
            if b["kind"] in ("h1", "h2", "h3") and i + 1 < len(blocks):
                group.append(blocks[i + 1])
            gh = sum(g["h"] for g in group)
            # Un groupe plus haut qu'une page pleine (titre + long paragraphe,
            # table longue) doit être découpé même en haut de page, sinon il
            # déborde sous la marge basse.
            if gh > pag.room() and (pag.y > TOP or gh > BOTTOM - TOP - 6):
                if (len(group) == 1 and b["kind"] == "p"
                        and pag.flowing(b["html"], b["h"])):
                    i += 1
                    continue
                if (len(group) == 1 and b["kind"] == "p"
                        and pag.flowing(b["html"], b["h"])):
                    i += 1
                    continue
                if (len(group) == 1 and b["kind"] == "table"
                        and pag.table_flow(b["html"], b["h"])):
                    i += 1
                    continue
                if (len(group) == 2 and group[1]["kind"] == "table"):
                    # le titre ne doit pas être posé hors marge : s'il ne
                    # tient pas, on tourne la page avant lui
                    if b["h"] > pag.room():
                        pag.new_page()
                    pag.place(b["html"], b["h"])
                    if pag.table_flow(group[1]["html"], group[1]["h"]):
                        i += 2
                        continue
                    pag.new_page()
                    pag.place(group[1]["html"], group[1]["h"])
                    i += 2
                    continue
                pag.new_page()
            for g in group:
                if g["kind"] == "figure" and g.get("src", "").lower().endswith(".svg"):
                    pag.figure(g["src"], root / "chapitres")
                else:
                    pag.place(g["html"], g["h"])
            i += len(group)
    pag.close()
    doc = pag.doc

    # ۹ فهرست مطالب با شمارهٔ صفحهٔ واقعی
    titre = meta.get("titre", slug)
    auteur = meta.get("auteur", "")
    rows = [(t, p, False) for t, p in front_entries]
    for t, p, is_part in entries:
        rows.append((t, p, is_part))
    lignes = []
    for t, p, is_part in rows:
        cls = "pt" if is_part else "ch"
        lignes.append(f'<tr class="{cls}"><td class="tn">{esc(t)}</td>'
                      f'<td class="tp">{fa_num(p)}</td></tr>')
    toc_html = (
        '<div style="direction:rtl;text-align:right">'
        '<div style="font-size:17pt;font-weight:800;color:#12261f;margin-bottom:2mm">فهرست مطالب</div>'
        '<div style="width:26mm;height:2pt;background:#8a5a12;margin-bottom:7mm"></div>'
        '<table style="width:100%;border-collapse:collapse">'
        + "".join(lignes) + "</table></div>"
    )
    toc_css = CSS + """
    td{padding:1.45mm 0;border:0;border-bottom:.4pt dotted #cfc7b8;font-size:9.3pt;vertical-align:bottom}
    tr.pt td{font-weight:800;color:#8a5a12;padding-top:3.4mm;font-size:9.9pt}
    tr.ch td{color:#1c2b25}
    td.tn{text-align:right;width:87%} td.tp{text-align:left;width:13%;color:#5b6b63}
    """
    # Le sommaire doit tenir sur une seule page : on efface la page à chaque
    # essai raté, sinon l'essai suivant s'empile sur le texte du précédent et
    # les dernières lignes finissent sous la marge.
    ok = False
    for fs, pad in ((9.3, "1.45mm"), (8.7, "1.05mm"), (8.1, "0.75mm"),
                    (7.4, "0.5mm"), (6.9, "0.35mm"), (6.4, "0.25mm")):
        css = toc_css.replace("9.3pt", f"{fs}pt").replace("1.45mm", pad)
        # page blanche propre, puis on l'insère à la place du sommaire
        _blank = pymupdf.open()
        _blank.new_page(width=PAGE_W, height=PAGE_H)
        pag.doc.delete_page(toc_index)
        pag.doc.insert_pdf(_blank, start_at=toc_index)
        _blank.close()
        page = pag.doc[toc_index]
        res = page.insert_htmlbox(pymupdf.Rect(56, 50, 539, 812), toc_html,
                                  css=css, archive=archive, scale_low=0.5)
        # insert_htmlbox renvoie (reste, échelle) ; le texte peut être rogné
        # alors que le reste est positif -> on vérifie aussi le bas réel.
        _last = max([b["bbox"][3] for b in page.get_text("dict")["blocks"]
                     if b["type"] == 0] or [0])
        if (res[0] if isinstance(res, tuple) else res) >= 0 and _last <= 806:
            ok = True
            break
    if not ok:
        print("WARN: فهرست مطالب سرریز شد")

    # ۱۰ سرصفحه و شمارهٔ صفحه
    total = doc.page_count
    head_css = CSS + """
    .hd{font-size:7.8pt;color:#8a8a80;direction:rtl;text-align:center}
    .fol{font-size:8.6pt;color:#5b6b63;direction:rtl;text-align:center}
    """
    for n, page in enumerate(doc, start=1):
        if n == 1:
            continue
        if n >= 8:  # corps seulement
            page.insert_htmlbox(pymupdf.Rect(48, 30, 547, 46),
                                f'<div class="hd">{esc(titre)}</div>',
                                css=head_css, archive=archive, scale_low=1)
        page.insert_htmlbox(pymupdf.Rect(40, 812, 555, 832),
                            f'<div class="fol">{fa_num(n)}</div>',
                            css=head_css, archive=archive, scale_low=1)

    doc.set_metadata({"title": titre, "author": auteur,
                      "subject": meta.get("sousTitre", ""),
                      "keywords": meta.get("keywords", ""),
                      "creator": "مجموعهٔ فرمولاسیون و بهداشت", "producer": "PyMuPDF"})
    if bookmarks and bookmarks[0][0] != 1:
        bookmarks.insert(0, [1, titre, 1])
    doc.set_toc(bookmarks)
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out), deflate=True, garbage=4)
    doc.close()
    return {"pages": total, "bookmarks": len(bookmarks), "chapters": len(meta["chapitres"]),
            "figures": figures, "tables": tables}


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    root = REPO / "content/livres" / a.slug
    out = Path(a.out) if a.out else root / f"{a.slug}.pdf"
    cov = root / "images/couverture" / f"couverture-{a.slug}.jpg"
    info = build_avance(a.slug, out, cov if cov.exists() else None)
    print(f"{a.slug}: {info['pages']} صفحه، {info['figures']} شکل، "
          f"{info['tables']} جدول، {info['bookmarks']} نشان → {out}")
