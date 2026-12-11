#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ساخت جلد نهایی کتاب روغن زیتون، آرگان و جوجوبا.

پسزمینهٔ علمی از قبل در images/couverture/fond-scientifique.jpg
قرار دارد و متن فارسی با همان قلم و موتور راستچین PyMuPDF روی
صفحهٔ A4 چیده میشود؛ سپس صفحه در وضوح چاپ رندر و به JPG تبدیل
میگردد. هیچ متن یا نشان تجاری در پسزمینه وجود ندارد.
"""
from __future__ import annotations

from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "content/livres/roghan-zeytoon-argan-joojoba-fa"
FONTS = ROOT / "public/fonts"
BACKGROUND = BOOK / "images/couverture/fond-scientifique.jpg"
OUTPUT = BOOK / "images/couverture/couverture-roghan-zeytoon-argan-joojoba-fa.jpg"
TEMP = BOOK / "images/couverture/_couverture-temp.pdf"

PAGE_W, PAGE_H = 595, 842  # A4 در واحد point
DPI = 300

CSS = """
@font-face{font-family:V;src:url(vazirmatn-400.ttf);font-weight:400}
@font-face{font-family:V;src:url(vazirmatn-800.ttf);font-weight:800}
body{font-family:V;direction:rtl;text-align:center;margin:0;color:#344E36}
.series{font-size:8.6pt;letter-spacing:.4pt;color:#7A5434;margin-bottom:5mm}
.title{font-size:19pt;font-weight:800;line-height:1.45;color:#344E36}
.rule{width:34mm;height:2.2pt;background:#B8914A;margin:5mm auto}
.subtitle{font-size:9pt;line-height:1.8;color:#4F6551}
.author{font-size:9.5pt;font-weight:800;line-height:1.3;color:#344E36}
.author small{display:block;font-size:6.4pt;font-weight:400;color:#5b6b63;margin-top:0.8mm;direction:ltr}
.edition{font-size:7pt;color:#7A5434;margin-top:1mm}
"""


def main() -> None:
    if not BACKGROUND.exists():
        raise FileNotFoundError(BACKGROUND)

    doc = pymupdf.open()
    page = doc.new_page(width=PAGE_W, height=PAGE_H)
    page.insert_image(page.rect, filename=str(BACKGROUND))
    # پنل کرم یکدست برای ناحیهٔ متن؛ از همپوشانی با نقاشی دانهٔ جوجوبا جلوگیری میکند.
    page.draw_rect(
        pymupdf.Rect(190, 600, 405, 842),
        color=None,
        fill=(0.973, 0.961, 0.925),
        fill_opacity=0.985,
    )
    archive = pymupdf.Archive(str(FONTS))

    # پنل کرم مرکزی پسزمینه تقریباً از x=184 تا x=410 است؛ متن را در
    # فضای خالی پایین همین پنل میچینیم تا روی نقاشیها قرار نگیرد.
    title_html = """
    <div class="title">روغن زیتون، آرگان و جوجوبا</div>
    <div class="rule"></div>
    """
    spare_title = page.insert_htmlbox(
        pymupdf.Rect(198, 620, 397, 705),
        title_html,
        css=CSS,
        archive=archive,
        scale_low=1,
    )
    spare_sub = page.insert_htmlbox(
        pymupdf.Rect(198, 710, 397, 780),
        '<div class="subtitle">مقایسهٔ علمی مواد اولیه، شیمی لیپیدها، خواص عملکردی و کاربرد عملی در فرمولاسیون محصولات آرایشی و بهداشتی</div>',
        css=CSS,
        archive=archive,
        scale_low=1,
    )
    print("spare title/subtitle:", spare_title, spare_sub)

    author_html = """
    <div class="author">Dr. Aria Moradkhani
      <small>PharmD, University of Tehran · Cosmetic &amp; Personal-Care Formulation Specialist</small>
    </div>
    <div class="edition">ویراست علمی دوم · دسامبر ۲۰۲۶</div>
    """
    spare_author = page.insert_htmlbox(
        pymupdf.Rect(198, 785, 397, 838),
        author_html,
        css=CSS,
        archive=archive,
        scale_low=1,
    )
    print("spare author:", spare_author)

    doc.save(str(TEMP), deflate=True, garbage=4)
    doc.close()

    rendered = pymupdf.open(str(TEMP))
    pix = rendered[0].get_pixmap(dpi=DPI, alpha=False)
    pix.save(str(OUTPUT))
    rendered.close()
    TEMP.unlink(missing_ok=True)
    print(f"جلد ساخته شد: {OUTPUT} ({pix.width}×{pix.height}, {DPI} dpi)")


if __name__ == "__main__":
    main()
