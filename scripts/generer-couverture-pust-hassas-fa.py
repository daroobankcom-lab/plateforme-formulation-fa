#!/usr/bin/env python3
"""Couverture de «پوست حساس و قرمزی» — composition native PyMuPDF.

Pourquoi pas Puppeteer : Chromium du dépôt ne démarre pas dans cet
environnement (libnspr4 absent). PyMuPDF compose un A4 300 dpi, dessine
l'illustration scientifique (couches cutanées + barrière lipidique) et place
les textes persans dans des boîtes HTML, ce qui garantit la liaison des
lettres et l'ordre RTL via la police Vazirmatn du dépôt.
"""
from __future__ import annotations

import json
from pathlib import Path

import pymupdf

REPO = Path(__file__).resolve().parents[1]
BOOK = REPO / "content/livres/pust-hassas-fa"
OUT = BOOK / "images/couverture/couverture-pust-hassas-fa.jpg"
FONTS = REPO / "public/fonts"

W, H = 595, 842          # A4 en points
SCALE = 3                # 300 dpi environ


def band(page, y0, y1, color, alpha=1.0):
    r = pymupdf.Rect(0, y0, W, y1)
    page.draw_rect(r, color=None, fill=color, fill_opacity=alpha, width=0)


def build() -> Path:
    doc = pymupdf.open()
    page = doc.new_page(width=W, height=H)

    # ---- fond : dégradé crème vers blanc rosé -------------------------
    for i in range(240):
        t = i / 239
        y0 = H * t
        y1 = H * (t + 1 / 239)
        r = 0.988 - 0.012 * t
        g = 0.972 - 0.020 * t
        b = 0.960 - 0.020 * t
        band(page, y0, y1, (r, g, b))
    # halo rosé très doux
    for i in range(60):
        page.draw_circle(pymupdf.Point(W * 0.78, 250), 210 - i * 3.2,
                         color=None, fill=(0.96, 0.86, 0.85),
                         fill_opacity=0.012)

    # ---- filets et repères --------------------------------------------
    rose = (0.76, 0.58, 0.51)
    navy = (0.10, 0.16, 0.24)
    gold = (0.62, 0.50, 0.32)

    page.draw_rect(pymupdf.Rect(48, 62, 132, 65.2), color=None, fill=gold)
    page.draw_rect(pymupdf.Rect(48, 62, W - 48, 62.4), color=None,
                   fill=(0.88, 0.88, 0.87), fill_opacity=0.9, width=0.4)

    # ---- illustration : coupe de peau ---------------------------------
    x0, x1 = 78, W - 78
    top = 404
    layers = [
        (top, top + 34, (0.972, 0.905, 0.868)),     # stratum corneum
        (top + 34, top + 84, (0.952, 0.845, 0.796)),  # epiderme vivant
        (top + 84, top + 146, (0.918, 0.780, 0.735)), # derme papillaire
        (top + 146, top + 212, (0.895, 0.808, 0.766)),# derme
    ]
    for (a, b, c) in layers:
        page.draw_rect(pymupdf.Rect(x0, a, x1, b), color=None, fill=c,
                       fill_opacity=0.92)

    # cornéocytes
    import random
    random.seed(7)
    y = top + 5
    while y < top + 30:
        x = x0 + 7
        while x < x1 - 32:
            w = random.uniform(26, 38)
            page.draw_rect(pymupdf.Rect(x, y, min(x + w, x1 - 5), y + 10),
                           color=(0.85, 0.72, 0.66), width=0.4,
                           fill=(1, 0.97, 0.95), fill_opacity=0.9)
            x += w + 4.5
        y += 12.5

    # kératinocytes de l'épiderme vivant
    for row in range(2):
        for col in range(11):
            cx = x0 + 28 + col * ((x1 - x0 - 40) / 10.4)
            cy = top + 48 + row * 26
            page.draw_circle(pymupdf.Point(cx, cy), 9.8,
                             color=(0.86, 0.74, 0.68), width=0.35,
                             fill=(0.99, 0.93, 0.90), fill_opacity=0.85)

    # vaisseaux du derme
    for k, yy in enumerate((top + 96, top + 122, top + 168, top + 192)):
        p = pymupdf.Point(x0 + 12, yy)
        shape = page.new_shape()
        shape.draw_line(p, pymupdf.Point(x1 - 12, yy + (6 if k == 1 else -4)))
        shape.finish(color=(0.80, 0.52, 0.52), width=1.15,
                     stroke_opacity=0.55)
        shape.commit()
    # terminaisons nerveuses
    for cx in (x0 + 70, x0 + 165, x0 + 260, x0 + 355, x0 + 448):
        shape = page.new_shape()
        shape.draw_bezier(pymupdf.Point(cx, top + 208),
                          pymupdf.Point(cx + 7, top + 160),
                          pymupdf.Point(cx - 9, top + 78),
                          pymupdf.Point(cx + 2, top + 36))
        shape.finish(color=navy, width=0.5, stroke_opacity=0.32,
                     dashes="[2 2] 0")
        shape.commit()

    # barrière lipidique : arc rosé-gold au-dessus de la couche cornée
    page.draw_rect(pymupdf.Rect(x0, top - 3.2, x1, top - 1.2), color=None,
                   fill=rose, fill_opacity=0.85)
    # flèche d'évaporation barrée
    page.draw_line(pymupdf.Point(x1 - 74, top - 8),
                   pymupdf.Point(x1 - 74, top - 38),
                   color=(0.35, 0.45, 0.42), width=0.6, dashes="[2 2] 0")
    page.draw_line(pymupdf.Point(x1 - 82, top - 27),
                   pymupdf.Point(x1 - 66, top - 27),
                   color=(0.45, 0.55, 0.50), width=0.9)

    # cadre fin autour de l'illustration
    page.draw_rect(pymupdf.Rect(x0 - 14, top - 44, x1 + 14, top + 222),
                   color=(0.86, 0.82, 0.77), width=0.5)

    css = """
    @font-face{font-family:V;src:url(vazirmatn-400.ttf);font-weight:400}
    @font-face{font-family:V;src:url(vazirmatn-800.ttf);font-weight:800}
    *{font-family:V;margin:0;padding:0;direction:rtl;text-align:right}
    """
    arc = pymupdf.Archive(str(FONTS))

    def text(rect, html, extra=""):
        page.insert_htmlbox(pymupdf.Rect(*rect), html, css=css + extra,
                            archive=arc, scale_low=0.5)

    # ---- légende de la planche ----------------------------------------
    ly = top + 236
    text((x0 - 14, ly, x1 + 14, ly + 20),
         '<table style="width:100%;border:0;font-size:6.6pt;color:#5d6d66">'
         '<tr>'
         '<td style="text-align:right;border:0;width:34%">'
         '<span style="color:#e8c9b8">■</span> لایهٔ شاخی و سد لیپیدی</td>'
         '<td style="text-align:center;border:0;width:33%">'
         '<span style="color:#e3b7a6">■</span> اپیدرم زنده</td>'
         '<td style="text-align:left;border:0;width:33%">'
         '<span style="color:#d9a99a">■</span> درم و پایانه‌های عصبی</td>'
         '</tr></table>', "table td{border:0;padding:0}")

    # ---- textes -------------------------------------------------------
    text((48, 74, W - 48, 104),
         '<div style="font-size:9.4pt;color:#7a6a58;letter-spacing:.2pt">'
         'مجموعهٔ فرمولاسیون و بهداشت · دفتر پوست</div>')

    text((48, 112, W - 48, 250),
         '<div style="font-size:35pt;font-weight:800;line-height:1.34;'
         'color:#1a2b3a">پوست حساس<br>و قرمزی</div>')

    text((48, 262, W - 56, 330),
         '<div style="font-size:10.4pt;line-height:1.85;color:#4b5c55">'
         'شناخت سد دفاعی پوست، مکانیسم‌های التهاب و قرمزی، '
         'مواد تسکین‌دهنده و اصول فرمولاسیون محصولات ملایم</div>')

    page.draw_rect(pymupdf.Rect(W - 118, 340, W - 48, 342.2), color=None,
                   fill=gold)

    text((48, 712, W - 48, 772),
         '<div style="font-size:11.6pt;font-weight:800;color:#1a2b3a">'
         'دکتر آریا مرادخانی</div>'
         '<div style="font-size:8.8pt;color:#5f7069;margin-top:2mm">'
         'دکترای داروسازی، دانشگاه تهران · متخصص فرمولاسیون آرایشی و بهداشتی</div>')

    page.draw_rect(pymupdf.Rect(48, 792, W - 48, 792.5), color=None,
                   fill=(0.86, 0.82, 0.77))
    text((48, 798, W - 48, 818),
         '<div style="font-size:7.8pt;color:#7b8b84;text-align:center">'
         'نسخهٔ بازبینی‌شدهٔ علمی · ۱۴۰۵ · ۱۹ فصل · ۲۱ شکل آموزشی</div>')

    # ---- export -------------------------------------------------------
    pix = page.get_pixmap(matrix=pymupdf.Matrix(SCALE, SCALE))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    pix.save(str(OUT), jpg_quality=94)
    meta = {"titre": "پوست حساس و قرمزی", "w": pix.width, "h": pix.height}
    print(json.dumps(meta, ensure_ascii=False))
    return OUT


if __name__ == "__main__":
    print(build())
