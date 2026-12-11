#!/usr/bin/env python3
"""Génère la couverture de « هیالورونیک اسید و آب‌رسانی پوست » (slug hyaluronic-fa).

Palette : blanc, pétrole profond (#123748), aqua (#2e8b9b), argent bleuté (#9fb8c4).
Motif : chaîne de disaccharides (cercles reliés) + réseau d'hydratation (anneaux).
Aucun filigrane, aucun visuel sous licence. Sortie JPEG 300 dpi.
"""
from __future__ import annotations

import json
from pathlib import Path

import pymupdf

REPO = Path(__file__).resolve().parents[1]
ROOT = REPO / "content" / "livres" / "hyaluronic-fa"
FONTS = REPO / "public" / "fonts"
OUT = ROOT / "images" / "couverture" / "couverture-hyaluronic-fa.jpg"

W, H = 595.0, 842.0
DEEP = (0x12 / 255, 0x37 / 255, 0x48 / 255)
AQUA = (0x2E / 255, 0x8B / 255, 0x9B / 255)
SILVER = (0x9F / 255, 0xB8 / 255, 0xC4 / 255)
WHITE = (1, 1, 1)

CSS = """
@font-face{font-family:V;src:url(vazirmatn-400.ttf);font-weight:400}
@font-face{font-family:V;src:url(vazirmatn-800.ttf);font-weight:800}
*{font-family:V;margin:0;padding:0;direction:rtl;text-align:right}
.kicker{font-size:9.4pt;color:#a8c2cd;letter-spacing:.2pt;line-height:1.7}
.title{font-size:33pt;font-weight:800;line-height:1.42;color:#ffffff}
.sub{font-size:11.4pt;line-height:1.92;color:#c6dae2;margin-top:6mm}
.band{font-size:10pt;color:#2e8b9b;font-weight:800}
.auth{font-size:15pt;font-weight:800;color:#123748}
.auth small{display:block;font-weight:400;font-size:9.6pt;color:#5d6d7a;margin-top:2mm}
.ed{font-size:10.2pt;color:#5f707c;line-height:2.0;text-align:right}
.ed b{color:#123748;font-weight:800}
.tag{font-size:9pt;color:#2e8b9b}
"""


def main() -> None:
    meta = json.loads((ROOT / "meta.json").read_text(encoding="utf-8"))
    archive = pymupdf.Archive(str(FONTS))
    doc = pymupdf.open()
    page = doc.new_page(width=W, height=H)

    page.draw_rect(pymupdf.Rect(0, 0, W, H), color=None, fill=WHITE)
    page.draw_rect(pymupdf.Rect(0, 0, W, 312), color=None, fill=DEEP)
    page.draw_rect(pymupdf.Rect(0, 312, W, 315), color=None, fill=AQUA)
    page.draw_rect(pymupdf.Rect(0, 315, W, 316.2), color=None, fill=SILVER)

    # motif : chaîne disaccharidique + anneaux d'hydratation
    y0 = 250.0
    xs = [70.0, 108.0, 146.0, 184.0, 222.0]
    for i in range(len(xs) - 1):
        page.draw_line(pymupdf.Point(xs[i], y0), pymupdf.Point(xs[i + 1], y0),
                       color=SILVER, width=1.1)
    for i, x in enumerate(xs):
        col = AQUA if i % 2 == 0 else SILVER
        page.draw_circle(pymupdf.Point(x, y0), 7.5 if i % 2 == 0 else 5.4,
                         color=col, width=1.2, fill=None)
    for r, col in ((46, AQUA), (36, SILVER), (26, AQUA)):
        page.draw_circle(pymupdf.Point(96, 196), r, color=col, width=0.9, fill=None)

    html = f"""<div class="kicker">{meta.get('collection','')}</div>
    <div style="height:5mm"></div>
    <div class="title">{meta['titre']}</div>
    <div class="sub">{meta.get('sousTitre','')}</div>"""
    page.insert_htmlbox(pymupdf.Rect(200, 44, 545, 300), html, css=CSS,
                        archive=archive, scale_low=1)

    mid = """<div class="band">شیمی هیالورونان، سد دفاعی پوست، فرمولاسیون تخصصی</div>"""
    page.insert_htmlbox(pymupdf.Rect(60, 346, 535, 386), mid, css=CSS,
                        archive=archive, scale_low=1)

    for i, y in enumerate((398.0, 404.0)):
        page.draw_rect(pymupdf.Rect(60, y, 535, y + 1.4), color=None,
                       fill=AQUA if i == 0 else SILVER)

    blurb = """<div class="ed">
    از ساختار لایهٔ شاخی و NMF تا وزن مولکولی و نفوذ،<br>
    از هیومکتانت و امولینت تا ۱۵ فرمول کامل با درصدهای دقیق،<br>
    و از سنجش کورنئومتری و TEWL تا ادعا و مقررات.
    </div>"""
    page.insert_htmlbox(pymupdf.Rect(60, 420, 535, 505), blurb, css=CSS,
                        archive=archive, scale_low=1)

    page.draw_rect(pymupdf.Rect(60, 512, 535, 559), color=AQUA, width=1.2, fill=None)
    box = """<div class="tag">۱۶ فصل در ۶ بخش · ۱۵ فرمول کامل با جمع دقیق ۱۰۰٪ · ۲۰ نمودار</div>"""
    page.insert_htmlbox(pymupdf.Rect(74, 524, 521, 552), box, css=CSS,
                        archive=archive, scale_low=1)

    auth = f"""<div class="auth">{meta['auteur']}<small>{meta.get('auteurTitreFa','')}</small></div>"""
    page.insert_htmlbox(pymupdf.Rect(60, 610, 535, 682), auth, css=CSS,
                        archive=archive, scale_low=1)

    page.draw_rect(pymupdf.Rect(60, 712, 535, 713.4), color=None, fill=SILVER)
    foot = f"""<div class="ed"><b>{meta.get('edition','')}</b> · {meta.get('editeur','')}
    <br>{meta.get('annee','')}</div>"""
    page.insert_htmlbox(pymupdf.Rect(60, 728, 535, 774), foot, css=CSS,
                        archive=archive, scale_low=1)

    page.draw_rect(pymupdf.Rect(0, H - 14, W, H), color=None, fill=DEEP)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    pix = page.get_pixmap(dpi=300)
    pix.save(str(OUT), jpg_quality=94)
    print(f"OK  {OUT.relative_to(REPO)}  {OUT.stat().st_size // 1024} Ko  {pix.width}×{pix.height}")


if __name__ == "__main__":
    main()
