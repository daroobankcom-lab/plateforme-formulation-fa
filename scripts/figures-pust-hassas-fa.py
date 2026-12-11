#!/usr/bin/env python3
"""Figures originales de «پوست حساس و قرمزی» — bibliothèque de primitives.

Chaque figure est décrite par une fonction qui compose un SVG 900×520 (ou plus
haut si besoin) avec la police Vazirmatn, puis l'écrit dans
content/livres/pust-hassas-fa/images/svg/<nom>.svg.

Les primitives restent volontairement simples (rect, circle, line, path, text)
parce que scripts/svg_figure.py les reconstruit ensuite en PDF avec
insert_htmlbox : c'est ce qui garantit le bon rendu du persan (liaisons,
ordre RTL) dans le PDF final.
"""
from __future__ import annotations

import math
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "content/livres/pust-hassas-fa/images/svg"

INK = "#1f2f28"
INK2 = "#4a5c54"
MUTE = "#6d7d75"
LINE = "#c9d4cc"
BG = "#faf7f2"
GREEN = "#2f6b45"
GREEN_L = "#e8f1ea"
RED = "#a4432c"
RED_L = "#f8ece7"
GOLD = "#8a5a12"
GOLD_L = "#f6efdd"
BLUE = "#2d5b7a"
BLUE_L = "#eaf0f5"
PLUM = "#6b3f5e"
PLUM_L = "#f3ecf1"

HEAD = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
    'height="{h}" font-family="Vazirmatn, Tahoma, sans-serif">\n'
    '<title>{title}</title>\n'
    f'<rect width="{{w}}" height="{{h}}" fill="{BG}"/>\n'
)


class Fig:
    def __init__(self, w: int, h: int, title: str):
        self.w, self.h, self.title = w, h, title
        self.parts: list[str] = []

    # -- helpers -------------------------------------------------------
    def raw(self, s: str):
        self.parts.append(s)

    def title_block(self, t: str, sub: str = "", y: int = 34):
        self.raw(f'<text direction="rtl" x="{self.w//2}" y="{y}" font-size="21" '
                 f'text-anchor="middle" fill="{INK}" font-weight="bold">{t}</text>')
        if sub:
            self.raw(f'<text direction="rtl" x="{self.w//2}" y="{y+23}" font-size="12" '
                     f'text-anchor="middle" fill="{MUTE}">{sub}</text>')

    def rect(self, x, y, w, h, fill="none", stroke=LINE, sw=1, rx=8, dash=None, op=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        o = f' fill-opacity="{op}"' if op is not None else ""
        self.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
                 f'fill="{fill}"{o} stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def circle(self, cx, cy, r, fill=GREEN, stroke="none", sw=1, op=None):
        o = f' fill-opacity="{op}"' if op is not None else ""
        self.raw(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" '
                 f'stroke="{stroke}" stroke-width="{sw}"{o}/>')

    def line(self, x1, y1, x2, y2, stroke=LINE, sw=1.4, dash=None, marker=False):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        m = ' marker-end="url(#ar)"' if marker else ""
        self.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
                 f'stroke-width="{sw}"{d}{m}/>')

    def path(self, d, fill="none", stroke=INK, sw=1.4, dash=None, marker=False, op=None):
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        mk = ' marker-end="url(#ar)"' if marker else ""
        o = f' fill-opacity="{op}"' if op is not None else ""
        self.raw(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"'
                 f'{ds}{mk}{o}/>')

    def text(self, x, y, t, size=12.5, fill=INK2, anchor="start", weight="normal", lh=None):
        lh = lh or round(size * 1.45, 1)
        w = "bold" if weight in ("bold", True, 800, "800") else "normal"
        self.raw(f'<text direction="rtl" x="{x}" y="{y}" font-size="{size}" '
                 f'text-anchor="{anchor}" fill="{fill}" font-weight="{w}" '
                 f'line-height="{lh}">{t}</text>')

    def chip(self, x, y, w, h, label, fill, stroke, size=11.5, color=None):
        self.rect(x, y, w, h, fill=fill, stroke=stroke, rx=h / 2)
        self.text(x + w / 2, y + h / 2 + size * 0.36, label, size=size,
                  fill=color or stroke, anchor="middle")

    def arrow(self, x1, y1, x2, y2, stroke=MUTE, sw=1.5, dash=None, head=6.0):
        """Trait + tête de flèche dessinée (les marqueurs SVG ne sont pas rendus
        par svg_figure.py, donc on trace le triangle nous-mêmes)."""
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1.0
        ux, uy = dx / L, dy / L
        bx, by = x2 - ux * head, y2 - uy * head
        self.line(x1, y1, bx + ux * 0.5, by + uy * 0.5, stroke=stroke, sw=sw, dash=dash)
        px, py = -uy * head * 0.45, ux * head * 0.45
        self.raw(f'<polygon points="{x2:.1f},{y2:.1f} {bx+px:.1f},{by+py:.1f} '
                 f'{bx-px:.1f},{by-py:.1f}" fill="{stroke}" stroke="{stroke}" stroke-width="0.5"/>')

    def svg(self) -> str:
        defs = ('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" '
                'markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
                f'<path d="M0,0 L10,5 L0,10 z" fill="{MUTE}"/></marker></defs>\n')
        head = HEAD.format(w=self.w, h=self.h, title=self.title)
        head = head.replace(f'<rect width="{self.w}" height="{self.h}" fill="{BG}"/>',
                            f'<rect width="{self.w}" height="{self.h}" fill="{BG}"/>')
        return (head + defs + "\n".join(self.parts) + "\n</svg>\n")

    def save(self, name: str):
        OUT.mkdir(parents=True, exist_ok=True)
        p = OUT / f"{name}.svg"
        p.write_text(self.svg(), encoding="utf-8")
        return p


# ---------------------------------------------------------------- 1-1
def f_sakhtar():
    f = Fig(900, 600, "ساختار سد پوستی: آجر و ملات، سه‌گانهٔ لیپیدی و پیامد آسیب")
    f.title_block("سد پوستی: آجر و ملات", "کراتینوسیت آجر است، لیپید میان‌سلولی ملات؛ آب از ملات بیرون می‌رود نه از آجر")
    # healthy
    f.rect(470, 88, 392, 326, fill=GREEN_L, stroke="#9dc4ab")
    f.text(842, 116, "سد سالم", 15, GREEN, weight="bold")
    f.text(842, 138, "ملات پیوسته · تبخیر کم · نفوذ کنترل‌شده", 11.5, INK2)
    for row in range(4):
        for col, w in enumerate((84, 84, 84, 56)):
            x = 498 + col * 95
            y = 162 + row * 44
            f.rect(x, y, w, 32, fill="#cfe3d3", stroke="#8ab39a", rx=5, sw=0.9)
    f.text(842, 350, "غشاء لیپیدی یکنواخت (ملات کامل)", 11.5, INK2)
    f.arrow(618, 400, 618, 366, stroke=GREEN)
    f.text(640, 402, "TEWL پایین · تحمل بالا", 11, GREEN)
    # damaged
    f.rect(38, 88, 392, 330, fill=RED_L, stroke="#d9a79a")
    f.text(408, 116, "سد آسیب‌دیده", 15, RED, weight="bold")
    f.text(408, 138, "فاصلهٔ آجرها · تبخیر زیاد · نفوذ محرک", 11.5, "#8a5a4c")
    import random
    random.seed(3)
    for row in range(4):
        x = 62 + row * 6
        while x < 396:
            w = random.uniform(48, 78)
            gap = random.choice((6, 9, 14, 20))
            h = 32 - random.choice((0, 0, 4))
            y = 162 + row * 44 + random.choice((0, 0, 3))
            f.rect(x, y, min(w, 398 - x), h, fill="#f0cfc2", stroke="#c98d7c", rx=5, sw=0.9)
            x += w + gap
    for cx in (120, 205, 300, 370):
        f.arrow(cx, 158, cx, 132, stroke=RED, sw=1.6)
    f.text(398, 430, "ورود محرک", 10.5, RED)
    f.arrow(196, 400, 196, 366, stroke=RED)
    f.text(260, 402, "TEWL بالا · سوزش · قرمزی", 11, RED)
    # bottom: three lipids
    f.text(852, 476, "سه‌گانهٔ لیپیدی میان‌سلولی: سنگ‌بنای ملات", 12.5, INK, weight="bold")
    items = [("سرامیدها", "۴۵–۵۰٪", GREEN, GREEN_L),
             ("کلسترول", "۲۵٪", BLUE, BLUE_L),
             ("اسید چرب آزاد", "۱۰–۱۵٪", GOLD, GOLD_L)]
    x = 620
    for lab, pct, col, bg in items:
        f.rect(x - 168, 486, 168, 58, fill=bg, stroke=col, rx=9, sw=1.1)
        f.text(x - 12, 512, lab, 12, col, weight="bold")
        f.text(x - 12, 534, pct, 12, col)
        x -= 182
    f.line(38, 498, 862, 498, stroke=LINE, sw=0.8)
    f.text(852, 560, "انحراف نسبت (کمبود سرامید یا کلسترول) ترمیم را کند می‌کند", 10.5, MUTE)
    return f.save("sakhtar-seporsh")


# ---------------------------------------------------------------- 1-2
def f_saramid():
    f = Fig(900, 500, "نسبت سه‌گانهٔ لیپیدی و اثر انحراف بر بازده ترمیم")
    f.title_block("نسبت فیزیولوژیک سه‌گانهٔ لیپیدی", "نسبت مولی سرامید : کلسترول : اسید چرب آزاد در اپیدرم سالم")
    f.rect(60, 96, 780, 120, fill="#ffffff", stroke=LINE)
    segs = [("سرامید", 0.47, GREEN, GREEN_L), ("کلسترول", 0.25, BLUE, BLUE_L),
            ("اسید چرب آزاد", 0.13, GOLD, GOLD_L), ("سایر لیپیدها", 0.15, MUTE, "#eef0ee")]
    x = 78
    for lab, v, col, bg in segs:
        w = 744 * v
        f.rect(x, 140, w, 46, fill=col, stroke=col, rx=4, sw=0.8, op=0.82)
        f.text(x + w / 2, 170, f"{lab} {int(round(v*100))}٪", 12.5, "#ffffff" if v > 0.2 else INK, anchor="middle")
        x += w
    f.text(820, 118, "ترکیب مرجع", 12.5, INK, weight="bold")
    # deviation cards
    cases = [
        ("کمبود سرامید", "سرامید ۲۵٪ · نسبت ۱:۲", "بازده ترمیم ۳۰–۴۰٪ کمتر؛ TEWL بالاتر", RED, RED_L, 0.30),
        ("کمبود کلسترول", "کلسترول ۸٪", "امولسیون ناپایدار در لایهٔ شاخی؛ ترمیم کند", GOLD, GOLD_L, 0.22),
        ("نسبت متعادل", "۱ : ۰٫۹ : ۰٫۸", "بیشترین بازده ترمیم در مدل‌های برون‌تنی", GREEN, GREEN_L, 0.47),
    ]
    y = 244
    for name, sub, eff, col, bg, bar in cases:
        f.rect(60, y, 780, 70, fill=bg, stroke=col, rx=10, sw=1)
        f.text(820, y + 28, name, 13.5, col, weight="bold")
        f.text(820, y + 50, sub, 11.5, INK2)
        f.rect(300, y + 20, 300, 12, fill="#ffffff", stroke=LINE, rx=6, sw=0.6)
        f.rect(600 - 300 * 1.0 + 0, y + 20, 300, 12, fill="#ffffff", stroke="none", rx=6)
        f.rect(600 - 300 * bar, y + 20, 300 * bar, 12, fill=col, stroke="none", rx=6, op=0.75)
        f.text(292, y + 31, "بازده نسبی", 10.5, MUTE, anchor="end")
        f.text(300, y + 58, eff, 11, INK2)
        y += 82
    f.text(60, 480, "نسبت‌ها از مدل‌های بازسازی سد و مطالعات ترکیب لیپید لایهٔ شاخی؛ مقادیر گرد شده‌اند.", 9.8, MUTE)
    return f.save("tarkib-saramid")


# ---------------------------------------------------------------- 2-1
def f_tarikhche():
    f = Fig(900, 540, "پوست حساس: از تعریف اجماعی تا دو مسیر افزایش گزارش‌ها")
    f.title_block("از توصیف تا تعریف", "پوست حساس یک تشخیص نیست؛ یک سندرم با معیارهای بالینی و آزمون‌های تحریکی است")
    # timeline
    f.line(70, 210, 830, 210, stroke=LINE, sw=2)
    pts = [("۱۹۷۷", "اولین توصیف «پوست حساس» در ادبیات درماتولوژی", 90),
           ("۲۰۰۱", "پیشنهاد نخستین آزمون‌های حسی استاندارد", 300),
           ("۲۰۱۴", "معیار اجماعی و تعریف عملیاتی", 510),
           ("۲۰۲۰→", "پژوهش‌های نوروژنیک و میکروبیوم", 720)]
    for i, (yr, lab, x) in enumerate(pts):
        f.circle(x, 210, 8, fill=GREEN if i % 2 == 0 else GOLD, stroke="#ffffff", sw=2)
        f.text(x, 186, yr, 14, INK, anchor="middle", weight="bold")
        f.text(x, 240 if i % 2 == 0 else 290, lab, 11.5, INK2, anchor="middle")
        if i % 2:
            f.line(x, 218, x, 264, stroke=LINE, sw=0.7, dash="2 2")
    # two routes
    f.rect(70, 320, 348, 186, fill=BLUE_L, stroke=BLUE, rx=12)
    f.text(398, 350, "مسیر ۱ — افزایش واقعی واکنش‌پذیری", 13, BLUE, weight="bold")
    for i, t in enumerate(["سد لیپیدی ناقص و TEWL بالاتر",
                           "آستانهٔ پایین‌تر پایانه‌های عصبی (TRPV1)",
                           "التهاب خفیف پایدار و میکروبیوم نامتعادل"]):
        f.text(392, 380 + i * 26, "• " + t, 11.5, INK2)
    f.text(392, 470, "نتیجه: واکنش به محصولات ملایم هم دیده می‌شود", 11, BLUE)
    f.rect(482, 320, 348, 186, fill=GOLD_L, stroke=GOLD, rx=12)
    f.text(810, 350, "مسیر ۲ — افزایش آگاهی و مصرف محصول", 13, GOLD, weight="bold")
    for i, t in enumerate(["دسترسی گسترده به محصولات فعال",
                           "ادعای «ملایم» بدون آزمون تحمل",
                           "بازاریابی و خودتشخیصی در شبکه‌های اجتماعی"]):
        f.text(804, 380 + i * 26, "• " + t, 11.5, INK2)
    f.text(804, 470, "نتیجه: شیوع گزارش‌شده بالا می‌رود، نه لزوماً بیماری", 11, GOLD)
    f.arrow(450, 300, 244, 316, stroke=BLUE)
    f.arrow(450, 300, 656, 316, stroke=GOLD)
    f.text(450, 505, "هر دو مسیر هم‌زمان کار می‌کنند؛ تفکیک آن‌ها تصمیم درمانی و فرمولاسیون را عوض می‌کند.", 10.5, MUTE, anchor="middle")
    return f.save("tarikhche-va-sheyu")


# ---------------------------------------------------------------- 2-2
def f_khatere():
    f = Fig(900, 520, "افتراق پوست حساس، تحریک، آلرژی و رزاسه بر پایهٔ زمان پاسخ")
    f.title_block("افتراق چهار وضعیت در یک نگاه", "زمان پاسخ، وابستگی به دوز و نیاز به آزمون، سه محور تفکیک")
    cols = ["پوست حساس", "درماتیت تحریکی", "آلرژی تماسی", "رزاسه"]
    xs = [640, 470, 300, 130]
    heads = [GREEN, GOLD, RED, PLUM]
    f.rect(60, 92, 780, 44, fill="#eef2ee", stroke=LINE, rx=6)
    f.text(844, 120, "شاخص", 12.5, INK, weight="bold")
    for x, c, col in zip(xs, cols, heads):
        f.text(x + 80, 120, c, 12.5, col, anchor="middle", weight="bold")
    rows = [
        ("زمان پاسخ", ["دقیقه تا ساعت", "دقیقه تا ساعت", "۲۴–۷۲ ساعت", "دقیقه (فلاش)"]),
        ("وابستگی به دوز", ["بله، آستانه‌ای", "بله، خطی", "خیر، حتی مقدار کم", "بله برای محرک"]),
        ("محل ضایعه", ["صورت، محدود", "هر جا تماس دارد", "هر جا تماس دارد", "مرکز صورت"]),
        ("نیاز به آزمون", ["آزمون حسی", "تست مصرف", "پچ تست", "معاینهٔ بالینی"]),
        ("پاسخ به پرهیز", ["کامل و سریع", "کامل در ۱–۲ هفته", "کامل در ۲–۴ هفته", "ناقص"]),
    ]
    y = 136
    for lab, vals in rows:
        f.rect(60, y, 780, 62, fill="#ffffff" if (y // 62) % 2 else "#fbfcfb", stroke=LINE, rx=0, sw=0.6)
        f.text(844, y + 36, lab, 11.8, INK, weight="bold")
        for x, v in zip(xs, vals):
            f.text(x + 80, y + 36, v, 11.2, INK2, anchor="middle")
        y += 62
    f.rect(60, 136, 780, 310, fill="none", stroke=LINE, rx=6, sw=0.8)
    f.text(60, 480, "زمان پاسخ ستون فقرات تفکیک است: واکنش فوری بدون خارش و پوسته، به نفع حساسیت یا رزاسه است.", 10.5, MUTE)
    return f.save("khatere-afraghi")


# ---------------------------------------------------------------- 3-1
def f_asab():
    f = Fig(900, 540, "مسیر عصب‌های حسی پوست: از محرک تا CGRP، مادهٔ P و قرمزی")
    f.title_block("از پایانهٔ عصبی تا قرمزی", "نوروپپتیدها واسطهٔ گشاد شدن مویرگ و التهاب نوروژنیک هستند")
    # skin layers
    f.rect(60, 220, 780, 46, fill="#f7dfd4", stroke="none")  # epidermis
    f.rect(60, 266, 780, 150, fill="#f3d3c6", stroke="none")  # dermis
    f.text(830, 240, "اپیدرم", 11.5, "#8a5a4c")
    f.text(830, 300, "درم", 11.5, "#8a5a4c")
    # nerve fiber
    f.path("M700 420 C640 380 600 340 560 300 C520 260 470 250 420 236 C380 226 330 232 290 236",
           stroke="#5a4a7a", sw=2.6)
    for i in range(6):
        x = 690 - i * 62
        f.line(x, 410 - i * 14, x - 8, 392 - i * 14, stroke="#5a4a7a", sw=1.2)
    f.rect(196, 208, 120, 40, fill="#e9e3f2", stroke="#5a4a7a", rx=8)
    f.text(256, 233, "پایانهٔ آزاد", 11.5, "#4a3a6a", anchor="middle")
    # triggers
    for x, lab in ((700, "UV"), (790, "گرما"), (610, "اسید")):
        f.chip(x - 30, 150, 62, 26, lab, "#f6efdd", GOLD, 10.5)
        f.arrow(x, 176, x, 206, stroke=GOLD, sw=1.2, head=5)
    # neurons -> CGRP
    f.rect(296, 330, 330, 150, fill="#ffffff", stroke="#5a4a7a", rx=10)
    f.text(608, 354, "آبشار نوروژنیک", 12, "#4a3a6a", weight="bold")
    steps = ["CGRP → گشاد شدن مویرگ و قرمزی",
             "مادهٔ P → خارش و جذب ماست‌سل",
             "TRPV1 → حساسیت پایدار به گرما"]
    for i, line in enumerate(steps):
        f.text(600, 384 + i * 32, line, 9.4, PLUM)
    f.arrow(290, 400, 250, 250, stroke="#5a4a7a")
    # vessel dilation
    f.path("M80 380 C160 360 220 400 300 378", stroke="#c9736a", sw=4)
    f.circle(120, 380, 7, fill="#d98a80", stroke="none", op=0.7)
    f.circle(180, 372, 5, fill="#d98a80", stroke="none", op=0.6)
    f.text(92, 452, "مویرگ گشاد و نشت‌پذیر", 11, "#a4432c")
    f.text(450, 510, "این مسیر توضیح می‌دهد چرا قرمزی پوست حساس با گرما و استرس تشدید می‌شود و چرا آرام‌کننده‌ها اثر موقت دارند.", 10.5, MUTE, anchor="middle")
    return f.save("asab-hassi")


# ---------------------------------------------------------------- 4-1
def f_sad_lipid():
    f = Fig(900, 540, "مقایسهٔ سد سالم و آسیب‌دیده و سهم سه‌گانهٔ لیپیدی در ترمیم")
    f.title_block("سد سالم در برابر سد آسیب‌دیده", "سه‌گانهٔ لیپیدی، فیزیولوژی سد را بازسازی می‌کند؛ فقط «چربی» کافی نیست")
    # left: healthy
    f.rect(60, 92, 380, 200, fill=GREEN_L, stroke="#9dc4ab", rx=10)
    f.text(424, 118, "سد سالم", 14, GREEN, weight="bold")
    for i in range(7):
        f.rect(78 + i * 51, 140, 44, 30, fill="#cfe3d3", stroke="#8ab39a", rx=4, sw=0.8)
        f.rect(84 + i * 51, 174, 44, 30, fill="#cfe3d3", stroke="#8ab39a", rx=4, sw=0.8)
        f.rect(78 + i * 51, 208, 44, 30, fill="#cfe3d3", stroke="#8ab39a", rx=4, sw=0.8)
    for i in range(6):
        f.line(78 + i * 51 + 22, 132, 78 + i * 51 + 22, 118, stroke=GREEN, sw=1.2)
    f.text(424, 268, "TEWL ۵–۱۰ g/m²/h · pH ۴٫۸ · آب لایهٔ شاخی ۲۵٪", 10.8, INK2)
    # right: damaged
    f.rect(460, 92, 380, 200, fill=RED_L, stroke="#d9a79a", rx=10)
    f.text(824, 118, "سد آسیب‌دیده", 14, RED, weight="bold")
    import random
    random.seed(11)
    for row in range(3):
        x = 476
        while x < 812:
            w = random.uniform(34, 46)
            gap = random.choice((4, 10, 18))
            f.rect(x, 140 + row * 34, min(w, 816 - x), 28, fill="#f0cfc2", stroke="#c98d7c", rx=4, sw=0.8)
            x += w + gap
    for cx in (520, 600, 690, 760):
        f.arrow(cx, 128, cx, 152, stroke=RED)
    f.text(824, 268, "TEWL ۲۵–۴۰ g/m²/h · pH ۵٫۸ · آب ۱۵٪", 10.8, INK2)
    # repair bar
    f.text(450, 330, "سهم هر جزء در بازسازی سد", 13, INK, anchor="middle", weight="bold")
    comps = [("سرامید (NP/AP/EOP)", 0.42, GREEN),
             ("کلسترول", 0.28, BLUE),
             ("اسید چرب آزاد (لینولئیک)", 0.20, GOLD),
             ("فیزیولوژیک باقی‌مانده (فسفولیپید، شیمیایی)", 0.10, MUTE)]
    y = 350
    for lab, v, col in comps:
        f.text(840, y + 16, lab, 11.5, INK2)
        f.rect(180, y + 4, 620, 20, fill="#ffffff", stroke=LINE, rx=10, sw=0.5)
        f.rect(800 - 620 * v, y + 4, 620 * v, 20, fill=col, stroke="none", rx=10, op=0.78)
        f.text(166, y + 19, f"{int(v*100)}٪", 11.5, col, anchor="end", weight="bold")
        y += 40
    f.text(60, 520, "بازسازی سد به نسبت نیاز دارد، نه به مقدار: افزودن یک جزء تنها، نسبت را بیشتر به هم می‌زند.", 10.5, MUTE)
    return f.save("sad-lipid-tarkib")


# ---------------------------------------------------------------- 5-1
def f_rotubat():
    f = Fig(900, 520, "تعادل آب، لیپید و pH و اثر شست‌وشوی گرم")
    f.title_block("سه تعادل در پوست سالم و واکنش‌پذیر", "شست‌وشوی گرم هر سه تعادل را هم‌زمان جابه‌جا می‌کند")
    # triangle diagram
    cx, cy, r = 290, 300, 120
    verts = [(cx, cy - r), (cx - r * 0.87, cy + r * 0.5), (cx + r * 0.87, cy + r * 0.5)]
    labs = [("آب", "NMF ۲۰–۳۵٪"), ("لیپید", "سرامید/کلسترول/FA"), ("pH", "۴٫۵–۵٫۵")]
    cols = [BLUE, GOLD, GREEN]
    f.path(f"M{verts[0][0]} {verts[0][1]} L{verts[1][0]} {verts[1][1]} L{verts[2][0]} {verts[2][1]} Z",
           stroke=LINE, sw=1.2, fill="#ffffff")
    for (x, y), (lab, sub), col in zip(verts, labs, cols):
        f.circle(x, y, 34, fill=col, stroke="#ffffff", sw=2, op=0.18)
        f.circle(x, y, 34, fill="none", stroke=col, sw=1.4)
        f.text(x, y - 2, lab, 14, col, anchor="middle", weight="bold")
        f.text(x, y + 16, sub, 9.5, INK2, anchor="middle")
    f.text(cx, cy + 8, "تعادل", 12, MUTE, anchor="middle")
    f.text(cx, cy + 28, "سه‌گانه", 12, MUTE, anchor="middle")
    # water temp panel
    f.rect(520, 130, 320, 290, fill="#ffffff", stroke=LINE, rx=12)
    f.text(824, 160, "دمای آب شست‌وشو", 12.5, INK, weight="bold")
    temps = [("آب سرد", "≤ ۲۵°", "حذف کم چربی · حس ناخوشایند", BLUE, 0.25),
             ("آب ولرم", "۳۲–۳۴°", "کمترین اثر بر سه تعادل", GREEN, 0.55),
             ("آب گرم", "≥ ۴۰°", "حذف چربی · TEWL بالاتر · قرمزی", RED, 0.92)]
    y = 182
    for lab, t, eff, col, bar in temps:
        f.text(824, y + 14, lab, 11.8, col, weight="bold")
        f.text(824, y + 32, t, 10.5, INK2)
        f.rect(540, y + 6, 180, 12, fill="#f2f4f2", stroke="none", rx=6)
        f.rect(720 - 180 * bar, y + 6, 180 * bar, 12, fill=col, stroke="none", rx=6, op=0.7)
        f.text(824, y + 62, eff, 10.2, INK2)
        y += 82
    # arrows
    f.arrow(430, 240, 500, 220, stroke=MUTE, dash="3 3")
    f.text(60, 180, "کاهش آب", 11, BLUE)
    f.text(60, 200, "→ خشکی و کشیدگی", 10.5, INK2)
    f.text(60, 380, "افزایش pH", 11, GREEN)
    f.text(60, 400, "→ فعال شدن آنزیم‌های تخریب‌کننده", 10.5, INK2)
    f.text(450, 490, "شویندهٔ ملایم، pH نزدیک ۵٫۵ و آب ولرم: سه تصمیم ساده با اثر اندازه‌گیری‌شدنی بر TEWL.", 10.5, MUTE, anchor="middle")
    return f.save("rotubat-va-keshidigi")


# ---------------------------------------------------------------- 6-1
def f_tashkhis():
    f = Fig(900, 580, "درخت تشخیص افتراقی قرمزی: چهار مسیر")
    f.title_block("قرمزی پوست: چهار مسیر، چهار تصمیم", "زمان پاسخ نخستین ابزار تفکیک است: دقیقه، ساعت، روز یا هفته")
    f.chip(350, 92, 200, 40, "قرمزی صورت یا بدن", "#ffffff", INK, 12.5)
    f.arrow(450, 132, 450, 156, stroke=INK, sw=1.6)
    f.chip(330, 158, 240, 34, "زمان پاسخ و الگوی تکرار؟", GOLD_L, GOLD, 11.5)
    branches = [
        ("عصبی-عروقی", "دقیقه", "فلاش، سوزش، گرما", "رزاسه · حساسیت عروقی", PLUM, PLUM_L, 640),
        ("التهابی", "ساعت تا روز", "پوسته، خارش، خشکی", "درماتیت تماسی · اگزما", RED, RED_L, 450),
        ("ساختاری", "همیشگی", "نازکی، رگ‌های ریز", "پیری · آسیب سد", GOLD, GOLD_L, 260),
        ("رنگدانه‌ای", "هفته‌ها", "تیره‌شدن پس از التهاب", "PIH · ملاسما", BLUE, BLUE_L, 70),
    ]
    for name, t, sign, dx, col, bg, x in branches:
        f.rect(x, 220, 160, 110, fill=bg, stroke=col, rx=10)
        f.text(x + 80, 246, name, 12.5, col, anchor="middle", weight="bold")
        f.text(x + 80, 268, "زمان: " + t, 10.5, INK2, anchor="middle")
        f.text(x + 80, 292, sign, 9.8, INK2, anchor="middle")
        f.text(x + 80, 314, dx, 9.5, col, anchor="middle")
        f.path(f"M450 192 C450 206 {x+80} 200 {x+80} 218", stroke=col, sw=1.3)
        f.arrow(x + 80, 330, x + 80, 356, stroke=col, sw=1.2)
    # decisions row
    f.rect(70, 356, 760, 70, fill="#ffffff", stroke=LINE, rx=10)
    dec = ["آرام‌کننده + پرهیز", "حذف ماده + پچ تست",
           "بازسازی سد + ضدآفتاب", "ضدآفتاب + درمان"]
    for i, d in enumerate(dec):
        f.text(770 - i * 180, 396, d, 10.2, INK2, anchor="middle")
    f.rect(70, 450, 760, 90, fill=RED_L, stroke=RED, rx=10)
    f.text(810, 478, "پرچم‌های قرمز: ارجاع فوری", 12, RED, weight="bold")
    flags = ["تورم یک‌طرفهٔ صورت", "تاول و زخم", "درگیری چشم", "تب یا درد شدید"]
    for i, fl in enumerate(flags):
        f.text(810 - i * 190, 508, "■ " + fl, 10.5, RED)
    f.text(60, 566, "هر شاخه یک آزمون و یک تصمیم دارد؛ اگر دو شاخه هم‌زمان فعال‌اند، اول شاخهٔ التهابی را درمان کنید.", 10, MUTE)
    return f.save("tashkhis-afraghi")


# ---------------------------------------------------------------- 7-1
def f_masire_eltehab():
    f = Fig(900, 520, "از نفوذ محرک تا آبشار التهابی و ظهور نشانه")
    f.title_block("آبشار التهاب در پوست حساس", "چهار ایستگاه: نفوذ، شناسایی ایمنی، ترشح واسطه، نشانهٔ بالینی")
    steps = [
        ("۱. نفوذ", "اختلال سد → عبور محرک و آلرژن", BLUE, BLUE_L),
        ("۲. شناسایی", "TLR و سلول‌های لانگرهانس → NF-κB", GOLD, GOLD_L),
        ("۳. ترشح", "IL-1α، IL-6، TNF-α، IL-8", RED, RED_L),
        ("۴. نشانه", "قرمزی، خارش، پوسته، سوزش", PLUM, PLUM_L),
    ]
    x = 62
    for i, (h, t, col, bg) in enumerate(steps):
        f.rect(x, 110, 178, 120, fill=bg, stroke=col, rx=10)
        f.text(x + 158, 140, h, 13, col, weight="bold")
        f.text(x + 158, 168, t, 10.5, INK2)
        if i < 3:
            f.arrow(x + 178, 170, x + 200, 170, stroke=MUTE, sw=1.6)
        x += 208
    # feedback loop
    f.path("M790 240 C790 300 700 300 620 300 L160 300 C90 300 90 250 90 236",
           stroke=RED, sw=1.4, dash="4 3")
    f.text(450, 292, "حلقهٔ تقویت: التهاب، سد را بیشتر تخریب می‌کند", 11, RED, anchor="middle")
    # mediators table
    f.rect(62, 330, 780, 120, fill="#ffffff", stroke=LINE, rx=10)
    f.text(822, 356, "واسطه", 11.5, INK, weight="bold")
    f.text(620, 356, "اثر اصلی", 11.5, INK, weight="bold")
    f.text(360, 356, "نشانهٔ بالینی", 11.5, INK, weight="bold")
    rows = [("IL-1α", "فعال‌سازی کراتینوسیت", "قرمزی، حساسیت"),
            ("TNF-α", "جذب سلول ایمنی", "تورم، گرمی"),
            ("IL-8", "جذب نوتروفیل", "پوست‌ریزی خفیف"),
            ("هیستامین/مادهٔ P", "خارش و گشادی عروق", "خارش، فلاش")]
    for i, (a, b, c) in enumerate(rows):
        y = 380 + i * 20
        f.text(822, y, a, 10.5, INK2)
        f.text(620, y, b, 10.3, INK2)
        f.text(360, y, c, 10.3, INK2)
    f.text(62, 486, "مداخله در ایستگاه ۱ (بازسازی سد) همیشه مؤثرتر از سرکوب نشانه در ایستگاه ۴ است.", 10.5, MUTE)
    return f.save("masire-eltehab")


# ---------------------------------------------------------------- 8-1
def f_aftab():
    f = Fig(900, 540, "تصمیم‌گیری ضدآفتاب در پوست مستعد قرمزی")
    f.title_block("ضدآفتاب برای پوست واکنش‌پذیر", "نوع فیلتر، SPF/UVA-PF، بافت و روش مصرف؛ چهار تصمیم پیاپی")
    # decision flow
    f.chip(330, 92, 240, 38, "پوست مستعد قرمزی و سوزش", "#ffffff", INK, 12)
    f.arrow(450, 130, 450, 152)
    f.chip(300, 154, 300, 36, "سوزش فوری با ضدآفتاب شیمیایی؟", GOLD_L, GOLD, 11)
    f.arrow(450, 190, 280, 216, stroke=GREEN)
    f.arrow(450, 190, 620, 216, stroke=BLUE)
    f.text(268, 208, "بله", 10.5, GREEN, anchor="end")
    f.text(632, 208, "خیر", 10.5, BLUE)
    # mineral branch
    f.rect(80, 216, 300, 150, fill=GREEN_L, stroke=GREEN, rx=10)
    f.text(356, 242, "مسیر معدنی", 12.5, GREEN, weight="bold")
    for i, t in enumerate(["اکسید روی ۱۰–۲۰٪ یا TiO₂", "بافت کرمی و بدون الکل",
                           "SPF 30–50 · UVA-PF ≥ ۱۰", "مناسب پوست آسیب‌دیده و کودکان"]):
        f.text(350, 268 + i * 24, "• " + t, 10.5, INK2)
    # hybrid branch
    f.rect(520, 216, 300, 150, fill=BLUE_L, stroke=BLUE, rx=10)
    f.text(796, 242, "مسیر ترکیبی/آلی", 12.5, BLUE, weight="bold")
    for i, t in enumerate(["فیلترهای بزرگ‌مولکول (Tinosorb، Mexoryl)", "بدون اکسی‌بنزون و اکتینوکسات",
                           "بافت سبک برای روزمره", "تست تحمل روی نیم‌صورت"]):
        f.text(790, 268 + i * 24, "• " + t, 10.5, INK2)
    # application panel
    f.rect(80, 388, 740, 108, fill="#ffffff", stroke=LINE, rx=10)
    f.text(796, 414, "روش مصرف تعیین‌کنندهٔ SPF واقعی است", 12, INK, weight="bold")
    apps = [("۲ mg/cm²", "معادل یک بند انگشت برای صورت"), ("۲ ساعت", "تجدید پس از تعریق و شست‌وشو"),
            ("۱۵ دقیقه", "پیش از مواجههٔ مستقیم"), ("۳۶۵ روز", "حتی در روزهای ابری")]
    for i, (a, b) in enumerate(apps):
        x = 750 - i * 180
        f.text(x, 446, a, 13, GOLD, anchor="middle", weight="bold")
        f.text(x, 470, b, 9.6, INK2, anchor="middle")
    f.text(60, 524, "پایهٔ معدنی کمترین تحریک را دارد؛ اما هیچ ضدآفتابی بدون مصرف کافی محافظت نمی‌کند.", 10.5, MUTE)
    return f.save("afatab-hassas")


# ---------------------------------------------------------------- 9-1
def f_moharrek():
    f = Fig(900, 540, "نقشهٔ چهار خانوادهٔ محرک پوست حساس")
    f.title_block("چهار خانوادهٔ محرک", "مسیر اثر، نشانهٔ غالب و راه حذف یا جایگزینی")
    fams = [
        ("شیمیایی", "سورفکتانت، اسید، الکل، نگهدارنده", "سوزش و خشکی فوری", RED, RED_L,
         ["شویندهٔ قوی (SLS)", "AHA/BHA با pH پایین", "الکل denat"]),
        ("فیزیکی", "مالش، لیف، حرارت، آب گرم", "قرمزی و سوزش مکانیکی", GOLD, GOLD_L,
         ["اسکراب دانه‌ای", "برس و لیف", "ماسک حرارتی"]),
        ("ایمنی", "آلرژن تماسی: عطر، نیکل، لانولین", "تأخیری ۲۴–۷۲ ساعت", PLUM, PLUM_L,
         ["عطر و اسانس", "نگهدارندهٔ آزادکنندهٔ فرمالدهید", "رنگ‌ها"]),
        ("زیستی", "میکروبیوم نامتعادل، pH بالا", "تشدید التهاب پایدار", BLUE, BLUE_L,
         ["شویندهٔ pH بالا", "استفادهٔ طولانی از آنتی‌بیوتیک موضعی", "آب سخت"]),
    ]
    x = 62
    for name, src, sign, col, bg, ex in fams:
        f.rect(x, 110, 190, 300, fill=bg, stroke=col, rx=12)
        f.text(x + 170, 140, name, 14, col, weight="bold")
        f.text(x + 170, 170, src, 9.8, INK2)
        f.line(x + 12, 184, x + 178, 184, stroke=col, sw=0.7)
        f.text(x + 170, 206, "نشانهٔ غالب", 9.6, MUTE)
        f.text(x + 170, 224, sign, 10.2, col)
        for i, e in enumerate(ex):
            f.text(x + 170, 258 + i * 24, "• " + e, 9.8, INK2)
        f.rect(x + 14, 350, 162, 34, fill="#ffffff", stroke=col, rx=8, sw=0.8)
        f.text(x + 95, 372, "حذف / جایگزینی", 9.8, col, anchor="middle")
        x += 208
    f.text(450, 450, "بار محرک تجمعی است: چهار محرک کوچک هم‌زمان، بیشتر از یک محرک بزرگ سد را می‌شکنند.", 11, INK, anchor="middle")
    f.text(450, 500, "هر بار فقط یک متغیر را عوض کنید؛ وگرنه نمی‌دانید کدام حذف، اثر داد.", 10.2, MUTE, anchor="middle")
    return f.save("moharrekha")


# ---------------------------------------------------------------- 10-1
def f_mavad_faalin():
    f = Fig(900, 540, "اثر تجمعی مواد فعال بر سد: از تحمل به تحریک")
    f.title_block("بار تجمعی مواد فعال", "چهار مرحله از تحمل کامل تا آسیب سد؛ هر مرحله نشانهٔ خود را دارد")
    stages = [
        ("تحمل", "بدون نشانه", "TEWL پایه، pH ۴٫۸", GREEN, 0.18),
        ("تحریک خفیف", "سوزش گذرا", "قرمزی موقت ۱۰–۳۰ دقیقه", GOLD, 0.42),
        ("تحریک آشکار", "قرمزی و پوسته", "TEWL ۲۵–۴۰", RED, 0.70),
        ("آسیب سد", "درد، ترشح، التهاب", "TEWL > ۴۰، کاهش pH buffer", PLUM, 0.95),
    ]
    # curve
    pts = []
    for i in range(101):
        t = i / 100
        # cumulative load axis -> irritation
        val = 1 / (1 + math.exp(-(t - 0.55) * 9))
        pts.append((70 + t * 760, 400 - val * 250))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    f.rect(70, 130, 760, 280, fill="#ffffff", stroke=LINE, rx=8)
    f.path(d, stroke=INK, sw=2.2)
    for i, (name, sign, metric, col, lvl) in enumerate(stages):
        y = 400 - (1 / (1 + math.exp(-(lvl - 0.55) * 9))) * 250
        x = 70 + lvl * 760
        f.circle(x, y, 6.5, fill=col, stroke="#ffffff", sw=1.6)
        f.text(x, y - 18 if i % 2 == 0 else y + 30, name, 11.5, col, anchor="middle", weight="bold")
        f.text(x, y - 4 if i % 2 == 0 else y + 44, sign, 9.5, INK2, anchor="middle")
    f.text(74, 126, "شدت التهاب", 10.5, MUTE)
    f.text(826, 428, "بار محرک تجمعی", 10.5, MUTE, anchor="end")
    # timeline strip
    f.text(450, 448, "نمونهٔ تجمع در یک هفته", 12, INK, anchor="middle", weight="bold")
    days = ["شویندهٔ قوی", "روز دوم AHA", "روز سوم رتینول", "روز چهارم اسکراب", "روز پنجم ضدآفتاب الکلی", "روز ششم: فروپاشی"]
    for i, dname in enumerate(days):
        x = 70 + i * 127
        f.rect(x, 462, 118, 58, fill=RED_L if i == 5 else "#f4f6f4", stroke=RED if i == 5 else LINE, rx=8, sw=0.9)
        f.text(x + 59, 486, f"روز {i+1}", 10, MUTE, anchor="middle")
        f.text(x + 59, 506, dname.split(":")[-1].strip() if i == 5 else dname[6:].strip(), 9.2, INK2, anchor="middle")
    return f.save("masire-faalin-hassas")


# ---------------------------------------------------------------- 11-1
def f_rosacea():
    f = Fig(900, 560, "مسیر تصمیم: از قرمزی صورت تا رزاسه، درماتیت، آکنه و پوست حساس")
    f.title_block("از قرمزی صورت تا تشخیص", "چهار وضعیت شبیه، چهار تصمیم متفاوت؛ نشانهٔ تعیین‌کننده را پیدا کنید")
    f.chip(330, 92, 240, 38, "قرمزی پایدار مرکز صورت", "#ffffff", INK, 12)
    f.arrow(450, 130, 450, 154, stroke=INK, sw=1.6)
    tests = [("جوش و پاپول بدون کومدون؟", 660), ("خارش و پوستهٔ چرب؟", 450),
             ("سوزش با محصولات؟", 240), ("رگ‌های ریز و ضخیم‌شدن؟", 40)]
    f.chip(300, 154, 300, 34, "نشانهٔ تعیین‌کننده کدام است؟", GOLD_L, GOLD, 11)
    for t, x in tests:
        f.text(x + 100, 212, t, 10.2, INK2, anchor="middle")
    dx = [("رزاسه پاپولوپوستولار", "پاپول و پوستول در مرکز صورت، بدون کومدون", PLUM, PLUM_L, 640),
          ("درماتیت سبورئیک", "پوستهٔ چرب در چین بینی و ابرو", GOLD, GOLD_L, 450),
          ("پوست حساس", "سوزش بدون ضایعهٔ قابل مشاهده", GREEN, GREEN_L, 260),
          ("رزاسه اریتماتوتلانژکتاتیک", "رگ‌های قابل مشاهده، فلاش", RED, RED_L, 70)]
    for name, desc, col, bg, x in dx:
        f.rect(x, 226, 170, 96, fill=bg, stroke=col, rx=10)
        f.text(x + 85, 252, name, 11, col, anchor="middle", weight="bold")
        f.text(x + 85, 276, desc, 9.4, INK2, anchor="middle")
        f.path(f"M450 188 L450 200 L{x+85} 200 L{x+85} 224", stroke=col, sw=1.2)
        f.arrow(x + 85, 322, x + 85, 346, stroke=col, sw=1.1)
    f.rect(70, 346, 780, 76, fill="#ffffff", stroke=LINE, rx=10)
    acts = ["مترونیدازول/ایورمکتین + پرهیز از محرک", "شامپو ضدقارچ + کاهش چربی",
            "بازسازی سد + حذف محرک", "بریمونیدین + لیزر عروقی"]
    for i, a in enumerate(acts):
        f.text(780 - i * 190, 376, a, 9.8, INK2, anchor="middle")
    f.rect(70, 440, 780, 92, fill=RED_L, stroke=RED, rx=10)
    f.text(818, 468, "ارجاع فوری به متخصص پوست", 12, RED, weight="bold")
    for i, t in enumerate(["تورم بینی (فیماتوز)", "درگیری چشم و سوزش قرنیه", "ندول سخت", "قرمزی یک‌طرفه"]):
        f.text(818 - i * 190, 496, "■ " + t, 9.8, RED)
    f.text(60, 546, "رزاسه تشخیص بالینی است؛ پچ تست و آزمون حسی جای آن را نمی‌گیرند.", 10, MUTE)
    return f.save("masire-roshd-rosacea")


# ---------------------------------------------------------------- 12-1
def f_dermatite():
    f = Fig(900, 520, "مقایسهٔ تحریک، حساسیت، اگزما و رزاسه بر پایهٔ زمان پاسخ و دوز")
    f.title_block("چهار وضعیت، سه محور تفکیک", "زمان پاسخ، رابطه با دوز و نیاز به آزمون تشخیصی")
    axes = [("تحریک تماسی", "دقیقه تا ساعت", "خطی و آستانه‌ای", "تست مصرف باز", GOLD, GOLD_L, 0.28),
            ("حساسیت تماسی", "۲۴–۷۲ ساعت", "غیرخطی، حتی مقدار کم", "پچ تست", RED, RED_L, 0.62),
            ("اگزما / درماتیت آتوپیک", "روز تا هفته", "وابسته به وضعیت سد", "معاینه + سابقه", BLUE, BLUE_L, 0.45),
            ("رزاسه", "دقیقه (فلاش)", "وابسته به محرک", "معاینهٔ بالینی", PLUM, PLUM_L, 0.80)]
    y = 110
    for name, t, dose, test, col, bg, pos in axes:
        f.rect(60, y, 780, 86, fill=bg, stroke=col, rx=10)
        f.text(818, y + 30, name, 13, col, weight="bold")
        f.text(818, y + 54, "زمان: " + t, 10.5, INK2)
        f.text(818, y + 72, "دوز: " + dose, 10.5, INK2)
        # timeline bar
        f.rect(200, y + 26, 440, 12, fill="#ffffff", stroke=LINE, rx=6, sw=0.6)
        f.rect(640 - 440 * (1 - pos) - 0, y + 26, 440 * pos, 12, fill=col, stroke="none", rx=6, op=0.55)
        f.text(190, y + 37, "۰", 9.5, MUTE, anchor="end")
        f.text(650, y + 37, "زمان", 9.5, MUTE)
        f.chip(120, y + 52, 150, 26, test, "#ffffff", col, 9.6)
        y += 96
    f.text(60, 494, "اگر پاسخ با مقدار بسیار کم و با تأخیر رخ دهد، به حساسیت فکر کنید و پچ تست بخواهید.", 10.5, MUTE)
    return f.save("dermatite-afraghi")


# ---------------------------------------------------------------- 13-1
def f_protokol():
    f = Fig(900, 540, "پروتکل ۲۸ روزهٔ بازسازی سد: چهار هفته، چهار هدف")
    f.title_block("پروتکل ۲۸ روزهٔ بازسازی سد", "هر هفته یک هدف؛ تصمیم نهایی در پایان هفتهٔ چهارم")
    weeks = [
        ("هفتهٔ ۱", "توقف و ترمیم", ["حذف همهٔ مواد فعال", "شویندهٔ ملایم یک‌بار در شب", "مرطوب‌کنندهٔ ساده ۲ بار"], GREEN, GREEN_L),
        ("هفتهٔ ۲", "بازسازی", ["افزودن کرم حاوی سرامید", "ادامهٔ پرهیز از محرک", "ثبت TEWL یا عکس روزانه"], BLUE, BLUE_L),
        ("هفتهٔ ۳", "ارزیابی تدریجی", ["افزودن یک ماده در هر ۳ روز", "دوز کم، ناحیهٔ کوچک", "توقف در صورت سوزش"], GOLD, GOLD_L),
        ("هفتهٔ ۴", "تصمیم", ["تثبیت روتین کمینه", "حذف آنچه تحمل نشد", "برنامهٔ نگهدارنده"], PLUM, PLUM_L),
    ]
    x = 58
    for wk, goal, items, col, bg in weeks:
        f.rect(x, 100, 190, 300, fill=bg, stroke=col, rx=12)
        f.text(x + 170, 128, wk, 13.5, col, weight="bold")
        f.text(x + 170, 152, goal, 11, INK2)
        f.line(x + 12, 168, x + 178, 168, stroke=col, sw=0.8)
        for i, it in enumerate(items):
            f.text(x + 170, 196 + i * 40, "• " + it, 9.8, INK2)
        if x < 700:
            f.arrow(x + 190, 250, x + 208, 250, stroke=MUTE, sw=1.4)
        x += 208
    f.rect(58, 416, 784, 62, fill="#ffffff", stroke=LINE, rx=10)
    f.text(826, 440, "سنجه‌های تصمیم در پایان روز ۲۸", 11.5, INK, weight="bold")
    for i, m in enumerate(["کاهش سوزش ≥ ۵۰٪", "کاهش قرمزی پایدار", "TEWL رو به کاهش", "تحمل ۳ محصول"]):
        f.text(826 - i * 195, 464, "✓ " + m, 10, GREEN)
    f.text(60, 508, "اگر در هفتهٔ ۳ سوزش برگشت، به هفتهٔ ۱ برگردید؛ بازگشت نشانهٔ شکست نیست، نشانهٔ دوز بالاست.", 10, MUTE)
    return f.save("protokol-28-rooz")


# ---------------------------------------------------------------- 14-1
def f_derakht():
    f = Fig(900, 580, "درخت تصمیم: از نشانه تا ارجاع با مسیرهای فوری و غیرفوری")
    f.title_block("درخت عیب‌یابی و ارجاع", "شش پرسش، سه خروجی: خودمراقبتی، ارجاع غیرفوری، ارجاع فوری")
    f.chip(340, 92, 220, 38, "شکایت اصلی چیست؟", "#ffffff", INK, 12)
    f.arrow(450, 130, 450, 152, stroke=INK, sw=1.6)
    qs = [
        ("سوزش و قرمزی فوری؟", "پوست حساس / تحریک", GREEN, GREEN_L, 640),
        ("خارش و پوستهٔ شبانه؟", "اگزما", BLUE, BLUE_L, 450),
        ("ضایعهٔ جدید پس از محصول؟", "آلرژی تماسی", RED, RED_L, 260),
        ("تورم، تاول، تب؟", "ارجاع فوری", PLUM, PLUM_L, 70),
    ]
    for q, out, col, bg, x in qs:
        f.rect(x, 160, 170, 70, fill="#ffffff", stroke=col, rx=10)
        f.text(x + 85, 190, q, 9.8, INK2, anchor="middle")
        f.arrow(x + 85, 230, x + 85, 254, stroke=col, sw=1.2)
        f.rect(x, 256, 170, 56, fill=bg, stroke=col, rx=10)
        f.text(x + 85, 288, out, 11, col, anchor="middle", weight="bold")
        f.path(f"M450 188 L450 200 L{x+85} 200 L{x+85} 158", stroke=col, sw=1, dash="2 2")
    # referral levels
    f.rect(70, 344, 760, 76, fill=GREEN_L, stroke=GREEN, rx=10)
    f.text(806, 372, "خودمراقبتی (۲–۴ هفته)", 11.5, GREEN, weight="bold")
    for i, t in enumerate(["روتین کمینه", "حذف محرک", "ضدآفتاب", "ثبت روزانه"]):
        f.text(806 - i * 180, 398, "• " + t, 9.8, INK2)
    f.rect(70, 432, 760, 66, fill=GOLD_L, stroke=GOLD, rx=10)
    f.text(806, 458, "ارجاع غیرفوری (۱–۲ هفته)", 11.5, GOLD, weight="bold")
    for i, t in enumerate(["قرمزی پایدار", "بدون پاسخ به پرهیز", "نیاز به پچ تست", "خارش مقاوم"]):
        f.text(806 - i * 180, 482, "• " + t, 9.8, INK2)
    f.rect(70, 510, 760, 56, fill=RED_L, stroke=RED, rx=10)
    f.text(806, 534, "ارجاع فوری (همان روز)", 11.5, RED, weight="bold")
    f.text(806, 554, "• تورم صورت  • تاول و زخم  • درگیری چشم  • تب", 9.8, RED)
    return f.save("derakht-ebyaabi-hassas")


# ---------------------------------------------------------------- 15-1
def f_surfactant():
    f = Fig(900, 540, "مقایسهٔ ملایمی خانواده‌های سورفکتانت با شاخص‌های TEWL، اریتم و امتیاز حسی")
    f.title_block("ملایمی سورفکتانت را چطور بسنجیم؟", "سه شاخص مستقل: TEWL، اریتم و امتیاز حسی؛ هیچ‌کدام تنها کافی نیست")
    fams = [("آنیونی قوی", "SLS", 0.92, 0.88, 0.80, RED),
            ("آنیونی ملایم", "اسیل ایزتیونات", 0.62, 0.55, 0.48, GOLD),
            ("آمفوتریک", "کوكوآمفودی‌استات", 0.38, 0.34, 0.30, BLUE),
            ("غیرآنیونی", "آلکیل پلی‌گلوکوزید", 0.28, 0.26, 0.22, GREEN),
            ("آمینواسیدی", "سدیم کوكوئیل گلیسینات", 0.18, 0.16, 0.14, PLUM)]
    f.text(800, 108, "خانواده", 11, INK, weight="bold")
    f.text(600, 108, "مثال", 11, INK, weight="bold")
    f.text(430, 108, "TEWL نسبی", 10, MUTE, anchor="middle")
    f.text(280, 108, "اریتم", 10, MUTE, anchor="middle")
    f.text(130, 108, "حسی", 10, MUTE, anchor="middle")
    y = 122
    for name, ex, a, b, c, col in fams:
        f.rect(60, y, 780, 66, fill="#ffffff" if y % 132 else "#fbfcfb", stroke=LINE, rx=6, sw=0.5)
        f.text(800, y + 38, name, 11.5, col, weight="bold")
        f.text(600, y + 38, ex, 10.5, INK2)
        for val, cx in ((a, 430), (b, 280), (c, 130)):
            f.rect(cx - 34, y + 24, 68, 12, fill="#f1f3f1", stroke="none", rx=6)
            f.rect(cx + 34 - 68 * val, y + 24, 68 * val, 12, fill=col, stroke="none", rx=6, op=0.7)
            f.text(cx, y + 50, f"{int(val*100)}", 8.8, MUTE, anchor="middle")
        y += 66
    f.rect(60, 452, 780, 66, fill=GOLD_L, stroke=GOLD, rx=10)
    f.text(820, 476, "تفسیر درست", 11.5, GOLD, weight="bold")
    f.text(820, 500, "TEWL بالا با اریتم کم = آسیب سد بدون التهاب آشکار؛ باید در فرمول اصلاح شود، نه در ادعا.", 10, INK2)
    f.text(60, 534, "مقادیر نسبی و شماتیک‌اند؛ رتبه‌بندی نهایی به غلظت، pH، میسل و زمان تماس بستگی دارد.", 9.6, MUTE)
    return f.save("shuande-molaem")


# ---------------------------------------------------------------- 16-1
def f_ruthin():
    f = Fig(900, 520, "روتین کمینهٔ پوست حساس در سه بازهٔ زمانی")
    f.title_block("روتین کمینه: صبح، شب، هفته", "هر بازه حداکثر سه گام؛ هر گام اضافه باید تحمل‌شدنی باشد")
    cols = [("صبح", "محافظت", GREEN, GREEN_L, ["شست‌وشوی ملایم یا فقط آب", "مرطوب‌کنندهٔ ساده", "ضدآفتاب SPF 30+"]),
            ("شب", "ترمیم", BLUE, BLUE_L, ["پاک‌سازی ملایم", "کرم حاوی سرامید", "در صورت نیاز: آرام‌کننده"]),
            ("هفته‌ای ۱–۲ بار", "تنظیم", GOLD, GOLD_L, ["مرور محصولات", "حذف یک محصول مشکوک", "ارزیابی دوبارهٔ نشانه"]),]
    x = 60
    for title, goal, col, bg, steps in cols:
        f.rect(x, 100, 246, 300, fill=bg, stroke=col, rx=12)
        f.text(x + 226, 132, title, 15, col, weight="bold")
        f.text(x + 226, 156, goal, 11, INK2)
        for i, s in enumerate(steps):
            cy = 200 + i * 66
            f.circle(x + 220, cy, 15, fill="#ffffff", stroke=col, sw=1.2)
            f.text(x + 220, cy + 5, str(i + 1), 11, col, anchor="middle", weight="bold")
            f.text(x + 196, cy + 5, s, 10.5, INK2)
            if i < 2:
                f.line(x + 220, cy + 16, x + 220, cy + 50, stroke=col, sw=1, dash="2 2")
        x += 264
    f.rect(60, 418, 780, 76, fill="#ffffff", stroke=LINE, rx=10)
    f.text(822, 444, "قاعدهٔ افزودن", 11.5, INK, weight="bold")
    f.text(822, 470, "یک محصول جدید در هر ۷–۱۴ روز · ابتدا نیم‌صورت · توقف در صورت سوزش بیش از ۵ دقیقه", 10.2, INK2)
    f.text(60, 512, "روتین کمینه یعنی «کمترین تعداد محصولی که پوست را آرام نگه می‌دارد»، نه «هیچ محصولی».", 9.8, MUTE)
    return f.save("ruthin-kamine")


# ---------------------------------------------------------------- 17-1
def f_memari():
    f = Fig(900, 560, "معماری سه‌لایهٔ کرم ترمیم‌کنندهٔ سد")
    f.title_block("معماری سه‌لایهٔ کرم ترمیم‌کننده", "فاز پیوسته، شبکهٔ امولسیفایر و لایهٔ لیپیدی فعال؛ هر لایه یک کارکرد")
    # stack
    f.rect(300, 100, 300, 340, fill="#ffffff", stroke=LINE, rx=10)
    layers = [("لایهٔ ۱ — فاز پیوستهٔ آبی", "گلیسیرین ۵٪ · پانتنول ۲٪ · آب تا ۱۰۰", BLUE, BLUE_L, 108),
              ("لایهٔ ۲ — شبکهٔ امولسیفایر", "گلیسرل استئارات · ستاریل الکل · پلی‌گلیسرل-۳", GOLD, GOLD_L, 208),
              ("لایهٔ ۳ — لایهٔ لیپیدی فعال", "سرامید NP/AP/EOP · کلسترول · اسید لینولئیک", GREEN, GREEN_L, 308)]
    for name, comp, col, bg, y in layers:
        f.rect(312, y, 276, 88, fill=bg, stroke=col, rx=8)
        f.text(576, y + 30, name, 11, col, weight="bold")
        f.text(576, y + 56, comp, 9.4, INK2)
    # callouts
    callouts = [
        ("pH نهایی ۵٫۳", "بافر سیترات/لاکتات، بازرسی پس از سرد شدن", 40, 150, BLUE),
        ("نسبت لیپید ۱ : ۰٫۹ : ۰٫۸", "سرامید : کلسترول : اسید چرب آزاد", 40, 250, GOLD),
        ("نگهدارنده سازگار", "فنوکسی‌اتانول + اتیل‌هگزیل‌گلیسرین", 40, 350, GREEN),
    ]
    for t, s, x, y, col in callouts:
        f.rect(620, y, 240, 62, fill="#ffffff", stroke=col, rx=8)
        f.text(844, y + 26, t, 10.5, col, weight="bold")
        f.text(844, y + 46, s, 9, INK2)
        f.arrow(620, y + 31, 594, y + 31, stroke=col, sw=1)
    f.rect(40, 418, 820, 82, fill="#ffffff", stroke=LINE, rx=10)
    f.text(840, 444, "سه پرسش کنترل کیفیت", 11.5, INK, weight="bold")
    for i, q in enumerate(["آیا نسبت لیپید حفظ شده؟", "آیا pH پس از ۳ ماه ثابت است؟", "آیا نگهدارنده در فاز روغنی تقسیم نشده؟"]):
        f.text(840 - i * 280, 472, "• " + q, 9.8, INK2)
    f.text(60, 528, "ترمیم سد وقتی اتفاق می‌افتد که هر سه لایه با هم کار کنند؛ یک امولسیون سادهٔ نرم‌کننده سد نمی‌سازد.", 10, MUTE)
    return f.save("memari-kream-terami")


# ---------------------------------------------------------------- 18-1
def f_kargah():
    f = Fig(900, 560, "پنج خانوادهٔ فرمول کارگاه و جایگاه هر فرمول")
    f.title_block("پنج خانوادهٔ فرمول در یک نگاه", "هر خانواده یک کارکرد، یک محدودهٔ pH و یک معیار پذیرش دارد")
    fams = [("پاک‌سازی", "شویندهٔ ملایم", "pH ۵٫۵", "کاهش SLS به زیر ۱٪", GREEN, GREEN_L, "F1"),
            ("آبرسانی", "سرم آبرسان", "pH ۵٫۲", "افزایش آب لایهٔ شاخی", BLUE, BLUE_L, "F2"),
            ("ترمیم", "کرم سرامید", "pH ۵٫۳", "کاهش TEWL ≥ ۲۰٪", GOLD, GOLD_L, "F3"),
            ("آرام‌سازی", "ژل آرام‌کننده", "pH ۵٫۵", "کاهش اریتم در ۷ روز", PLUM, PLUM_L, "F4"),
            ("محافظت", "کرم معدنی", "pH ۵٫۵", "SPF درون‌ویترو ≥ ۳۰", RED, RED_L, "F5")]
    x = 56
    for name, form, ph, crit, col, bg, code in fams:
        f.rect(x, 104, 150, 250, fill=bg, stroke=col, rx=12)
        f.text(x + 130, 132, code, 10, MUTE, weight="bold")
        f.text(x + 130, 162, name, 13.5, col, weight="bold")
        f.text(x + 130, 188, form, 10.5, INK2)
        f.rect(x + 14, 202, 122, 26, fill="#ffffff", stroke=col, rx=13, sw=0.8)
        f.text(x + 75, 220, ph, 10, col, anchor="middle")
        f.text(x + 130, 258, "معیار پذیرش", 9.2, MUTE)
        f.text(x + 130, 280, crit, 9.4, INK2)
        f.text(x + 130, 330, f"فرمول {code[1]}", 10, col, anchor="middle")
        x += 166
    f.rect(56, 372, 788, 96, fill="#ffffff", stroke=LINE, rx=10)
    f.text(824, 398, "مسیر ساخت مشترک همهٔ فرمول‌ها", 11.5, INK, weight="bold")
    steps = ["وزن‌کشی فاز آبی", "حرارت ۷۵° و همگن‌سازی", "سرد شدن و افزودن فعال‌ها", "تنظیم pH", "پایداری و چالش میکروبی"]
    for i, s in enumerate(steps):
        f.text(824 - i * 162, 428, f"{i+1}. {s}", 9.2, INK2)
    f.text(56, 500, "هر فرمول مجموعاً ۱۰۰٫۰۰٪ است؛ جدول کامل مواد در فصل کارگاه آمده است.", 10, MUTE)
    return f.save("kargah-panj-molaem")


# ---------------------------------------------------------------- 19-1
def f_kontrol():
    f = Fig(900, 560, "توالی ارزیابی فرمول: از فرمول تا آزادسازی")
    f.title_block("توالی ارزیابی و آزادسازی", "هشت ایستگاه، سه نقطهٔ توقف؛ عبور از هر ایستگاه مستند می‌شود")
    stages = [("فرمول", "نسخهٔ آزمایشگاهی", GREEN),
              ("پایداری", "۳ ماه تسریع‌شده", GREEN),
              ("سازگاری", "بسته‌بندی واقعی", BLUE),
              ("چالش میکروبی", "ISO 11930", BLUE),
              ("تحمل پوستی", "پچ تست ۳۰ نفر", GOLD),
              ("کارایی", "TEWL/کورنئومتری", GOLD),
              ("ادعا", "پشتوانهٔ مستند", PLUM),
              ("آزادسازی", "ISO 22716", INK)]
    x = 46
    for i, (name, sub, col) in enumerate(stages):
        f.rect(x, 110, 96, 120, fill="#ffffff", stroke=col, rx=10)
        f.text(x + 84, 140, name, 10.5, col, weight="bold")
        f.text(x + 84, 168, sub, 8.8, INK2)
        f.text(x + 84, 200, str(i + 1), 13, col, anchor="middle", weight="bold")
        if i < 7:
            f.arrow(x + 96, 170, x + 108, 170, stroke=MUTE, sw=1.2)
        x += 106
    # gates
    f.rect(48, 250, 800, 60, fill=GOLD_L, stroke=GOLD, rx=10)
    f.text(830, 276, "سه نقطهٔ توقف اجباری", 11.5, GOLD, weight="bold")
    for i, g in enumerate(["پایداری ناموفق → بازفرمولاسیون", "چالش میکروبی ناموفق → سیستم نگهدارنده", "تحمل پوستی ناموفق → حذف جزء مشکوک"]):
        f.text(830 - i * 266, 300, "■ " + g, 9.4, INK2)
    # table
    f.rect(48, 326, 800, 130, fill="#ffffff", stroke=LINE, rx=10)
    f.text(830, 352, "آزمون", 11.5, INK, weight="bold")
    f.text(600, 352, "استاندارد / روش", 11.5, INK, weight="bold")
    f.text(300, 352, "معیار پذیرش", 11.5, INK, weight="bold")
    rows = [("پایداری", "ISO/TR 18811", "بدون جدایی فاز، pH ±۰٫۳"),
            ("چالش میکروبی", "ISO 11930", "کاهش ≥ ۳ log در ۷ روز"),
            ("سازگاری بسته", "ISO 24443 (SPF درون‌ویترو)", "بدون تغییر رنگ و وزن"),
            ("تحمل پوستی", "پچ تست ۴۸ ساعته", "بدون واکنش درجهٔ ۲ یا بالاتر")]
    for i, (a, b, c) in enumerate(rows):
        y = 378 + i * 20
        f.text(830, y, a, 9.8, INK2)
        f.text(600, y, b, 9.6, INK2)
        f.text(300, y, c, 9.6, INK2)
    f.text(48, 490, "هیچ ادعایی پیش از عبور از ایستگاه ۷ نوشته نمی‌شود؛ و هیچ محصولی پیش از ایستگاه ۸ آزاد نمی‌شود.", 10, MUTE)
    return f.save("tavali-arzyabi")


if __name__ == "__main__":
    made = []
    for fn in (f_sakhtar, f_saramid, f_tarikhche, f_khatere, f_asab, f_sad_lipid,
               f_rotubat, f_tashkhis, f_masire_eltehab, f_aftab, f_moharrek,
               f_mavad_faalin, f_rosacea, f_dermatite, f_protokol, f_derakht,
               f_surfactant, f_ruthin, f_memari, f_kargah, f_kontrol):
        made.append(fn())
    for p in made:
        print(p.name, p.stat().st_size)
