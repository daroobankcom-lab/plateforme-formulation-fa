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
OUT = "/home/user/plateforme-formulation-fa/content/livres/asib-shimiai-mo-bazsazi-fa/images/svg"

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
# -*- coding: utf-8 -*-
# ---------------------------------------------------------------- figures 01-08


def fig01():
    s = Svg("نقشهٔ چهارلایه و ناحیهٔ آسیب", "هر لایه، قربانی متفاوتی دارد")
    layers = [
        ("green", "لایهٔ آب‌گریز سطحی (18-MEA)", ["دفع آب و درخشش", "آسیب: رنگ‌بری قوی، شویندهٔ قوی، حرارت"]),
        ("sand", "کوتیکول و سیمان سلولی", ["حفاظت مکانیکی و بازتاب نور", "آسیب: باز شدن پولک، زبری، موخوره"]),
        ("blue", "لیپیدهای داخلی", ["کنترل عبور آب", "آسیب: خروج لیپید، تخلخل بالا"]),
        ("plum", "کورتکس و پیوندها", ["استحکام کششی و فنریت", "آسیب: اکسایش دی‌سولفید، افت استحکام"]),
    ]
    y = 100
    for pal, head, rows in layers:
        card(s, 40, y, 820, 74, pal, head, rows, head_fs=12.6, row_fs=10.6)
        y += 82
    band(s, [
        ("پاسخ هر فرمول، به تشخیص لایهٔ آسیب‌دیده وابسته است؛ نه به شدت ظاهری مشکل.", 11.2, INK),
    ], y=436, h=62)
    return s.save("sakhtar-se-laye-asib.svg")


def fig02():
    s = Svg("نقشهٔ اکسایش: از دی‌سولفید تا اسید سیستئیک", "زنجیرهٔ رخدادی که استحکام را می‌برد")
    s.box(600, 108, 260, 92, PAL["green"][0], PAL["green"][1])
    s.text(846, 140, "پیوند دی‌سولفید سالم", 12.4, PAL["green"][2], "start", 24, maxw=230)
    s.text(846, 168, "سیستئین–سیستئین، پایداری ساختاری", 10.4, INK, "start", 24, maxw=230)
    s.box(310, 108, 240, 92, PAL["sand"][0], PAL["sand"][1])
    s.text(536, 140, "اکسایش (اکسیدان/قلیا)", 12.4, PAL["sand"][2], "start", 24, maxw=215)
    s.text(536, 168, "زمان، غلظت و pH مؤثرند", 10.4, INK, "start", 24, maxw=215)
    s.box(40, 108, 230, 92, PAL["rose"][0], PAL["rose"][1])
    s.text(256, 140, "اسید سیستئیک", 12.4, PAL["rose"][2], "start", 24, maxw=205)
    s.text(256, 168, "بار سطحی، حساسیت به آب", 10.4, INK, "start", 24, maxw=205)
    s.arrow(598, 154, 556, 154)
    s.arrow(308, 154, 274, 154)
    rows = [
        ("کاهش پایداری ساختاری", "پیوندهای کمتری برای نگه‌داشتن شکل"),
        ("افزایش تخلخل", "ورود و خروج سریع آب"),
        ("افت استحکام کششی", "شکستگی در حالت مرطوب"),
        ("کاهش درخشش", "ناهمواری و پراکندگی نور"),
    ]
    y = 216
    for i, (a, b) in enumerate(rows):
        pal = ["green", "blue", "plum", "sand"][i]
        light, mid, dark = PAL[pal]
        s.box(40, y, 820, 46, light if i % 2 == 0 else "#ffffff", mid, rx=8)
        s.text(846, y + 29, a, 11.6, dark, "start", 24, maxw=300)
        s.text(520, y + 29, b, 10.4, INK, "start", 24, maxw=380)
        y += 52
    band(s, [
        ("این زنجیره، انتخابی نیست: هر عاملی که ملانین را می‌شکند، به کراتین هم می‌رسد.", 11.0, INK),
        ("«بازگرداندن پیوند شکسته» ادعای ساختاری است و به شاهد ساختاری نیاز دارد (فصل ۱۰).", 10.4, MUTED),
    ], y=436, h=76)
    return s.save("naghsheh-oksayesh-disolfid.svg")


def fig03():
    s = Svg("سلسله‌مراتب خروج لیپیدهای داخلی", "چهار درجه، چهار رفتار")
    steps = [
        ("درجهٔ ۰ — سطح سالم", "لیپید کامل، تورم کم، درخشش یکنواخت"),
        ("درجهٔ ۱ — خروج جزئی", "خشکی پس از شست‌وشو، شروع تخلخل"),
        ("درجهٔ ۲ — خروج گسترده", "جذب سریع آب، خشک‌شدن سریع، وز"),
        ("درجهٔ ۳ — تخلخل بالا", "افت فنریت، شکستگی در حالت مرطوب"),
    ]
    ladder(s, 60, 104, 780, 300, steps, pal="blue", gap=8)
    band(s, [
        ("«نرمی فوری پس از رنگ‌بری» می‌تواند نشانهٔ خروج لیپید باشد، نه سلامت: مو سریع آب می‌گیرد و همان‌قدر سریع از دست می‌دهد.", 10.8, INK),
        ("اقدام فرمولی: آبرسان + فیلم محافظ + امولینت سبک، با حفظ pH ۴ تا ۵.", 10.4, MUTED),
    ], y=418, h=86)
    return s.save("solsolesmorat-khoruj-lipid.svg")


def fig04():
    s = Svg("چهار مسیر آسیب روی یک ساقه", "هر مسیر، امضای خود را می‌گذارد")
    items = [
        ("روز", ["افزایش تخلخل", "خروج لیپید", "افت درخشش"], "rose"),
        ("قلیایی", ["تورم ساقه", "بلند شدن پولک", "شکستن پیوند"], "plum"),
        ("حرارتی", ["حباب درونی", "سفیدی نقطه‌ای", "شکستگی موضعی"], "sand"),
        ("مکانیکی", ["مالش و شانه", "موخوره", "شکستگی سطحی"], "blue"),
    ]
    w, gap = 196, 14
    for i, (head, rows, pal) in enumerate(items):
        x = 820 - w - i * (w + gap)
        card(s, x, 104, w, 224, pal, head, rows, head_fs=13.0, row_fs=10.2)
    band(s, [
        ("ترکیب نشانگرها، مسیر غالب را نشان می‌دهد: تخلخل (اکسایشی)، سنگینی (قلیایی)، سفیدی نقطه‌ای (حرارتی)، موخورهٔ انتها (مکانیکی).", 10.6, INK),
    ], y=344, h=74)
    return s.save("chahar-masir-asib.svg")


def fig05():
    s = Svg("تخلخل در برابر شدت آسیب", "منحنی، نقطهٔ تصمیم را نشان می‌دهد")
    x0, y0, x1, y1 = 110, 330, 820, 120
    s.line(110, 120, 110, 330, MUTED, 1.2)
    s.line(110, 330, 830, 330, MUTED, 1.2)
    s.text(470, 352, "شدت آسیب تجمعی (رنگ‌بری، رنگ، حرارت، مکانیکی)", 10.4, MUTED, "middle")
    s.text(96, 226, "تخلخل", 10.4, MUTED, "middle")
    s.path("M 110 322 C 300 306 420 250 520 196 C 620 148 740 128 820 124", PAL["rose"][2], 2.6)
    for x, lab in ((300, "کم"), (520, "متوسط"), (720, "بالا")):
        s.line(x, 330, x, 336, MUTED, 1)
        s.text(x, 352 - 0, "", 10.0, MUTED, "middle") if False else None
    s.box(430, 168, 300, 66, PAL["sand"][0], PAL["sand"][1], rx=10)
    s.text(712, 194, "نقطهٔ تصمیم فرمولی", 11.4, PAL["sand"][2], "start", 22, maxw=270)
    s.text(712, 218, "پروتئین سبک دوره‌ای + فیلم محافظ", 10.2, INK, "start", 22, maxw=270)
    band(s, [
        ("در تخلخل کم، پروتئین بیشتر از نیاز اضافه می‌شود و شکنندگی می‌سازد؛ در تخلخل بالا، بی‌فیلم‌ماندن، شکستگی را تشدید می‌کند.", 10.8, INK),
        ("قاعدهٔ سنجش: تخلخل را با آزمون جذب رنگ و کشش مرطوب، ثبت کنید.", 10.4, MUTED),
    ], y=394, h=84)
    return s.save("nemodar-takhal-khol-vasib.svg")


def fig06():
    s = Svg("باز شدن و جمع شدن پولک با pH", "همان pH که نفوذ می‌دهد، آسیب هم می‌زند")
    pal_list = [("green", "pH ۴ تا ۵", "پولک جمع و صاف", "تورم کم، نفوذ کم، درخشش"),
                ("sand", "pH ۸ تا ۹", "پولک نیمه‌باز", "تعادل نفوذ و آسیب"),
                ("rose", "pH ۹٫۵ تا ۱۱", "پولک باز", "تورم شدید، خروج لیپید")]
    x = 60
    for pal, head, state, note in pal_list:
        light, mid, dark = PAL[pal]
        s.box(x, 104, 250, 220, light, mid)
        s.text(x + 238, 134, head, 13.0, dark, "start", 20, maxw=215)
        s.text(x + 238, 162, state, 11.4, INK, "start", 20, maxw=215)
        # dessin : 3 ecailles
        base = 250
        for i in range(3):
            xx = x + 210 - i * 62
            s.path(f"M {xx} {base} q -14 -26 -28 0 q 14 -6 28 0", dark, 2.2)
            s.path(f"M {xx} {base + 6} q -14 -26 -28 0 q 14 -6 28 0", dark, 2.2)
        for j, ln in enumerate(wrap(note, 210, 10.4)):
            s.text(x + 238, 300 + j * 16, ln, 10.4, INK, "start", 20, maxw=215)
        x += 262
    band(s, [
        ("مدیریت pH، کم‌هزینه‌ترین ابزار کاهش آسیب در کار روزانه است: در رنگ قلیایی، آسیب را بالا می‌برد و در مراقبت، پایین می‌آورد.", 10.6, INK),
    ], y=346, h=72)
    return s.save("baz-shodan-polk-ph.svg")


def fig07():
    s = Svg("اکسیدان و pH در رنگ دائم", "سه وظیفه، یک پیامد جانبی")
    bars(s, 470, 104, 390, 240, [
        ("اکسایش پیش‌ساز (رنگ)", 0.85),
        ("روشن‌سازی ملایم ملانین", 0.55),
        ("اکسایش جانبی کراتین", 0.45),
    ], pal="sand")
    card(s, 40, 104, 410, 240, "blue", "زنجیرهٔ رخداد در رنگ دائم", [
        "بالا رفتن pH و باز شدن پولک",
        "نفوذ پیش‌ساز و اکسیدان",
        "تشکُّل رنگ‌دانه در کورتکس",
        "اکسایش جانبی کراتین و لیپید",
        "آبکشی و اسیدی‌کردن نهایی",
    ], head_fs=12.4, row_fs=10.4)
    band(s, [
        ("هر «درجه روشن‌تر» در رنگ، هزینهٔ ساختاری دارد؛ نسبت اکسیدان، نخستین اهرم کاهش آسیب است.", 11.0, INK),
        ("«رنگ بدون آمونیاک» به‌معنای «بدون pH قلیایی» نیست.", 10.4, MUTED),
    ], y=360, h=84)
    return s.save("sakhtar-oksidan-ph.svg")


def fig08():
    s = Svg("مقایسهٔ سه خانوادهٔ احیاکننده", "کارآمدی، pH و ریسک")
    y = table(s, 40, 100, 820,
              ["خانواده", "مادهٔ نمونه", "pH کاری", "مکانیزم", "ریسک اصلی"],
              [["قلیایی قوی", "سدیم هیدروکسید", "۱۲ تا ۱۳", "هیدرولیز قلیایی پیوند", "سوختگی شیمیایی"],
               ["قلیایی میانه", "گوانیدین هیدروکسید", "۱۱ تا ۱۲", "باز آلی، کنترل بیشتر", "تحریک و شکنندگی"],
               ["احیا با تیول", "تیوگلیکولات آمونیوم", "۹ تا ۱۰", "احیای نوکلئوفیلی", "بوی تیول، تحریک"]],
              widths=[180, 200, 130, 170, 140], pal="blue", row_h=52)
    band(s, [
        ("هیچ‌کدام از این سه، برای استفادهٔ خانگی مناسب نیست: کنترل زمان، تهویه و تجهیزات ایمنی، شرط انجام است.", 11.0, INK),
        ("انتخاب، بده‌بستان میان کارآمدی و ریسک است؛ ملایم‌تر، بی‌خطرتر نیست.", 10.4, MUTED),
    ], y=y + 14, h=80)
    return s.save("moghaese-se-khanevadeh-ehya.svg")
# -*- coding: utf-8 -*-
# ---------------------------------------------------------------- figures 09-16


def fig09():
    s = Svg("سه محدودهٔ رفتاری مو در برابر گرما", "دمای بحرانی، عدد ثابت نیست")
    x0, x1 = 120, 820
    s.line(x0, 320, x1, 320, MUTED, 1.2)
    zones = [
        ("green", 120, 300, "تا حدود ۶۰ درجه", "تبخیر آب سطحی", "بدون آسیب ساختاری"),
        ("sand", 300, 300, "۶۰ تا ۱۲۰ درجه", "بازآرایی پیوند هیدروژنی", "شکل‌دهی برگشت‌پذیر"),
        ("rose", 300, 300, "بالای محدودهٔ بحرانی", "تغییر ساختاری و تبخیر داخلی", "آسیب برگشت‌ناپذیر"),
    ]
    x = 120
    widths = [180, 300, 220]
    for (pal, w, h, head, mid, foot), wd in zip(zones, widths):
        light, m, dark = PAL[pal]
        s.box(x, 150, wd, 150, light, m)
        s.text(x + wd - 10, 178, head, 11.8, dark, "start", 18, maxw=wd - 20)
        s.text(x + wd - 10, 206, mid, 10.4, INK, "start", 18, maxw=wd - 20)
        s.text(x + wd - 10, 254, foot, 10.2, MUTED, "start", 18, maxw=wd - 20)
        x += wd + 10
    s.text(470, 344, "افزایش دما و تعداد پاس", 10.4, MUTED, "middle")
    band(s, [
        ("آستانهٔ آسیب به رطوبت مو، تعداد پاس، ضخامت رشته و سابقهٔ شیمیایی وابسته است؛ معیار عملی، دستور سازندهٔ ابزار است.", 10.6, INK),
        ("موی خیس، در دمای پایین‌تری به محدودهٔ آسیب می‌رسد.", 10.4, MUTED),
    ], y=378, h=84)
    return s.save("manhani-dama-shishei.svg")


def fig10():
    s = Svg("موی حبابی در برابر موی سالم", "آسیب نقطه‌ای و برگشت‌ناپذیر")
    s.box(470, 104, 390, 230, "#ffffff", "#d9d2c6")
    s.text(846, 132, "موی سالم", 12.6, PAL["green"][2], "start", 24, maxw=360)
    s.path("M 500 220 Q 660 214 840 220", PAL["green"][1], 12)
    s.text(846, 268, "ساختار پیوسته، بازتاب یکنواخت", 10.4, INK, "start", 24, maxw=360)
    s.text(846, 292, "کشش فنری و شکست دیرهنگام", 10.4, INK, "start", 24, maxw=360)
    s.box(40, 104, 400, 230, "#ffffff", "#d9d2c6")
    s.text(418, 132, "موی حبابی", 12.6, PAL["rose"][2], "start", 24, maxw=370)
    s.path("M 70 220 Q 230 214 410 220", PAL["rose"][1], 12)
    for cx in (160, 250, 340):
        s.circle(cx, 218, 13, "#f6e7e2", PAL["rose"][2])
    s.text(418, 268, "حباب‌های درونی از تبخیر ناگهانی آب", 10.4, INK, "start", 24, maxw=370)
    s.text(418, 292, "نقطهٔ تمرکز تنش و شکستگی موضعی", 10.4, INK, "start", 24, maxw=370)
    band(s, [
        ("حباب درونی، ساختار کورتکس را می‌شکند؛ هیچ ماسک و سرمی آن را بازنمی‌سازد.", 11.0, INK),
        ("پیشگیری: اتو فقط روی موی کاملاً خشک، پاس کم و محافظ حرارتی سبک.", 10.4, MUTED),
    ], y=350, h=84)
    return s.save("mui-hababi-vs-salem.svg")


def fig11():
    s = Svg("هشت آزمون سنجش آسیب", "چهار آزمون کارگاهی، چهار آزمون تخصصی")
    craft = [
        ("green", "۱. کشش مرطوب", ["فنریت و تعادل"]),
        ("green", "۲. اصطکاک", ["لیزخوری، مقیاس ۱ تا ۵"]),
        ("green", "۳. شمارش شکستگی", ["۱۰ پاس در ۴ ناحیه"]),
        ("green", "۴. درخشش تصویری", ["عکس با نور ثابت"]),
    ]
    lab = [
        ("blue", "۵. استحکام کششی", ["نیرو و ازدیاد طول"]),
        ("blue", "۶. پروتئین آزادشده", ["روش رنگی یا طیفی"]),
        ("blue", "۷. جذب رنگ", ["شاخص تخلخل"]),
        ("blue", "۸. تصویربرداری", ["پولک، ترک، حباب"]),
    ]
    w, gap = 196, 14
    for i, (pal, head, rows) in enumerate(craft):
        x = 820 - w - i * (w + gap)
        card(s, x, 96, w, 150, pal, head, rows, head_fs=11.0, row_fs=9.8)
    for i, (pal, head, rows) in enumerate(lab):
        x = 820 - w - i * (w + gap)
        card(s, x, 254, w, 150, pal, head, rows, head_fs=11.0, row_fs=9.8)
    band(s, [
        ("بدون نمونهٔ شاهد، شرایط ثابت و ارزیابی کور، هیچ نتیجه‌ای قابل استناد نیست.", 11.0, INK),
        ("رطوبت نسبی محیط را در هر آزمون ثبت کنید؛ کشش و وز به آن وابسته‌اند.", 10.4, MUTED),
    ], y=416, h=80)
    return s.save("hasht-azmoon-sanjesh.svg")


def fig12():
    s = Svg("سه سطح بازسازی", "واقعی، مشروط و نوظهور")
    steps = [
        ("سطح ۱ — پوشش سطحی", "فیلم سبک روی کوتیکول؛ اثر: صافی و لیزخوری تا شست‌وشوی بعدی"),
        ("سطح ۲ — پیوند سطحی و پرکننده", "واکنش سطحی و تقویت کوتیکول؛ اثر: چند شست‌وشو تا چند هفته"),
        ("سطح ۳ — بازسازی درون‌ساختاری", "فناوری پیوند‌ساز؛ نوظهور، شواهد انسانی محدود"),
    ]
    ladder(s, 60, 104, 780, 280, steps, pal="green", gap=8)
    band(s, [
        ("ادعای درست برای سطح ۱ و ۲: «صافی و کاهش شکستگی». ادعای ساختاری برای سطح ۳، نیازمند شاهد ساختاری است.", 10.8, INK),
        ("کراتین ازدست‌رفتهٔ کورتکس، از بیرون جایگزین نمی‌شود: اندازهٔ مولکول، سد کوتیکول و ماهیت آسیب.", 10.4, MUTED),
    ], y=396, h=84)
    return s.save("se-sath-bazsazi.svg")


def fig13():
    s = Svg("معماری فرمول پس از آسیب", "ترتیب فازها، تصمیم اصلی است")
    items = [
        ("پایه", ["آب دیونیزه", "پانتنول", "سدیم PCA"]),
        ("آبرسان", ["گلیسرین", "بتائین", "طبق اقلیم"]),
        ("سطح", ["پلیمر کاتیونی", "پپتید کوچک", "پروتئین سبک"]),
        ("فیلم", ["VP/VA", "PVP", "امولینت سبک"]),
        ("پایان", ["اسید تا pH ۳٫۸ تا ۴٫۵", "نگه‌دارنده", "ثبت pH و ویسکوزیته"]),
    ]
    chain(s, 104, 214, items, pals=("blue", "green", "sand", "plum", "rose"), w=152, gap=14)
    band(s, [
        ("پپتید و نگه‌دارنده زیر ۴۰ درجه افزوده می‌شوند؛ pH، پایان‌کار است، نه شروع.", 11.0, INK),
        ("پنج فرمول فصل ۱۱، همه بر پایهٔ همین معماری ساخته شده‌اند.", 10.4, MUTED),
    ], y=336, h=84)
    return s.save("memari-formool-pas-asib.svg")


def fig14():
    s = Svg("تصمیم درمان پس از رنگ‌بری", "شدت روشن‌سازی، پروتکل را تعیین می‌کند")
    y = table(s, 40, 100, 820,
              ["سطح روشن‌سازی", "آسیب", "محصول اصلی", "بسامد", "پرهیز"],
              [["ملایم (۱ تا ۲ درجه)", "متوسط", "شامپوی ملایم pH ۴٫۵ و فیلم سبک", "هر شست‌وشو", "pH بالا"],
               ["متوسط (۳ تا ۴ درجه)", "بالا", "ماسک بازسازی سطحی pH ۴٫۵", "هفتگی", "حرارت، پروتئین سنگین"],
               ["شدید (۵ درجه و بیشتر)", "بسیار بالا", "کرم پیوندساز pH ۳٫۸ و سرم محافظ", "۱ تا ۲ بار هفته", "رنگ‌بری مجدد"]],
              widths=[190, 90, 250, 130, 160], pal="sand", row_h=56)
    band(s, [
        ("فاصلهٔ ۷۲ ساعت بدون شست‌وشو و بدون حرارت، در همهٔ سه سطح ثابت است.", 11.0, INK),
        ("پس از سه نوبت رنگ‌بری روی یک ناحیه، احتمال شکستگی جهش می‌کند.", 10.4, MUTED),
    ], y=y + 14, h=80)
    return s.save("jadval-tasmim-darman-rangbari.svg")


def fig15():
    s = Svg("پنجرهٔ pH: کارآمدی در برابر تحریک", "کم‌هزینه‌ترین ابزار کنترل آسیب")
    rows = [
        ("زیر ۳", 0.95, "صاف‌کردن قوی سطح", "تحریک بالا؛ توصیه نمی‌شود"),
        ("۳٫۵ تا ۴٫۵", 0.35, "کارآمدی خوب", "تحریک کم تا متوسط"),
        ("۴٫۵ تا ۵٫۵", 0.2, "کارآمدی مناسب", "تحریک کم"),
        ("بیش از ۹", 0.85, "ویژهٔ مداخلهٔ تخصصی", "ریسک سوختگی شیمیایی"),
    ]
    s.box(40, 100, 820, 250, "#ffffff", "#d9d2c6")
    y = 128
    for rng, val, eff, risk in rows:
        s.text(846, y + 18, rng, 11.6, INK, "start", 24, maxw=120)
        s.box(120, y + 6, 420, 14, "#f1ece4", "#e6e0d6", rx=6)
        bw = max(420 * val, 10)
        s.box(540 - bw, y + 6, bw, 14, PAL["rose"][1] if val > 0.6 else PAL["green"][1],
              PAL["rose"][2] if val > 0.6 else PAL["green"][2], rx=6)
        s.text(560, y + 18, eff, 10.4, INK, "start", 20, maxw=160)
        s.text(560, y - 2, "", 10.0, MUTED, "start", 20) if False else None
        s.text(120, y + 40, risk, 10.0, MUTED, "start", 20, maxw=400)
        y += 56
    band(s, [
        ("برای محصولات خانگی پس از آسیب، محدودهٔ ۳٫۵ تا ۵ هدف است؛ پایین‌تر از ۳٫۵ نیازمند توجیه فنی و آزمون تحریک است.", 10.6, INK),
    ], y=366, h=70)
    return s.save("ph-marz-tahrik.svg")


def fig16():
    s = Svg("نقشهٔ تصمیم چهار هفته‌ای پس از آسیب شدید", "بازگشت تدریجی و محافظت‌شده به روتین")
    weeks = [
        ("green", "هفتهٔ ۱", ["توقف عوامل شیمیایی", "شست‌وشوی pH ۴ تا ۵", "آبرسان سبک"]),
        ("sand", "هفتهٔ ۲", ["افزودن فیلم و امولینت", "آزمون‌های کارگاهی", "بدون حرارت داغ"]),
        ("blue", "هفتهٔ ۳", ["یک نوبت پروتئین سبک", "ثبت نتایج آزمون", "پرهیز از تکرار"]),
        ("plum", "هفتهٔ ۴", ["تصمیم درصدها و بسامد", "کوتاه‌کردن انتها", "بازگشت کنترل‌شده"]),
    ]
    x = 60
    for i, (pal, head, rows) in enumerate(weeks):
        card(s, x, 104, 190, 234, pal, head, rows, head_fs=13.0, row_fs=9.8)
        if i < 3:
            s.arrow(x + 194, 221, x + 214, 221)
        x += 218
    band(s, [
        ("بدون ثبت عکس و عدد، «حس بهتر» نتیجهٔ انتظار است، نه نتیجهٔ فرمول.", 11.2, INK),
        ("پس از هفتهٔ چهارم، بازگشت به روتین پرسابقه، بزرگ‌ترین خطر است.", 10.4, MUTED),
    ], y=364, h=84)
    return s.save("naghsheh-tasmim-chahar-hafte-asib.svg")


if __name__ == "__main__":
    for f in (fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08,
              fig09, fig10, fig11, fig12, fig13, fig14, fig15, fig16):
        print(f())
