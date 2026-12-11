#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تولید شکلهای برداری اختصاصی کتاب روغن زیتون، آرگان و جوجوبا.

همهٔ شکلها بهصورت SVG و با متن فارسی/لاتین، پالت محدود و منبع مشخص
ایجاد میشوند. محتوای عددی نمودارها، بازههای مرجع یا رابطههای کیفی است
و هیچ دادهٔ آزمایشگاهی تازهای ارائه نمیشود.
"""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "content/livres/roghan-zeytoon-argan-joojoba-fa/images/svg"
OUT.mkdir(parents=True, exist_ok=True)

CREAM = "#F8F5EC"
OLIVE = "#344E36"
GOLD = "#B8914A"
BROWN = "#7A5434"
GRAPHITE = "#2F3231"
LIGHT = "#E5EAD9"
MID = "#9CAE88"
PALE = "#DCE6CF"
WHITE = "#FFFFFF"


def head(title: str, subtitle: str = "") -> str:
    sub = f'<text x="470" y="44" text-anchor="middle" font-size="10.5" fill="{GRAPHITE}">{escape(subtitle)}</text>' if subtitle else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="940" height="520" viewBox="0 0 940 520" role="img" aria-label="{escape(title)}">
<rect width="940" height="520" fill="{CREAM}"/>
<text x="470" y="28" text-anchor="middle" font-family="Vazirmatn, Tahoma, sans-serif" font-size="18" font-weight="700" fill="{OLIVE}">{escape(title)}</text>
{sub}
<line x1="55" y1="57" x2="885" y2="57" stroke="{GOLD}" stroke-width="1.4"/>
'''


def foot(src: str) -> str:
    return f'''<text x="55" y="500" font-family="Vazirmatn, Tahoma, sans-serif" font-size="9.5" fill="{GRAPHITE}">{escape(src)}</text>
<text x="885" y="500" text-anchor="end" font-size="9.5" fill="{GRAPHITE}">Zeology Scientific Publishing</text>
</svg>'''


def save(name: str, title: str, body: str, source: str, subtitle: str = ""):
    (OUT / name).write_text(head(title, subtitle) + body + foot(source), encoding="utf-8")


def box(x, y, w, h, text, fill=WHITE, stroke=OLIVE, size=12, color=GRAPHITE, bold=False):
    lines = text.split("\n")
    weight = "700" if bold else "400"
    parts = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.3"/>']
    dy = 22 if len(lines) == 1 else 18
    start = y + (h - (len(lines) - 1) * dy) / 2 + 5
    for i, line in enumerate(lines):
        parts.append(f'<text x="{x + w/2}" y="{start + i*dy}" text-anchor="middle" font-family="Vazirmatn, Tahoma, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(line)}</text>')
    return "\n".join(parts)


def arrow(x1, y1, x2, y2, color=OLIVE):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.8" marker-end="url(#ar)"/>'
            f'<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="{color}"/></marker></defs>')


def label(x, y, text, size=11, color=GRAPHITE, anchor="middle", weight="400"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Vazirmatn, Tahoma, sans-serif" '
            f'font-size="{size}" font-weight="{weight}" fill="{color}">{escape(text)}</text>')


# ── ۱. پروفایل مقایسهای اسید چرب ─────────────────────────────────
b = [label(155, 86, "اسید چرب", 12, OLIVE, weight="700"),
     label(390, 86, "زیتون (بازهٔ مرجع)", 12, OLIVE, weight="700"),
     label(670, 86, "آرگان (بازهٔ مرجع)", 12, OLIVE, weight="700")]
rows = [
    ("C18:1 اولئیک", "۵۵–۸۳٪", 55, 83, "۴۳–۴۹٪", 43, 49),
    ("C18:2 لینولئیک", "۳٫۵–۲۱٪", 3.5, 21, "۲۹–۳۷٪", 29, 37),
    ("C16:0 پالمیتیک", "۷٫۵–۲۰٪", 7.5, 20, "۱۱٫۵–۱۵٪", 11.5, 15),
    ("C18:0 استئاریک", "۰٫۵–۵٪", 0.5, 5, "۴٫۳–۷٫۲٪", 4.3, 7.2),
    ("C18:3 لینولنیک", "≤ ۱٪", 0, 1, "≤ ۰٫۵٪", 0, 0.5),
]
for i, (nom, a, a0, a1, c, c0, c1) in enumerate(rows):
    y = 110 + i * 72
    b.append(label(150, y + 18, nom, 12, GRAPHITE, anchor="end", weight="700"))
    for x0, lo, hi, txt in [(240, a0, a1, a), (520, c0, c1, c)]:
        scale = 3.1
        b.append(f'<rect x="{x0}" y="{y}" width="{260}" height="24" rx="4" fill="{LIGHT}"/>')
        b.append(f'<rect x="{x0 + lo*scale}" y="{y}" width="{max(3,(hi-lo)*scale)}" height="24" rx="3" fill="{OLIVE if x0==240 else GOLD}"/>')
        b.append(label(x0 + 130, y + 40, txt, 10.5, GRAPHITE))
b.append(label(470, 478, "جوجوبا: استر مومی C40/C42 با اسید و الکل چرب C20:1/C22:1؛ پروفایل تریگلیسریدی قابل اعمال نیست.", 10.5, BROWN))
save("moghayeseh-porofil-esid-charb.svg", "پروفایل اسید چرب: بازههای مرجع", "\n".join(b),
     "منابع: CXS 33-1981 [R049]؛ مرور ترکیب آرگان [R019]؛ شیمی جوجوبا [R024].",
     "بازهها از استاندارد/مرور علمی گرفته شده و نتیجهٔ آزمایش جدیدی نیستند")

# ── ۲. پایداری اکسیداتیو (کیفی) ───────────────────────────────────
b = [label(470, 88, "رتبهبندی کیفی برآمده از ساختار مولکولی — نمودار بدون دادهٔ آزمایشگاهی", 11, BROWN)]
bars = [
    ("جوجوبا", "استر مومی C40/C42؛ زنجیر بلند تکغیراشباع", 760, OLIVE),
    ("زیتون تصفیهشده", "تریگلیسرید اولئیکبالا؛ فنول کمتر", 540, MID),
    ("زیتون بکر", "اولئیکبالا؛ فنول و کلروفیل", 470, GOLD),
    ("آرگان", "لینولئیک ۲۹–۳۷٪؛ گاماتوکوفرول", 380, BROWN),
]
for i, (nom, desc, width, color) in enumerate(bars):
    y = 125 + i * 82
    b.append(label(190, y + 20, nom, 13, GRAPHITE, anchor="end", weight="700"))
    b.append(f'<rect x="210" y="{y}" width="{width}" height="26" rx="6" fill="{color}" opacity="0.88"/>')
    b.append(label(215, y + 48, desc, 10.5, GRAPHITE, anchor="start"))
b.append(f'<line x1="210" y1="450" x2="860" y2="450" stroke="{GRAPHITE}" stroke-width="1"/>')
b.append(label(210, 470, "پایداری کمتر", 10, GRAPHITE, anchor="start"))
b.append(label(860, 470, "پایداری بیشتر", 10, GRAPHITE, anchor="end"))
save("moghayeseh-paedari-oksidasion.svg", "مقایسهٔ کیفی پایداری اکسیداتیو", "\n".join(b),
     "منابع: [R024]، [R025]، [R026]، [R028]، [R049]، [R019]. مقیاس، رتبهای و کیفی است.",
     "طول میلهها نمایشگر رتبهٔ کیفی است، نه زمان القا یا عدد اندازهگیریشده")

# ── ۳. استر مومی جوجوبا ──────────────────────────────────────────
b = [box(75, 100, 360, 74, "اسید چرب زنجیرهبلند  C20:1 / C22:1", PALE, OLIVE, 13, OLIVE, True),
     box(505, 100, 360, 74, "الکل چرب زنجیرهبلند  C20:1 / C22:1", LIGHT, OLIVE, 13, OLIVE, True),
     arrow(435, 137, 495, 137),
     box(270, 225, 400, 78, "پیوند استری  R–COO–R′", CREAM, GOLD, 16, GOLD, True),
     arrow(255, 175, 400, 220), arrow(685, 175, 540, 220),
     box(145, 345, 650, 74, "استر مومی غالب C40 / C42\nدو پیوند دوگانهٔ جدا از هم؛ بدون متیلن بسآللیلی", WHITE, OLIVE, 13, GRAPHITE),
     arrow(470, 305, 470, 340),
     label(470, 460, "در تریگلیسرید، سه زنجیر روی گلیسرول استر میشوند؛ در جوجوبا گلیسرولی وجود ندارد.", 11, BROWN)]
save("wax-ester-joojoba.svg", "ساختار استر مومی جوجوبا", "\n".join(b),
     "منبع: مرور جامع شیمی جوجوبا [R024] و ارزیابی ایمنی CIR [R081].",
     "ترسیم شماتیک؛ نسبت طول زنجیرها مقیاس واقعی نیست")

# ── ۴. استخراج / تصفیه ────────────────────────────────────────────
b = []
steps = [
    ("میوه / دانه", "کیفیت باغ، برداشت، خشککردن"),
    ("خردکردن و مالش", "دمای خروجی ثبت شود"),
    ("پرس مکانیکی", "روغن خام + بخش جزئی"),
    ("صاف کردن", "حذف ذرات و رطوبت"),
]
for i, (t, d) in enumerate(steps):
    x = 60 + i * 215
    b.append(box(x, 105, 185, 82, t + "\n" + d, WHITE, OLIVE, 11, GRAPHITE))
    if i < 3:
        b.append(arrow(x + 188, 146, x + 210, 146))
b.append(label(470, 220, "مسیر تصفیه (در صورت نیاز)", 13, BROWN, weight="700"))
ref = [("خنثیسازی", "حذف اسید آزاد"), ("رنگبری", "حذف رنگدانه"), ("بوگیری", "کاهش ترکیبات فرّار"), ("فیلتراسیون", "شفافیت")]
for i, (t, d) in enumerate(ref):
    x = 60 + i * 215
    b.append(box(x, 250, 185, 82, t + "\n" + d, LIGHT, GOLD, 11, GRAPHITE))
    if i < 3:
        b.append(arrow(x + 188, 291, x + 210, 291))
b.append(box(250, 370, 440, 70, "بستهبندی مادهٔ اولیه\nظرف تیره، کمترین هوا، کد بچ و COA", PALE, OLIVE, 12, OLIVE, True))
b.append(arrow(470, 335, 470, 365))
b.append(label(470, 472, "تصفیه عدد اسیدی و بو را بهبود میدهد، ولی فنولها و توکوفرولها را کاهش میدهد.", 10.5, BROWN))
save("diagram-estekhraj-tasfieh.svg", "دیاگرام استخراج و تصفیه روغنهای گیاهی", "\n".join(b),
     "منابع: [R009]، [R020]، [R050]، [R096]، [R097].", "دیاگرام فرایندی آموزشی؛ شرایط دما در متن فصل ۷ آمده است")

# ── ۵. فلوچارت QC ────────────────────────────────────────────────
b = []
nodes = [
    (340, 80, 260, 52, "دریافت محموله و بررسی اسناد"),
    (340, 160, 260, 52, "نمونهبرداری سهنقطهای"),
    (340, 240, 260, 52, "آزمون تازگی: AV / PV / AnV"),
    (340, 320, 260, 52, "لایهٔ هویت: GC / HPLC"),
    (340, 400, 260, 52, "تصمیم: پذیرش، مشروط یا رد"),
]
for x, y, w, h, t in nodes:
    b.append(box(x, y, w, h, t, WHITE, OLIVE, 11.5, GRAPHITE))
for y in (132, 212, 292, 372):
    b.append(arrow(470, y, 470, y + 25))
b.append(box(65, 232, 220, 66, "انحراف از حد\nتکرار آزمون و نمونهبرداری", LIGHT, GOLD, 10.5, GRAPHITE))
b.append(arrow(340, 266, 290, 266, GOLD))
b.append(box(655, 232, 220, 66, "نیاز به تأیید مستقل\nNMR / DNA / آزمون تکمیلی", LIGHT, GOLD, 10.5, GRAPHITE))
b.append(arrow(600, 266, 650, 266, GOLD))
b.append(label(470, 475, "ترتیب درست: سند ← نمونه ← عدد ← هویت ← تصمیم.", 11, BROWN))
save("flowchart-kontorol-keifiat.svg", "فلوچارت کنترل کیفیت و آزادسازی مادهٔ اولیه", "\n".join(b),
     "منابع: [R016]، [R021]، [R022]، [R023]، [R052]–[R061]، [R062].", "چارچوب تصمیمگیری آموزشی؛ حدود عددی در مشخصات پذیرش تعیین میشود")

# ── ۶. نمودار انتخاب روغن ─────────────────────────────────────────
b = [box(350, 80, 240, 54, "هدف محصول چیست؟", PALE, OLIVE, 13, OLIVE, True)]
branches = [
    (65, "پوشانندگی و ماندگاری", "زیتون\n(تریگلیسرید اولئیکبالا)", OLIVE),
    (355, "حس مخملی و ارزش حسی", "آرگان\n(اولئیک + لینولئیک)", GOLD),
    (645, "پخش سریع و پایداری", "جوجوبا\n(استر مومی)", BROWN),
]
for x, q, a, c in branches:
    b.append(box(x, 175, 230, 62, q, WHITE, c, 11, GRAPHITE))
    b.append(arrow(470, 137, x + 115, 170, c))
    b.append(box(x, 275, 230, 74, a, LIGHT, c, 11.5, c, True))
    b.append(arrow(x + 115, 240, x + 115, 270, c))
b.append(box(190, 390, 560, 58, "قید نهایی: نوع سامانه (بیآب / O/W / W/O)، بستهبندی، پایداری و ادعا", CREAM, OLIVE, 11.5, OLIVE, True))
for x in (180, 470, 760):
    b.append(arrow(x, 352, 470, 385))
save("chart-entekhab-roghan.svg", "نمودار انتخاب روغن بر اساس هدف محصول", "\n".join(b),
     "منابع: [R019]، [R024]، [R047]، [R049]. نمودار کیفی و آموزشی است.",
     "هیچ رتبهبندی مطلقی میان سه روغن ارائه نمیشود")

# ── ۷. طراحی فاز روغنی ────────────────────────────────────────────
b = [box(60, 90, 220, 66, "۱. اهداف حسی و عملکردی\nپخش، پوشش، براقیت", WHITE, OLIVE, 10.5, GRAPHITE),
     box(350, 90, 240, 66, "۲. ترکیب فاز روغنی\nزیتون / آرگان / جوجوبا / استر", WHITE, OLIVE, 10.5, GRAPHITE),
     box(660, 90, 220, 66, "۳. محاسبهٔ rHLB\nمیانگین وزنی اجزا", WHITE, OLIVE, 10.5, GRAPHITE),
     arrow(283, 123, 345, 123), arrow(593, 123, 655, 123),
     box(660, 210, 220, 66, "۴. انتخاب امولسیفایر\nO/W یا W/O", LIGHT, GOLD, 10.5, GRAPHITE),
     box(350, 210, 240, 66, "۵. ساختاردهنده و غلیظکننده\nشبکهٔ لاملار", LIGHT, GOLD, 10.5, GRAPHITE),
     box(60, 210, 220, 66, "۶. نمونهٔ آزمایشگاهی\nتاریخچهٔ دما و برش", LIGHT, GOLD, 10.5, GRAPHITE),
     arrow(770, 160, 770, 205), arrow(655, 243, 595, 243), arrow(345, 243, 285, 243),
     box(170, 320, 600, 70, "۷. پایش ویسکوزیته، pH، اندازهٔ قطره و پایداری → بازگشت به گام ۲", PALE, OLIVE, 12, OLIVE, True),
     arrow(170, 280, 470, 315)]
save("diagram-tarrahi-faz-roghani.svg", "دیاگرام حلقهای طراحی فاز روغنی", "\n".join(b),
     "منابع: [R003]، [R043]، [R044]، [R045]، [R101]، [R102].", "HLB نقطهٔ شروع است، نه تضمین پایداری")

# ── ۸. فرایند تولید ───────────────────────────────────────────────
b = []
stages = [
    ("توزین و شناسایی", 70), ("فاز روغنی ۷۲–۷۵°", 195),
    ("فاز آبی ۷۲–۷۵°", 320), ("امولسیون / هموژن", 445),
]
for t, y in stages:
    b.append(box(70, y, 230, 58, t, WHITE, OLIVE, 11, GRAPHITE))
for y in (128, 253, 378):
    b.append(arrow(185, y, 185, y + 40))
b.append(box(355, 70, 230, 58, "سردکردن تدریجی", LIGHT, GOLD, 11, GRAPHITE))
b.append(box(355, 195, 230, 58, "مواد حساس زیر ۴۰°", LIGHT, GOLD, 11, GRAPHITE))
b.append(box(355, 320, 230, 58, "pH و ویسکوزیته", LIGHT, GOLD, 11, GRAPHITE))
b.append(box(355, 445, 230, 58, "نمونهبرداری و کنترل", LIGHT, GOLD, 11, GRAPHITE))
for y in (128, 253, 378):
    b.append(arrow(470, y, 470, y + 40))
b.extend([arrow(300, 445, 350, 474), arrow(300, 349, 350, 349), arrow(300, 224, 350, 224), arrow(300, 99, 350, 99)])
b.append(box(640, 210, 240, 100, "پرکردن، دربندی\nکد بچ و نمونهٔ نگهداشتهشده\nآزادسازی توسط کیفیت", PALE, OLIVE, 11, OLIVE, True))
b.append(arrow(590, 349, 635, 310))
b.append(label(470, 475, "هر گام، نقطهٔ کنترل و سند مکتوب خود را دارد [R062].", 10.5, BROWN))
save("diagram-farayand-tolid.svg", "نمودار فرایند تولید و نقاط کنترل", "\n".join(b),
     "منابع: [R003]، [R062]، [R064]، [R091]، [R092].", "دماها پیشنهاد آزمایشگاهیاند و باید در مقیاس صنعتی بازبینی شوند")

# ── ۹. ساختار پوست / پخش / ساقه / مثلث / زنجیره (اشکال تکمیلی) ────
b = [f'<rect x="70" y="100" width="800" height="62" rx="8" fill="{LIGHT}" stroke="{OLIVE}"/>',
     label(470, 138, "هوای محیط / تبخیر آب", 13, OLIVE, weight="700"),
     f'<rect x="70" y="180" width="800" height="62" rx="8" fill="{PALE}" stroke="{GOLD}"/>',
     label(470, 218, "فیلم روغنی نازک: کندکردن خروج آب و کاهش اصطکاک", 12, GRAPHITE),
     f'<rect x="70" y="260" width="800" height="100" fill="{CREAM}" stroke="{OLIVE}"/>']
for i in range(9):
    b.append(f'<rect x="{90+i*86}" y="282" width="62" height="30" rx="4" fill="{WHITE}" stroke="{OLIVE}" stroke-width="1.1"/>')
b.append(label(470, 340, "کورنئوسیتها و لیپیدهای لاملار لایهٔ شاخی", 11, GRAPHITE))
b.append(f'<rect x="70" y="378" width="800" height="60" rx="8" fill="{LIGHT}" stroke="{OLIVE}"/>')
b.append(label(470, 416, "مرطوبکنندهها (گلیسیرین، اوره، PCA) آب را در لایهٔ شاخی نگه میدارند", 11.5, GRAPHITE))
b.append(label(470, 475, "روغن = نرمکننده / پوشاننده  ≠  مرطوبکننده", 12, BROWN, weight="700"))
save("diagram-oclusion.svg", "لایهٔ شاخی، فیلم روغنی و تمایز سه نقش", "\n".join(b),
     "منابع: [R011]، [R033]، [R036]، [R037].", "ترسیم شماتیک؛ ضخامت لایهها مقیاس واقعی نیست")

b = [f'<line x1="80" y1="410" x2="870" y2="410" stroke="{GRAPHITE}" stroke-width="1.4"/>',
     f'<line x1="80" y1="410" x2="80" y2="110" stroke="{GRAPHITE}" stroke-width="1.4"/>',
     label(475, 445, "ویسکوزیته / کشش سطحی / قطبیت", 11, GRAPHITE),
     label(55, 260, "حس", 11, GRAPHITE, anchor="middle")]
for i, (x, y, t, c) in enumerate([
    (150, 340, "زیتون: ماندگار", OLIVE), (340, 275, "آرگان: مخملی", GOLD),
    (560, 205, "جوجوبا: سبک و سریع", BROWN), (760, 155, "استر سبک: خشک", MID)]):
    b.append(f'<circle cx="{x}" cy="{y}" r="15" fill="{c}"/>')
    b.append(label(x, y - 25, t, 10.5, GRAPHITE))
b.append(label(470, 480, "رابطهٔ کیفی؛ هیچ محور عددی یا دادهٔ اندازهگیریشدهای ارائه نشده است.", 10.5, BROWN))
save("diagram-pakhsh-hes.svg", "رابطهٔ کیفی ویژگیهای فیزیکی و حس مصرف", "\n".join(b),
     "منابع: [R045]، [R046]، [R047]، [R048].", "نمودار مفهومی؛ جایگاه نقاط تقریبی و آموزشی است")

b = [f'<rect x="200" y="110" width="540" height="120" rx="20" fill="{LIGHT}" stroke="{OLIVE}" stroke-width="1.6"/>',
     f'<rect x="215" y="125" width="510" height="90" rx="14" fill="{CREAM}" stroke="{GOLD}"/>',
     label(470, 175, "کورتکس / فیبر مو", 13, OLIVE, weight="700")]
for i in range(6):
    b.append(f'<path d="M200,{130+i*18} l-30,-8 l30,-8" fill="{PALE}" stroke="{OLIVE}" stroke-width="1"/>')
b.append(f'<rect x="160" y="270" width="620" height="18" rx="5" fill="{GOLD}" opacity="0.75"/>')
b.append(label(470, 315, "فیلم روغنی نازک: کاهش اصطکاک و یکنواختکردن بازتاب نور", 11.5, GRAPHITE))
b.append(label(470, 370, "روغنهای تکغیراشباع آزمایشگاهی: نفوذ بهتر؛ روغنهای چندغیراشباع: عمدتاً کوتیکول", 10.5, BROWN))
b.append(label(470, 420, "شواهد TOF-SIMS و چسبندگی مویین؛ نه اثبات ترمیم ساختاری محصول تجاری", 10.5, BROWN))
save("diagram-sagheh-mo.svg", "ساقهٔ مو و جایگاه فیلم روغنی", "\n".join(b),
     "منابع: [R040]، [R041]، [R103]، [R104].", "ترسیم شماتیک؛ مقیاس لایهها واقعی نیست")

b = [f'<path d="M470,100 L160,400 L780,400 Z" fill="{CREAM}" stroke="{OLIVE}" stroke-width="1.6"/>',
     label(470, 90, "پایداری و پخش (جوجوبا)", 12, BROWN, weight="700"),
     label(145, 420, "پوشانندگی (زیتون)", 12, OLIVE, anchor="end", weight="700"),
     label(795, 420, "حس مخملی (آرگان)", 12, GOLD, anchor="start", weight="700"),
     f'<circle cx="470" cy="300" r="34" fill="{LIGHT}" stroke="{OLIVE}"/>',
     label(470, 305, "تعادل", 12, OLIVE, weight="700"),
     label(470, 462, "نسبتهای درون مثلث، الگوهای آموزشی فصل ۱۳اند و نتیجهٔ بهینهسازی آزمایشگاهی نیستند.", 10.5, BROWN)]
save("diagram-tarkib-se-roghan.svg", "مثلث تصمیم ترکیب سه روغن", "\n".join(b),
     "منابع: [R019]، [R024]، [R047]، [R049].", "نمودار کیفی طراحی؛ هیچ درصد تجربی اندازهگیری نشده است")

b = []
chain = [("مزرعه / باغ", 60), ("استخراج", 225), ("COA و هویت", 390), ("تولید", 555), ("ادعا و برچسب", 720)]
for t, x in chain:
    b.append(box(x, 150, 145, 80, t, WHITE, OLIVE, 11, GRAPHITE))
for x in (205, 370, 535, 700):
    b.append(arrow(x, 190, x + 20, 190))
b.append(box(120, 300, 700, 82, "هر مرحله، سند خود را تولید میکند: کد بچ، کارت استخراج، برگهٔ آنالیز، کارت تولید، پروندهٔ ادعا", PALE, GOLD, 11.5, OLIVE, True))
b.append(label(470, 430, "بدون سند هویت، متن «منشأ تأییدشده» قابل دفاع نیست.", 11, BROWN))
save("diagram-zanjireh-tamin.svg", "زنجیرهٔ تأمین و جایگاه مستندات", "\n".join(b),
     "منابع: [R062]، [R068]، [R072]، [R090]، [R091].", "چارچوب مستندسازی آموزشی")

# ── ۱۰. جداول تصویری مقایسهای و عیبیابی ────────────────────────────
b = [f'<rect x="55" y="85" width="830" height="350" rx="8" fill="{WHITE}" stroke="{OLIVE}"/>']
cols = [55, 255, 455, 655, 885]
heads = ["ویژگی", "زیتون", "آرگان", "جوجوبا"]
for i in range(4):
    b.append(f'<rect x="{cols[i]}" y="85" width="{cols[i+1]-cols[i]}" height="42" fill="{OLIVE}"/>')
    b.append(label((cols[i]+cols[i+1])/2, 112, heads[i], 12, WHITE, weight="700"))
data = [
    ("کلاس لیپیدی", "تریگلیسرید", "تریگلیسرید", "استر مومی"),
    ("زنجیر غالب", "C18:1", "C18:1 / C18:2", "C20:1 / C22:1"),
    ("توکوفرول غالب", "آلفا", "گاما", "اندک"),
    ("پایداری", "متوسط تا خوب", "متوسط", "بسیار بالا"),
    ("حس", "ماندگار", "مخملی", "سبک و خشک"),
    ("نشانگر اصالت", "فنول / استرول", "کمپسترول پایین", "استرهای C40/C42"),
    ("عدد صابونی", "نزدیک ۱۸۴–۱۹۶", "نزدیک ۱۸۵–۱۹۵", "پایینتر"),
]
for r, row in enumerate(data):
    y = 127 + r * 44
    fill = CREAM if r % 2 == 0 else LIGHT
    b.append(f'<rect x="55" y="{y}" width="830" height="44" fill="{fill}" opacity="0.65"/>')
    for i, cell in enumerate(row):
        b.append(label((cols[i]+cols[i+1])/2, y + 28, cell, 10.5, GRAPHITE))
for x in cols[1:-1]:
    b.append(f'<line x1="{x}" y1="85" x2="{x}" y2="435" stroke="{OLIVE}" stroke-width="0.8"/>')
b.append(label(470, 470, "جدول کیفی و بازههای مرجع؛ جایگزین برگهٔ آنالیز بچ نیست.", 10.5, BROWN))
save("jadval-moghayese-se-roghan.svg", "جدول مقایسهای سه روغن", "\n".join(b),
     "منابع: [R019]، [R024]، [R038]، [R049]، [R050]، [R055].", "اعداد تقریبی یا کیفی؛ مقادیر دقیق باید از COA همان بچ گرفته شود")

b = [f'<rect x="55" y="85" width="830" height="350" rx="8" fill="{WHITE}" stroke="{OLIVE}"/>']
heads2 = ["عیب", "علت محتمل", "نخستین آزمون"]
for i in range(3):
    x = [55, 305, 625][i]
    w = [250, 320, 260][i]
    b.append(f'<rect x="{x}" y="85" width="{w}" height="42" fill="{OLIVE}"/>')
    b.append(label(x + w/2, 112, heads2[i], 12, WHITE, weight="700"))
defects = [
    ("جدایش فاز", "rHLB، دما، ساختاردهنده", "میکروسکوپ قطرات و ویسکوزیته"),
    ("بوی کهنگی", "اکسیداسیون فاز روغنی", "PV و AnV، ارزیابی بوی کور"),
    ("کاهش ویسکوزیته", "شکست شبکه یا pH", "منحنی جریان و pH"),
    ("دانهدانهدشدن", "تبلور موم در سردکردن", "بازبینی شیب دما"),
    ("تغییر رنگ", "فنولها، یون فلزی، نور", "ΔE و مقایسهٔ ظرف تیره/شفاف"),
    ("کف پایدار", "هوادهی هنگام هموژنایز", "پرهزنی و استراحت"),
    ("نشت درپوش", "ناسازگاری واشر", "آزمون تماس بسته"),
]
for r, row in enumerate(defects):
    y = 127 + r * 44
    b.append(f'<rect x="55" y="{y}" width="830" height="44" fill="{CREAM if r%2==0 else LIGHT}" opacity="0.7"/>')
    for i, (x, w) in enumerate([(55, 250), (305, 320), (625, 260)]):
        b.append(label(x + w/2, y + 28, row[i], 10, GRAPHITE))
b.append(label(470, 470, "چارچوب عیبیابی آموزشی؛ جزئیات در فصلهای ۱۶ و ۱۸ و پیوست ۶.", 10.5, BROWN))
save("jadval-eibyabi-tolid.svg", "جدول عیبیابی تولید و پایداری", "\n".join(b),
     "منابع: [R003]، [R053]، [R056]، [R062]، [R064].", "هیچ نتیجهٔ آزمایشگاهی واقعی در جدول درج نشده است")

print(f"{len(list(OUT.glob('*.svg')))} SVG در {OUT.relative_to(ROOT)}")
