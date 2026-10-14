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
OUT = "/home/user/plateforme-formulation-fa/content/livres/mo-farfari-mojad-fa/images/svg"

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
    s = Svg("مقطع ساقه: موی صاف در برابر موی فرفری", "تفاوت ساختاری، ریشهٔ تفاوت رفتار است")
    # panneau droit : sécante droite
    s.box(470, 104, 390, 250, "#ffffff", "#d9d2c6")
    s.text(848, 132, "موی صاف", 13.0, PAL["green"][2], "start", 24, maxw=360)
    s.path("M 500 300 Q 660 296 840 300", PAL["green"][1], 3.0)
    s.circle(660, 300, 34, "#ffffff", PAL["green"][2])
    s.text(660, 306, "دایرهٔ", 10.4, PAL["green"][2], "middle")
    s.text(660, 320, "متقارن", 10.4, PAL["green"][2], "middle")
    s.text(848, 344, "توزیع متقارن پیوندها، سطح یکنواخت‌تر", 10.4, INK, "start", 24, maxw=360)
    # panneau gauche : sécante frisée
    s.box(40, 104, 400, 250, "#ffffff", "#d9d2c6")
    s.text(418, 132, "موی فرفری", 13.0, PAL["plum"][2], "start", 24, maxw=370)
    s.path("M 400 250 q -26 -34 -52 0 q -26 34 -52 0 q -26 -34 -52 0 q -26 34 -52 0 "
           "q -26 -34 -52 0 q -26 34 -52 0", PAL["plum"][1], 3.0)
    s.box(58, 300, 340, 40, PAL["plum"][0], PAL["plum"][1], rx=8)
    s.text(386, 326, "مقطع بیضوی و نامتقارن؛ توزیع نامتقارن پیوندها", 10.4, PAL["plum"][2],
           "start", 20, maxw=320)
    band(s, [
        ("مقطع بیضوی، سطح ناهموارتر و تمرکز تنش در محل خمش، سه عامل شکنندگی بیشتر موی مجعد است.", 11.2, INK),
        ("هیچ محصولی این ساختار را تغییر نمی‌دهد؛ هدف، سازگاری با ساختار است.", 10.8, MUTED),
    ], y=372, h=96)
    return s.save("maghta-saghe-saf-farfari.svg")


def fig02():
    s = Svg("پیوندها و پیچش", "چهار پیوند، با نقش‌های متفاوت در موی مجعد")
    items = [
        ("دی‌سولفید", ["قوی‌ترین پیوند", "حساس به احیا و رنگ‌بری"]),
        ("یونی", ["وابسته به pH", "کلید ماندگاری محصول"]),
        ("هیدروژنی", ["وابسته به رطوبت", "شکل موقت را می‌سازد"]),
        ("آب‌گریز", ["لایهٔ چربی سطح", "با شویندهٔ قوی می‌رود"]),
    ]
    chain(s, 104, 220, items, pals=("green", "sand", "blue", "rose"), w=196, gap=14)
    band(s, [
        ("پیوند یونی و هیدروژنی، شکل موقت را می‌سازند؛ همان چیزی که با آب و pH تغییر می‌کند.", 11.2, INK),
        ("پیوند دی‌سولفید فقط با شیمی تخصصی تغییر می‌کند — و محصول Leave-in به آن دسترسی ندارد (فصل ۱۳).", 10.8, MUTED),
    ], y=352, h=100)
    return s.save("taviz-payvandha-pich.svg")


def fig03():
    s = Svg("نقشهٔ الگوهای فرفری", "از موج باز تا زیگزاگ: طیفی، نه دسته‌های جدا")
    labels = [("موج‌دار", "موج باز و کشیده", "green"),
              ("فرفری", "حلقه‌های مشخص", "sand"),
              ("فرفری تنگ", "حلقهٔ تنگ و کشسان", "blue"),
              ("زیگزاگ", "پیچش تند و شکننده", "rose")]
    x = 60
    for i, (name, desc, pal) in enumerate(labels):
        light, mid, dark = PAL[pal]
        s.box(x, 108, 190, 240, light, mid)
        s.text(x + 178, 140, name, 13.0, dark, "start", 20, maxw=164)
        amp = 14 + i * 7
        s.path(f"M {x + 168} 230 q -{amp} -{amp * 1.4} -{amp * 2} 0 "
               f"q -{amp} {amp * 1.4} -{amp * 2} 0 q -{amp} -{amp * 1.4} -{amp * 2} 0 "
               f"q -{amp} {amp * 1.4} -{amp * 2} 0", dark, 2.4)
        for j, line in enumerate(wrap(desc, 150, 10.2)):
            s.text(x + 178, 300 + j * 16, line, 10.2, INK, "start", 20, maxw=164)
        x += 197
    band(s, [
        ("دسته‌بندی عددی بازار (۲a تا ۴c) ابزار گفت‌وگوی آموزشی است، نه طبقه‌بندی علمی؛ در این کتاب از چهار خانوادهٔ توصیفی استفاده می‌شود.", 10.8, INK),
    ], y=368, h=72)
    return s.save("naghsheh-olgohaye-farfari.svg")


def fig04():
    s = Svg("تعادل رطوبت و پروتئین", "دو کفهٔ یک ترازو: کمبود و انباشت، دو روی یک سکه‌اند")
    s.box(52, 108, 360, 240, PAL["blue"][0], PAL["blue"][1])
    s.text(400, 140, "کمبود پروتئین", 13.4, PAL["blue"][2], "start", 24, maxw=330)
    for i, t in enumerate(["موی شل و بی‌بازگشت", "کشش بدون فنریت", "مخصوص تخلخل بالا"]):
        s.text(400, 176 + i * 26, "• " + t, 10.8, INK, "start", 24, maxw=330)
    s.text(400, 262, "راه‌حل", 11.6, PAL["blue"][2], "start", 24, maxw=330)
    for i, t in enumerate(["پروتئین سبک دوره‌ای", "آزمون کشش مرطوب پیش از هر نوبت"]):
        s.text(400, 288 + i * 24, "• " + t, 10.6, INK, "start", 24, maxw=330)

    s.box(488, 108, 360, 240, PAL["rose"][0], PAL["rose"][1])
    s.text(836, 140, "انباشت پروتئین", 13.4, PAL["rose"][2], "start", 24, maxw=330)
    for i, t in enumerate(["سختی و کاهش انعطاف", "خشکی پس از خشک‌شدن", "افت تعریف فر"]):
        s.text(836, 176 + i * 26, "• " + t, 10.8, INK, "start", 24, maxw=330)
    s.text(836, 262, "راه‌حل", 11.6, PAL["rose"][2], "start", 24, maxw=330)
    for i, t in enumerate(["توقف پروتئین دو تا چهار هفته", "آبرسان و فیلم سبک"]):
        s.text(836, 288 + i * 24, "• " + t, 10.6, INK, "start", 24, maxw=330)

    s.line(450, 104, 450, 352, "#d9d2c6", 2, dash="6 6")
    band(s, [
        ("پروتئین، چاشنی است نه غذای اصلی: مقدار کم و دوره‌ای، به تعادل کمک می‌کند.", 11.2, INK),
        ("نشانهٔ انباشت، همیشه با آزمون کشش مرطوب و یک‌متغیری تأیید شود.", 10.6, MUTED),
    ], y=372, h=96)
    return s.save("tarazou-abresan-protein.svg")


def fig05():
    s = Svg("مکانیزم لیزخوری", "چهار منبع، یک حس: عبور آسان انگشت از موی خیس")
    rows = [
        ("پلیمر کاتیونی", "کاهش اصطکاک سطح", "Polyquaternium-10 · Guar کاتیونی", "green"),
        ("سورفکتانت کاتیونی", "نرمی و بازکردن گره", "BTMS · Cetrimonium Chloride", "sand"),
        ("امولینت و الکل چرب", "پوشش سطح، حس مخملی", "Cetearyl Alcohol · استرهای سبک", "blue"),
        ("pH اسیدی", "جمع‌شدن پولک‌ها", "اسید سیتریک · لاکتیک (۴ تا ۵)", "plum"),
    ]
    y = 108
    for name, eff, ex, pal in rows:
        light, mid, dark = PAL[pal]
        s.box(40, y, 820, 52, light, mid, rx=10)
        s.text(846, y + 32, name, 12.0, dark, "start", 24, maxw=200)
        s.text(636, y + 32, eff, 11.0, INK, "start", 20, maxw=200)
        s.text(412, y + 32, ex, 10.2, MUTED, "start", 20, maxw=300)
        y += 60
    band(s, [
        ("لیزخوری در موی خیس سنجیده می‌شود، چون بیشترین آسیب مکانیکی همان‌جا رخ می‌دهد.", 11.2, INK),
    ], y=372, h=68)
    return s.save("mekanizm-lizkhori.svg")


def fig06():
    s = Svg("وز در برابر رطوبت نسبی", "دو مسئلهٔ متفاوت با دو سرنوشت متفاوت")
    x0, x1 = 90, 820
    s.line(x0, 150, x0, 330, MUTED, 1.2)
    s.line(x0, 330, x1, 330, MUTED, 1.2)
    labels = [(30, "۳۰٪"), (45, "۴۵٪"), (60, "۶۰٪"), (75, "۷۵٪"), (90, "۹۰٪")]
    for i, (rh, lab) in enumerate(labels):
        px = x0 + i * (x1 - x0) / (len(labels) - 1)
        s.line(px, 330, px, 338, MUTED, 1)
        s.text(px, 356, lab, 10.4, MUTED, "middle")
        s.text(px, 374, "رطوبت نسبی", 9.4, MUTED, "middle") if i == 2 else None
    # courbe frizz (monte avec l'humidité)
    s.path("M 90 300 C 250 290 350 250 460 210 C 570 170 700 140 820 132", PAL["rose"][2], 2.6)
    s.text(830, 128, "فریزوز با رطوبت بالا", 10.8, PAL["rose"][2], "start", 20, maxw=200)
    # courbe statique (monte quand l'humidité baisse)
    s.path("M 90 140 C 250 150 350 200 460 240 C 570 280 700 300 820 310", PAL["blue"][2], 2.6)
    s.text(830, 314, "الکتریسیتهٔ ساکن در هوای خشک", 10.8, PAL["blue"][2], "start", 20, maxw=220)
    band(s, [
        ("در اقلیم مرطوب، مسئلهٔ غالب فریزوز است و درمان آن فیلم و روش خشک‌کردن؛ در هوای خشک، الکتریسیتهٔ ساکن و درمان آن پلیمر کاتیونی است.", 10.8, INK),
        ("قاعدهٔ آزمون: هر ادعای ضدوز، باید رطوبت نسبی آزمون را ذکر کند.", 10.4, MUTED),
    ], y=392, h=84)
    return s.save("nemodar-vaz-rotubat.svg")


def fig07():
    s = Svg("ساختار فیلم ژل (کاستینگ)", "فیلم باید نگه دارد و بعد، به‌راحتی بشکند")
    y = 112
    layers = [
        ("green", "سطح ساقه", ["پولک و سطح ناهموار", "بار منفی سطح"]),
        ("blue", "لایهٔ چسبنده", ["پلیمر کاتیونی", "چسبندگی به سطح"]),
        ("sand", "شبکهٔ فیلم‌ساز", ["VP/VA و PVP", "نگه‌داشتن حلقه‌ها"]),
        ("plum", "لایهٔ نرم‌کننده", ["امولینت سبک", "شکستن نرم فیلم"]),
        ("rose", "نتیجه", ["تعریف تا روز ۲ و ۳", "شکستن با فشار ملایم دست"]),
    ]
    for pal, name, rows in layers:
        light, mid, dark = PAL[pal]
        s.box(140, y, 620, 56, light, mid, rx=10)
        s.text(746, y + 34, name, 12.0, dark, "start", 24, maxw=180)
        s.text(600, y + 34, " · ".join(rows), 10.6, INK, "start", 20, maxw=420)
        y += 62
    band(s, [
        ("فیلم سخت، وز را کوتاه‌مدت می‌خواباند اما ترک می‌خورد؛ فیلم انعطاف‌پذیر، تعریف را زنده نگه می‌دارد.", 11.0, INK),
        ("ثبات قوی به‌معنای سختی نیست: ژل خوب، در لمس می‌شکند و با فشار ملایم نرم می‌شود.", 10.6, MUTED),
    ], y=428, h=76)
    return s.save("sakhtar-film-jel.svg")


def fig08():
    s = Svg("مقایسهٔ پنج فرمول موی مجعد", "یک صفحه، پنج معماری")
    items = [
        ("green", "۱. نرم‌کنندهٔ آبکشی", ["pH ۴٫۵", "BTMS + الکل چرب", "لیزخوری سبک"]),
        ("sand", "۲. کرم Leave-in", ["pH ۵٫۰", "گلیسرین + کاتیونی", "آبرسانی و ضدوز"]),
        ("blue", "۳. ژل متوسط", ["pH ۴٫۵", "VP/VA ۳٪", "تعریف روزانه"]),
        ("plum", "۴. ژل قوی مرطوب", ["pH ۴٫۵", "VP/VA ۵٪ + PVP", "ماندگاری چندروزه"]),
        ("rose", "۵. ماسک آبرسان", ["pH ۵٫۰", "گلیسرین ۴٪ + BTMS", "آبرسانی هفتگی"]),
    ]
    w, gap = 152, 15
    for i, (pal, head, rows) in enumerate(items):
        x = 820 - w - i * (w + gap)
        card(s, x, 104, w, 232, pal, head, rows, head_fs=10.4, row_fs=9.4)
    band(s, [
        ("در همهٔ پنج فرمول، چهار الزام ثابت: پچ تست ۲۴ ساعته، سقف مقرراتی از مرجع رسمی بازار، پرهیز از ادعای ترمیم ساختاری و تغییر الگوی فر و رویش، و توقف در پوست تحریک‌شده.", 10.4, INK),
        ("pH هدف در همه، ۴٫۵ تا ۵ است.", 10.2, MUTED),
    ], y=352, h=104)
    return s.save("moghaese-panj-formool-farfari.svg")
# -*- coding: utf-8 -*-
# ---------------------------------------------------------------- figures 09-16


def fig09():
    s = Svg("روتین روز شست‌وشو", "شش گام، با کمترین تماس دست")
    steps = [
        ("۱. خیس‌کردن کامل", "آب ولرم، اشباع کامل رشته — کمترین فشار دست"),
        ("۲. شامپوی ملایم", "فقط پوست سر؛ ساقه با کف جاری شسته می‌شود"),
        ("۳. نرم‌کننده", "از میانه تا انتها؛ باز کردن گره با انگشت"),
        ("۴. آبکشی جزئی", "بخشی از نرم‌کننده روی ساقه می‌ماند"),
        ("۵. Leave-in و ژل", "Scrunching از پایین به بالا"),
        ("۶. پارچه / دیفیوزر", "جذب آب، سپس هوای خنک با آشفتگی کم"),
    ]
    ladder(s, 60, 104, 780, 330, steps, pal="green", gap=8)
    band(s, [
        ("هدف، حداقل تماس با مو در حالت نیمه‌خشک است؛ همان مرحله‌ای که آسیب‌پذیری بیشترین حد است.", 10.8, INK),
    ], y=448, h=56)
    return s.save("rotin-roz-shushteshu.svg")


def fig10():
    s = Svg("فیلم یا نرم و سبک؟", "انتخاب باید با اقلیم، نه با توصیهٔ عمومی")
    items = [
        ("blue", "هوای خشک (زیر ۴۰٪)", ["گلیسرین کم", "بتائین + پانتنول", "فیلم سبک"]),
        ("green", "هوای متوسط (۴۰–۶۵٪)", ["آبرسان متعادل", "فیلم متوسط", "تعریف پایدار"]),
        ("rose", "هوای مرطوب (بالای ۶۵٪)", ["گلیسرین کمتر", "فیلم قوی‌تر", "ضدوز و ضد افت"]),
    ]
    w, gap = 252, 24
    for i, (pal, head, rows) in enumerate(items):
        x = 820 - w - i * (w + gap)
        card(s, x, 104, w, 250, pal, head, rows, head_fs=12.0, row_fs=11.0)
    band(s, [
        ("تنظیم یک متغیر در هر نوبت، تنها راه فهمیدن پاسخ موی خودتان است.", 11.0, INK),
        ("ثبت رطوبت نسبی در آزمون، ادعا را قابل دفاع می‌کند.", 10.4, MUTED),
    ], y=372, h=96)
    return s.save("film-ya-narm-sabok.svg")


def fig11():
    s = Svg("تصمیم لایه‌بندی", "چهار پرسش پیش از افزودن هر لایه")
    qs = [
        ("۱. هدف", "آبرسانی، تعریف، ضدوز یا ماندگاری؟", "green"),
        ("۲. لایهٔ موجود", "kram + ژل کافی است؟", "sand"),
        ("۳. ترتیب", "آب → کاتیونی → آبرسان → فیلم", "blue"),
        ("۴. مقدار", "کمتر از دوز قبلی، به‌عنوان آزمون", "rose"),
    ]
    w, gap = 192, 16
    for i, (head, body, pal) in enumerate(qs):
        x = 820 - w - i * (w + gap)
        card(s, x, 104, w, 226, pal, head, [body], head_fs=12.0, row_fs=11.0)
    band(s, [
        ("هرچه لایه بیشتر، احتمال سنگینی، افت تعریف و فولیکولیت بیشتر است.", 11.2, INK),
        ("قاعدهٔ عملی: در هر نوبت، فقط یک متغیر را تغییر دهید.", 10.6, MUTED),
    ], y=348, h=100)
    return s.save("tasmim-layebandi.svg")


def fig12():
    s = Svg("شکن، شکست، سازگاری", "سه منبع، سه راه‌حل")
    rs = [
        ("دست یا شانهٔ نادرست", ["شکستگی مکانیکی", "شانه در حالت اشباع، انگشت در گره"], "green"),
        ("اصطکاک در نیمه‌خشکی", ["باز شدن و موخوره", "کاهش تماس، پارچهٔ نرم، ساتن"], "blue"),
        ("انباشت پروتئین یا الکل", ["خشکی و شکنندگی", "بازبینی فرمول، آبرسان بدون الکل"], "rose"),
    ]
    w, gap = 250, 22
    for i, (head, rows, pal) in enumerate(rs):
        x = 820 - w - i * (w + gap)
        card(s, x, 104, w, 226, pal, head, rows, head_fs=12.0, row_fs=10.4)
    band(s, [
        ("بیشترین آسیب موی مجعد، در نیمه‌خشکی رخ می‌دهد؛ نه در شست‌وشو.", 11.2, INK),
    ], y=348, h=72)
    return s.save("shekan-shekanesh-sazgari.svg")


def fig13():
    s = Svg("زمان، دما و pH", "سه متغیر، سه محدودهٔ مطلوب")
    items = [
        ("green", "pH فرمول", ["۴ تا ۵", "برای بیشتر فرمول‌ها", "پایین‌تر: تحریک"]),
        ("sand", "دمای ساخت", ["۶۵ تا ۷۵ درجه", "فاز چرب و ذوب‌کردن", "فعال‌ها زیر ۴۰ درجه"]),
        ("blue", "وقت شامپو", ["۱ تا ۴ بار هفته", "بر پایهٔ پوست سر؛ نه ساقه", "کاهش شست‌وشو با Co-wash"]),
    ]
    w, gap = 252, 24
    for i, (pal, head, rows) in enumerate(items):
        x = 820 - w - i * (w + gap)
        card(s, x, 104, w, 244, pal, head, rows, head_fs=12.4, row_fs=10.8)
    band(s, [
        ("دمای ابزار، عدد ثابت ندارد؛ دستور سازندهٔ ابزار و تحمل موی خودتان معیار است.", 11.0, INK),
    ], y=364, h=72)
    return s.save("zaman-dama-ph.svg")


def fig14():
    s = Svg("چرخهٔ ایمنی و ارجاع", "شش گام از آزمون تا مرز مسئولیت")
    steps = [
        ("۱. پچ تست ۲۴ ساعته", "پیش از نخستین مصرف، روی ساعد یا پشت گوش"),
        ("۲. مصرف آزمایشی", "مقدار کم، یک متغیر در هر نوبت"),
        ("۳. پایش", "قرمزی، خارش، سوزش، جوش، شورهٔ زرد"),
        ("۴. توقف", "در هر واکنش: مصرف را متوقف کنید"),
        ("۵. ارزیابی", "یادداشت نشانه‌ها و محصول مصرف‌شده"),
        ("۶. ارجاع", "خارش و قرمزی بیش از ۷۲ ساعت، جوش، ترشح، ریزش ناحیه‌ای"),
    ]
    ladder(s, 60, 104, 780, 330, steps, pal="rose", gap=8)
    band(s, [
        ("واکنش، نشانهٔ پاک‌سازی پوست سر نیست؛ واکنش، دستور توقف است.", 11.0, INK),
    ], y=448, h=56)
    return s.save("charkheh-imani-erja.svg")


def fig15():
    s = Svg("قیف ادعا", "از ادعا به آزمون، و از آزمون به برچسب")
    y = 108
    stages = [
        ("green", "ادعای مجاز", "لیزخوری · گره‌گشایی آسان · کاهش وز و الکتریسیتهٔ ساکن"),
        ("sand", "ادعای مرزی مشروط", "تعریف بیشتر · ماندگاری چندروزه — نیازمند روش و شرایط"),
        ("rose", "ادعای ممنوع", "ترمیم ساختاری · تغییر دائمی الگوی فر · رویش مو"),
    ]
    for pal, head, body in stages:
        light, mid, dark = PAL[pal]
        s.box(360, y, 400, 74, light, mid, rx=12)
        s.box(780, y + 14, 16, 46, mid, dark, rx=6)
        s.text(748, y + 32, head, 12.6, dark, "start", 24, maxw=380)
        s.text(748, y + 54, body, 10.2, INK, "start", 24, maxw=380)
        s.box(120, y + 14, 16, 46, mid, dark, rx=6)
        y += 86
    band(s, [
        ("هر ادعای عددی باید به آزمون با روش مشخص ارجاع دهد: رطوبت نسبی، مقدار محصول، وضعیت نمونه.", 10.4, INK),
        ("بدون روش و شرط، هر عدد وعده است، نه نتیجه.", 10.2, MUTED),
    ], y=372, h=94)
    return s.save("ghif-edaa.svg")


def fig16():
    s = Svg("نقشهٔ تصمیم چهار هفته‌ای", "شخصی‌سازی روتین با تغییر یک‌متغیری")
    weeks = [
        ("green", "هفتهٔ ۱", ["تثبیت روتین پایه", "عکس روز ۰ و ۱", "ارزیابی حسی ۱ تا ۵"]),
        ("sand", "هفتهٔ ۲", ["تغییر یک متغیر", "نسبت فیلم‌ساز", "همان شرایط عکس"]),
        ("plum", "هفتهٔ ۳", ["آزمون دو شرایط رطوبتی", "روز خشک و روز مرطوب", "ثبت وز و ماندگاری"]),
        ("blue", "هفتهٔ ۴", ["تصمیم نهایی درصدها", "ترتیب لایه‌ها", "جدول تصمیم"]),
    ]
    x = 60
    for i, (pal, head, rows) in enumerate(weeks):
        card(s, x, 104, 190, 244, pal, head, rows, head_fs=13.0, row_fs=9.8)
        if i < 3:
            s.arrow(x + 194, 226, x + 214, 226)
        x += 218
    band(s, [
        ("بدون ثبت عکس و عدد، «حس بهتر» نتیجهٔ انتظار است، نه فرمول.", 11.2, INK),
        ("رطوبت نسبی محیط را در هر آزمون یادداشت کنید؛ وز و زمان خشک‌شدن به آن وابسته‌اند.", 10.4, MUTED),
    ], y=372, h=90)
    return s.save("naghsheh-tasmim-chahar-hafte.svg")


if __name__ == "__main__":
    for f in (fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08,
              fig09, fig10, fig11, fig12, fig13, fig14, fig15, fig16):
        print(f())
