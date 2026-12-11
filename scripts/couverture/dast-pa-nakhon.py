#!/usr/bin/env python3
"""Couverture de «مراقبت از پوست دست، پا و ناخن» — collection Zeology.

Maquette : papier chaud, bandeau marine en tête et en pied, planche anatomique
en frise (main, pied, ongle, épiderme) au centre, bloc titre au-dessus, auteur au
pied. Les textes persans sont composés par `insert_htmlbox` : moteur RTL de
MuPDF + Vazirmatn du dépôt (ligatures et chiffres corrects) — c'est la raison
pour laquelle aucun texte n'est dessiné en pixels.

Sortie : content/livres/dast-pa-nakhon-fa/images/couverture/
         couverture-dast-pa-nakhon-fa.jpg  (→ 1654 × 2339 px, 200 dpi A4)

Usage : python3 scripts/couverture/dast-pa-nakhon.py
"""
from __future__ import annotations

from pathlib import Path

import pymupdf

REPO = Path(__file__).resolve().parents[2]
FONTS = REPO / "public/fonts"
SLUG = "dast-pa-nakhon-fa"
BOOK = REPO / "content/livres" / SLUG
ART = BOOK / "images/couverture/art-band-crop.jpg"
OUT = BOOK / "images/couverture" / f"couverture-{SLUG}.jpg"

W, H = 595.0, 842.0            # A4 en points
ZOOM = 200 / 72                # 200 dpi

NAVY = "#101f33"
NAVY_SOFT = "#1b3350"
GRAPHITE = "#39414e"
SILVER = "#a8b9cb"
STEEL = "#40628a"
PAPER = "#f7f5f0"
INK_LIGHT = "#eaf0f6"

CSS = """@font-face{font-family:V;src:url(vazirmatn-400.ttf);font-weight:400}
@font-face{font-family:V;src:url(vazirmatn-800.ttf);font-weight:800}
*{font-family:V;margin:0;padding:0;}"""


def rgb(hexcode: str):
    """#rrggbb → triplet 0..1 (getColor n'accepte pas les hex en PyMuPDF 2)."""
    h = hexcode.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def box(page, rect, html, css_extra="", low=1.0):
    page.insert_htmlbox(
        pymupdf.Rect(rect), html,
        css=CSS + css_extra,
        archive=pymupdf.Archive(str(FONTS)),
        scale_low=low,
    )


def build() -> Path:
    doc = pymupdf.open()
    page = doc.new_page(width=W, height=H)
    page.draw_rect(page.rect, color=None, fill=rgb(PAPER))

    # ---- bandeau de tête : collection + titre + sous-titre -------------
    page.draw_rect(pymupdf.Rect(0, 0, W, 6.5), color=None, fill=rgb(NAVY))
    page.draw_rect(pymupdf.Rect(0, 6.5, W, 7.6), color=None, fill=rgb(SILVER))

    box(page, (42, 30, 553, 50),
        f'<div style="font-size:8.2pt;letter-spacing:.3pt;color:{STEEL};direction:rtl">'
        f'مجموعهٔ فرمولاسیون و بهداشت · جلد تخصصی</div>')

    box(page, (42, 56, 553, 148),
        f'<div style="font-size:30pt;font-weight:800;line-height:1.5;color:{NAVY};'
        f'text-align:right;direction:rtl">مراقبت از پوست<br>دست، پا و ناخن</div>')

    # filet double
    page.draw_rect(pymupdf.Rect(42, 158, 553, 160.2), color=None, fill=rgb(NAVY))
    page.draw_rect(pymupdf.Rect(42, 164.6, 520, 165.6), color=None, fill=rgb(SILVER))

    box(page, (42, 176, 553, 232),
        f'<div style="font-size:10.4pt;line-height:1.9;color:{GRAPHITE};text-align:right;'
        f'direction:rtl">از فیزیولوژی پوست و بهداشت ناخن<br>'
        f'تا فرمولاسیون محصولات تخصصی و طراحی روتین مراقبتی</div>')

    # ---- frise anatomique ---------------------------------------------
    art_rect = pymupdf.Rect(42, 252, 553, 252 + (553 - 42) * 528 / 1276)
    page.insert_image(art_rect, filename=str(ART), keep_proportion=False)
    # filets fins au-dessus et au-dessous de la planche
    for y in (art_rect.y0 - 6, art_rect.y1 + 6):
        page.draw_rect(pymupdf.Rect(42, y, 553, y + 0.5), color=None, fill=rgb(SILVER))

    # légende de planche + note de contenu (remplissage du bloc médian)
    box(page, (42, art_rect.y1 + 12, 553, art_rect.y1 + 30),
        f'<div style="font-size:7.4pt;color:{STEEL};text-align:center;direction:rtl">'
        f'طرح علمی: دست، پا، صفحهٔ ناخن و لایه‌های اپیدرم</div>')

    page.draw_rect(pymupdf.Rect(42, art_rect.y1 + 46, 553, art_rect.y1 + 46.6),
                   color=None, fill=rgb(SILVER))
    box(page, (42, art_rect.y1 + 58, 553, art_rect.y1 + 118),
        f'<div style="font-size:8.8pt;line-height:2.0;color:{GRAPHITE};text-align:right;'
        f'direction:rtl">ساختار و فیزیولوژی پوست دست و پا · سد دفاعی، رطوبت و لیپیدها<br>'
        f'ترک پاشنه و مراقبت از پوست ضخیم‌شده · ناخن، کوتیکول و رفتار ایمن ابزار<br>'
        f'<span style="color:{GRAPHITE}">مواد مؤثره، فرمولاسیون کرم دست و بالم پا، ارزیابی و ایمنی</span></div>')

    # ---- bandeau de pied ----------------------------------------------
    band = 658.0
    page.draw_rect(pymupdf.Rect(0, band, W, H), color=None, fill=rgb(NAVY))
    page.draw_rect(pymupdf.Rect(0, band, W, band + 1.4), color=None, fill=rgb(SILVER))

    box(page, (42, band + 22, 400, band + 56),
        '<div style="font-size:15pt;font-weight:800;color:#f4f8fb;text-align:right;'
        'direction:rtl">دکتر آریا مرادخانی</div>')
    box(page, (42, band + 54, 430, band + 84),
        f'<div style="font-size:7.9pt;line-height:1.7;color:{SILVER};text-align:right;'
        f'direction:rtl">دکترای داروسازی (PharmD)، دانشگاه علوم پزشکی تهران<br>'
        f'متخصص فرمولاسیون محصولات آرایشی و مراقبت شخصی</div>')

    box(page, (410, band + 24, 553, band + 44),
        '<div style="font-size:7.6pt;color:#d3dde8;text-align:left;direction:ltr;'
        'letter-spacing:1.8pt">ZIBOLOGY</div>')
    box(page, (410, band + 44, 553, band + 62),
        '<div style="font-size:6.6pt;color:#b9c9d8;text-align:left;direction:ltr;'
        'letter-spacing:.8pt">SCIENTIFIC EDITION · 2026</div>')

    box(page, (42, H - 46, 553, H - 26),
        '<div style="font-size:7.1pt;color:#c2d0dd;text-align:center;direction:rtl">'
        'مرجع آموزشی و فرمولاسیون · نسخهٔ نخست · ۲۰۲۶</div>')

    OUT.parent.mkdir(parents=True, exist_ok=True)
    pix = page.get_pixmap(matrix=pymupdf.Matrix(ZOOM, ZOOM), alpha=False)
    pix.save(str(OUT))
    doc.close()
    print(f"couverture → {OUT} ({pix.width}×{pix.height})")
    return OUT


if __name__ == "__main__":
    build()
