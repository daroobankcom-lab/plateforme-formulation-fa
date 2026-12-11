#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""جلد کتاب «مراقبت از موهای فرفری و مجعد» — صفحه‌آرایی متن روی نگارهٔ بدون حروف.

نگارهٔ تصویری (jpg) فقط بافت و تصویر است؛ هیچ حرفی در آن نیست. متن جلد با
فونت Vazirmatn و راست‌چین واقعی روی آن چیده می‌شود تا هم از نظر نگارش فارسی
درست باشد و هم از نظر کیفیت چاپ (A4، ۳۰۰ نقط در اینچ).

اجرا:  python3 scripts/generer-couverture-mo-farfari-mojad-fa.py
خروجی: content/livres/mo-farfari-mojad-fa/images/couverture/couverture-mo-farfari-mojad-fa.jpg
"""
from __future__ import annotations

import json
from pathlib import Path

import pymupdf

REPO = Path(__file__).resolve().parents[1]
BOOK = REPO / "content/livres/mo-farfari-mojad-fa"
PLATE = BOOK / "images/couverture/plate-sans-texte.jpg"
OUT = BOOK / "images/couverture/couverture-mo-farfari-mojad-fa.jpg"
FONTS = REPO / "public/fonts"

PAGE_W, PAGE_H = 595.28, 841.89   # A4 در نقطه
RTL_CSS = """
@font-face{font-family:V;src:url(vazirmatn-400.ttf);font-weight:400}
@font-face{font-family:V;src:url(vazirmatn-800.ttf);font-weight:800}
*{font-family:V;direction:rtl;margin:0;padding:0}
.kicker{font-size:9.2pt;color:#8a5a12;text-align:right;letter-spacing:.6pt}
.title{font-size:33pt;font-weight:800;color:#20140c;text-align:right;line-height:1.42}
.sub{font-size:10.2pt;color:#4a5a44;text-align:right;line-height:1.72}
.author{font-size:12.4pt;color:#20140c;text-align:right;letter-spacing:.4pt}
.role{font-size:8.6pt;color:#6b6153;text-align:right;line-height:1.6}
.serie{font-size:8.2pt;color:#7a6a52;text-align:right}
"""


def place(page, rect, html, css=RTL_CSS):
    page.insert_htmlbox(rect, html, css=css,
                        archive=pymupdf.Archive(str(FONTS)), scale_low=0.7)


def main() -> None:
    meta = json.loads((BOOK / "meta.json").read_text(encoding="utf-8"))
    doc = pymupdf.open()
    page = doc.new_page(width=PAGE_W, height=PAGE_H)

    # ۱) نگاره: تمام‌صفحه
    page.insert_image(pymupdf.Rect(-3, -3, PAGE_W + 3, PAGE_H + 3), filename=str(PLATE))

    # ۲) نوار نازک بالایی برای تعادل بصری
    page.draw_rect(pymupdf.Rect(0, 0, PAGE_W, 6), color=None, fill=(0.129, 0.078, 0.047))

    # ۳) مجموعه
    place(page, pymupdf.Rect(60, 52, 436, 76),
          '<div class="kicker">مجموعهٔ علمی فرمولاسیون و بهداشت، جلد ۲۷</div>')

    # ۴) عنوان (دو سطر، راست‌چین)
    place(page, pymupdf.Rect(56, 100, 438, 230),
          '<div class="title">مراقبت از موهای<br>فرفری و مجعد</div>')

    # ۵) خط طلایی مات
    page.draw_rect(pymupdf.Rect(56, 238, 146, 239.8), color=None, fill=(0.725, 0.541, 0.235))

    # ۶) زیرعنوان
    place(page, pymupdf.Rect(56, 248, 432, 306),
          '<div class="sub">علم ساختار مو، شناخت الگوهای فر، مراقبت تخصصی،<br>'
          'مواد اولیه و فرمولاسیون محصولات حرفه‌ای</div>')

    # ۷) نویسنده و عنوان حرفه‌ای
    place(page, pymupdf.Rect(56, 676, 438, 706),
          '<div class="author">Dr. Aria Moradkhani</div>')
    place(page, pymupdf.Rect(56, 708, 438, 758),
          '<div class="role">PharmD, University of Tehran<br>'
          'Cosmetic &amp; Personal-Care Formulation Specialist<br>'
          'داروساز، متخصص فرمولاسیون محصولات مراقبت شخصی</div>')

    # ۸) پانویس مجموعه
    page.draw_rect(pymupdf.Rect(56, 774, 438, 775.2), color=None, fill=(0.79, 0.75, 0.68))
    place(page, pymupdf.Rect(56, 782, 438, 806),
          f'<div class="serie">{meta.get("edition", "")} — انتشارات مجموعهٔ فرمولاسیون و بهداشت</div>')

    doc.set_metadata({"title": meta["titre"], "author": "Dr. Aria Moradkhani",
                      "subject": meta.get("sousTitre", ""), "creator": "Zeology"})
    pix = page.get_pixmap(dpi=300)
    pix.save(str(OUT))
    print(f"{OUT} — {pix.width}×{pix.height}")


if __name__ == "__main__":
    main()
