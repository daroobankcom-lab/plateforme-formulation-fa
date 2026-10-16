# -*- coding: utf-8 -*-
"""Generateur des 16 SVG du livre #27 « مراقبت از موهای فرفری و مجعد ».

Modele durci : largeur de caractere conservatrice (0,75 em), retour a la ligne a 2 lignes,
ancrage explicite (text-anchor=middle avec x pre-centre) pour un rendu identique dans tous
les moteurs SVG (navigateur, resvg).
"""
import os
import re
import math

W, H = 900, 520
BG = "#faf7f2"; INK = "#22302b"; MUTED = "#5b6b64"; BRASS = "#b88d51"
PAL = {
    "green": ("#eef4ef", "#9dc4ab", "#2f6b45"),
    "sand":  ("#f4f0e8", "#d8c39a", "#8a6a2f"),
    "blue":  ("#eef1f5", "#a9bcd0", "#3d5a7a"),
    "rose":  ("#f7efec", "#dfbdb4", "#a1563f"),
    "plum":  ("#f2eef6", "#c3b0d6", "#6a4f8a"),
}
FONT = "Vazirmatn, Tahoma, 'Noto Naskh Arabic', 'DejaVu Sans', sans-serif"
OUT = "/home/user/plateforme-formulation-fa/content/livres/kerm-powder-pooshesh-fa/images/svg"

CHAR_W = 0.75  # modele conservateur (em)


def est(txt, fs):
    lat = sum(1 for c in str(txt) if ord(c) < 0x600)
    other = len(str(txt)) - lat
    return (other * CHAR_W + lat * 0.56) * fs


def fit(txt, maxw, fs, minscale=0.70):
    w = est(txt, fs)
    if w <= maxw or w == 0:
        return fs
    return max(fs * maxw / w, fs * minscale)


def wrap(txt, maxw, fs, maxlines=2):
    words = str(txt).split(" ")
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if est(trial, fs) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur); cur = wd
    if cur:
        lines.append(cur)
    if len(lines) > maxlines:
        lines = lines[:maxlines - 1] + [" ".join(lines[maxlines - 1:])]
    return lines


class Svg:
    def __init__(self, title, sub=None):
        self.parts = []
        self.box(0, 0, W, H, BG, None, 0)
        self.text(450, 36, title, 22, INK, "middle", 34, maxw=W - 80)
        if sub:
            self.text(450, 60, sub, 12.5, MUTED, "middle", 34, maxw=W - 80)

    def text(self, x, y, txt, fs, fill, anchor="start", margin=40, maxw=None):
        if maxw:
            fs = fit(str(txt), maxw, fs)
        if anchor in ("start", "end"):
            w = est(str(txt), fs)
            x = x - w / 2 if anchor == "start" else x + w / 2
            anchor = "middle"
        esc = (str(txt).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
        self.parts.append(
            f'  <text direction="rtl" x="{x:.1f}" y="{y:.1f}" font-size="{fs:.1f}" '
            f'text-anchor="{anchor}" fill="{fill}">{esc}</text>')

    def box(self, x, y, w, h, fill, stroke=None, rx=12, op=None):
        st = f' stroke="{stroke}"' if stroke else ""
        o = f' opacity="{op}"' if op else ""
        self.parts.append(f'  <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
                          f'rx="{rx}" fill="{fill}"{st}{o}/>')

    def line(self, x1, y1, x2, y2, stroke=MUTED, w=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'  <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                          f'stroke="{stroke}" stroke-width="{w}"{d}/>')

    def circle(self, cx, cy, r, fill, stroke=None):
        st = f' stroke="{stroke}"' if stroke else ""
        self.parts.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}"{st}/>')

    def path(self, d, stroke, w=2.0, fill="none"):
        self.parts.append(f'  <path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" '
                          f'stroke-linecap="round"/>')

    def arrow(self, x1, y1, x2, y2, stroke=BRASS, w=1.6):
        self.line(x1, y1, x2, y2, stroke, w)
        a = math.atan2(y2 - y1, x2 - x1)
        for s in (2.5, -2.5):
            self.line(x2, y2, x2 - 9 * math.cos(a + s * 0.12), y2 - 9 * math.sin(a + s * 0.12),
                      stroke, w)

    def save(self, name):
        head = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                f'width="{W}" height="{H}" font-family="{FONT}">\n'
                f'  <title>{name}</title>\n')
        body = "\n".join(self.parts) + "\n</svg>\n"
        os.makedirs(OUT, exist_ok=True)
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(head + body)
        return name


def card(s, x, y, w, h, pal, head, rows, note=None, head_fs=13.0, row_fs=10.6):
    light, mid, dark = PAL[pal]
    s.box(x, y, w, h, light, mid)
    s.text(x + w - 12, y + 28, head, head_fs, dark, "start", 30, maxw=w - 44)
    n = max(len(rows), 1)
    top = y + 42
    bot = y + h - (26 if note else 12)
    step = max(bot - top, 20) / n
    chip_h = min(30, max(step - 6, 16))
    for i, r in enumerate(rows):
        cy = top + i * step
        s.box(x + 12, cy, w - 24, chip_h, "#ffffff", mid, rx=6)
        lines = wrap(r, w - 46, row_fs, 2)
        if len(lines) == 1:
            s.text(x + w - 22, cy + chip_h * 0.68, lines[0], row_fs, INK, "start", 30, maxw=w - 46)
        else:
            f2 = max(row_fs * 0.92, 9.2)
            s.text(x + w - 22, cy + chip_h * 0.46, lines[0], f2, INK, "start", 30, maxw=w - 46)
            s.text(x + w - 22, cy + chip_h * 0.82, lines[1], f2, INK, "start", 30, maxw=w - 46)
    if note:
        s.text(x + w - 12, y + h - 10, note, 10.0, MUTED, "start", 30, maxw=w - 44)


def band(s, lines, y=410, h=90):
    fs_used = lines[0][1] if lines else 11.0
    wrapped = []
    for txt, fs, col in lines:
        for ln in wrap(txt, W - 130, fs, 2):
            wrapped.append((ln, fs, col))
    need = 26 + len(wrapped) * (fs_used + 6) + 8
    h = max(h, need)
    if y + h > 508:
        y = max(508 - h, 300)
    s.box(40, y, W - 80, h, "#ffffff", "#d9d2c6", rx=12)
    n = len(wrapped)
    top = y + 26
    step = (h - 26 - 14) / (n - 1) if n > 1 else 0
    for i, (txt, fs, col) in enumerate(wrapped):
        s.text(W - 60, top + i * step, txt, fs, col, "start", 40, maxw=W - 130)


def cols(n, y=96, h=300, gap=18, margin=40):
    w = (W - 2 * margin - (n - 1) * gap) / n
    return [(W - margin - w - i * (w + gap), y, w, h) for i in range(n)]


def chain(s, y, h, items, pals=("green", "sand", "blue", "rose", "plum"), w=150, gap=24):
    n = len(items)
    total = n * w + (n - 1) * gap
    x0 = (W - total) / 2
    for i, (head, rows) in enumerate(items):
        x = x0 + (n - 1 - i) * (w + gap)
        card(s, x, y, w, h, pals[i % len(pals)], head, rows, head_fs=12.0, row_fs=10.0)
        if i < n - 1:
            s.arrow(x - 4, y + h / 2, x - gap + 4, y + h / 2)


def ladder(s, x, y, w, h, steps, pal="sand", gap=6):
    light, mid, dark = PAL[pal]
    n = len(steps)
    bh = h / n
    for i, (t, d) in enumerate(steps):
        yy = y + i * bh
        s.box(x, yy, w, bh - gap, light if i % 2 == 0 else "#ffffff", mid, rx=8)
        s.text(x + w - 12, yy + bh * 0.40, t, 12.2, dark, "start", 30, maxw=w - 30)
        s.text(x + w - 12, yy + bh * 0.76, d, 10.4, INK, "start", 30, maxw=w - 30)


def bars(s, x, y, w, h, rows, pal="blue"):
    light, mid, dark = PAL[pal]
    s.box(x, y, w, h, "#ffffff", "#d9d2c6", rx=12)
    n = len(rows)
    top = y + 22
    step = (h - 32) / n
    for i, (lab, val) in enumerate(rows):
        yy = top + i * step
        s.text(x + w - 14, yy + 14, lab, 11.0, INK, "start", 30, maxw=w - 30)
        s.box(x + 14, yy + 20, w - 28, 10, "#f1ece4", "#e6e0d6", rx=5)
        bw = max((w - 28) * val, 8)
        s.box(x + w - 14 - bw, yy + 20, bw, 10, mid, dark, rx=5)


def table(s, x, y, w, headers, rows, widths=None, pal="blue", row_h=38, head_h=34, fs=10.4):
    """Tableau simple : en-tete + lignes, colonnes de largeur egale ou explicite."""
    light, mid, dark = PAL[pal]
    n = len(headers)
    widths = widths or [w / n] * n
    s.box(x, y, w, head_h, light, mid, rx=8)
    cx = x + w
    for hd, cw in zip(headers, widths):
        s.text(cx - 14, y + head_h * 0.68, hd, 11.2, dark, "start", 20, maxw=cw - 24)
        cx -= cw
    yy = y + head_h + 4
    for i, r in enumerate(rows):
        fill = "#ffffff" if i % 2 == 0 else "#f6f2ea"
        s.box(x, yy, w, row_h, fill, "#e2dcd2", rx=6)
        cx = x + w
        for val, cw in zip(r, widths):
            lines = wrap(val, cw - 24, fs, 2)
            if len(lines) == 1:
                s.text(cx - 14, yy + row_h * 0.66, lines[0], fs, INK, "start", 20, maxw=cw - 24)
            else:
                f2 = max(fs * 0.9, 8.8)
                s.text(cx - 14, yy + row_h * 0.44, lines[0], f2, INK, "start", 20, maxw=cw - 24)
                s.text(cx - 14, yy + row_h * 0.80, lines[1], f2, INK, "start", 20, maxw=cw - 24)
            cx -= cw
        yy += row_h + 4
    return yy


def fig01():
    s = Svg("پوست و لایهٔ آرایش: چهار لایه، چهار سرنوشت", "محصول روی سطح می‌ماند، ولی اثرش از سطح شروع می‌شود")
    layers = [
        ("green", "لایهٔ شاخی (استراتوم کورنئوم)", ["سلول‌های پولک‌مانند مرده روی هم", "تعیین‌کنندهٔ حس سطحی و بازتاب نور"]),
        ("sand", "فیلم چربی و عرق سطحی", ["چربی، پوشش را حل و پخش می‌کند", "دشمن اصلی ماندگاری رنگ"]),
        ("blue", "اپیدرم زنده", ["سد پوست و محل تحریک", "مرز هشدار: سوزش، قرمزی، خارش"]),
        ("plum", "درم و رنگ زمینه", ["ملانین، هموگلوبین و ته‌رنگ پوست", "تعیین‌کنندهٔ تُن پایهٔ محصول"]),
    ]
    y = 100
    for pal, head, rows in layers:
        card(s, 40, y, 820, 74, pal, head, rows, head_fs=12.6, row_fs=10.6)
        y += 82
    band(s, [
        ("پوشش در سطح می‌ماند، پس هر چیزی که سطح را تغییر دهد — چربی، عرق، مالش — پوشش را تغییر می‌دهد.", 10.9, INK),
    ], y=436, h=62)
    return s.save("posto-laye-arayesh.svg")


def fig02():
    s = Svg("سه محور رنگ: روشنی، ته‌رنگ، اشباع", "روشنی و ته‌رنگ، دو پرسش مستقل‌اند")
    items = [
        ("green", "محور ۱ — روشنی (L*)", ["از روشن تا تیره", "مستقل از ته‌رنگ", "مبنای جدول ITA"]),
        ("sand", "محور ۲ — ته‌رنگ", ["گرم: زرد و طلایی", "سرد: صورتی و زیتونی", "خنثی: میانه"]),
        ("blue", "محور ۳ — اشباع (C*)", ["رنگ زمینه چقدر پررنگ است", "تعیین غلظت پیگمنت", "کنترل «تیرگی» ناشی از پوشش"]),
    ]
    for (pal, head, rows), (x, y, w, h) in zip(items, cols(3, y=100, h=210)):
        card(s, x, y, w, h, pal, head, rows, head_fs=12.6, row_fs=10.4)
    band(s, [
        ("دو پوست می‌توانند روشنی یکسان و ته‌رنگ متفاوت داشته باشند؛ پس «روشن» یک تُن نیست، یک بازه است.", 11.0, INK),
        ("اشتباه پرتکرار: انتخاب تُن تنها با روشنی، بی توجه به ته‌رنگ — نتیجهٔ آن، تُن خاکستری است.", 10.4, MUTED),
    ], y=340, h=96)
    return s.save("se-mehvar-rang.svg")


def fig03():
    s = Svg("جدول ITA و اقدام فرمولی", "روشنی عددی، تصمیم رنگی")
    rows = [
        ("بالای ۵۵", "بسیار روشن", "مرز تیرگی: پیگمنت آلی و پرکنندهٔ نوری"),
        ("۴۱ تا ۵۵", "روشن", "پرهیز از TiO2 زیاد؛ مرز خاکستری‌شدن"),
        ("۲۸ تا ۴۱", "متوسط", "تعادل زرد و قرمز؛ مجاز به پرکنندهٔ بیشتر"),
        ("۱۰ تا ۲۸", "گندمی", "TiO2 کنترل‌شده؛ اکسید آهن زرد برای گرمی"),
        ("زیر ۱۰", "تیره", "پرهیز از پودر سفید؛ قرمز و سیاه اکسید آهن"),
    ]
    table(s, 40, 104, 820, ["بازهٔ ITA°", "توصیف روشنی", "اقدام فرمولی در انتخاب تُن"],
          rows, widths=[130, 190, 500], pal="sand", row_h=44, head_h=36, fs=10.6)
    band(s, [
        ("ITA شاخصی عددی برای روشنی پوست است و به تنهایی ته‌رنگ را توصیف نمی‌کند؛ همیشه با ارزیابی بصری و آزمون خط فک کامل شود.", 10.7, INK),
    ], y=400, h=72)
    return s.save("jadval-ita-toon.svg")


def fig04():
    s = Svg("چهار خانوادهٔ معماری فرمول", "انتخاب معماری، پیش از انتخاب عددها")
    items = [
        ("O/W سبک", ["آب پیوسته، روغن پراکنده", "حس سبک، پخش آسان", "pH ۵٫۵ تا ۶٫۰"]),
        ("O/W غنی", ["امولینت و آبرسان بیشتر", "برای پوست خشک و بالغ", "ماندگاری متوسط"]),
        ("W/O", ["روغن پیوسته، آب پراکنده", "مقاومت به آب و عرق", "حس سنگین‌تر"]),
        ("بی‌آب / کرم‌به‌پودر", ["موم و روغن جامد", "ماندگاری بالا", "آنتی‌اکسیدان الزامی"]),
    ]
    chain(s, 104, 236, items, pals=("green", "sand", "blue", "plum"), w=190, gap=18)
    band(s, [
        ("معماری، نه حس لحظه‌ای را تعیین می‌کند و نه فقط تولید را: مرزهای pH، نگه‌دارنده و آزمون پایداری را هم مشخص می‌کند.", 10.9, INK),
        ("هر تغییری در خانوادهٔ معماری، نیازمند تکرار آزمون پایداری و آزمون چالشی است.", 10.4, MUTED),
    ], y=356, h=92)
    return s.save("chahar-khanevadeh-memari.svg")


def fig05():
    s = Svg("TiO2، اکسید روی و پرکننده: سه نقش متفاوت", "همهٔ پودرها پوشش نمی‌سازند")
    cards = [
        ("green", "دی‌اکسید تیتانیوم", ["ضریب شکست بالا", "پراکندگی قوی", "پوشش و سفیدی"], "120"),
        ("blue", "اکسید روی", ["ضریب شکست میانه", "پوشش متوسط", "فیلتر معدنی"], "۲۰"),
        ("sand", "پرکننده: تالک، میکا، سیلیکا", ["ضریب شکست پایین", "پخش نور ملایم", "حس و جذب چربی"], "۲۰"),
    ]
    x = 40
    for pal, head, rows, _n in cards:
        card(s, x, 100, 260, 158, pal, head, rows, head_fs=12.4, row_fs=10.2)
        x += 280
    s.text(846, 286, "ضریب شکست تقریبی: TiO2 پیگمنت‌گرید ۲٫۵ تا ۲٫۷ · اکسید روی حدود ۲٫۰ · پرکننده‌ها ۱٫۵ تا ۱٫۶", 10.2, MUTED, "start", 30, maxw=800)
    rows = [
        ("پوشش بالا", "TiO2 با ذرهٔ بهینه", "سفیدی زمینه را کنترل کنید"),
        ("شفافیت و گرمی", "اکسید آهن + پیگمنت آلی", "پیش‌پخش در فاز روغن"),
        ("حس و جذب چربی", "پرکنندهٔ صفحه‌مانند و جاذب", "بار بالای پرکننده، فیلم را می‌شکند"),
    ]
    table(s, 40, 306, 820, ["هدف", "جزء کلیدی", "نکتهٔ اجرایی"], rows,
          widths=[190, 250, 380], pal="plum", row_h=34, head_h=32, fs=10.2)
    return s.save("naghsh-tio2-porkonande.svg")


def fig06():
    s = Svg("پوشش در برابر اندازهٔ ذره", "برای هر پیگمنت، یک بازهٔ بهینه وجود دارد")
    s.line(140, 96, 140, 320, MUTED, 1.4)
    s.line(140, 320, 860, 320, MUTED, 1.4)
    s.path("M 150 300 C 230 292 275 190 360 152 C 430 122 520 148 610 236 C 680 306 780 316 850 318",
           BRASS, 2.4)
    s.line(360, 152, 360, 320, MUTED, 1, "4 4")
    s.box(300, 100, 220, 40, PAL["green"][0], PAL["green"][1], rx=8)
    s.text(510, 126, "بازهٔ بهینهٔ پراکندگی", 11.6, PAL["green"][2], "start", 26, maxw=200)
    s.box(140, 200, 170, 62, PAL["blue"][0], PAL["blue"][1], rx=8)
    s.text(300, 228, "ذرهٔ کوچک: پراکندگی کم، شفافیت بیشتر، حساسیت نوری بالا", 9.8, INK, "start", 26, maxw=160)
    s.box(640, 214, 200, 62, PAL["rose"][0], PAL["rose"][1], rx=8)
    s.text(830, 242, "ذرهٔ درشت: سفیدی، رسوب، حس زبری، پوشش ناهموار", 9.8, INK, "start", 26, maxw=186)
    s.text(140, 344, "اندازهٔ ذره (قطر، مقیاس نسبی)", 10.4, MUTED, "end", 20)
    s.box(40, 372, 820, 112, "#ffffff", "#d9d2c6", rx=12)
    lines = [
        "ذرهٔ بسیار ریز: پوشش نوری ضعیف و شفافیت بیشتر، اما ریسک تجمع و رفتار نوری حساس به محیط.",
        "ذرهٔ بسیار درشت: پوشش ناهموار، رسوب در فرمول و حس زبری روی پوست.",
        "کنترل عملی: اندازهٔ ذرهٔ میانه (D50) را از تأمین‌کننده بگیرید و در آزمون فرمول، پوشش را کور ارزیابی کنید.",
    ]
    yy = 400
    for ln in lines:
        s.text(846, yy, ln, 10.8, INK, "start", 30, maxw=780)
        yy += 27
    return s.save("manhani-pooshesh-andazeh-zarreh.svg")



def fig07():
    s = Svg("دو مکانیزم مات‌کنندگی", "کاهش بازتاب سطحی، یا جذب چربی؟")
    card(s, 40, 100, 400, 176, "green", "۱. کاهش بازتاب نوری",
         ["پرکننده و ذرهٔ ریز، نور را پخش می‌کند",
          "سطح، نور را به‌جای آینه‌ای، پراکنده بازمی‌گرداند",
          "نتیجه: ظاهر مخملی و مات",
          "محدودیت: با چربی سطحی، اثر کم می‌شود"], head_fs=12.6, row_fs=10.2)
    card(s, 460, 100, 400, 176, "sand", "۲. جذب و پخش چربی",
         ["جاذب‌های متخلخل چربی را می‌بلعند",
          "سیلیکا، پرلیت، کائولین، نشاستهٔ اصلاح‌شده",
          "نتیجه: مات‌ماندن در طول روز",
          "محدودیت: بار زیاد، حس کششی می‌سازد"], head_fs=12.6, row_fs=10.2)
    table(s, 40, 296, 820, ["جاذب", "بار پیشنهادی (٪)", "حس غالب"],
          [("سیلیکا سیلیلات", "۱ تا ۳", "سبک و مات"),
           ("پرلیت", "۲ تا ۵", "سبک و مخملی"),
           ("کائولین / نشاستهٔ اصلاح‌شده", "۲ تا ۵", "مات کلاسیک")],
          widths=[330, 200, 290], pal="blue", row_h=32, head_h=32, fs=10.2)
    s.text(846, 466, "افزایش هر واحد جاذب، یک واحد آبرسان سبک می‌خواهد تا حس کششی نیاید.", 10.4, MUTED, "start", 30, maxw=800)
    return s.save("mekanizm-matkonande.svg")


def fig08():
    s = Svg("فیلم مقاوم: سه ترکیب، سه رفتار", "چربی و آب، دو دشمن جدا هستند")
    rows = [
        ("حساسیت به آب و عرق", "سریع‌ترین شکست", "مقاوم‌تر، ولی شکننده", "مقاوم و پیوسته"),
        ("حساسیت به چربی", "پوشش حل می‌شود", "چربی روی سطح می‌ماند", "چربی روی سطح، پوشش پایدار"),
        ("انعطاف فیلم", "متوسط", "کم: ترک و پوسته", "بالا: هم‌کشش با پوست"),
        ("حس روی پوست", "سبک", "کششی و خشک", "مخملی و سبک"),
        ("کاربرد پیشنهادی", "ماندگاری کوتاه", "محصول بی‌آب", "کرم پودر روزمره"),
    ]
    table(s, 40, 104, 820, ["معیار", "بدون فیلم‌ساز", "فیلم‌ساز تنها", "فیلم‌ساز + پلاستی‌سایزر"],
          rows, widths=[190, 190, 190, 250], pal="plum", row_h=42, head_h=36, fs=10.2)
    band(s, [
        ("ماندگاری، نتیجهٔ تعادل است: فیلم بسیار سخت، در برابر حرکت پوست ترک می‌خورد و همان‌قدر بی‌ماندگار است.", 10.7, INK),
    ], y=400, h=68)
    return s.save("film-moghavem-charbi.svg")


def fig09():
    s = Svg("مقدار مصرف، حافظ سلامت SPF است", "SPF در شرایط استاندارد اندازه‌گیری می‌شود، نه در شرایط مصرف روزمره")
    rows = [
        ("مقدار آزمون استاندارد (۲ میلی‌گرم بر سانتی‌متر مربع)", 1.00),
        ("مقدار مصرف روزمرهٔ معمول (۰٫۵ تا ۱)", 0.40),
        ("حفاظت مؤثر در مصرف روزمره نسبت به عدد اعلامی", 0.35),
    ]
    bars(s, 60, 104, 780, 172, rows, pal="sand")
    s.text(846, 292, "نمودار مفهومی است؛ نسبت‌ها به مقدار مصرف، روش پخش و فرمول وابسته‌اند.", 10.2, MUTED, "start", 30, maxw=800)
    rows2 = [
        ("۱. لایه‌ای مصرف کنید", "دو لایهٔ نازک، مؤثرتر از یک لایهٔ ضخیم"),
        ("۲. مقدار مصرف را افزایش دهید", "کرم پودر روزمره، معمولاً کمتر از مقدار آزمون است"),
        ("۳. ضدآفتاب مستقل بزنید", "کرم پودر، مکمل است نه جایگزین"),
        ("۴. تجدید کنید", "در تماس طولانی با آفتاب، تکرار لازم است"),
    ]
    table(s, 40, 318, 820, ["راهبرد", "توضیح"], rows2, widths=[280, 540], pal="green",
          row_h=32, head_h=32, fs=10.4)
    return s.save("naghsh-spf-kerm-powder.svg")


def fig10():
    s = Svg("چهار پروفایل پوست و تنظیم فرمول", "یک فرمول پایه، چهار تنظیم")
    rows = [
        ("خشک", "۰ تا ۲٪ (کم)", "آبرسان + امولینت غنی", "متوسط", "۵٫۵ تا ۶٫۰"),
        ("چرب", "۴ تا ۶٪ (بالا)", "آبرسان سبک و محدود", "متوسط و مات", "۵٫۵ تا ۶٫۰"),
        ("مختلط", "۲ تا ۴٪ + راهبرد منطقه‌ای", "متعادل", "متغیر بر پایهٔ ناحیه", "۵٫۵ تا ۶٫۰"),
        ("بالغ", "۱ تا ۳٪", "آبرسان + امولینت بازساز سطحی", "نازک تا متوسط", "۵٫۵ تا ۶٫۰"),
    ]
    table(s, 40, 104, 820, ["پروفایل", "جاذب چربی", "آبرسان / امولینت", "سطح پوشش", "pH هدف"],
          rows, widths=[130, 190, 230, 160, 110], pal="blue", row_h=48, head_h=38, fs=10.0)
    band(s, [
        ("پوست حساس، پروفایل پنجم است: در آن، فرمول بدون عطر و با کمترین تعداد جزء ساخته می‌شود (فصل ۱۰).", 10.6, INK),
    ], y=372, h=72)
    return s.save("chahar-profile-tanzim-formool.svg")


def fig11():
    s = Svg("چک‌لیست حذفی پوست حساس", "حذف هدف‌مند، مؤثرتر از افزودن بی‌قاعده است")
    steps = [
        ("گام ۱ — حذف عطر", "عطر، شایع‌ترین عامل واکنش در محصول پوششی"),
        ("گام ۲ — حذف الکل بالا", "خشکی، سوزش و تشدید قرمزی"),
        ("گام ۳ — کاهش روغن‌های سنگین", "کاهش حس سنگینی و گرفتگی منافذ"),
        ("گام ۴ — بازنگری نگه‌دارنده", "انتخاب سامانهٔ کم‌تحریک و آزمون‌شده"),
        ("گام ۵ — کاهش بار جاذب", "پرهیز از حس کششی و خشکی"),
        ("گام ۶ — آزمون پچ و آزمون کوتاه", "پیش از گسترش استفاده"),
        ("گام ۷ — ثبت واکنش‌ها", "جدول واکنش: کدام جزء، کدام نشانه"),
    ]
    ladder(s, 60, 100, 780, 300, steps, pal="rose", gap=6)
    band(s, [
        ("حذف عطر و الکل بالا، دو تصمیمی است که با کمترین هزینه، بیشترین اثر را روی تحمل پوست دارد.", 10.7, INK),
    ], y=418, h=64)
    return s.save("checklist-hazfi-post-hassas.svg")


def fig12():
    s = Svg("چارچوب مقرراتی رنگ‌ها در کرم پودر", "از فهرست مجاز تا برچسب")
    items = [
        ("فهرست‌های رسمی", ["مجاز، محدود یا ممنوع", "شرایط و سقف استفاده", "به‌روزرسانی دوره‌ای"]),
        ("ارزیابی ایمنی", ["گزارش CIR و نظرهای نهادی", "مرز تحریک و حساسیت", "سطح مصرف و تماس"]),
        ("زنجیرهٔ تأمین", ["نام INCI و CoA", "خلوص و ناخالصی‌ها", "ردیابی دسته"]),
        ("برچسب و بازار", ["فهرست مواد به‌ترتیب", "الزام نانومواد", "مرجع رسمی بازار هدف"]),
    ]
    chain(s, 104, 240, items, pals=("green", "sand", "blue", "plum"), w=190, gap=18)
    band(s, [
        ("یک رنگ مجاز در یک بازار، می‌تواند محدود یا ممنوع در بازار دیگری باشد؛ فهرست، پیوست ثابت نیست.", 10.8, INK),
        ("پیش از هر تولید، فهرست و سقف رنگ‌ها را از مرجع رسمی بازار خود بگیرید.", 10.4, MUTED),
    ], y=360, h=88)
    return s.save("charchoob-mogharati-rangha.svg")



def fig13():
    s = Svg("پنج فرمول کارگاهی در یک نگاه", "مقایسهٔ معماری، حس و کاربرد")
    rows = [
        ("فلوئید سبک (O/W)", "نازک", "آبی و روان", "متوسط", "چرب، مختلط، روزمره"),
        ("کرم پودر آبرسان (O/W)", "متوسط", "نرم و مخملی", "متوسط", "خشک، معمولی"),
        ("کرم پودر مات (O/W)", "متوسط تا کامل", "مات و سبک", "بالا", "چرب، اقلیم گرم"),
        ("کرم پودر پوششی (O/W غنی)", "کامل", "پوشاننده، غنی", "بالا", "خشک، بالغ، مناسبتی"),
        ("کرم‌به‌پودر (بی‌آب)", "متوسط تا کامل", "مخملی و خشک‌تر", "بسیار بالا", "چرب، ماندگاری بالا"),
    ]
    table(s, 40, 104, 820, ["فرمول", "سطح پوشش", "حس غالب", "ماندگاری", "مناسب برای"],
          rows, widths=[230, 130, 160, 120, 180], pal="green", row_h=42, head_h=36, fs=10.0)
    band(s, [
        ("هر پنج فرمول، در pH ۵٫۵ تا ۶٫۰ و با پنج الزام ثابت ساخته می‌شوند؛ فرمول بی‌آب، الزام ششم (ایمنی تنفسی) دارد.", 10.6, INK),
    ], y=400, h=68)
    return s.save("moghayeseh-panj-formool.svg")


def fig14():
    s = Svg("pH: پنجرهٔ ایمنی و کارآمدی", "پوست و نگه‌دارنده، دو محدودیت متفاوت می‌سازند")
    rows = [
        ("پوست سالم", 0.55),
        ("بازهٔ هدف کرم پودر", 0.62),
        ("مرز پایین برای پوست حساس", 0.35),
        ("مرز بالای ناراحتی و قلیایی شدن", 0.80),
    ]
    bars(s, 60, 104, 780, 176, rows, pal="blue")
    s.text(846, 296, "شرح محور: نزدیکی به بازهٔ معمول pH پوست (۴٫۵ تا ۵٫۵) و بازهٔ هدف فرمول (۵٫۵ تا ۶٫۰).", 10.2, MUTED, "start", 30, maxw=800)
    table(s, 40, 322, 820, ["موضوع", "قاعدهٔ عملی"],
          [("پوست", "pH طبیعی حدود ۴٫۵ تا ۵٫۵ است؛ قلیایی‌شدن طولانی، سد را ضعیف می‌کند"),
           ("سامانهٔ نگه‌دارنده", "هر نگه‌دارنده، بازهٔ pH کارآمد خود را دارد؛ پیش از پرشدن کنترل کنید"),
           ("پیگمنت و رنگ", "برخی رنگ‌ها در pH بالا یا پایین ناپایدارند؛ پایداری رنگ را آزمون کنید"),
           ("دستور تولید", "pH پیش از پرشدن و پس از ۲۴ ساعت، هر دو ثبت شود")],
          widths=[190, 630], pal="sand", row_h=32, head_h=32, fs=10.2)
    return s.save("ph-vinneh-imani.svg")


def fig15():
    s = Svg("جدول زمانی ارزیابی: چهار نقطهٔ ثبت", "هر زمان، یک پرسش متفاوت")
    rows = [
        ("۰ دقیقه — لحظهٔ پخش", "پخش‌شوندگی، یکنواختی مرز، حس اول", "شاهد و نمونه را کور مقایسه کنید"),
        ("۳۰ دقیقه — نشستن پوشش", "تغییر تُن، ترک‌خوردگی، تیرگی", "مرز بیماری‌آور: خاکستری یا نارنجی‌شدن"),
        ("۲ ساعت — آغاز روز کاری", "براقی، ثبات تُن، لکه‌گذاری در منافذ", "آزمون چربی: کاغذ جاذب یا تصویر استاندارد"),
        ("۸ ساعت — پایان روز", "ماندگاری، سایش، جابه‌جایی", "تصمیم دربارهٔ فیلم‌ساز و بار جاذب"),
    ]
    table(s, 40, 104, 820, ["زمان", "چه ثبت کنیم", "تصمیم بر پایهٔ آن"],
          rows, widths=[190, 300, 330], pal="plum", row_h=48, head_h=36, fs=10.0)
    band(s, [
        ("شرط اعتبار: مقدار وزن‌شده، نور و دمای ثابت، نمونهٔ شاهد و ارزیابی کور؛ در غیر این صورت «حس بهتر» نتیجهٔ انتظار است.", 10.5, INK),
    ], y=396, h=72)
    return s.save("jadval-zamani-arzyabi.svg")


def fig16():
    s = Svg("نقشهٔ تصمیم انتخاب و ساخت کرم پودر", "هفت گام از پروفایل پوست تا آزمون نهایی")
    steps = [
        ("گام ۱ — پروفایل پوست", "خشک، معمولی، چرب، مختلط، بالغ، حساس"),
        ("گام ۲ — اقلیم و سبک زندگی", "گرم و مرطوب: کنترل چربی · خشک: آبرسانی"),
        ("گام ۳ — سطح پوشش هدف", "نازک، متوسط، کامل یا قابل‌لایه‌بندی"),
        ("گام ۴ — معماری فرمول", "O/W سبک یا غنی، W/O، بی‌آب، کرم‌به‌پودر"),
        ("گام ۵ — تُن و ته‌رنگ", "آزمون خط فک در نور روز، پس از ۳۰ دقیقه"),
        ("گام ۶ — تعادل جاذب و آبرسان", "آزمون ۳۰ دقیقه و ۲ ساعت، سپس تنظیم"),
        ("گام ۷ — آزمون نهایی", "pH، پایداری، چرخهٔ حرارتی، چالش، ارزیابی کور"),
    ]
    ladder(s, 60, 100, 780, 300, steps, pal="green", gap=6)
    band(s, [
        ("هر گام، تصمیم خود را می‌خواهد؛ پریدن از گام ۱ به گام ۷، رایج‌ترین خطای ساخت کرم پودر است.", 10.7, INK),
    ], y=418, h=64)
    return s.save("naghsheh-tasmim-kerm-powder.svg")


if __name__ == "__main__":
    for f in (fig13, fig14, fig15, fig16):
        print(f())
