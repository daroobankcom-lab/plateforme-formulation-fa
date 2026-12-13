#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""شکل\u200cهای SVG ویرایش علمی «شامپوی ضدشوره».

این اسکریپت فقط نمودارهای مفهومی و تطبیقی می\u200cسازد؛ هیچ\u200cیک نتیجهٔ آزمون
آزمایشگاهی یا بالینی نیست. اجرا: python3 scripts/generer-figures-shampoo-zed-shure-fa.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "content/livres/shampoo-zed-shure-fa/images/svg"
OUT.mkdir(parents=True, exist_ok=True)

HEAD = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {h}" width="900" '
        'height="{h}" font-family="Vazirmatn, Tahoma, \'Noto Naskh Arabic\', '
        '\'DejaVu Sans\', sans-serif">\n'
        '  <title>{title}</title>\n'
        '  <rect width="900" height="{h}" fill="#f4f7f9"/>\n'
        '  <text direction="rtl" x="450" y="38" font-size="22" text-anchor="middle" '
        'fill="#17242e">{title}</text>\n'
        '  <text direction="rtl" x="450" y="62" font-size="12.5" text-anchor="middle" '
        'fill="#526775">{sub}</text>\n')
FOOT = '</svg>\n'


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def box(x, y, w, h, title, lines, fill="#ffffff", stroke="#b8c9d6", fs=13):
    out = [f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" '
           f'stroke="{stroke}" stroke-width="1"/>\n']
    out.append(f'  <text direction="rtl" x="{x+w/2:.0f}" y="{y+24}" font-size="{fs+1}" '
               f'font-weight="bold" text-anchor="middle" fill="#12324a">{esc(title)}</text>\n')
    for i, line in enumerate(lines):
        out.append(f'  <text direction="rtl" x="{x+w/2:.0f}" y="{y+48+i*21}" '
                   f'font-size="{fs-1}" text-anchor="middle" fill="#344b59">{esc(line)}</text>\n')
    return "".join(out)


def save(name, title, sub, h, body):
    (OUT / name).write_text(HEAD.format(h=h, title=esc(title), sub=esc(sub)) + body + FOOT,
                             encoding="utf-8")
    print("✓", name)


# ۱) نقشهٔ تطبیقی مقررات — فقط وضعیت، بدون رقم بی\u200cسند
rows = [
    ("Zinc Pyrithione", "EU: ممنوع ۲۰۲۲", "US: مادهٔ فعال OTC", "CN/ASEAN: استعلام"),
    ("Piroctone Olamine", "EU: پیوست V / ۳۵", "US: خارج از مونوگراف", "سایر: فهرست ملی"),
    ("Climbazole", "EU: III/۳۱۰ و V/۳۲", "US: خارج از مونوگراف", "CN: اصلاح ۲۰۲۸"),
    ("Salicylic Acid", "EU: III/۹۸ و V/۳", "US: ۱٫۸ تا ۳٪ OTC", "سایر: فهرست ملی"),
    ("Selenium Disulfide", "EU: III/۴۹ + هشدار", "US: ۱٪ OTC", "سایر: فهرست ملی"),
    ("Ketoconazole", "EU: پیوست II", "US: داروی OTC/Rx", "سایر: دارو"),
]
body = [f'  <rect x="40" y="86" width="820" height="34" fill="#dfeaf1"/>\n']
for j, (x, w, label) in enumerate([(40, 240, "مادهٔ فعال"), (280, 210, "اتحادیهٔ اروپا"),
                                    (490, 210, "ایالات متحده"), (700, 160, "سایر بازارها")]):
    body.append(f'  <text direction="rtl" x="{x+w/2:.0f}" y="108" font-size="13" '
                f'font-weight="bold" text-anchor="middle" fill="#12324a">{esc(label)}</text>\n')
for i, row in enumerate(rows):
    y = 120 + i * 54
    fill = "#ffffff" if i % 2 == 0 else "#eef3f6"
    body.append(f'  <rect x="40" y="{y}" width="820" height="54" fill="{fill}" '
                f'stroke="#d5dde3" stroke-width="0.6"/>\n')
    for k, (x, w) in enumerate([(40, 240), (280, 210), (490, 210), (700, 160)]):
        body.append(f'  <text direction="rtl" x="{x+w/2:.0f}" y="{y+33}" font-size="12.5" '
                    f'text-anchor="middle" fill="#344b59">{esc(row[k])}</text>\n')
body.append('  <text direction="rtl" x="450" y="470" font-size="11.5" text-anchor="middle" '
            'fill="#6b7d89">ارقام آموزشی\u200cاند؛ متن رسمی و تاریخ استعلام، ملاک تصمیم است.</text>\n')
save("moghararat-bazarha-2026.svg", "مقررات مواد ضدشوره: بازار به بازار",
     "وضعیت تا ۱۳ دسامبر ۲۰۲۶؛ ورودی\u200cها و سقف\u200cها در فصل پنجم", 500, "".join(body))

# ۲) نقشهٔ سازگاری مادهٔ فعال با پایه
body = [box(40, 100, 250, 150, "مادهٔ فعال", ["حلالیت آبی در برابر میسلی", "شکل یونی وابسته به pH",
                                             "اندازهٔ ذره و پوشش سطحی"], "#e8f1f6"),
        box(330, 100, 250, 150, "پایهٔ شوینده", ["آنیونی / آمفوتر / غیریونی", "غلظت نمک و الکترولیت",
                                                 "پلیمر کاتیونی و کیلیت\u200cکننده"], "#ffffff"),
        box(620, 100, 240, 150, "محیط و بسته", ["دما، نور، اکسیژن", "یون\u200cهای سختی آب",
                                                 "جذب سطحی به HDPE/PET"], "#e8f1f6")]
body.append('  <line x1="290" y1="175" x2="330" y2="175" stroke="#1d4e6f" stroke-width="2" '
             'marker-end="url(#a)"/>\n'
             '  <line x1="580" y1="175" x2="620" y2="175" stroke="#1d4e6f" stroke-width="2"/>\n'
             '  <defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="3" '
             'orient="auto"><path d="M0,0 L6,3 L0,6" fill="none" stroke="#1d4e6f" '
             'stroke-width="1"/></marker></defs>\n')
body.append(box(40, 290, 820, 130, "چهار پیامد قابل آزمون",
                ["رسوب یا بلوری\u200cشدن · افت مقدار مادهٔ فعال (HPLC) · تغییر ویسکوزیته و کف · "
                 "تغییر رنگ یا بو"], "#fbfcfd"))
body.append('  <text direction="rtl" x="450" y="450" font-size="11.5" text-anchor="middle" '
            'fill="#6b7d89">نقشهٔ مفهومی؛ جایگزین آزمون پایداری و سازگاری نیست.</text>\n')
save("naghsheh-sazgari.svg", "سازگاری مادهٔ مؤثره با پایهٔ شامپو",
     "سه منبع برهم\u200cکنش و چهار پیامد قابل اندازه\u200cگیری", 470, "".join(body))

# ۳) دروازه\u200cهای مقیاس\u200cپذیری
gates = [("G1", "فرمول و مشخصات", "جمع ۱۰۰٪، pH، ویسکوزیته"),
         ("G2", "همزن و حرارت", "توان بر حجم، زمان رسیدن به دما"),
         ("G3", "هواگیری و پرکردن", "کف، افت مادهٔ فعال، دقت دوز"),
         ("G4", "دستهٔ آزمایشی", "نمونه\u200cبرداری بالا/میانه/ته"),
         ("G5", "آزادسازی", "QC، میکروبی، پایداری، بسته")]
body = []
for i, (g, t, s) in enumerate(gates):
    x = 40 + i * 168
    body.append(box(x, 120, 156, 160, g, [t, s], "#ffffff" if i % 2 == 0 else "#e8f1f6", fs=12))
    if i < len(gates) - 1:
        body.append(f'  <text x="{x+166}" y="205" font-size="18" fill="#1d4e6f">←</text>\n')
body.append('  <text direction="rtl" x="450" y="330" font-size="12.5" text-anchor="middle" '
            'fill="#344b59">هر دروازه، معیار پذیرش و امضای مسئول دارد؛ عبور مشروط، ثبت می\u200cشود.</text>\n')
save("darvazehaye-scale-up.svg", "پنج دروازهٔ انتقال از آزمایشگاه به تولید",
     "از ۵۰۰ گرم تا ۵۰ کیلوگرم؛ بدون پرش از دروازه", 360, "".join(body))

# ۴) درخت عیب\u200cیابی
body = [box(40, 100, 260, 120, "نشانهٔ مشاهده\u200cشده",
            ["رسوب · افت ویسکوزیته", "تغییر بو · تغییر رنگ"], "#e8f1f6"),
        box(330, 100, 260, 120, "تفکیک منشأ",
            ["مادهٔ فعال / پایه", "فرایند / بسته / نگهداری"], "#ffffff"),
        box(620, 100, 240, 120, "آزمون تأیید",
            ["HPLC، pH، میکروسکوپ", "چرخهٔ دما، چالش"], "#e8f1f6")]
body.append(box(40, 260, 820, 130, "اقدام اصلاحی مستند",
                 ["بازگشت به دستهٔ مرجع · تغییر ترتیب افزودن · تنظیم حلال/پلیمر · "
                  "بازنگری مشخصات بسته", "هیچ اصلاحی بدون آزمون پایداری دوباره منتشر نمی\u200cشود"],
                 "#fbfcfd"))
body.append('  <text direction="rtl" x="450" y="425" font-size="11.5" text-anchor="middle" '
            'fill="#6b7d89">نقشهٔ تصمیم فصل شانزدهم؛ جدول کامل علت\u200cها در همان فصل.</text>\n')
save("derakht-eybyabi.svg", "درخت عیب\u200cیابی شامپوی ضدشوره",
     "از نشانه تا علت، آزمون و اقدام اصلاحی", 445, "".join(body))
