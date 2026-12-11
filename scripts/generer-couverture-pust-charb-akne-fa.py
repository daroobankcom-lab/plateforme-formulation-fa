#!/usr/bin/env python3
"""Génère la couverture de « پوست چرب و آکنه » (slug pust-charb-akne-fa).

Palette imposée : blanc (#ffffff), bleu marine (#132a45), turquoise (#1a6b72),
argent (#8b9aa8). Aucun filigrane, aucun visuel sous licence.

La couverture est composée avec les primitives de PyMuPDF puis exportée en JPEG
300 dpi, afin d'obtenir un texte persan correctement façonné (RTL) sans passer
par un moteur de rendu externe.

Sortie : content/livres/pust-charb-akne-fa/images/couverture/couverture-pust-charb-akne-fa.jpg
"""
from __future__ import annotations

import json
from pathlib import Path

import pymupdf

REPO = Path(__file__).resolve().parents[1]
ROOT = REPO / "content" / "livres" / "pust-charb-akne-fa"
FONTS = REPO / "public" / "fonts"
OUT = ROOT / "images" / "couverture" / "couverture-pust-charb-akne-fa.jpg"

W, H = 595.0, 842.0
INK = (0x1B / 255, 0x28 / 255, 0x36 / 255)
NAVY = (0x13 / 255, 0x2A / 255, 0x45 / 255)
TEAL = (0x1A / 255, 0x6B / 255, 0x72 / 255)
SILVER = (0x8B / 255, 0x9A / 255, 0xA8 / 255)
WHITE = (1, 1, 1)

CSS = """
@font-face{font-family:V;src:url(vazirmatn-400.ttf);font-weight:400}
@font-face{font-family:V;src:url(vazirmatn-800.ttf);font-weight:800}
*{font-family:V;margin:0;padding:0;direction:rtl;text-align:right}
.kicker{font-size:9.6pt;color:#9fb0bd;letter-spacing:.2pt;line-height:1.7}
.title{font-size:41pt;font-weight:800;line-height:1.34;color:#ffffff}
.sub{font-size:12.6pt;line-height:1.95;color:#c9d4dd;margin-top:7mm}
.band{font-size:10pt;color:#1a6b72;font-weight:800}
.auth{font-size:15pt;font-weight:800;color:#132a45}
.auth small{display:block;font-weight:400;font-size:9.6pt;color:#5d6d7a;margin-top:2mm}
.ed{font-size:9.2pt;color:#7d8b98;line-height:1.9}
.ed b{color:#132a45;font-weight:800}
.tag{font-size:9pt;color:#1a6b72}
"""


def tag_lines(page, rect):
    """Petits traits argent/turquoise, motif de « sébum » stylisé."""
    page.draw_rect(pymupdf.Rect(rect[0], rect[1], rect[2], rect[3]), color=None, fill=SILVER)


def main() -> None:
    meta = json.loads((ROOT / "meta.json").read_text(encoding="utf-8"))
    archive = pymupdf.Archive(str(FONTS))
    doc = pymupdf.open()
    page = doc.new_page(width=W, height=H)

    # fond blanc
    page.draw_rect(pymupdf.Rect(0, 0, W, H), color=None, fill=WHITE)

    # bandeau marine supérieur
    page.draw_rect(pymupdf.Rect(0, 0, W, 300), color=None, fill=NAVY)
    # filet turquoise
    page.draw_rect(pymupdf.Rect(0, 300, W, 304), color=None, fill=TEAL)
    # filet argent
    page.draw_rect(pymupdf.Rect(0, 304, W, 305.2), color=None, fill=SILVER)

    # motif : cercles concentriques (goutte de sébum) en bas à gauche du bandeau
    cx, cy = 92.0, 226.0
    for i, (r, col, wid) in enumerate(
        ((44, TEAL, 1.6), (33, SILVER, 1.0), (22, TEAL, 0.8), (11, SILVER, 0.8))
    ):
        page.draw_circle(pymupdf.Point(cx, cy), r, color=col, width=wid, fill=None)
    page.draw_circle(pymupdf.Point(cx, cy), 3.2, color=None, fill=TEAL)

    # titre
    html = f"""<div class="kicker">{meta.get('collection','')}</div>
    <div style="height:6mm"></div>
    <div class="title">{meta['titre']}</div>
    <div class="sub">{meta.get('sousTitre','')}</div>"""
    page.insert_htmlbox(pymupdf.Rect(205, 46, 545, 288), html, css=CSS,
                        archive=archive, scale_low=1)

    # bloc central : éditeur scientifique / angle
    mid = """<div class="band">راهنمای علمی فرمولاسیون، مراقبت و ارزیابی</div>"""
    page.insert_htmlbox(pymupdf.Rect(60, 340, 535, 382), mid, css=CSS,
                        archive=archive, scale_low=1)

    # trois filets de séparation
    for i, y in enumerate((398.0, 404.0)):
        page.draw_rect(pymupdf.Rect(60, y, 535, y + 1.4), color=None,
                       fill=TEAL if i == 0 else SILVER)

    # résumé en quatre lignes (silver / ink)
    blurb = """<div class="ed">
    از زیست‌شناسی پوست و غدهٔ سباسه تا پاتوفیزیولوژی آکنه،<br>
    از فعال‌های مؤثر تا فرمولاسیون کامل با درصدهای دقیق،<br>
    و از کنترل کیفیت تا ارزیابی اثربخشی و ادعا.
    </div>"""
    page.insert_htmlbox(pymupdf.Rect(60, 420, 535, 505), blurb, css=CSS,
                        archive=archive, scale_low=1)

    # cartouche turquoise avec le nombre de chapitres / parties
    page.draw_rect(pymupdf.Rect(60, 512, 535, 559), color=TEAL, width=1.2, fill=None)
    box = """<div class="tag">۲۴ فصل در ۵ بخش · ۱۵ فرمول کامل با جمع دقیق ۱۰۰٪</div>"""
    page.insert_htmlbox(pymupdf.Rect(74, 524, 521, 552), box, css=CSS,
                        archive=archive, scale_low=1)

    # auteur
    auth = f"""<div class="auth">{meta['auteur']}<small>{meta.get('auteurTitreFa','')}</small></div>"""
    page.insert_htmlbox(pymupdf.Rect(60, 610, 535, 682), auth, css=CSS,
                        archive=archive, scale_low=1)

    # pied de couverture
    page.draw_rect(pymupdf.Rect(60, 712, 535, 713.4), color=None, fill=SILVER)
    foot = f"""<div class="ed"><b>{meta.get('edition','')}</b> · {meta.get('editeur','')}
    <br>{meta.get('annee','')}</div>"""
    page.insert_htmlbox(pymupdf.Rect(60, 728, 535, 774), foot, css=CSS,
                        archive=archive, scale_low=1)

    page.draw_rect(pymupdf.Rect(0, H - 14, W, H), color=None, fill=NAVY)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    pix = page.get_pixmap(dpi=300)
    pix.pil_save = None  # pas de Pillow : on écrit le JPEG via PyMuPDF
    pix.save(str(OUT), jpg_quality=94)
    print(f"OK  {OUT.relative_to(REPO)}  {OUT.stat().st_size // 1024} Ko  {pix.width}×{pix.height}")


if __name__ == "__main__":
    main()
