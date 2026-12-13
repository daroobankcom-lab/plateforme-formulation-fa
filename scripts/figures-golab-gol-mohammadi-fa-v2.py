#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تولید SVGهای اختصاصی کتاب گلاب (نسخهٔ دوم — اشکال جدید).

همهٔ اشکال با سبک مشترک: بوم ۹۰۰×۵۲۰، پس‌زمینهٔ کرم، متن راست‌چین با
Vazirmatn. خروجی: content/livres/golab-gol-mohammadi-fa/images/svg/
"""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "content/livres/golab-gol-mohammadi-fa/images/svg")
W, H = 900, 520
FONT = ("Vazirmatn, Tahoma, 'Noto Naskh Arabic', 'DejaVu Sans', sans-serif")

BG = "#faf7f2"
INK = "#22302b"
SUB = "#5b6b64"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def wrap(text: str, max_chars: int):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + len(w) + 1 > max_chars:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines


class SVG:
    def __init__(self, title, subtitle, name):
        self.el = []
        self.name = name
        self.el.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}">')
        self.el.append(f"<title>{esc(name)}</title>")
        self.el.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{BG}"/>')
        self.el.append(f'<text direction="rtl" x="{W/2}" y="38" font-size="22" text-anchor="middle" fill="{INK}">{esc(title)}</text>')
        self.el.append(f'<text direction="rtl" x="{W/2}" y="62" font-size="12.5" text-anchor="middle" fill="{SUB}">{esc(subtitle)}</text>')

    def rect(self, x, y, w, h, fill="#ffffff", stroke="#e2dcd2", rx=8, sw=1):
        self.el.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def text(self, x, y, s, size=11, fill=INK, anchor="middle", bold=False):
        w = ' font-weight="bold"' if bold else ""
        self.el.append(f'<text direction="rtl" x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{w}>{esc(s)}</text>')

    def line(self, x1, y1, x2, y2, stroke="#b9c2bc", sw=1.4, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.el.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def arrow(self, x1, y1, x2, y2, stroke="#8a978f"):
        self.line(x1, y1, x2, y2, stroke=stroke)
        import math
        ang = math.atan2(y2 - y1, x2 - x1)
        a = 7
        p1 = (x2 - a * math.cos(ang - 0.45), y2 - a * math.sin(ang - 0.45))
        p2 = (x2 - a * math.cos(ang + 0.45), y2 - a * math.sin(ang + 0.45))
        self.el.append(f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{stroke}"/>')

    def save(self):
        self.el.append("</svg>")
        os.makedirs(OUT, exist_ok=True)
        path = os.path.join(OUT, self.name)
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(self.el))
        print("wrote", path)


def flow_rows(svg: SVG, x, y, w, header, rows, col_fracs=None, row_h=44,
              head_fill="#eef1f5", head_stroke="#a9bcd0", alt=True,
              head_color="#3d5a7a", font=10.4):
    ncol = len(header)
    if col_fracs is None:
        col_fracs = [1 / ncol] * ncol
    # header
    svg.rect(x, y, w, 32, fill=head_fill, stroke=head_stroke)
    cx = x + w
    for k in range(ncol):
        cw = w * col_fracs[k]
        svg.text(cx - cw / 2, y + 21, header[k], size=11.2, fill=head_color)
        cx -= cw
    yy = y + 36
    for i, row in enumerate(rows):
        fill = "#ffffff" if (i % 2 == 0 or not alt) else "#f6f2ea"
        svg.rect(x, yy, w, row_h, fill=fill, stroke="#e2dcd2", rx=6)
        cx = x + w
        for k, cell in enumerate(row):
            cw = w * col_fracs[k]
            lines = wrap(cell, max(8, int(cw / (font * 0.55))))
            ly = yy + row_h / 2 - (len(lines) - 1) * 5.5
            for ln in lines:
                svg.text(cx - cw / 2, ly + 4, ln, size=font)
                ly += 11
            cx -= cw
        yy += row_h + 4
    return yy


def grid_boxes(svg: SVG, x, y, w, h, items, title_fill, title_stroke, title_color):
    """items: list of (title, [lines]) — laid out right-to-left in one row."""
    n = len(items)
    gap = 14
    bw = (w - gap * (n - 1)) / n
    for i, (t, lines) in enumerate(items):
        bx = x + w - (i + 1) * bw - i * gap
        svg.rect(bx, y, bw, h, fill=title_fill, stroke=title_stroke, rx=12)
        svg.text(bx + bw / 2, y + 28, t, size=11, fill=title_color, bold=True)
        ly = y + 52
        for ln in lines:
            svg.rect(bx + 12, ly, bw - 24, 26, fill="#ffffff", stroke=title_stroke, rx=6)
            for j, part in enumerate(wrap(ln, max(8, int((bw - 30) / 5.2)))[:2]):
                svg.text(bx + bw / 2, ly + 17 + j * 0, part, size=9.2)
                ly2 = 0
            ly += 34


# ══════════════ اشکال ══════════════

def derakht_taghlab():
    s = SVG("درخت تصمیم تشخیص تقلب در گلاب و اسانس",
            "از نشانهٔ مشکوک تا تصمیم نهایی؛ هر گام با روش تحلیلی معین", "derakht-taghlab.svg")
    # ریشه
    s.rect(330, 84, 240, 44, fill="#f7efec", stroke="#dfbdb4")
    s.text(450, 111, "نشانهٔ مشکوک (بو، قیمت، COA، پروفایل)", size=11)
    s.arrow(450, 128, 450, 158)
    s.rect(320, 158, 260, 40, fill="#eef4ef", stroke="#9dc4ab")
    s.text(450, 183, "غربالگری سریع: FT-IR یا DBDI-MS", size=11)
    s.arrow(450, 198, 450, 228)
    # سه شاخه
    branches = [
        (705, "طبیعی به‌نظر می‌رسد", "GC-MS کمّی + کایرال\n(تأیید نهایی)", "#eef4ef", "#9dc4ab"),
        (450, "انحراف جزئی", "تکرار نمونه‌برداری (ISO 212)\nو تحلیل با روش دوم", "#f4f0e8", "#d8c39a"),
        (195, "تقلب آشکار", "قرنطینه بچ + اطلاع به\nمسئول فنی + بررسی تأمین‌کننده", "#f7efec", "#dfbdb4"),
    ]
    for bx, label, action, fill, stroke in branches:
        s.arrow(450, 228, bx, 262)
        s.rect(bx - 115, 262, 230, 38, fill=fill, stroke=stroke)
        s.text(bx, 286, label, size=11)
        s.rect(bx - 115, 316, 230, 62, fill="#ffffff", stroke=stroke)
        yy = 338
        for ln in action.split("\n"):
            s.text(bx, yy, ln, size=9.6)
            yy += 13
    s.line(120, 412, 780, 412, dash="4,4")
    s.text(450, 438, "قاعدهٔ طلایی: «عدم تشخیص با یک روش» ≠ «طبیعی بودن»؛ تقلب حرفه‌ای ممکن است GC ساده را فریب دهد",
           size=11, fill="#a1563f")
    s.text(450, 464, "پایه: روش‌های ترکیبی و طبقه‌بندی سه‌لایهٔ تقلب [[do2015]]", size=10, fill=SUB)
    s.save()


def entekhab_negahdarende():
    s = SVG("مسیر انتخاب نگهدارنده برای محصولات گلاب‌پایه",
            "از فرمول و بسته‌بندی تا آزمون چالش ISO 11930", "entekhab-negahdarende.svg")
    flow = [
        (["محصول آبی گلاب‌پایه", "pH و بسته‌بندی مشخص"], "سیستم‌های بدون پارابن", "فنوکسی‌اتانول + اتیل‌هگزیل‌گلیسرین"),
        (["نیاز به طیف وسیع‌تر", "یا pH خارج ۴٫۵ تا ۷"], "سازگاری با اجزا", "بنزوات/سوربات (در pH پایین)"),
        (["بسته‌بندی پمپی/ایرلس", "تماس کمتر با هوا"], "سطح مصرف کمتر", "بازبینی سطح نگهدارنده"),
        (["همهٔ موارد", ""], "آزمون چالش ISO 11930", "معیار A = پذیرش نهایی"),
    ]
    y = 88
    for left, mid, right in flow:
        s.rect(560, y, 300, 52, fill="#eef4ef", stroke="#9dc4ab")
        yy = y + 22
        for ln in left:
            if ln:
                s.text(710, yy, ln, size=10.2)
                yy += 15
        s.arrow(560, y + 26, 420, y + 26)
        s.rect(140, y, 280, 52, fill="#f4f0e8", stroke="#d8c39a")
        s.text(280, y + 22, mid, size=10.4)
        s.text(280, y + 40, right, size=9.8)
        y += 74
    s.text(450, 420, "نگهدارندهٔ مجاز؟ — چنین عبارتی در فرمول جایی ندارد؛ نام و سطح دقیق نوشته می‌شود",
           size=11, fill="#a1563f")
    s.text(450, 446, "شکست آزمون چالش = بازگشت به مسیر انتخاب؛ نه افزایش خودسرانهٔ سطح", size=10, fill=SUB)
    s.save()


def matrix_sazegari():
    s = SVG("ماتریس سازگاری گلاب با اجزای فرمولاسیون",
            "راهنمای سریع: آب، الکل، حل‌ساز، امولسیفایر، حامل روغنی", "matrix-sazegari.svg")
    header = ["جزء", "سازگاری با گلاب", "نکتهٔ فنی"]
    rows = [
        ["آب / گلاب", "کامل", "فاز آبی یکنواخت"],
        ["اتانول تا ۲۰٪", "کامل", "پایداری رنگ و بو"],
        ["حل‌ساز (PS20/PEG-40)", "با نسبت معین", "شفافیت نیازمند حداقل نسبت"],
        ["امولسیفایر O/W", "کامل", "گلاب در فاز پراکنده"],
        ["روغن‌های سبک", "در امولسیون", "جداگانه نامحلول"],
        ["نگهدارنده‌های رایج", "کامل", "pH را چک کنید"],
        ["پلیمرهای کاتیونی", "احتیاط", "رسوب احتمالی"],
    ]
    flow_rows(s, 60, 88, 780, header, rows, col_fracs=[0.28, 0.28, 0.44], row_h=46)
    s.text(450, 480, "کدورت، رسوب یا تغییر رنگ = سیگنال سازگاری؛ پیش از تولید در مقیاس آزمایش شود", size=10.5, fill="#a1563f")
    s.save()


def fazaye_khali():
    s = SVG("فضای خالی، اکسیژن و سرنوشت رایحه",
            "چرا بسته‌بندی، بخشی از فرمول است", "fazaye-khali.svg")
    # سه ظرف
    vessels = [
        (700, "فضای خالی زیاد", "اکسیژن بیشتر\nاکسیداسیون سریع‌تر", "#f7efec", "#dfbdb4"),
        (450, "فضای خالی کم", "وضعیت استاندارد\nکنترل وزن پرکردن", "#f4f0e8", "#d8c39a"),
        (200, "نیتروژن/ایرلس", "کمترین اکسیژن\nبهترین پایداری بو", "#eef4ef", "#9dc4ab"),
    ]
    for cx, t, note, fill, stroke in vessels:
        s.rect(cx - 105, 100, 210, 150, fill="#ffffff", stroke=stroke, rx=14)
        s.rect(cx - 105, 100, 210, 42, fill=fill, stroke=stroke, rx=14)
        s.text(cx, 127, t, size=11.4, fill=INK, bold=True)
        # مایع
        s.rect(cx - 92, 195, 184, 44, fill="#e7f0ec", stroke=stroke)
        s.text(cx, 222, "گلاب / فرمول", size=9.6, fill="#2f6b45")
        yy = 165
        for ln in note.split("\n"):
            s.text(cx, yy, ln, size=9.8)
            yy += 14
        s.text(cx, 278, ["زیاد", "کم", "حداقل"][vessels.index((cx, t, note, fill, stroke))] + " اکسیژن",
               size=10, fill=SUB)
    s.arrow(300, 320, 600, 320, stroke="#8a978f")
    s.text(450, 312, "جهت بهبود پایداری بو", size=10, fill=SUB)
    s.rect(150, 350, 600, 96, fill="#ffffff", stroke="#e2dcd2")
    s.text(450, 378, "اقدام‌های عملی: (۱) حداقل فضای خالی؛ (۲) نیتروژن‌دهی برای محصولات ارزشمند؛", size=10.6)
    s.text(450, 400, "(۳) ظرف کوچک‌تر با مصرف‌کنندهٔ کم‌مصرف؛ (۴) پایش عدد پراکسید و پروفایل بو در پایداری", size=10.6)
    s.text(450, 422, "منطق: اکسیداسیون ترپن‌ها → اکسیدها و پراکسیدها → تغییر بو و افزایش حساسیت‌زایی", size=10, fill=SUB)
    s.save()


def flouchart_tolid():
    s = SVG("فلوچارت تولید صنعتی گلاب و فرمول گلی",
            "از تحویل گل تا آزادسازی بچ؛ نقاط کنترلی با نشان ستاره", "flouchart-tolid.svg")
    steps_right = ["تحویل و نمونه‌برداری گل ★", "قرنطینهٔ گلاب/اسانس ★", "تقطیر (کنترل نسبت و زمان) ★",
                   "استقرار فرمول (A/B/C) ★", "کنترل حین تولید: pH/ظاهر ★"]
    steps_left = ["آزادسازی بچ (COA + بچ رکورد) ★", "پرکردن و بسته‌بندی ★", "انبارش < ۲۵°C",
                  "توزیع با ردیابی", "بازخورد بازار و شکایت"]
    y = 92
    for i in range(5):
        s.rect(520, y, 330, 46, fill="#eef4ef" if i % 2 == 0 else "#ffffff", stroke="#9dc4ab")
        s.text(685, y + 28, steps_right[i], size=10.8)
        s.rect(50, y, 330, 46, fill="#f4f0e8" if i % 2 == 0 else "#ffffff", stroke="#d8c39a")
        s.text(215, y + 28, steps_left[i], size=10.8)
        if i < 4:
            s.arrow(685, y + 46, 685, y + 62)
            s.arrow(215, y + 62, 215, y + 46)
        y += 68
    s.arrow(520, 115, 430, 115)
    s.arrow(430, 331, 520, 331)
    s.text(450, 110, "نقطهٔ تحویل بین تولید", size=9.4, fill=SUB)
    s.text(450, 480, "★ = نقطهٔ کنترلی بحرانی (CCP) یا کنترلی؛ ثبت در بچ رکورد الزامی است", size=10.5, fill="#a1563f")
    s.save()


def se_sath_shavahed():
    s = SVG("سه سطح شواهد و مرز ادعاها",
            "کدام داده، کدام جمله را مجاز می‌کند", "se-sath-shavahed.svg")
    levels = [
        (60, 300, "سطح ۱: دادهٔ آزمایشگاهی", "GC، HPLC، میکروب، پایداری",
         "ادعای مجاز: «مشخصات استاندارد»، «پایدار در شرایط آزمون»", "#eef4ef", "#9dc4ab"),
        (320, 300, "سطح ۲: مطالعهٔ انسانی محدود", "patch test، ارزیابی حسی",
         "ادعای مجاز: «با پوست سازگار (شرایط آزمون)»، «حس خوشایند»", "#f4f0e8", "#d8c39a"),
        (580, 300, "سطح ۳: مطالعهٔ بالینی کنترل‌شده", "RCT با پروتکل ثبت‌شده",
         "ادعای مجاز: اثر فیزیولوژیک مشخص (بدون ادعای درمان بیماری)", "#eef1f5", "#a9bcd0"),
    ]
    for x, w, t, d, a, fill, stroke in levels:
        s.rect(x, 100, w - 20, 60, fill=fill, stroke=stroke, rx=12)
        s.text(x + (w - 20) / 2, 126, t, size=11.4, bold=True)
        s.text(x + (w - 20) / 2, 148, d, size=9.8, fill=SUB)
        s.rect(x, 180, w - 20, 110, fill="#ffffff", stroke=stroke)
        yy = 210
        for ln in wrap(a, 32):
            s.text(x + (w - 20) / 2, yy, ln, size=10)
            yy += 18
    s.rect(60, 330, 780, 120, fill="#f7efec", stroke="#dfbdb4")
    s.text(450, 362, "ادعاهای ممنوع بدون شواهد سطح ۳: «درمانی»، «ضدالتهاب»، «ضدپیری اثبات‌شده»، «تأثیر قطعی»",
           size=11, fill="#a1563f")
    s.text(450, 392, "دادهٔ in-vitro (مثلاً آنتیاکسیدانی) حتی اگر درست باشد، ادعای بالینی نمی‌سازد", size=10.4)
    s.text(450, 420, "مرجع: مقررات ادعاهای آرایشی [[eu655]] و اصل جداسازی درون‌ریختهٔ این کتاب", size=10, fill=SUB)
    s.save()


def haft_sanje():
    s = SVG("هفت‌سنجهٔ کنترل کیفیت گلاب",
            "شاخص‌های روزانه، دوره‌ای و ویژه با نقطهٔ تصمیم", "haft-sanje.svg")
    header = ["سنجه", "روش", "بسامد", "نقطهٔ تصمیم"]
    rows = [
        ["pH", "pH‌متر", "هر بچ", "خارج ۴٫۵–۶٫۰ = بررسی"],
        ["شفافیت و رنگ", "مشاهده", "هر بچ", "کدورت = قرنطینه"],
        ["بو", "پانل/بلاتر", "هر بچ", "انحراف = بررسی GC"],
        ["بار میکروبی", "ISO 21149/16212", "هر بچ", "خارج محدوده = رد"],
        ["پروفایل فرار", "GC-MS", "فصلی", "نسبت C/G غیرعادی"],
        ["فنول کل (نشانگر)", "Folin", "ماهانه", "افت شدید = تقلب/کهنه"],
        ["نگهدارنده (فرمول)", "HPLC", "هر بچ", "زیر هدف = اصلاح"],
    ]
    flow_rows(s, 60, 88, 780, header, rows, col_fracs=[0.22, 0.22, 0.16, 0.40], row_h=46)
    s.text(450, 480, "هیچ‌کدام به‌تنهایی «گواهی طبیعی بودن» نیست؛ مجموعهٔ داده‌ها تصمیم می‌سازد", size=10.5, fill="#a1563f")
    s.save()


def golab_shishe_tire_phmetr():
    s = SVG("کنترل روزانهٔ گلاب در آزمایشگاه",
            "شیشه، pH‌متر، دما و ثبت؛ حداقل ابزار کنترل کیفیت", "golab-shishe-tire-phmetr.svg")
    # نمودار دایره‌ای ساده از مراحل
    steps = [
        (170, "نمونه‌برداری", "طبق ISO 212\nحداقل حجم استاندارد"),
        (390, "اندازه‌گیری", "pH، دما، ظاهر\nبو در دمای اتاق"),
        (610, "ثبت و مقایسه", "مقایسه با مرجع\nو تصمیم (آزاد/قرنطینه)"),
    ]
    for i, (cx, t, d) in enumerate(steps):
        s.rect(cx - 110, 110, 220, 120, fill="#ffffff", stroke="#9dc4ab", rx=14)
        s.text(cx, 142, "گام " + ["یک", "دو", "سه"][i] + " — " + t, size=11.4, bold=True)
        yy = 172
        for ln in d.split("\n"):
            s.text(cx, yy, ln, size=10)
            yy += 17
        if i < 2:
            s.arrow(cx + 112, 170, steps[i + 1][0] - 112, 170)
    s.rect(150, 270, 600, 120, fill="#f4f0e8", stroke="#d8c39a")
    s.text(450, 302, "قاعدهٔ ثبت: هر اندازه‌گیری بدون عدد، تاریخ و نام اپراتور «انجام‌نشده» است", size=11)
    s.text(450, 332, "دمای نمونه هنگام pH باید ثبت شود (pH با دما جابه‌جا می‌شود)", size=10.2)
    s.text(450, 360, "نمونهٔ مرجع گلاب (بچ ممتاز) برای مقایسهٔ بو و رنگ نگه داشته می‌شود", size=10.2)
    s.text(450, 428, "این کنترل‌ها مکمل — نه جایگزین — آزمون‌های دوره‌ای GC و میکروب هستند", size=10.5, fill="#a1563f")
    s.save()


def kart_haye_blatter_boo():
    s = SVG("کارت‌های بلاتر ارزیابی بو",
            "ابزار سادهٔ پانل حسی برای ثبت رایحهٔ گلاب و اسانس", "kart-haye-blatter-boo.svg")
    cards = [
        (700, "تازهٔ گلی", "یادداشت: گلبرگ تازه، سبز ملایم"),
        (540, "شیرین-عسلی", "یادداشت: فنیل‌اتانول غالب"),
        (380, "فلزی-سبز", "یادداشت: اکسید رز، نشانهٔ کهنه"),
        (220, "میخکی-ادویه", "یادداشت: اوژنول بالا"),
    ]
    for cx, t, d in cards:
        s.rect(cx - 70, 110, 140, 190, fill="#ffffff", stroke="#d8c39a", rx=10)
        s.rect(cx - 70, 110, 140, 36, fill="#f4f0e8", stroke="#d8c39a", rx=10)
        s.text(cx, 134, t, size=11)
        s.line(cx - 50, 180, cx + 50, 180, stroke="#e2dcd2")
        s.line(cx - 50, 215, cx + 50, 215, stroke="#e2dcd2")
        s.line(cx - 50, 250, cx + 50, 250, stroke="#e2dcd2")
        yy = 170
        for ln in wrap(d, 18):
            s.text(cx, yy, ln, size=8.6, fill=SUB)
            yy += 12
    s.rect(150, 330, 600, 110, fill="#eef4ef", stroke="#9dc4ab")
    s.text(450, 362, "پروتکل: بلاتر ۳ ثانیه پس از نزدیک شدن به بینی، یادداشت فوری، استراحت ۶۰ ثانیه", size=10.6)
    s.text(450, 390, "آموزش پانل با مرجع‌ها (ISO 8586)؛ نتایج با آزمون مثلث (ISO 4120) تفسیر می‌شود", size=10.6)
    s.text(450, 418, "کارت بلاتر، دادهٔ کیفی می‌سازد؛ عدد و آمار از آزمون‌های استاندارد می‌آید", size=10, fill=SUB)
    s.save()


def shenasnameh():
    s = SVG("شناسنامهٔ گلاب و اسانس",
            "هویت، منشأ، فرایند و آزمون در یک سند", "shenasnameh.svg")
    header = ["بخش", "قلم‌های کلیدی", "سند پشتیبان"]
    rows = [
        ["هویت", "نام علمی، رقم، منطقه", "بیج/شناسنامهٔ گلستان"],
        ["فرایند", "نسبت، زمان، جنس دیگ، آتش", "بچ رکورد تقطیر"],
        ["نتیجه", "pH، چگالی، پروفایل GC", "COA + نمونهٔ مرجع"],
        ["ایمنی", "متیل اوژنول، آلرژن‌ها", "COA + محاسبهٔ IFRA"],
        ["ردیابی", "شمارهٔ بچ، تاریخ، انبار", "برچسب + سامانه"],
    ]
    flow_rows(s, 60, 88, 780, header, rows, col_fracs=[0.18, 0.42, 0.40], row_h=48)
    s.text(450, 420, "بدون شناسنامه، «گلاب» فقط یک نام است؛ با شناسنامه، یک مادهٔ قابل خرید و راستی‌آزمایی",
           size=11, fill="#a1563f")
    s.text(450, 452, "الگوی این سند، پیوست‌های ۱ تا ۴ کتاب است", size=10, fill=SUB)
    s.save()


def manabe_va_noqat():
    s = SVG("منابع و نقطه‌های بحرانی در یک نگاه",
            "کدام منبع، کدام تصمیم را پشتیبانی می‌کند", "manabe-va-noqat.svg")
    items = [
        ("ISO 9842:2024", ["مشخصات اسانس", "بازه‌های عددی"], "#eef4ef", "#9dc4ab"),
        ("IFRA STD 100", ["سقف متیل اوژنول", "دسته‌بندی محصول"], "#f7efec", "#dfbdb4"),
        ("ISO 11930", ["آزمون چالش", "نگهدارنده"], "#f4f0e8", "#d8c39a"),
        ("EU 2023/1545", ["آلرژن‌ها", "برچسب‌گذاری"], "#eef1f5", "#a9bcd0"),
    ]
    n = 4
    bw, gap = 190, 16
    x0 = (W - (n * bw + (n - 1) * gap)) / 2
    for i, (t, lines, fill, stroke) in enumerate(items):
        bx = W - x0 - (i + 1) * bw - i * gap
        s.rect(bx, 100, bw, 120, fill=fill, stroke=stroke, rx=12)
        s.text(bx + bw / 2, 132, t, size=11.6, bold=True)
        yy = 162
        for ln in lines:
            s.rect(bx + 14, yy, bw - 28, 28, fill="#ffffff", stroke=stroke, rx=6)
            s.text(bx + bw / 2, yy + 19, ln, size=9.6)
            yy += 34
    s.rect(120, 260, 660, 150, fill="#ffffff", stroke="#e2dcd2")
    s.text(450, 296, "قاعدهٔ ارجاع: هر عدد، استاندارد و تاریخ انتشار/بازنگری دارد؛", size=11)
    s.text(450, 326, "هر حدس یا شمارهٔ DOI تأییدنشده، از متن حذف می‌شود", size=11)
    s.text(450, 356, "منابع بدون DOI (گزارش‌ها و پایگاه‌ها) با برچسب «بدون DOI تأییدشده» می‌آیند", size=10.2, fill=SUB)
    s.text(450, 386, "بازنگری منابع: دسامبر ۲۰۲۶ (تاریخ بازنگری این کتاب)", size=10.2, fill=SUB)
    s.save()


def naqsh_golab_dar_formool():
    s = SVG("نقش گلاب در فرمولاسیون",
            "گلاب به‌عنوان فاز آبی فعال: نقش‌ها و محدودیت‌ها", "naqsh-golab-dar-formool.svg")
    roles = [
        ("فاز آبی معطر", ["جایگزین بخشی از آب", "رایحهٔ ملایم و یکنواخت"]),
        ("کمک‌کنندهٔ حس", ["لطافت، احساس طراوات", "بدون چربی"]),
        ("بستر فعال‌ها", ["حل فعال‌های آب‌پذیر", "pH نزدیک پوست"]),
        ("هویت برند", ["روایت گل محمدی", "تفکیک از «اسانس»"]),
    ]
    n = 4
    bw, gap = 190, 16
    x0 = (W - (n * bw + (n - 1) * gap)) / 2
    for i, (t, lines) in enumerate(roles):
        bx = W - x0 - (i + 1) * bw - i * gap
        fill, stroke = ["#eef4ef", "#f4f0e8", "#eef1f5", "#f7efec"][i], ["#9dc4ab", "#d8c39a", "#a9bcd0", "#dfbdb4"][i]
        s.rect(bx, 100, bw, 150, fill=fill, stroke=stroke, rx=12)
        s.text(bx + bw / 2, 132, t, size=11.4, bold=True)
        yy = 162
        for ln in lines:
            s.rect(bx + 12, yy, bw - 24, 30, fill="#ffffff", stroke=stroke, rx=6)
            s.text(bx + bw / 2, yy + 20, ln, size=9.4)
            yy += 38
    s.rect(120, 290, 660, 120, fill="#ffffff", stroke="#e2dcd2")
    s.text(450, 326, "محدودیت‌ها: میکروب‌پذیری بالا، نیاز به نگهدارنده، درصد بالای آب،", size=11)
    s.text(450, 356, "وابستگی به کیفیت گلاب (هر بچ)، و مصرف بالای مادهٔ اولیه", size=11)
    s.text(450, 386, "نتیجه: گلاب «آب معطر ساده» نیست؛ ماده‌ای با مشخصات، هزینه و مسئولیت است", size=10.4, fill="#a1563f")
    s.save()


def masir_edaa():
    s = SVG("مسیر رسانش فعال‌ها از فرمول تا پوست",
            "حل، رهایش و محدودیت‌های هر سیستم", "masir-edaa.svg")
    header = ["سیستم", "مسیر رسانش", "مناسب برای", "محدودیت"]
    rows = [
        ["تونر/میست", "تعریق + تبخیر سریع", "مرطوب‌کننده‌های سبک", "ماندگاری کم"],
        ["سرم آبی", "جذب سطحی هومکتانت", "HA، نیاسینامید", "پایداری میکروبی"],
        ["O/W", "رهایش از فاز روغنی", "امولینت‌ها + فعال‌ها", "پایداری امولسیون"],
        ["بی‌آب", "فیلم روغنی", "اسانس، توکوفرول", "سقف IFRA سخت‌گیرانه"],
    ]
    flow_rows(s, 60, 88, 780, header, rows, col_fracs=[0.18, 0.28, 0.30, 0.24], row_h=48)
    s.text(450, 420, "انتخاب سیستم = تعادل بین حس مصرف، پایداری، ایمنی و هزینه", size=11, fill="#a1563f")
    s.save()


def halqeh_edaa():
    s = SVG("حلقهٔ رسانش: از مادهٔ اولیه تا تجربهٔ مصرف‌کننده",
            "چهار حلقهٔ به‌هم‌پیوسته", "halqeh-edaa.svg")
    rings = [
        (225, 300, "مادهٔ اولیه", "مشخصات + COA", "#eef4ef", "#9dc4ab"),
        (675, 300, "فرمول", "حل‌سازی + پایداری", "#f4f0e8", "#d8c39a"),
        (225, 150, "بسته‌بندی", "محافظت + دوز", "#eef1f5", "#a9bcd0"),
        (675, 150, "مصرف‌کننده", "حس + ایمنی", "#f7efec", "#dfbdb4"),
    ]
    for cx, cy, t, d, fill, stroke in rings:
        s.rect(cx - 130, cy - 55, 260, 110, fill=fill, stroke=stroke, rx=16)
        s.text(cx, cy - 12, t, size=13, bold=True)
        s.text(cx, cy + 18, d, size=10.4, fill=SUB)
    s.arrow(355, 300, 545, 300)
    s.arrow(675, 245, 675, 205)
    s.arrow(545, 150, 355, 150)
    s.arrow(225, 205, 225, 245)
    s.text(450, 420, "شکست هر حلقه، زنجیره را می‌شکند: COA بدون فرمول، و فرمول بدون بسته‌بندی درست، بی‌ثمر است",
           size=10.6, fill="#a1563f")
    s.text(450, 450, "بازخورد مصرف‌کننده (شکایت/حس) دوباره به حلقهٔ اول برمی‌گردد", size=10, fill=SUB)
    s.save()


def panj_formool_goli():
    s = SVG("پنج فرمول گلی در یک نگاه",
            "F1 تا F5: از پایهٔ آبی تا امولسیون", "panj-formool-goli.svg")
    header = ["فرمول", "نوع", "ستارهٔ فرمول", "حساسیت ایمنی"]
    rows = [
        ["F1", "محلول نگهداری‌شده", "گلاب ۹۶٫۱۵٪ + PE/EHG", "کم"],
        ["F2", "تونر", "گلاب + پانتنول/NaPCA", "کم"],
        ["F3", "میست", "ابسولوت ۰٫۰۲٪ + PS20", "متوسط (حل‌ساز)"],
        ["F4", "سرم آبی", "نیاسینامید + HA + زانتان", "کم"],
        ["F5", "کرم O/W", "اسانس کم‌ME ۰٫۰۵٪", "بالا (محاسبهٔ IFRA)"],
    ]
    flow_rows(s, 60, 88, 780, header, rows, col_fracs=[0.12, 0.22, 0.38, 0.28], row_h=48)
    s.text(450, 420, "همهٔ فرمول‌ها جمع دقیق ۱۰۰٫۰۰٪ دارند و تا پیش از آزمون، «تئوریک» محسوب می‌شوند",
           size=11, fill="#a1563f")
    s.text(450, 452, "جزئیات کامل: فصل ۱۸ — F6 (روغن عطر) و F7 (مقایسه) نیز در همان فصل", size=10, fill=SUB)
    s.save()


def shabakeh_tarkib():
    s = SVG("شبکهٔ ترکیب‌های کلیدی گل محمدی",
            "از زیست‌سنتز تا حضور در گلاب، اسانس و عصاره", "shabakeh-tarkib.svg")
    nodes = [
        (700, "فنیل‌اتانول", "گلاب: غالب", "فنیل‌پروپانوئید"),
        (520, "سیترونلول", "اسانس: ۲۰–۳۴٪", "مونوترپن‌الکل"),
        (340, "ژرانیول", "اسانس: ۱۴–۲۲٪", "مونوترپن‌الکل"),
        (160, "متیل اوژنول", "محدودشدهٔ IFRA", "فنیل‌پروپانوئید"),
    ]
    for cx, t, d, fam in nodes:
        s.rect(cx - 85, 120, 170, 120, fill="#ffffff", stroke="#c3b0d6", rx=12)
        s.text(cx, 152, t, size=12, bold=True)
        s.text(cx, 180, fam, size=9.4, fill=SUB)
        s.text(cx, 210, d, size=9.8, fill="#6a4f8a")
        s.arrow(cx, 240, cx, 300)
    s.rect(90, 300, 720, 60, fill="#eef4ef", stroke="#9dc4ab")
    s.text(450, 328, "منشأ مشترک: مسیرهای MEP (مونوترپن‌ها) و فنیل‌پروپانوئید (فنیل‌اتانول/اوژنول)", size=11)
    s.text(450, 350, "نسبت‌ها، نه صرف حضور، اصالت و کیفیت را نشان می‌دهد", size=10, fill=SUB)
    s.rect(90, 390, 720, 70, fill="#f4f0e8", stroke="#d8c39a")
    s.text(450, 422, "کاربرد فرمولاسیون: فنیل‌اتانول → بوی گلاب؛ سیترونلول/ژرانیول → قلب رایحهٔ اسانس؛", size=10.6)
    s.text(450, 446, "متیل اوژنول → محدودیت ایمنی. هر کدام جای خود را دارند", size=10.6)
    s.save()


if __name__ == "__main__":
    derakht_taghlab()
    entekhab_negahdarende()
    matrix_sazegari()
    fazaye_khali()
    flouchart_tolid()
    se_sath_shavahed()
    haft_sanje()
    golab_shishe_tire_phmetr()
    kart_haye_blatter_boo()
    shenasnameh()
    manabe_va_noqat()
    naqsh_golab_dar_formool()
    masir_edaa()
    halqeh_edaa()
    panj_formool_goli()
    shabakeh_tarkib()
    print("done:", len(os.listdir(OUT)), "svgs in", OUT)
