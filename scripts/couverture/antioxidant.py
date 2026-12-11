#!/usr/bin/env python3
"""Couverture de «آنتی‌اکسیدان‌ها در مراقبت از پوست» — collection Zeology.

Maquette : papier chaud, bandeaux vert profond en tête et en pied, motif
vectoriel central (anneau aromatique + captation de radical par points
d'électron), bloc titre au-dessus, auteur au pied. Les textes persans sont
composés par `insert_htmlbox` (moteur RTL de MuPDF + Vazirmatn du dépôt) : aucun
texte n'est dessiné en pixels.

Le motif central est entièrement vectoriel — pas de photo ni d'image générée :
il représente une structure chimique stylisée (noyau benzénique, chaîne
polyphénolique, radical capté), pas un résultat expérimental.

Sortie : content/livres/antioxidant-fa/images/couverture/
         couverture-antioxidant-fa.jpg  (→ 1654 × 2339 px, 200 dpi A4)

Usage : python3 scripts/couverture/antioxidant.py
"""
from __future__ import annotations

import math
from pathlib import Path

import pymupdf

REPO = Path(__file__).resolve().parents[2]
FONTS = REPO / "public/fonts"
SLUG = "antioxidant-fa"
BOOK = REPO / "content/livres" / SLUG
OUT = BOOK / "images/couverture" / f"couverture-{SLUG}.jpg"

W, H = 595.0, 842.0            # A4 en points
ZOOM = 200 / 72                # 200 dpi

DEEP = "#12362c"
DEEP_SOFT = "#1c4c3f"
LEAF = "#3f6f5e"
AMBER = "#b8792a"
AMBER_LIGHT = "#d9a45c"
GRAPHITE = "#39413c"
PAPER = "#f6f3ea"
MINT = "#dfeae2"
INK_LIGHT = "#f2f7f3"

CSS = """@font-face{font-family:V;src:url(vazirmatn-400.ttf);font-weight:400}
@font-face{font-family:V;src:url(vazirmatn-800.ttf);font-weight:800}
*{font-family:V;margin:0;padding:0;}"""


def rgb(hexcode: str):
    """#rrggbb → triplet 0..1."""
    h = hexcode.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def box(page, rect, html, css_extra="", low=1.0):
    page.insert_htmlbox(
        pymupdf.Rect(rect), html,
        css=CSS + css_extra,
        archive=pymupdf.Archive(str(FONTS)),
        scale_low=low,
    )


def hexagon(page, cx, cy, r, color, width=1.5, fill=None, rot=0.0):
    pts = [(cx + r * math.cos(rot + i * math.pi / 3),
            cy + r * math.sin(rot + i * math.pi / 3)) for i in range(6)]
    for i in range(6):
        page.draw_line(pymupdf.Point(*pts[i]), pymupdf.Point(*pts[(i + 1) % 6]),
                       color=rgb(color), width=width)
    if fill:
        page.draw_polyline([pymupdf.Point(*p) for p in pts] + [pymupdf.Point(*pts[0])],
                           color=None, fill=rgb(fill), closePath=True)


def motif(page):
    """Anneau aromatique + cycle catéchol + radical capté (vectoriel)."""
    cx, cy = 300.0, 398.0
    r = 54.0
    rot = -math.pi / 2

    # halo doux (deux cercles concentriques très clairs)
    page.draw_circle(pymupdf.Point(cx, cy), r * 1.95, color=rgb(MINT),
                     fill=rgb(MINT), width=0.4)
    page.draw_circle(pymupdf.Point(cx, cy), r * 1.45, color=rgb("#eef4ef"),
                     fill=rgb("#eef4ef"), width=0.4)

    # noyau benzénique : hexagone + cercle aromatique interne
    hexagon(page, cx, cy, r, DEEP, width=2.3)
    page.draw_circle(pymupdf.Point(cx, cy), r * 0.52, color=rgb(DEEP), width=1.4)

    # substituants : trois hydroxyles (symétriques, sommets libres)
    for a in (math.pi / 2, math.pi / 2 + 2 * math.pi / 3,
              math.pi / 2 - 2 * math.pi / 3):  # 90°, 210°, -30°
        x0, y0 = cx + (r + 1.5) * math.cos(a), cy + (r + 1.5) * math.sin(a)
        x1, y1 = cx + (r + 23) * math.cos(a), cy + (r + 23) * math.sin(a)
        page.draw_line(pymupdf.Point(x0, y0), pymupdf.Point(x1, y1),
                       color=rgb(LEAF), width=1.2)
        page.draw_circle(pymupdf.Point(x1, y1), 9.2, color=rgb(AMBER),
                         fill=rgb("#fdf8ef"), width=1.1)
        box(page, (x1 - 11, y1 - 6.0, x1 + 11, y1 + 6.0),
            f'<div style="font-size:5.3pt;color:{AMBER};text-align:center;'
            f'direction:ltr;font-weight:800">OH</div>')

    # chaîne alkyle courte, vers le haut-gauche (sommet libre)
    aR = math.pi / 2 + math.pi / 3          # 150° (lower-left)
    chain = [(cx + (r + 1.5) * math.cos(aR), cy + (r + 1.5) * math.sin(aR)),
             (cx + (r + 16) * math.cos(aR) - 6, cy + (r + 16) * math.sin(aR) - 4),
             (cx + (r + 30) * math.cos(aR) - 14, cy + (r + 30) * math.sin(aR) - 3)]
    sky = page.new_shape()
    for k in range(len(chain) - 1):
        sky.draw_line(pymupdf.Point(*chain[k]), pymupdf.Point(*chain[k + 1]))
    sky.finish(color=rgb(LEAF), width=1.2)
    sky.commit()
    tx, ty = chain[-1]
    page.draw_circle(pymupdf.Point(tx, ty), 8.6, color=rgb(LEAF),
                     fill=rgb("#f4f8f2"), width=1.1)
    box(page, (tx - 10, ty - 5.8, tx + 10, ty + 5.8),
        f'<div style="font-size:5.4pt;color:{LEAF};text-align:center;'
        f'direction:ltr;font-weight:800">R</div>')

    # radical capté : deux arcs fins en pointillé au-dessus du cycle
    R = r + 19
    for Rk, col, wid, dash in ((R, AMBER, 1.35, "[2.6 3.0] 0"),
                               (R + 9, AMBER_LIGHT, 1.0, "[2.0 3.4] 0")):
        a_start, a_end = math.radians(-124), math.radians(-56)
        shape = page.new_shape()
        steps = 26
        for k in range(steps):
            a1 = a_start + (a_end - a_start) * k / steps
            a2 = a_start + (a_end - a_start) * (k + 1) / steps
            shape.draw_line(
                pymupdf.Point(cx + Rk * math.cos(a1), cy + Rk * math.sin(a1)),
                pymupdf.Point(cx + Rk * math.cos(a2), cy + Rk * math.sin(a2)))
        shape.finish(color=rgb(col), width=wid, dashes=dash)
        shape.commit()

    # radical libre au départ de l'arc (côté gauche), capturé vers la droite
    sx0, sy0 = cx + (R + 4) * math.cos(math.radians(-124)), \
                cy + (R + 4) * math.sin(math.radians(-124))
    page.draw_circle(pymupdf.Point(sx0, sy0), 4.8, color=rgb(AMBER),
                     fill=rgb(AMBER_LIGHT), width=0.8)
    # tête de flèche à l'autre extrémité
    aT = math.radians(-56)
    ex, ey = cx + R * math.cos(aT), cy + R * math.sin(aT)
    ang_in = aT + math.pi
    for da in (0.6, -0.6):
        page.draw_line(pymupdf.Point(ex, ey),
                       pymupdf.Point(ex + 9 * math.cos(ang_in + da),
                                     ey + 9 * math.sin(ang_in + da)),
                       color=rgb(AMBER), width=1.35)

    # radicaux libres résiduels
    for (px, py, rad) in ((cx + 152, cy + 78, 2.6), (cx - 152, cy - 30, 3.0),
                          (cx - 126, cy + 86, 2.2), (cx + 118, cy - 92, 2.4)):
        page.draw_circle(pymupdf.Point(px, py), rad, color=rgb(AMBER_LIGHT),
                         fill=rgb(AMBER_LIGHT), width=0.5)

    # légende discrète du motif
    box(page, (42, cy + 126, 553, cy + 144),
        f'<div style="font-size:7.3pt;color:{LEAF};text-align:center;direction:rtl">'
        f'طرح شماتیک: هستهٔ فنولی، گروه‌های هیدروکسیل و گیراندازی رادیکال</div>')


def build() -> Path:
    doc = pymupdf.open()
    page = doc.new_page(width=W, height=H)
    page.draw_rect(page.rect, color=None, fill=rgb(PAPER))

    # ---- bande de tête -------------------------------------------------
    page.draw_rect(pymupdf.Rect(0, 0, W, 7.0), color=None, fill=rgb(DEEP))
    page.draw_rect(pymupdf.Rect(0, 7.0, W, 8.2), color=None, fill=rgb(AMBER))

    box(page, (42, 30, 553, 50),
        f'<div style="font-size:8.2pt;letter-spacing:.3pt;color:{AMBER};direction:rtl">'
        f'مجموعهٔ فرمولاسیون و بهداشت · جلد تخصصی ۹</div>')

    box(page, (42, 56, 553, 156),
        f'<div style="font-size:29pt;font-weight:800;line-height:1.5;color:{DEEP};'
        f'text-align:right;direction:rtl">آنتی‌اکسیدان‌ها<br>در مراقبت از پوست</div>')

    page.draw_rect(pymupdf.Rect(42, 166, 553, 168.4), color=None, fill=rgb(DEEP))
    page.draw_rect(pymupdf.Rect(42, 173.2, 520, 174.3), color=None, fill=rgb(AMBER))

    box(page, (42, 184, 553, 240),
        f'<div style="font-size:10.3pt;line-height:1.95;color:{GRAPHITE};text-align:right;'
        f'direction:rtl">شیمی، پایداری، سنجش و فرمولاسیون<br>'
        f'از رادیکال آزاد تا محصول پایدار و قابل‌دفاع</div>')

    # ---- motif ---------------------------------------------------------
    motif(page)

    # ---- bloc de contenu ------------------------------------------------
    y = 590
    page.draw_rect(pymupdf.Rect(42, y, 553, y + 0.6), color=None, fill=rgb(LEAF))
    box(page, (42, y + 12, 553, y + 74),
        f'<div style="font-size:8.7pt;line-height:2.0;color:{GRAPHITE};text-align:right;'
        f'direction:rtl">۲۶ فرمول آموزشی کامل با جدول ۱۰۰ درصد · ۲۰ فصل<br>'
        f'ویتامین C، ویتامین E، پلی‌فنول‌ها، کاروتنوئیدها و آنزیم‌های درون‌زا<br>'
        f'DPPH، ABTS، FRAP، ORAC و مرز میان آزمون و اثربخشی پوستی</div>')

    # ---- bande de pied -------------------------------------------------
    band = 672.0
    page.draw_rect(pymupdf.Rect(0, band, W, H), color=None, fill=rgb(DEEP))
    page.draw_rect(pymupdf.Rect(0, band, W, band + 1.6), color=None, fill=rgb(AMBER))

    box(page, (42, band + 24, 400, band + 58),
        f'<div style="font-size:15pt;font-weight:800;color:{INK_LIGHT};text-align:right;'
        f'direction:rtl">دکتر آریا مرادخانی</div>')
    box(page, (42, band + 56, 430, band + 88),
        f'<div style="font-size:7.9pt;line-height:1.75;color:{MINT};text-align:right;'
        f'direction:rtl">دکترای داروسازی (PharmD)، دانشگاه علوم پزشکی تهران<br>'
        f'متخصص فرمولاسیون محصولات آرایشی و مراقبت شخصی</div>')

    box(page, (410, band + 26, 553, band + 46),
        f'<div style="font-size:7.6pt;color:{AMBER_LIGHT};text-align:left;direction:ltr;'
        f'letter-spacing:1.8pt">ZIBOLOGY</div>')
    box(page, (410, band + 46, 553, band + 64),
        f'<div style="font-size:6.6pt;color:{MINT};text-align:left;direction:ltr;'
        f'letter-spacing:.8pt">SCIENTIFIC EDITION · 2026</div>')

    box(page, (42, H - 44, 553, H - 22),
        f'<div style="font-size:7.1pt;color:{MINT};text-align:center;direction:rtl">'
        f'مرجع آموزشی و فرمولاسیون · نسخهٔ نخست · ۲۰۲۶</div>')

    OUT.parent.mkdir(parents=True, exist_ok=True)
    pix = page.get_pixmap(matrix=pymupdf.Matrix(ZOOM, ZOOM), alpha=False)
    pix.save(str(OUT))
    doc.close()
    print(f"couverture → {OUT} ({pix.width}×{pix.height})")
    return OUT


if __name__ == "__main__":
    build()
