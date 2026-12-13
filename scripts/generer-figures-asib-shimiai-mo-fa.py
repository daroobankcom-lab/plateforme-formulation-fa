#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""شکل‌های برداری کتاب «آسیب‌های شیمیایی مو و بازسازی» (asib-shimiai-mo-bazsazi-fa).

همهٔ شکل‌ها از صفر و بدون وابستگی خارجی تولید می‌شوند: هر فایل SVG مستقل است و
فونت وزیرمتن را به‌صورت base64 درون خود دارد (سازگار با scripts/svg_figure.py که
در مسیر ساخت PDF، شکل را با موتور RTL دوباره می‌کشد).

پالت کتاب: کرم #faf7f2، مرکب #22302b، مسی #8a5a12، زیتونی #2f6b45، گرافیت #3d4a54.

اسکریپت idempotent است: اجرای دوباره همان فایل‌ها را بازتولید می‌کند.
خروجی: content/livres/asib-shimiai-mo-bazsazi-fa/images/svg/*.svg
"""
from __future__ import annotations

import math
from base64 import b64encode
from html import escape
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DEST = REPO / "content/livres/asib-shimiai-mo-bazsazi-fa/images/svg"
FONT = b64encode((REPO / "public/fonts/vazirmatn-400.woff2").read_bytes()).decode()

INK = "#22302b"
COPPER = "#8a5a12"
OLIVE = "#2f6b45"
GRAPH = "#3d4a54"
CREAM = "#faf7f2"
SAND = "#f2ece1"
LINE = "#c9bfae"
MUTED = "#5b6b64"
RED = "#a1563f"
BLUE = "#3d5a7a"
GOLD = "#b98a3c"
VIOLET = "#6a4f8a"

W, H = 920, 560
FSCALE = 1.13


# ───────────────────────────────────────────────────────────── primitives
def rect(x, y, w, h, fill, r=0, stroke=None, sw=1.4):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'rx="{r}" fill="{fill}"{s}/>')


def line(x1, y1, x2, y2, c=INK, w=1.8, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{c}" stroke-width="{w}"{d}/>')


def poly(pts, c=INK, w=2.0, dash=None, close=False, fill="none"):
    """Polyline/polygon. Note : svg_figure.py remplace un « fill » absent par du
    noir pour les polygones ; on écrit donc toujours un fill explicite."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    tag = "polygon" if close else "polyline"
    return (f'<{tag} points="{p}" fill="{fill}" stroke="{c}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"{d}/>')


def circle(cx, cy, r, fill, stroke=None, sw=1.2):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}"{s}/>'


def txt(x, y, s, size=15, c=INK, anchor="middle", weight=None):
    # svg_figure.py compose le texte persan dans une boîte insérée par
    # insert_htmlbox : le moteur RTL place le premier caractère à droite de la
    # boîte. L'ancrage « start » se comporte donc comme un ancrage à droite.
    size = round(size * FSCALE, 2)
    w = ' font-weight="800"' if weight else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" '
            f'direction="rtl" text-anchor="{anchor}"{w}>{escape(s)}</text>')


def tw(x, y, w, s, size=14, c=INK, lh=None):
    lh = lh or size * 1.55
    return "".join(txt(x, y + i * lh, part, size, c) for i, part in enumerate(s.split("\n")))


def arrow(x1, y1, x2, y2, c=COPPER, w=2.2):
    ang = math.atan2(y2 - y1, x2 - x1)
    L, a = 9.0, 0.42
    p1 = (x2 - L * math.cos(ang - a), y2 - L * math.sin(ang - a))
    p2 = (x2 - L * math.cos(ang + a), y2 - L * math.sin(ang + a))
    return line(x1, y1, x2, y2, c, w) + poly([p1, (x2, y2), p2], c, w, close=True)


def box(x, y, w, h, title, body="", fill=SAND, stroke=LINE, tsize=15, bsize=12.5):
    out = [rect(x, y, w, h, fill, 10, stroke)]
    out.append(txt(x + w / 2, y + 26, title, tsize, INK, weight=True))
    if body:
        out.append(txt(x + w / 2, y + 26 + bsize * 1.75, body, bsize, MUTED))
    return "".join(out)


def chip(x, y, w, h, label, fill, tc=INK, size=12.5):
    return (rect(x, y, w, h, fill, 8, LINE)
            + txt(x + w / 2, y + h / 2 + size * 0.36, label, size, tc))


def head(title, sub):
    return (rect(0, 0, W, 76, INK)
            + txt(W / 2, 36, title, 23, "#ffffff", weight=True)
            + txt(W / 2, 62, sub, 12.5, "#d8d2c6"))


def foot(s):
    return txt(W / 2, H - 16, s, 12, MUTED)


def save(key, title, body, subtitle, note):
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
        f'width="{W}" height="{H}" font-family="Vazirmatn, Tahoma, sans-serif">'
        f'<title>{escape(title)}</title>'
        f'<style>@font-face{{font-family:Vazirmatn;src:url(data:font/woff2;base64,{FONT}) '
        f'format("woff2")}}</style>'
        f'{rect(0, 0, W, H, CREAM)}'
        f'{head(title, subtitle)}'
        f'{body}'
        f'{foot(note)}'
        f'</svg>\n'
    )
    DEST.mkdir(parents=True, exist_ok=True)
    (DEST / f"{key}.svg").write_text(svg, encoding="utf-8")


# ─────────────────────────────────────────── ۱. پنج پرسش تشخیصی
def f_panj_porsesh():
    b = []
    qs = [
        ("کدام لایه؟", "کوتیکول، لیپید داخلی، کورتکس، مدولا", "#eef4ef", OLIVE),
        ("کدام مسیر؟", "اکسایشی، قلیایی، حرارتی، مکانیکی", "#f4f0e8", COPPER),
        ("چقدر شدید؟", "سطحی، متوسط، ساختاری", "#eef1f5", BLUE),
        ("چقدر برگشت‌پذیر؟", "ظاهری، بخشی، برگشت‌ناپذیر", "#f2eef6", VIOLET),
        ("کدام آزمون؟", "کشش، اصطکاک، تخلخل، تصویر", "#f7efec", RED),
    ]
    for i, (q, a, fill, col) in enumerate(qs):
        y = 100 + i * 82
        b.append(rect(48, y, 824, 68, fill, 10, LINE))
        b.append(rect(48, y, 6, 68, col, 3))
        b.append(txt(800, y + 28, q, 15.5, INK, weight=True))
        b.append(txt(800, y + 52, a, 12.5, MUTED))
        b.append(circle(84, y + 34, 19, "#ffffff", col, 1.6))
        b.append(txt(84, y + 40, str(i + 1).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")),
                     15, col, weight=True))
    b.append(rect(48, 508, 824, 30, "#ffffff", 8, LINE))
    b.append(txt(460, 528, "پاسخ هر پنج پرسش، پیش از انتخاب محصول و پیش از نوشتن فرمول", 12.5, MUTED))
    save("panj-porsesh-tashkhis", "پنج پرسش تشخیصی پیش از مداخله", "".join(b),
         "ترتیب پرسش‌ها مهم است: از ناحیه به آزمون", "طرح پرسش‌ها قراردادی آموزشی است، نه مقیاس بالینی.")


# ─────────────────────────────────────────── ۲. کوتیکول: پولک و سیمان
def f_kotikol():
    b = []
    # سه حالت: سالم، بازشده، کنده‌شده
    states = [("کوتیکول سالم", "لبه‌ها خوابیده، بازتاب یکنواخت", "#eef4ef", OLIVE, 0.0),
              ("لبه‌های بلندشده", "سایش، شویندهٔ قوی، خشک‌کردن با حوله", "#f4f0e8", COPPER, 0.55),
              ("پولک کنده‌شده", "رنگ‌بری مکرر، اصطکاک شدید، موخوره", "#f7efec", RED, 1.0)]
    for i, (name, desc, fill, col, sev) in enumerate(states):
        x = 44 + i * 288
        b.append(rect(x, 96, 268, 250, fill, 12, LINE))
        b.append(txt(x + 134, 122, name, 14.5, INK, weight=True))
        b.append(txt(x + 134, 144, desc, 11.2, MUTED))
        # محور ساقه
        cx = x + 134
        b.append(rect(cx - 48, 164, 100, 140, "#eee7da", 3, "#dfd6c6"))
        # پولک‌ها از بالا به پایین؛ لبهٔ آزاد پایینی، به بیرون بلند می‌شود
        for k in range(5):
            yy = 166 + k * 27
            lift = (4 + 30 * sev) * (0.6 + 0.1 * k)
            b.append(poly([(cx - 46, yy), (cx + 46, yy),
                           (cx + 46 + lift * 0.7, yy + 10 + lift),
                           (cx - 46, yy + 16)],
                          col, 1.5, close=True,
                          fill=("#ffffff" if sev < 0.6 else "#fdf6f2")))
        b.append(txt(cx, 330, "نوک مو به سمت پایین", 10.4, MUTED))
    b.append(rect(44, 360, 824, 150, "#ffffff", 12, LINE))
    b.append(txt(800, 390, "چرا «صاف‌کردن سطح» با «ترمیم کوتیکول» یکی نیست", 15, INK, weight=True))
    b.append(txt(800, 418, "فیلم و پلیمر کاتیونی، ناهمواری را می‌پوشانند و بازتاب را یکنواخت می‌کنند.", 12.5, MUTED))
    b.append(txt(800, 442, "پولکِ کنده‌شده بازنمی‌گردد؛ آنچه برمی‌گردد، ظاهر و اصطکاک است.", 12.5, MUTED))
    b.append(txt(800, 466, "کوتیکول در چند لایه روی هم قرار دارد؛ یک لایهٔ ازدست‌رفته جایگزین نمی‌شود.", 12.5, MUTED))
    b.append(txt(800, 490, "قاعدهٔ سنجش: بازتاب، اصطکاک و شمارش شکستگی، سه شاهد مستقل‌اند.", 12.5, MUTED))
    save("kotikol-se-halat", "کوتیکول: سه حالت آسیب پولک", "".join(b),
         "لبهٔ پولک، نخستین قربانی فرایندهای آرایشی",
         "نمودار شماتیک است؛ مقیاس پولک‌ها واقعی نیست.")


# ─────────────────────────────────────────── ۳. ساختار ساقه و ناحیهٔ آسیب
def f_layeha():
    b = []
    layers = [("لایهٔ آب‌گریز سطحی (18-MEA)", "دفع آب، درخشش", "رنگ‌بری قوی، شویندهٔ قوی", "#eef4ef", OLIVE),
              ("کوتیکول و سیمان سلولی", "حفاظت مکانیکی، بازتاب نور", "باز شدن پولک، موخوره", "#f4f0e8", COPPER),
              ("لیپیدهای داخلی (CMA)", "کنترل عبور آب", "خروج لیپید، تخلخل", "#eef1f5", BLUE),
              ("کورتکس: کراتین + پیوند", "استحکام کششی، فنریت", "اکسایش دی‌سولفید", "#f2eef6", VIOLET),
              ("مدولا", "بی‌نقش در استحکام", "تغییر ظاهری در موی قطور", "#f2f2f2", GRAPH)]
    for i, (name, role, dmg, fill, col) in enumerate(layers):
        y = 96 + i * 66
        b.append(rect(40, y, 560, 54, fill, 10, LINE))
        b.append(rect(40, y, 5, 54, col, 2))
        b.append(txt(580, y + 22, name, 13.8, INK, weight=True))
        b.append(txt(580, y + 42, role, 11.4, MUTED))
        b.append(txt(308, y + 32, dmg, 11.4, col))
        if i < 4:
            b.append(line(40, y + 54, 600, y + 54, "#e4dccd", 1))
    b.append(rect(620, 96, 258, 318, "#ffffff", 12, LINE))
    b.append(txt(749, 124, "سه پیوند کورتکس", 14.5, INK, weight=True))
    bonds = [("دی‌سولفید", "قوی، حساس به احیا", COPPER),
             ("یونی", "وابسته به pH", BLUE),
             ("هیدروژنی", "وابسته به آب", OLIVE)]
    for k, (nm, desc, col) in enumerate(bonds):
        y = 150 + k * 84
        b.append(rect(640, y, 218, 68, "#fafbf9", 8, LINE))
        b.append(circle(662, y + 34, 9, col))
        b.append(txt(846, y + 30, nm, 13, INK, weight=True))
        b.append(txt(846, y + 52, desc, 11.2, MUTED))
    b.append(rect(620, 428, 258, 92, "#f4f0e8", 12, LINE))
    b.append(txt(749, 456, "پیام ساختاری", 13.5, COPPER, weight=True))
    b.append(txt(749, 482, "هر فرمول، یک لایه را هدف می‌گیرد؛", 11.5, MUTED))
    b.append(txt(749, 502, "ادعای «همه‌لایه» نیازمند چند آزمون است.", 11.5, MUTED))
    save("layehaye-saghe-va-payvand", "لایه‌های ساقه و ناحیهٔ آسیب هر یک", "".join(b),
         "از سطح آب‌گریز تا مدولا؛ سه پیوند تعیین‌کنندهٔ کورتکس",
         "ضخامت لایه‌ها در نمودار، نمایشی است؛ نسبت واقعی در موی نازک و قطور تفاوت دارد.")


# ─────────────────────────────────────────── ۴. نقشهٔ اکسایش دی‌سولفید
def f_oksayesh():
    b = []
    steps = [("Cys–S–S–Cys", "دی‌سولفید سالم", "#eef4ef", OLIVE),
             ("Cys–SO₂H", "اسید سیستئیک (مرحلهٔ ۱)", "#f4f0e8", GOLD),
             ("Cys–SO₃H", "اسید سیستئیک (مرحلهٔ ۲)", "#f7efec", COPPER),
             ("شکست زنجیره", "افت استحکام، شکنندگی", "#f2eef6", VIOLET)]
    for i, (chem, label, fill, col) in enumerate(steps):
        y = 104 + i * 88
        b.append(rect(48, y, 300, 70, fill, 10, LINE))
        b.append(txt(198, y + 30, chem, 15, col, weight=True))
        b.append(txt(198, y + 54, label, 11.5, MUTED))
        if i < 3:
            b.append(arrow(198, y + 70, 198, y + 86, MUTED, 2))
    b.append(rect(372, 104, 500, 350, "#ffffff", 12, LINE))
    b.append(txt(846, 134, "سه پیامد قابل سنجش", 15, INK, weight=True))
    cons = [("۱. استحکام کششی مرطوب کاهش می‌یابد", "کشش مرطوب، پیش و پس از تیمار، با شاهد"),
            ("۲. پروتئین محلول آزاد می‌شود", "سنجش پروتئین در محلول شوینده یا آب خیساندن"),
            ("۳. بار سطحی و تخلخل تغییر می‌کند", "جذب رنگ، زاویهٔ تماس، میکروسکوپ")]
    for k, (t1, t2) in enumerate(cons):
        y = 158 + k * 94
        b.append(rect(392, y, 460, 78, "#fafbf9", 8, LINE))
        b.append(txt(832, y + 30, t1, 12.5, INK, weight=True))
        b.append(txt(832, y + 54, t2, 11.4, MUTED))
    b.append(rect(48, 470, 824, 46, "#f4f0e8", 10, LINE))
    b.append(txt(830, 498, "قاعده: اکسایش برگشت‌پذیر نیست؛ اسید سیستئیک با شست‌وشو حذف نمی‌شود.", 12.8, COPPER))
    save("oksayesh-disolfid-se-pegah", "اکسایش دی‌سولفید: مسیر و پیامد", "".join(b),
         "از پیوند سالم تا اسید سیستئیک و افت استحکام",
         "مراحل اکسایش ساده‌سازی شده‌اند؛ در الیاف، واکنش‌های موازی هم رخ می‌دهد.")


# ─────────────────────────────────────────── ۵. pH و تورم الیاف
def f_ph_tavarom():
    b = []
    # محورها
    x0, y0 = 110, 440
    x1, y1 = 830, 120
    b.append(line(x0, y0, x1, y0, GRAPH, 1.6))
    b.append(line(x0, y0, x0, y1, GRAPH, 1.6))
    b.append(txt(470, 500, "pH محلول", 13, INK, weight=True))
    b.append(txt(56, 280, "تورم الیاف", 13, INK, weight=True))
    # منحنی نمادین: تورم کم در pH اسیدی، افزایش در قلیایی
    pts = []
    for i in range(0, 71):
        ph = 2 + i * 0.14
        swell = 2 + 20 / (1 + math.exp(-(ph - 8.2) * 1.5))
        x = x0 + (ph - 2) / 10 * (x1 - x0)
        y = y0 - (swell - 2) / 22 * (y0 - y1)
        pts.append((x, y))
    b.append(poly(pts + [(pts[-1][0], y0), (pts[0][0], y0)], "#f4efe4", 0, close=True))
    b.append(poly(pts, COPPER, 3))
    # نوارهای pH
    for ph, label, col in [(3.5, "اسیدی: انقباض، پولک خوابیده", OLIVE),
                           (5.5, "نزدیک خنثی: کم‌آسیب", GOLD),
                           (9.5, "قلیایی: تورم، بلند شدن پولک", RED)]:
        x = x0 + (ph - 2) / 10 * (x1 - x0)
        b.append(line(x, y0, x, y1 + 10, col, 1.2, "5 4"))
        b.append(txt(x, y1 - 4, label, 11.2, col))
    b.append(txt(470, 530, "منحنی کیفی است؛ مقدار مطلق تورم به نوع مو، دما و زمان وابسته است.", 11.5, MUTED))
    save("ph-tavarom-kifiat", "pH و تورم الیاف: منحنی کیفی", "".join(b),
         "هرچه pH بالاتر، نفوذ و تورم بیشتر",
         "این منحنی، مدل مفهومی است و عدد اندازه‌گیری‌شدهٔ یک نمونهٔ خاص نیست.")


# ─────────────────────────────────────────── ۶. سه خانوادهٔ رنگ
def f_se_khanevade_rang():
    b = []
    fams = [("رنگ اکسیداتیو (دائم)", "پیش‌ساز + اکسیدان، pH قلیایی ۹ تا ۱۰", "نفوذ و واکنش در کورتکس", "#f4f0e8", COPPER),
            ("رنگ نیمه‌دائم", "رنگ مستقیم اسیدی/کاتیونی، pH نزدیک خنثی", "نفوذ محدود، بدون اکسیدان", "#eef1f5", BLUE),
            ("رنگ مستقیم موقت", "رنگدانهٔ بزرگ، اتصال سطحی", "پوشش کوتیکول، آبکشی سریع", "#eef4ef", OLIVE)]
    for i, (name, mech, site, fill, col) in enumerate(fams):
        x = 40 + i * 284
        b.append(rect(x, 96, 264, 250, fill, 12, LINE))
        b.append(txt(x + 132, 124, name, 13.5, INK, weight=True))
        b.append(txt(x + 132, 170, "سازوکار:", 11, MUTED))
        b.append(txt(x + 132, 192, mech, 11.2, INK))
        b.append(txt(x + 132, 238, "محل اثر:", 11, MUTED))
        b.append(txt(x + 132, 260, site, 11.2, INK))
        # عمق نفوذ
        b.append(rect(x + 40, 286, 184, 16, "#ffffff", 6, LINE))
        depth = [184, 96, 30][i]
        b.append(rect(x + 40, 286, depth, 16, col, 6))
        b.append(txt(x + 132, 322, "عمق نفوذ نمادین", 10.2, MUTED))
    b.append(rect(40, 360, 840, 156, "#ffffff", 12, LINE))
    b.append(txt(856, 390, "آنچه رنگ می‌کند، همان چیزی است که آسیب می‌زند", 15, INK, weight=True))
    rows = [("اکسیدان + pH قلیایی", "باز شدن پولک و تورم، شرط نفوذ رنگ", "آسیب اکسایشی و قلیایی همزمان"),
            ("رنگ مستقیم بدون اکسیدان", "نفوذ سطحی‌تر، آسیب کمتر", "پایداری رنگ کمتر، شست‌وشوپذیری بیشتر"),
            ("رنگ‌بری (بلیچ)", "اکسایش ملانین و پیوند", "برگشت‌ناپذیرترین مسیر رنگ")]
    for k, (a, bcol, c) in enumerate(rows):
        y = 406 + k * 34
        b.append(txt(300, y, a, 11.8, INK, weight=True))
        b.append(txt(560, y, bcol, 11.4, MUTED))
        b.append(txt(830, y, c, 11.4, COPPER))
    save("se-khanevade-rang", "سه خانوادهٔ رنگ و سازوکار آن‌ها", "".join(b),
         "دائم، نیمه‌دائم و موقت؛ سه سطح نفوذ و سه سطح آسیب",
         "عمق نفوذ در نمودار، نمادین است و به فرمول، pH و زمان بستگی دارد.")


# ─────────────────────────────────────────── ۷. دوگانهٔ احیا و بازسازی پیوند
def f_ehya_bazsazi():
    b = []
    cols = [("مرحلهٔ ۱ — احیا", "دی‌سولفید به سیستئین باز می‌شود", "#f4f0e8", COPPER),
            ("مرحلهٔ ۲ — شکل‌دهی", "ساقه در شکل جدید قرار می‌گیرد", "#eef1f5", BLUE),
            ("مرحلهٔ ۳ — اکسایش مجدد", "پیوند جدید شکل می‌گیرد", "#eef4ef", OLIVE)]
    for i, (t, d, fill, col) in enumerate(cols):
        x = 40 + i * 284
        b.append(rect(x, 96, 264, 96, fill, 12, LINE))
        b.append(txt(x + 132, 124, t, 13.5, col, weight=True))
        b.append(txt(x + 132, 150, d, 11.4, MUTED))
        if i < 2:
            b.append(arrow(x + 264, 144, x + 284, 144, MUTED, 2))
    b.append(rect(40, 214, 404, 296, "#ffffff", 12, LINE))
    b.append(txt(372, 244, "چه چیزی به دست می‌آید", 14.5, INK, weight=True))
    gains = ["شکل جدید پایدار (تا احیای بعدی)",
             "کاهش حجم و وز در موی مجعد",
             "افزایش صافی و درخشش سطحی",
             "کاهش زمان خشک‌شدن"]
    for k, g in enumerate(gains):
        b.append(txt(420, 278 + k * 30, "• " + g, 11.8, INK))
    b.append(txt(372, 410, "هزینهٔ ساختاری", 14.5, COPPER, weight=True))
    costs = ["افت استحکام کششی در چرخه‌های بعدی",
             "خطر سوختگی شیمیایی پوست سر",
             "شکنندگی اگر بیش از حد تکرار شود"]
    for k, c in enumerate(costs):
        b.append(txt(420, 440 + k * 26, "• " + c, 11.4, MUTED))
    b.append(rect(464, 214, 416, 296, "#fafbf9", 12, LINE))
    b.append(txt(828, 244, "قاعدهٔ چرخهٔ ایمن", 14.5, INK, weight=True))
    rules = [("۱. فاصلهٔ زمانی", "چرخهٔ احیا روی موی آسیب‌دیده تکرار نشود"),
             ("۲. آزمون رشته", "کشش مرطوب پیش از هر چرخه"),
             ("۳. مرز پزشکی", "زخم یا تاول = توقف و ارجاع"),
             ("۴. ادعای درست", "«شکل جدید» نه «ترمیم ساختاری»")]
    for k, (a, c) in enumerate(rules):
        y = 278 + k * 50
        b.append(txt(838, y, a, 11.8, INK, weight=True))
        b.append(txt(838, y + 20, c, 11.2, MUTED))
    save("ehya-bazsazi-payvand", "احیای شیمیایی: سه مرحله و دو حساب", "".join(b),
         "شکل جدید به دست می‌آید؛ استحکام، هزینه می‌شود",
         "جزئیات پروتکل حرفه‌ای و سقف مقرراتی، خارج از دامنهٔ این شکل است.")


# ─────────────────────────────────────────── ۸. فرمالدهید و مقررات
def f_formaldehyde():
    b = []
    regions = [("اتحادیهٔ اروپا", "فرمالدهید در پیوست II (ممنوع)؛ آزادکننده‌ها مجاز با سقف و برچسب", "releases formaldehyde در ≥ ۱۰ ppm", "#eef4ef", OLIVE),
               ("برزیل (ANVISA)", "استفاده به‌عنوان صاف‌کننده ممنوع؛ سقف نگه‌دارنده ۰٫۲٪", "فروش محصول صاف‌کنندهٔ حاوی فرمالدهید ممنوع", "#f4f0e8", COPPER),
               ("ایالات متحده (FDA)", "قاعدهٔ پیشنهادی منع، در مرحلهٔ پیشنویس", "بدون قاعدهٔ نهایی؛ هشدار OSHA پابرجاست", "#eef1f5", BLUE)]
    for i, (name, rule, note, fill, col) in enumerate(regions):
        y = 96 + i * 104
        b.append(rect(40, y, 840, 92, fill, 12, LINE))
        b.append(txt(850, y + 28, name, 14, col, weight=True))
        b.append(txt(850, y + 52, rule, 11.6, INK))
        b.append(txt(850, y + 74, note, 11.0, MUTED))
    b.append(rect(40, 424, 840, 92, "#ffffff", 12, LINE))
    b.append(txt(850, 452, "چرا «بدون فرمالدهید» به‌تنهایی کافی نیست", 14, INK, weight=True))
    b.append(txt(850, 476, "متیلن گلیکول و سایر آزادکننده‌ها در گرما فرمالدهید آزاد می‌کنند؛", 11.6, MUTED))
    b.append(txt(850, 498, "برچسب بدون آزمون هوای کارگاه، ادعای ایمنی نیست.", 11.6, MUTED))
    save("formaldehyde-moghararat", "فرمالدهید در صاف‌کننده‌ها: وضعیت مقرراتی", "".join(b),
         "سه حوزهٔ مقرراتی، سه وضعیت متفاوت",
         "وضعیت مقرراتی متغیر است؛ پیش از هر تصمیم، متن جاری مرجع رسمی بازار هدف را بخوانید.")


# ─────────────────────────────────────────── ۹. حرارت و موی حبابی
def f_hararat():
    b = []
    # محور دما
    x0, x1 = 90, 840
    y = 250
    b.append(line(x0, y, x1, y, GRAPH, 2))
    for t, label in [(20, "۲۰"), (100, "۱۰۰"), (150, "۱۵۰"), (180, "۱۸۰"), (220, "۲۲۰"), (240, "۲۴۰")]:
        x = x0 + (t - 20) / 240 * (x1 - x0)
        b.append(line(x, y - 8, x, y + 8, GRAPH, 1.6))
        b.append(txt(x, y + 30, label + "°C", 11.5, MUTED))
    b.append(txt(470, y + 58, "دمای ابزار (اتو/سشوار) — مقیاس تقریبی", 11.8, INK))
    zones = [(60, 140, "آب‌زدایی برگشت‌پذیر", "#eef4ef", OLIVE),
             (140, 190, "منطقهٔ گذار: Tg کراتین", "#f4f0e8", COPPER),
             (190, 240, "حباب‌زایی و تخریب", "#f7efec", RED)]
    for a, c, label, fill, col in zones:
        xa = x0 + (a - 20) / 240 * (x1 - x0)
        xc = x0 + (c - 20) / 240 * (x1 - x0)
        b.append(rect(xa, y - 76, xc - xa, 46, fill, 8, col))
        b.append(txt((xa + xc) / 2, y - 48, label, 10.8, col))
    b.append(rect(40, 340, 840, 176, "#ffffff", 12, LINE))
    b.append(txt(850, 368, "سه واقعیت دربارهٔ حرارت", 14.5, INK, weight=True))
    facts = ["۱. موی خیس، حرارت را به بخار تبدیل می‌کند؛ بخار محبوس، حباب می‌سازد.",
             "۲. هر پاس اتو، رطوبت را کم می‌کند؛ رطوبت از دست رفته، شکنندگی می‌آورد.",
             "۳. آسیب حرارتی با آسیب شیمیایی جمع می‌شود؛ نه جای آن را می‌گیرد."]
    for k, f in enumerate(facts):
        b.append(txt(850, 398 + k * 32, f, 11.8, MUTED))
    b.append(txt(470, 532, "محدوده‌ها قراردادی‌اند و به نوع مو، رطوبت و زمان تماس بستگی دارند.",
                 11.4, MUTED))
    save("hararat-tg-habab", "حرارت: از آب‌زدایی تا حباب", "".join(b),
         "دمای ابزار و سه ناحیهٔ پیامد",
         "Tg کراتین در منابع مختلف حدود ۱۴۰ تا ۲۳۰ درجه و وابسته به رطوبت گزارش شده است.")


# ─────────────────────────────────────────── ۱۰. آزمون‌های سنجش آسیب
def f_azmoonha():
    b = []
    groups = [("آزمون‌های کارگاهی (بدون تجهیزات)", OLIVE, "#eef4ef",
               ["کشش مرطوب", "اصطکاک و شانه‌پذیری", "شمارش شکستگی", "درخشش تصویری"]),
              ("آزمون‌های آزمایشگاهی", BLUE, "#eef1f5",
               ["استحکام کششی (دستگاه)", "تخلخل و جذب آب", "پروتئین آزادشده", "میکروسکوپ و SEM"])]
    for i, (title, col, fill, items) in enumerate(groups):
        y = 96 + i * 196
        b.append(rect(40, y, 500, 176, fill, 12, LINE))
        b.append(txt(520, y + 28, title, 13.5, col, weight=True))
        for k, it in enumerate(items):
            yy = y + 62 + k * 28
            b.append(circle(66, yy - 5, 5, col))
            b.append(txt(498, yy, it, 11.8, INK))
    b.append(rect(560, 96, 320, 372, "#ffffff", 12, LINE))
    b.append(txt(840, 124, "هر آزمون چه می‌گوید", 13.5, INK, weight=True))
    rows = [("کشش مرطوب", "افت فنریت و شکنندگی"),
            ("اصطکاک", "اثر نرم‌کننده و فیلم"),
            ("شمارش شکستگی", "شاخص نیمه‌عینی مصرفی"),
            ("درخشش", "صافی و بازتاب سطح"),
            ("تخلخل", "آسیب لیپیدی و کوتیکولی"),
            ("پروتئین آزاد", "تخریب کورتکس"),
            ("میکروسکوپ", "شکل پولک و حباب")]
    for k, (a, c) in enumerate(rows):
        y = 154 + k * 42
        b.append(txt(858, y, a, 11.6, INK, weight=True))
        b.append(txt(858, y + 18, c, 10.8, MUTED))
    b.append(rect(40, 484, 840, 32, "#f4f0e8", 8, LINE))
    b.append(txt(850, 505, "سه شرط اعتبار: نمونهٔ شاهد، شرایط ثابت، ثبت تعداد نمونه.", 12, COPPER))
    save("hasht-azmoon-dastebandi", "هشت آزمون سنجش آسیب: دسته‌بندی", "".join(b),
         "چهار آزمون کارگاهی و چهار آزمون تخصصی",
         "فهرست آزمون‌ها جامع نیست؛ انتخاب، به ادعای محصول و منابع آزمون بستگی دارد.")


# ─────────────────────────────────────────── ۱۱. سه سطح بازسازی
def f_se_sath():
    b = []
    levels = [("سطح ۱ — پوشش سطحی", "فیلم، پلیمر، سیلیکون", "کاهش اصطکاک، درخشش", "چند ساعت تا یک شست‌وشو", "#eef4ef", OLIVE),
              ("سطح ۲ — کاهش شکستگی", "پروتئین سبک، پپتید، پلیمر", "افت شمارش شکستگی در آزمون", "تا شست‌وشوی بعدی", "#f4f0e8", COPPER),
              ("سطح ۳ — تغییر شیمیایی", "فناوری پیوندساز با شواهد خاص", "اثر مکانیکی در آزمون تخصصی", "پرسش باز؛ بسته به ماده", "#f2eef6", VIOLET)]
    for i, (name, mat, effect, dur, fill, col) in enumerate(levels):
        y = 96 + i * 118
        b.append(rect(40, y, 840, 106, fill, 12, LINE))
        b.append(rect(40, y, 6, 106, col, 3))
        b.append(txt(852, y + 30, name, 14.5, col, weight=True))
        b.append(txt(852, y + 54, "ابزار: " + mat, 11.6, INK))
        b.append(txt(852, y + 76, "شاهد قابل قبول: " + effect, 11.6, MUTED))
        b.append(txt(852, y + 96, "دوام: " + dur, 11.4, MUTED))
    b.append(rect(40, 456, 840, 60, "#ffffff", 12, LINE))
    b.append(txt(860, 482, "قاعدهٔ ادعا: هر سطح، آزمون خودش را می‌خواهد؛", 12.2, INK, weight=True))
    b.append(txt(860, 504, "ادعای سطح ۳ با آزمون سطح ۱ اثبات نمی‌شود.", 12.2, COPPER))
    save("se-sath-bazsazi-mantaghi", "سه سطح بازسازی و شاهد هر سطح", "".join(b),
         "پوشش، کاهش شکستگی، تغییر شیمیایی",
         "مرزها آموزشی‌اند؛ یک محصول می‌تواند هم‌زمان در دو سطح اثر بگذارد.")


# ─────────────────────────────────────────── ۱۲. ماتریس سازگاری فرایندها
def f_matrice():
    b = []
    ops = ["رنگ دائم", "رنگ‌بری", "احیا", "صاف‌کننده", "حرارت"]
    x0, y0 = 96, 120
    cw, ch = 112, 58
    for j, o in enumerate(ops):
        b.append(txt(x0 + cw * j + cw / 2, y0 - 16, o, 10.4, INK, weight=True))
    for i, o in enumerate(ops):
        b.append(txt(x0 + cw * 5 + 12, y0 + ch * i + ch / 2 + 4, o, 10.4, INK, weight=True, anchor="start"))
    risk = {(0, 0): 2, (0, 1): 3, (0, 2): 1, (0, 3): 3, (0, 4): 2,
            (1, 1): 3, (1, 2): 3, (1, 3): 3, (1, 4): 3,
            (2, 2): 3, (2, 3): 3, (2, 4): 2,
            (3, 3): 3, (3, 4): 3,
            (4, 4): 2}
    colors = {1: "#eef4ef", 2: "#f4f0e8", 3: "#f7efec"}
    strokes = {1: OLIVE, 2: GOLD, 3: RED}
    for i in range(5):
        for j in range(5):
            k = (min(i, j), max(i, j))
            if i == j:
                b.append(rect(x0 + cw * j + 2, y0 + ch * i + 2, cw - 4, ch - 4, "#eeeeee", 6, LINE))
                b.append(txt(x0 + cw * j + cw / 2, y0 + ch * i + ch / 2 + 4, "همان", 10.5, MUTED))
                continue
            lvl = risk.get(k, 1)
            b.append(rect(x0 + cw * j + 2, y0 + ch * i + 2, cw - 4, ch - 4,
                          colors[lvl], 6, strokes[lvl]))
            label = {1: "مراقبت", 2: "احتیاط", 3: "پرهیز"}[lvl]
            b.append(txt(x0 + cw * j + cw / 2, y0 + ch * i + ch / 2 + 4, label, 10.5, strokes[lvl]))
    b.append(rect(40, 452, 840, 64, "#ffffff", 12, LINE))
    b.append(txt(860, 476, "قاعدهٔ طلایی هم‌پوشانی: فاصلهٔ زمانی و آزمون رشته، پیش از هر ترکیب.", 12.2, INK, weight=True))
    b.append(txt(860, 498, "ماتریس، راهنمای آموزشی است؛ پروتکل نهایی با آزمون رشته و ارزیابی پوست تعیین می‌شود.", 11.6, MUTED))
    save("matrice-sazegari-forayand", "ماتریس سازگاری فرایندهای شیمیایی و حرارتی", "".join(b),
         "کدام ترکیب، احتیاط و کدام، پرهیز می‌خواهد",
         "درجه‌بندی، جمع‌بندی آموزشی از ریسک شناخته‌شده است؛ نه امتیاز بالینی.")


# ─────────────────────────────────────────── ۱۳. تعادل پروتئین و رطوبت
def f_tavazon():
    b = []
    # چهار ربع
    cx, cy = 460, 300
    b.append(line(cx, 110, cx, 500, GRAPH, 1.2, "6 4"))
    b.append(line(140, cy, 790, cy, GRAPH, 1.2, "6 4"))
    quads = [("پروتئین زیاد / رطوبت کم", "شکنندگی، زبری، مقاومت کششی", 300, 170, "#f7efec", RED),
             ("رطوبت زیاد / پروتئین کم", "شلی، کشیدگی، از دست رفتن فنریت", 620, 170, "#eef1f5", BLUE),
             ("تعادل", "فنریت، درخشش، شانه‌پذیری", 620, 430, "#eef4ef", OLIVE),
             ("کم‌آبی و کم‌پروتئین", "خشکی، الکتریسیته، وز", 300, 430, "#f4f0e8", COPPER)]
    for t, d, x, y, fill, col in quads:
        b.append(rect(x - 128, y - 44, 256, 88, fill, 10, LINE))
        b.append(txt(x, y - 14, t, 12.2, col, weight=True))
        b.append(txt(x, y + 10, d, 10.8, MUTED))
    b.append(txt(470, 528, "محور افقی: رطوبت نسبی سطح · محور عمودی: پروتئین ساختمانی", 11.4, MUTED))
    b.append(txt(160, cy - 16, "پروتئین ↑", 11, INK))
    b.append(txt(760, cy - 16, "رطوبت →", 11, INK))
    save("tavazon-protein-rOtubat", "تعادل پروتئین و رطوبت: چهار ربع تصمیم", "".join(b),
         "نه پروتئین بیشتر همیشه بهتر، نه رطوبت بیشتر",
         "محورها کیفی‌اند؛ برای تصمیم عملی، آزمون کشش مرطوب و مشاهدهٔ رفتاری لازم است.")


# ─────────────────────────────────────────── ۱۴. معماری فرمول پس از آسیب
def f_memari():
    b = []
    phases = [("فاز A — آب و آبرسان", "آب دیونیزه، گلیسرین، پانتنول، سدیم PCA", "#eef1f5", BLUE),
              ("فاز B — ساختار و امولسیون", "BTMS، الکل چرب، امولینت سبک", "#f4f0e8", COPPER),
              ("فاز C — عملکرد و pH", "پپتید، پروتئین، پلیمر، اسید، نگه‌دارنده", "#eef4ef", OLIVE)]
    for i, (t, d, fill, col) in enumerate(phases):
        x = 40 + i * 284
        b.append(rect(x, 96, 264, 120, fill, 12, LINE))
        b.append(txt(x + 132, 126, t, 13, col, weight=True))
        b.append(txt(x + 132, 160, d, 11, MUTED))
        b.append(txt(x + 132, 196, ["۲۰ تا ۷۰ °C", "۷۰ تا ۷۵ °C", "زیر ۴۰ °C"][i], 12, INK))
        if i < 2:
            b.append(arrow(x + 264, 156, x + 284, 156, MUTED, 2))
    b.append(rect(40, 240, 404, 270, "#ffffff", 12, LINE))
    b.append(txt(372, 270, "پنج محدودیت طراحی", 14.5, INK, weight=True))
    lims = ["۱. جمع دقیق ۱۰۰٫۰۰٪ با آب جبران‌گر",
            "۲. pH هدف مشخص و روش تنظیم ثبت‌شده",
            "۳. نگه‌دارندهٔ سازگار با pH اسیدی",
            "۴. پروتئین فقط زیر ۴۰ درجه",
            "۵. ادعا، متناسب با سطح اثر"]
    for k, l in enumerate(lims):
        b.append(txt(420, 304 + k * 36, l, 11.8, INK))
    b.append(rect(464, 240, 416, 270, "#fafbf9", 12, LINE))
    b.append(txt(838, 270, "خطاهای پرشمار کارگاه", 14, INK, weight=True))
    errs = ["افزودن گوار کاتیونی بدون پیش‌پخش",
            "تنظیم pH پیش از سرد شدن",
            "افزودن نگه‌دارنده در دمای بالا",
            "جمع درصد بدون آب جبران‌گر",
            "ادعای «ترمیم» برای یک فیلم سطحی"]
    for k, e in enumerate(errs):
        b.append(txt(848, 304 + k * 36, "• " + e, 11.4, MUTED))
    save("memari-formool-pas-asib-2", "معماری فرمول پس از آسیب: فاز، دما، محدودیت", "".join(b),
         "سه فاز، پنج محدودیت و پنج خطای رایج",
         "دماها بازهٔ عمومی کارگاهی‌اند؛ هر فرمول، برگهٔ فنی و آزمون خودش را دارد.")


# ─────────────────────────────────────────── ۱۵. طراحی مطالعهٔ اثربخشی
def f_motale():
    b = []
    steps = [("۱. پرسش", "کدام ادعا؟ کدام جمعیت؟"),
             ("۲. نمونه", "دستهٔ مو، تعداد، پیش‌تیمار"),
             ("۳. شاهد", "فرمول پایه بدون مادهٔ فعال"),
             ("۴. سنجش", "آزمون، ابزار، تکرار"),
             ("۵. تفسیر", "اندازهٔ اثر و محدودیت")]
    for i, (t, d) in enumerate(steps):
        x = 44 + (i % 3) * 284
        y = 104 + (i // 3) * 130
        b.append(rect(x, y, 264, 106, "#fafbf9", 12, LINE))
        b.append(circle(x + 32, y + 32, 16, "#ffffff", COPPER, 1.4))
        b.append(txt(x + 32, y + 37, str(i + 1).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")),
                     13, COPPER, weight=True))
        b.append(txt(x + 150, y + 30, t, 13, INK, weight=True))
        b.append(txt(x + 150, y + 56, d, 10.8, MUTED))
    b.append(rect(44, 372, 828, 146, "#ffffff", 12, LINE))
    b.append(txt(852, 400, "چهار تلهٔ تفسیر", 14.5, INK, weight=True))
    traps = ["تعمیم نتیجهٔ یک دستهٔ مو به همهٔ موها",
             "مقایسهٔ فرمول کامل با هیچ (بدون شاهد پایه)",
             "گزارش بهترین نتیجه به‌جای میانگین و پراکندگی",
             "نادیده‌گرفتن اثر شرطی‌سازی در اندازه‌گیری فوری"]
    for k, t in enumerate(traps):
        b.append(txt(852, 430 + k * 26, "• " + t, 11.4, MUTED))
    save("tarh-motale-asar", "طراحی مطالعهٔ اثربخشی: پنج گام و چهار تله", "".join(b),
         "ادعا بدون طرح آزمون، ادعا نیست",
         "این چارچوب، جایگزین پروتکل آماری و کمیتهٔ اخلاق نیست.")


# ─────────────────────────────────────────── ۱۶. چرخهٔ عمر محصول
def f_chrohe():
    b = []
    cx, cy, r = 460, 300, 150
    steps = ["تعریف ادعا", "طراحی فرمول", "آزمون پایداری", "چالش میکروبی",
             "آزمون اثربخشی", "برچسب و ادعا", "پایش پس از عرضه"]
    n = len(steps)
    for i, s in enumerate(steps):
        ang = -math.pi / 2 + i * 2 * math.pi / n
        x = cx + r * math.cos(ang)
        y = cy + r * math.sin(ang) * 0.86
        b.append(circle(x, y, 46, "#fafbf9", LINE, 1.2))
        b.append(txt(x, y + 4, s, 9.8, INK, weight=True))
    b.append(circle(cx, cy, 66, "#eef4ef", OLIVE, 1.4))
    b.append(txt(cx, cy - 6, "چرخهٔ عرضه", 12.5, OLIVE, weight=True))
    b.append(txt(cx, cy + 16, "بدون میان‌بر", 10.5, MUTED))
    for i in range(n):
        a1 = -math.pi / 2 + i * 2 * math.pi / n + 0.3
        a2 = -math.pi / 2 + (i + 1) * 2 * math.pi / n - 0.3
        x1 = cx + r * math.cos(a1)
        y1 = cy + r * math.sin(a1) * 0.86
        x2 = cx + r * math.cos(a2)
        y2 = cy + r * math.sin(a2) * 0.86
        b.append(arrow(x1, y1, x2, y2, "#cfc4b0", 1.6))
    b.append(txt(470, 540, "هیچ گامی را نمی‌توان با ادعای بازاریابی جایگزین کرد.", 11.4, MUTED))
    save("charkhe-omr-mahsool", "چرخهٔ عرضهٔ محصول مراقبتی", "".join(b),
         "هفت گام از ادعا تا پایش پس از عرضه",
         "ترتیب گام‌ها منطقی است؛ در عمل، بازخورد مرحلهٔ ۷ به مرحلهٔ ۱ برمی‌گردد.")


# ─────────────────────────────────────────── ۱۷. قیف شواهد
def f_ghif():
    b = []
    levels = [("ادعای بازاریابی", 780, "#f7efec", RED),
              ("مطالعهٔ آزمایشگاهی روی الیاف", 640, "#f4f0e8", GOLD),
              ("مطالعهٔ ex vivo روی دستهٔ مو", 500, "#f2f2ec", COPPER),
              ("مطالعهٔ مصرفی با شاهد", 360, "#eef1f5", BLUE),
              ("شواهد تکرارشده و مستقل", 220, "#eef4ef", OLIVE)]
    for i, (label, w, fill, col) in enumerate(levels):
        x = 460 - w / 2
        y = 100 + i * 72
        b.append(rect(x, y, w, 60, fill, 8, col))
        b.append(txt(460, y + 36, label, 12.2, INK, weight=True))
    b.append(rect(40, 470, 840, 46, "#ffffff", 12, LINE))
    b.append(txt(860, 498, "ادعای روی بسته باید در پایین‌ترین سطحی که شاهد دارد، بماند.", 12, COPPER))
    save("ghif-shavahed-eda", "قیف شواهد: از ادعا تا شاهد مستقل", "".join(b),
         "هرچه ادعا قوی‌تر، شاهد بالاتر لازم است",
         "سطح‌ها سلسله‌مراتبی‌اند؛ یک مطالعهٔ واحد، سطح «تکرارشده» نمی‌سازد.")


def main():
    f_panj_porsesh()
    f_kotikol()
    f_layeha()
    f_oksayesh()
    f_ph_tavarom()
    f_se_khanevade_rang()
    f_ehya_bazsazi()
    f_formaldehyde()
    f_hararat()
    f_azmoonha()
    f_se_sath()
    f_matrice()
    f_tavazon()
    f_memari()
    f_motale()
    f_chrohe()
    f_ghif()
    print(f"{len(list(DEST.glob('*.svg')))} figures → {DEST}")


if __name__ == "__main__":
    main()
