#!/usr/bin/env python3
"""Figures complémentaires du livre «پوست حساس و قرمزی» (deuxième série).

Même bibliothèque de primitives que `figures-pust-hassas-fa.py` : chaque figure
est un SVG autonome de 900×520, avec libellés persans, destiné à être
reconstruit dans le PDF par `svg_figure.svg_page` (rtl_align=False).
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "figs1", REPO / "scripts/figures-pust-hassas-fa.py")
figs1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figs1)

Fig = figs1.Fig
INK, INK2, MUTE, LINE, GREEN, GREEN_L = (figs1.INK, figs1.INK2, figs1.MUTE,
                                        figs1.LINE, figs1.GREEN, figs1.GREEN_L)
RED, RED_L, GOLD, GOLD_L = figs1.RED, figs1.RED_L, figs1.GOLD, figs1.GOLD_L
BLUE, BLUE_L, PLUM, PLUM_L = figs1.BLUE, figs1.BLUE_L, figs1.PLUM, figs1.PLUM_L


# ------------------------------------------------------------ 1. gradient TEWL
def f_tewl_gradient() -> Path:
    f = Fig(900, 520, "گرادیان آب و TEWL در لایه‌های اپیدرم")
    f.title_block("گرادیان آب در اپیدرم و نقطهٔ اندازه‌گیری TEWL",
                  "آب از درم به سطح حرکت می‌کند؛ TEWL، همان آبِ خارج‌شده است")
    layers = [("هوا / محیط", 74, "#ffffff", "بخار آب"),
              ("لایهٔ شاخی", 84, GOLD_L, "۱۰ تا ۲۰ درصد آب"),
              ("گرانولار", 78, GREEN_L, "۳۰ تا ۵۰ درصد آب"),
              ("اسپینوز", 74, BLUE_L, "۶۰ تا ۷۰ درصد آب"),
              ("بازال", 70, PLUM_L, "۷۵ تا ۸۰ درصد آب")]
    y = 92
    for name, h, col, note in layers:
        f.rect(70, y, 470, h, fill=col, stroke=LINE, rx=6)
        f.text(300, y + h / 2 + 5, name, 14, INK, anchor="middle", weight="bold")
        f.text(60, y + h / 2 + 5, note, 11, MUTE, anchor="start")
        y += h
    # flèche TEWL
    f.arrow(556, y - 20, 556, 96, stroke=RED, sw=2.2, head=9)
    f.text(600, 250, "TEWL", 15, RED, weight="bold")
    f.text(600, 272, "g/m²/h", 11, MUTE)
    # échelle
    f.line(60, 92, 60, y, stroke=LINE, sw=1.2)
    f.text(60, 84, "سطح", 10, MUTE, anchor="middle")
    f.text(60, y + 16, "عمق", 10, MUTE, anchor="middle")
    # encadré
    f.rect(620, 96, 236, 250, fill="#ffffff", stroke=LINE, rx=10)
    f.text(840, 126, "سه نکتهٔ اندازه‌گیری", 12.5, INK, weight="bold")
    for i, t in enumerate([
        "TEWL نشت آب است، نه محتوای آب",
        "کورنئومتری رطوبت سطح را می‌سنجد",
        "هر دو، به دما و رطوبت اتاق وابسته‌اند",
        "تک‌اندازه‌گیری، خطای بزرگ دارد",
    ]):
        f.text(840, 156 + i * 26, "• " + t, 10.3, INK2)
    f.rect(620, 366, 236, 120, fill=RED_L, stroke=RED, rx=10)
    f.text(840, 392, "خطای رایج", 12, RED, weight="bold")
    f.text(840, 418, "کاهش TEWL با یک لایهٔ چرب", 10.3, INK2)
    f.text(840, 440, "روی سطح، به معنای ترمیم", 10.3, INK2)
    f.text(840, 462, "ساختار لاملار نیست.", 10.3, INK2)
    return f.save("tewl-geradian")


# --------------------------------------------------------- 2. carte surfactant
def f_surfactant_map() -> Path:
    f = Fig(900, 520, "نقشهٔ سورفکتانت‌ها: قدرت پاک‌کنندگی در برابر تحریک‌زایی")
    f.title_block("نقشهٔ خانواده‌های سورفکتانت",
                  "محور افقی: قدرت پاک‌کنندگی | محور عمودی: تحریک‌زایی")
    x0, y0, w, h = 90, 92, 640, 350
    f.rect(x0, y0, w, h, fill="#ffffff", stroke=LINE, rx=10)
    f.line(x0, y0 + h, x0 + w, y0 + h, stroke=INK2, sw=1.6)
    f.line(x0, y0, x0, y0 + h, stroke=INK2, sw=1.6)
    f.text(x0 + w - 10, y0 + h + 26, "قدرت پاک‌کنندگی", 11.5, INK2, anchor="end")
    f.text(x0 + 12, y0 + 18, "تحریک‌زایی", 11.5, INK2)
    pts = [("سدیم لوریل سولفات", 0.92, 0.92, RED),
           ("سولفات اتر", 0.80, 0.70, RED),
           ("اولفین سولفونات", 0.72, 0.55, GOLD),
           ("ایزتیونات", 0.58, 0.42, GOLD),
           ("سارکوزینات", 0.52, 0.30, GREEN),
           ("بتائین", 0.48, 0.26, GREEN),
           ("گلوکوزید", 0.30, 0.16, GREEN),
           ("سوربیتان استر", 0.18, 0.10, GREEN)]
    for name, cx, cy, col in pts:
        x = x0 + cx * w
        y = y0 + h - cy * h
        f.circle(x, y, 9, fill=col, op=0.85)
        f.text(x, y - 16, name, 10.4, INK2, anchor="middle")
    f.rect(752, 92, 110, 350, fill=GREEN_L, stroke=LINE, rx=10)
    f.text(807, 122, "ناحیهٔ", 11.5, INK, anchor="middle", weight="bold")
    f.text(807, 142, "پوست حساس", 11.5, INK, anchor="middle", weight="bold")
    for i, t in enumerate(["گلوکوزید", "سارکوزینات", "بتائین", "سوربیتان"]):
        f.text(807, 176 + i * 24, t, 10, INK2, anchor="middle")
    f.text(807, 290, "پرهیز:", 10.6, RED, anchor="middle")
    f.text(807, 312, "سولفات", 10.2, RED, anchor="middle")
    f.text(807, 332, "صابون قلیایی", 10.2, RED, anchor="middle")
    f.text(x0 + 12, y0 + h + 26, "ترکیب چند خانوادهٔ ملایم، از یک سورفکتانت قوی تنها، کم‌تحریک‌تر است.", 10.2, MUTE)
    return f.save("surfaktant-naghshe")


# ------------------------------------------------------- 3. charge irritante
def f_bar_tahrik() -> Path:
    f = Fig(900, 520, "بار تحریکی تجمعی در چهار هفته")
    f.title_block("بار تحریکی تجمعی: چگونه یک روتین در چهار هفته سد را می‌شکند",
                  "هر ستون: مجموع امتیاز روزانهٔ محصولات مصرف‌شده")
    x0, y0, w, h = 110, 100, 620, 320
    f.rect(x0, y0, w, h, fill="#ffffff", stroke=LINE, rx=10)
    for i in range(5):
        yy = y0 + h - i * h / 4
        f.line(x0, yy, x0 + w, yy, stroke=LINE, sw=0.8, dash="4 4")
        f.text(x0 - 10, yy + 4, str(i * 5).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")), 10, MUTE, anchor="end")
    weeks = [("هفتهٔ ۱", 8, 6, 2), ("هفتهٔ ۲", 10, 6, 3), ("هفتهٔ ۳", 12, 5, 4), ("هفتهٔ ۴", 12, 5, 4)]
    cols = [GOLD, RED, PLUM]
    labels = ["شویندهٔ قوی", "اسید و رتینول", "تونیک الکلی"]
    for i, (wk, a, b, c) in enumerate(weeks):
        bx = x0 + 80 + i * 140
        base = y0 + h
        for v, col in ((a, cols[0]), (b, cols[1]), (c, cols[2])):
            hh = v * h / 20
            f.rect(bx, base - hh, 62, hh, fill=col, stroke="none", rx=3, op=0.85)
            base -= hh
        tot = a + b + c
        f.text(bx + 31, base - 10, str(tot).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")),
               12, INK, anchor="middle", weight="bold")
        f.text(bx + 31, y0 + h + 22, wk, 10.5, INK2, anchor="middle")
    for i, (lab, col) in enumerate(zip(labels, cols)):
        f.rect(750, 120 + i * 34, 16, 16, fill=col, stroke="none", rx=3)
        f.text(742, 133 + i * 34, lab, 10.4, INK2, anchor="end")
    f.rect(748, 240, 116, 170, fill=GOLD_L, stroke=GOLD, rx=10)
    f.text(806, 266, "آستانهٔ آسیب", 11, GOLD, anchor="middle", weight="bold")
    f.text(806, 290, "امتیاز بالای ۱۵", 10.2, INK2, anchor="middle")
    f.text(806, 312, "در بیشتر افراد", 10.2, INK2, anchor="middle")
    f.text(806, 334, "به خشکی و سوزش", 10.2, INK2, anchor="middle")
    f.text(806, 356, "می‌رسد.", 10.2, INK2, anchor="middle")
    f.text(x0 + 12, y0 + h + 54, "کاهش بسامد، مؤثرتر از افزودن «مواد آرام‌کننده» به فرمول تحریک‌زا است.", 10.3, MUTE)
    return f.save("bar-tahriki")


# ------------------------------------------------------------ 4. pH trajectory
def f_ph_trajectory() -> Path:
    f = Fig(900, 520, "pH سطح پوست پس از شست‌وشو با دو شوینده")
    f.title_block("بازگشت pH سطح پوست پس از شست‌وشو",
                  "شویندهٔ قلیایی و شویندهٔ pH متعادل، در چهار ساعت")
    x0, y0, w, h = 110, 110, 640, 310
    f.rect(x0, y0, w, h, fill="#ffffff", stroke=LINE, rx=10)
    times = [0, 30, 60, 120, 180, 240]
    phs_a = [5.0, 6.9, 6.5, 5.9, 5.5, 5.2]
    phs_b = [5.0, 5.6, 5.5, 5.3, 5.1, 5.05]
    def px(t): return x0 + 30 + (t / 240) * (w - 60)
    def py(p): return y0 + h - ((p - 4.5) / 2.8) * (h - 30)
    for p in (5.0, 5.5, 6.0, 6.5, 7.0):
        f.line(x0, py(p), x0 + w, py(p), stroke=LINE, sw=0.8, dash="4 4")
        f.text(x0 - 10, py(p) + 4, f"{p:.1f}".translate(str.maketrans("0123456789.", "۰۱۲۳۴۵۶۷۸۹٫")),
               10, MUTE, anchor="end")
    def curve(pts, col):
        d = "M " + " L ".join(f"{px(t):.1f},{py(p):.1f}" for t, p in zip(times, pts))
        f.path(d, stroke=col, sw=2.4)
        for t, p in zip(times, pts):
            f.circle(px(t), py(p), 5, fill=col)
    curve(phs_a, RED)
    curve(phs_b, GREEN)
    for t, lab in zip(times, ["۰", "۳۰د", "۱س", "۲س", "۳س", "۴س"]):
        f.text(px(t), y0 + h + 22, lab, 10, MUTE, anchor="middle")
    f.text(760, 180, "شویندهٔ قلیایی", 11.4, RED, weight="bold")
    f.text(760, 206, "بازگشت کند", 10.2, INK2)
    f.text(760, 250, "شویندهٔ pH ۵٫۵", 11.4, GREEN, weight="bold")
    f.text(760, 276, "بازگشت سریع", 10.2, INK2)
    f.rect(748, 320, 128, 100, fill=GOLD_L, stroke=GOLD, rx=10)
    f.text(812, 346, "پیامد", 11, GOLD, anchor="middle", weight="bold")
    f.text(812, 370, "مصرف روزانهٔ", 10, INK2, anchor="middle")
    f.text(812, 390, "شویندهٔ قلیایی", 10, INK2, anchor="middle")
    f.text(812, 410, "تعادل را جابه‌جا", 10, INK2, anchor="middle")
    f.text(x0 + 12, y0 + h + 50, "هر بار شست‌وشو یک اختلال است؛ پرسش، شدت و مدت آن است.", 10.3, MUTE)
    return f.save("ph-pas-az-shustoshu")


# --------------------------------------------------------------- 5. eczema loop
def f_ekzema_loop() -> Path:
    f = Fig(900, 520, "حلقهٔ خودتقویت‌کنندهٔ اگزما")
    f.title_block("حلقهٔ خودتقویت‌کننده: سد، ایمنی، میکروبیوم",
                  "هر گره، گرهٔ بعدی را تقویت می‌کند؛ مداخله باید حلقه را قطع کند")
    cx, cy, R = 455, 252, 108
    nodes = [("سد آسیب‌دیده", 0, GREEN_L, GREEN),
             ("ورود آلرژن و میکروب", 90, RED_L, RED),
             ("التهاب نوع ۲", 180, GOLD_L, GOLD),
             ("کاهش فیلاگرین و سرامید", 270, BLUE_L, BLUE)]
    import math
    pos = []
    for i, (name, ang, fill, stroke) in enumerate(nodes):
        a = math.radians(ang - 90)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        pos.append((x, y))
        f.rect(x - 84, y - 24, 168, 48, fill=fill, stroke=stroke, rx=12)
        f.text(x, y + 5, name, 10.6, INK, anchor="middle", weight="bold")
    for i in range(4):
        x1, y1 = pos[i]
        x2, y2 = pos[(i + 1) % 4]
        f.arrow(x1 + (x2 - x1) * 0.30, y1 + (y2 - y1) * 0.30,
                x1 + (x2 - x1) * 0.70, y1 + (y2 - y1) * 0.70, stroke=MUTE, sw=1.8)
    f.text(cx, cy - 2, "حلقهٔ اگزما", 12.5, INK, anchor="middle", weight="bold")
    f.text(cx, cy + 18, "چرخهٔ بسته", 10.5, MUTE, anchor="middle")
    f.rect(40, 420, 820, 70, fill="#ffffff", stroke=LINE, rx=10)
    f.text(850, 446, "نقاط قطع حلقه", 11.4, INK, weight="bold")
    f.text(840, 470, "مرطوب‌کنندهٔ سدساز  (سد)  •  پرهیز از آلرژن  (ورود)  •  درمان پزشکی  (التهاب)  •  شویندهٔ ملایم  (میکروبیوم)", 10.2, INK2)
    return f.save("ekzema-halqe")


# --------------------------------------------------------- 6. ceramide ratio
def f_saramid_ratio() -> Path:
    f = Fig(900, 520, "نسبت سه‌گانهٔ لیپید و سرعت ترمیم سد")
    f.title_block("نسبت سرامید، کلسترول و اسید چرب: چرا فقط سرامید کافی نیست",
                  "سرعت بازگشت سد در چهار نسبت متفاوت")
    cases = [("۱ : ۱ : ۱", 100, GREEN, "بهینه"),
             ("۳ : ۱ : ۱", 62, GOLD, "کندتر"),
             ("۱ : ۱ : ۳", 55, GOLD, "کندتر و ناپایدار"),
             ("سرامید تنها", 28, RED, "کم‌اثر")]
    y = 120
    for name, pct, col, note in cases:
        f.text(830, y + 20, name, 12, INK, weight="bold")
        f.rect(150, y, 600, 30, fill="#ffffff", stroke=LINE, rx=8)
        f.rect(150 + 600 * (1 - pct / 100), y, 600 * pct / 100, 30, fill=col, stroke="none", rx=8, op=0.85)
        f.text(150 + 600 * (1 - pct / 100) + 12, y + 20, note, 10.6, "#ffffff", weight="bold")
        y += 52
    f.rect(150, y + 10, 600, 110, fill=GOLD_L, stroke=GOLD, rx=10)
    f.text(740, y + 40, "قاعدهٔ فرمول", 11.6, GOLD, weight="bold")
    f.text(730, y + 66, "سرامید بدون کلسترول و اسید چرب بلندزنجیره، لاملار منظم نمی‌سازد.", 10.4, INK2)
    f.text(730, y + 90, "معادل تقریبی وزنی: ۲٪ سرامید، ۱٪ کلسترول، ۱٪ اسید چرب C18 تا C20.", 10.4, INK2)
    f.text(60, y + 88, "درصد ترمیم", 10, MUTE)
    f.line(60, 120, 60, y - 10, stroke=LINE, sw=1)
    return f.save("saramid-nisbat")


# ------------------------------------------------------------------ 7. QC flow
def f_qc_flow() -> Path:
    f = Fig(900, 540, "جریان آزادسازی بچ و دروازه‌های کنترل کیفیت")
    f.title_block("از مواد اولیه تا آزادسازی بچ: پنج دروازه",
                  "هر دروازه، شرط عبور دارد؛ عبور بدون سند، مجاز نیست")
    steps = [("۱. ورود مواد اولیه", "CoA، MSDS، انطباق مقرراتی", GREEN_L, GREEN),
             ("۲. ساخت طبق دستور", "سند بچ، دمای هر فاز، ترتیب افزودن", BLUE_L, BLUE),
             ("۳. آزمون محصول", "pH، ویسکوزیته، ظاهر، شمارش میکروبی", GOLD_L, GOLD),
             ("۴. چالش و پایداری", "ISO 11930، ۴۰ درجه، چرخهٔ انجماد-ذوب", PLUM_L, PLUM),
             ("۵. آزادسازی", "بازبینی پرونده، نمونهٔ نگهداری، امضا", GREEN_L, GREEN)]
    y = 96
    for i, (title, sub, fill, stroke) in enumerate(steps):
        f.rect(220, y, 470, 66, fill=fill, stroke=stroke, rx=10)
        f.text(670, y + 28, title, 12, INK, weight="bold")
        f.text(670, y + 50, sub, 9.8, INK2)
        if i < 4:
            f.arrow(455, y + 66, 455, y + 88, stroke=MUTE, sw=1.8)
        y += 88
    f.rect(706, 96, 156, 374, fill="#ffffff", stroke=LINE, rx=10)
    f.text(784, 126, "در صورت شکست", 11, RED, anchor="middle", weight="bold")
    for i, t in enumerate(["پایداری:", "بازفرمولاسیون", "چالش:", "تغییر نگهدارنده",
                           "تحمل:", "حذف جزء مشکوک", "سند:", "توقف آزادسازی"]):
        f.text(784, 158 + i * 36, t, 9.2, INK2, anchor="middle")
    f.rect(40, 96, 160, 300, fill=GOLD_L, stroke=GOLD, rx=10)
    f.text(120, 124, "اصل طلایی", 11, GOLD, anchor="middle", weight="bold")
    for i, t in enumerate(["اگر آزمونی", "انجام نشده،", "نتیجه «نامعلوم»", "است، نه «قبول»."]):
        f.text(120, 154 + i * 26, t, 10.2, INK2, anchor="middle")
    return f.save("qc-jaryan")


# -------------------------------------------------------- 8. material decision
def f_mavad_map() -> dict:
    f = Fig(900, 520, "نقشهٔ تصمیم انتخاب مواد اولیه برای پوست حساس")
    f.title_block("نقشهٔ تصمیم: انتخاب مادهٔ اولیه",
                  "از کارکرد به گزینهٔ کم‌ریسک، با شرط آزمون")
    branches = [("آبرسانی", ["گلیسرین", "PCA سدیم", "بتائین"], GREEN),
                ("امولینت", ["اسکوالان", "تری‌گلیسرید", "روغن‌های سبک"], BLUE),
                ("ترمیم سد", ["سرامید + کلسترول", "اسید چرب بلند", "فیتواسفنگوزین"], GOLD),
                ("آرام‌سازی", ["پانتنول", "بیزابولول", "مادکاسوزید"], PLUM),
                ("نگهداری", ["فنوکسی‌اتانول", "با اتیل‌هگزیل‌گلیسرین", "بنزوات + سوربات"], RED)]
    x = 60
    for name, items, col in branches:
        f.rect(x, 110, 150, 250, fill="#ffffff", stroke=col, rx=12)
        f.rect(x, 110, 150, 40, fill=col, stroke=col, rx=12, op=0.14)
        f.text(x + 75, 137, name, 11.2, INK, anchor="middle", weight="bold")
        for i, it in enumerate(items):
            f.text(x + 75, 180 + i * 46, it, 9.6, INK2, anchor="middle")
        f.arrow(x + 75, 360, x + 75, 392, stroke=MUTE, sw=1.4)
        x += 164
    f.rect(60, 396, 780, 96, fill=GREEN_L, stroke=GREEN, rx=12)
    f.text(820, 422, "سه شرط پذیرش هر ماده", 11.4, INK, weight="bold")
    f.text(810, 448, "۱. کارکرد آزمون‌شده   ۲. سازگاری با pH و الکترولیت فرمول   ۳. انطباق مقرراتی و CoA", 10.2, INK2)
    f.text(810, 472, "ماده‌ای که یکی از این سه را ندارد، در فرمول پوست حساس جایگاه دفاع‌پذیر ندارد.", 10.2, MUTE)
    return f.save("mavad-tasmim")


# --------------------------------------------------- 9. sensitive vs dry etc.
def f_chahar_vaziyat() -> Path:
    f = Fig(900, 520, "چهار وضعیت: حساس، خشک، آسیب‌دیده، آلرژیک")
    f.title_block("چهار وضعیت که یک نام گرفته‌اند",
                  "مکانیسم، زمان و مسیر مداخله در هر یک متفاوت است")
    quads = [("پوست حساس", "آستانهٔ پایین عصبی و سدی", "سوزش، کشیدگی", GREEN_L, GREEN),
             ("پوست خشک", "کاهش آب و لیپید سطحی", "زبری، پوستهٔ ریز", GOLD_L, GOLD),
             ("پوست آسیب‌دیده", "نقص سد اکتسابی", "ترک، سوزش، قرمزی", RED_L, RED),
             ("پوست آلرژیک", "حساسیت ایمنی نوع چهارم", "اگزمای دیررس", BLUE_L, BLUE)]
    for i, (name, mech, sign, fill, stroke) in enumerate(quads):
        x = 70 + (i % 2) * 400
        y = 100 + (i // 2) * 200
        f.rect(x, y, 360, 170, fill=fill, stroke=stroke, rx=14)
        f.text(x + 340, y + 38, name, 14, INK, weight="bold")
        f.text(x + 340, y + 70, mech, 10.6, INK2)
        f.text(x + 340, y + 98, sign, 10.6, INK2)
        f.text(x + 340, y + 132, "مداخله: " + ("محصول ملایم + ترمیم" if i == 0 else
                                              "آبرسانی و اکلوسیو" if i == 1 else
                                              "توقف محرک + ترمیم" if i == 2 else
                                              "پچ تست + پرهیز"), 10.4, stroke)
    f.text(70, 500, "یک محصول نمی‌تواند هر چهار وضعیت را با یک فرمول پوشش دهد؛ برچسب «پوست حساس» نباید جای تشخیص را بگیرد.", 10.3, MUTE)
    return f.save("chahar-vaziyat")


# ----------------------------------------------------------- 10. evaluation chain
def f_arzyabi_chain() -> Path:
    f = Fig(900, 500, "زنجیرهٔ ارزیابی محصول پوست حساس")
    f.title_block("زنجیرهٔ ارزیابی: از طراحی آزمون تا ادعا",
                  "هر حلقهٔ ضعیف، نتیجهٔ کل را ضعیف می‌کند")
    steps = ["طراحی آزمون", "انتخاب شاخص", "نمونهٔ هدف", "اجرای کنترل‌شده", "تحلیل", "تفسیر محتاطانه", "ادعا"]
    x = 60
    for i, s in enumerate(steps):
        col = GREEN if i < 5 else GOLD
        f.rect(x, 180, 100, 90, fill="#ffffff", stroke=col, rx=10)
        f.text(x + 50, 232, s, 9.8, INK, anchor="middle")
        if i < len(steps) - 1:
            f.arrow(x + 100, 225, x + 112, 225, stroke=MUTE, sw=1.6, head=7)
        x += 112
    for i, t in enumerate(["TEWL و کورنئومتری، سنجهٔ سد", "رنگ‌سنجی، سنجهٔ قرمزی", "آزمون حسی، تجربهٔ فرد"]):
        f.text(60 + i * 260, 120, "■ " + t, 10.4, INK2)
    f.rect(60, 320, 780, 120, fill=RED_L, stroke=RED, rx=12)
    f.text(820, 348, "سه ادعای غیرقابل دفاع", 11.4, RED, weight="bold")
    f.text(810, 376, "«بدون حساسیت»  •  «مناسب همهٔ پوست‌ها»  •  «اثر قطعی در ۲۴ ساعت»", 10.2, INK2)
    f.text(810, 404, "ادعای قابل دفاع، همیشه سه جزء دارد: سنجه، مدت، و گروه مقایسه.", 10.2, INK2)
    return f.save("zanjire-arzyabi")


if __name__ == "__main__":
    made = []
    for fn in (f_tewl_gradient, f_surfactant_map, f_bar_tahrik, f_ph_trajectory,
               f_ekzema_loop, f_saramid_ratio, f_qc_flow, f_mavad_map,
               f_chahar_vaziyat, f_arzyabi_chain):
        made.append(fn())
    for p in made:
        print(p.name, p.stat().st_size)
