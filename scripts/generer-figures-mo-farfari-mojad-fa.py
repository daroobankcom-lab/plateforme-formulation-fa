#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""شکل‌های برداری آموزشی کتاب «مراقبت از موهای فرفری و مجعد» (mo-farfari-mojad-fa).

بدون هیچ وابستگی خارجی: هر شکل یک فایل SVG مستقل با فونت Vazirmatn درون‌خطی
(base64) است. رنگ‌ها با پالت کتاب یکی است: کرم #faf7f2، مرکب #22302b،
مسی #8a5a12، زیتونی #2f6b45، گرافیت #3d4a54.

اسکریپت idempotent است: اجرای دوباره همان فایل‌ها را بازتولید می‌کند.
خروجی: content/livres/mo-farfari-mojad-fa/images/svg/*.svg
"""
from __future__ import annotations

from base64 import b64encode
from html import escape
from math import cos, pi, sin
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DEST = REPO / "content/livres/mo-farfari-mojad-fa/images/svg"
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

W, H = 920, 560


# ────────────────────────────────────────────────────────── primitives
def rect(x, y, w, h, fill, r=0, stroke=None, sw=1.4):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}"{s}/>'


def line(x1, y1, x2, y2, c=INK, w=1.8, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{c}" stroke-width="{w}"{d}/>')


def poly(pts, c=INK, w=2.0, dash=None, close=False):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    tag = "polygon" if close else "polyline"
    fill = "none"
    return (f'<{tag} points="{p}" fill="{fill}" stroke="{c}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"{d}/>')


def circle(cx, cy, r, fill, stroke=None, sw=1.2):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}"{s}/>'


FSCALE = 1.13  # بزرگ‌نمایی یکنواخت متن برای خوانایی چاپ (شکل در عرض ۱۷۶ میلی‌متر چاپ می‌شود)


def txt(x, y, s, size=15, c=INK, anchor="middle", weight=None):
    size = round(size * FSCALE, 2)
    w = ' font-weight="800"' if weight else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" '
            f'direction="rtl" text-anchor="{anchor}"{w}>{escape(s)}</text>')


def tw(x, y, w, s, size=14, c=INK, lh=None):
    """متن چندخطی ساده (هر خط یک text)."""
    lh = lh or size * 1.55
    out = []
    for i, part in enumerate(s.split("\n")):
        out.append(txt(x, y + i * lh, part, size, c))
    return "".join(out)


def arrow(x1, y1, x2, y2, c=COPPER, w=2.2):
    """پیکان ساده با سر مثلثی (بدون marker)."""
    ang = __import__("math").atan2(y2 - y1, x2 - x1)
    L, a = 9.0, 0.42
    p1 = (x2 - L * cos(ang - a), y2 - L * sin(ang - a))
    p2 = (x2 - L * cos(ang + a), y2 - L * sin(ang + a))
    return (line(x1, y1, x2, y2, c, w) +
            poly([p1, (x2, y2), p2], c, w, close=True))


def box(x, y, w, h, title, body="", fill=SAND, stroke=LINE, tsize=15, bsize=13):
    out = [rect(x, y, w, h, fill, 10, stroke)]
    out.append(txt(x + w / 2, y + 26, title, tsize, INK, weight=True))
    if body:
        out.append(txt(x + w / 2, y + 26 + bsize * 1.6, body, bsize, MUTED))
    return "".join(out)


def chip(x, y, w, h, label, fill, tc=INK, size=13):
    return rect(x, y, w, h, fill, 8, LINE) + txt(x + w / 2, y + h / 2 + size * 0.36, label, size, tc)


def head(title, sub):
    return (rect(0, 0, W, 76, INK) + txt(W / 2, 36, title, 24, "#ffffff", weight=True) +
            txt(W / 2, 62, sub, 13, "#d8d2c6"))


def foot(s):
    return txt(W / 2, H - 16, s, 12.5, MUTED)


def save(key, title, body, subtitle, note):
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'font-family="Vazirmatn, Tahoma, sans-serif">'
        f'<title>{escape(title)}</title>'
        f'<style>@font-face{{font-family:Vazirmatn;src:url(data:font/woff2;base64,{FONT}) format("woff2")}}</style>'
        f'{rect(0, 0, W, H, CREAM)}'
        f'{head(title, subtitle)}'
        f'{body}'
        f'{foot(note)}'
        f'</svg>\n'
    )
    DEST.mkdir(parents=True, exist_ok=True)
    (DEST / f"{key}.svg").write_text(svg, encoding="utf-8")


# ────────────────────────────────────────────────────────── 1. الگوهای فر
def f_spectre():
    b = []
    groups = [("موج باز", "۲A", "#eef4ef", OLIVE, 26), ("موج کشیده", "۲B", "#f2f4ec", "#4f7a4a", 34),
              ("فرفری باز", "۳A", "#f4f0e8", GOLD, 46), ("فرفری تنگ", "۳B", "#f6efe6", COPPER, 58),
              ("فر حلقه‌ای", "۳C", "#f7efec", RED, 70), ("زیگزاگ", "۴A", "#f2eef0", "#7a3d5c", 86)]
    for i, (name, code, fill, col, amp) in enumerate(groups):
        x = 40 + i * 140
        b.append(rect(x, 108, 128, 232, fill, 12, LINE))
        b.append(txt(x + 64, 136, name, 14.5, INK, weight=True))
        b.append(txt(x + 64, 156, code, 12.5, MUTED))
        pts = []
        for k in range(0, 120):
            yy = 178 + k * 1.35
            xx = x + 64 + amp * 0.55 * sin(k / 6.2 * (1 + amp / 120))
            pts.append((xx, yy))
        b.append(poly(pts, col, 2.6))
    b.append(rect(40, 356, 840, 132, "#ffffff", 12, LINE))
    b.append(txt(460, 386, "آنچه این طیف نشان می‌دهد و آنچه نشان نمی‌دهد", 15, INK, weight=True))
    b.append(txt(460, 414, "شکل: پیوستگی طیفی از موج باز تا زیگزاگ — مرزها قراردادی‌اند", 13.5, MUTED))
    b.append(txt(460, 440, "شکل: رابطهٔ ضعیف با قطر، تخلخل و سلامت ساقه", 13.5, MUTED))
    b.append(txt(460, 466, "شکل: هیچ پیش‌بینی‌ای دربارهٔ نیاز به پروتئین یا حرارت", 13.5, MUTED))
    save("naghsheh-olgohaye-farfari", "طیف الگوهای فر", "".join(b),
         "شش خانوادهٔ توصیفی؛ مرزها قراردادی، نه زیستی",
         "طول و دامنهٔ نمادها تنها برای خوانایی است و مقیاس واقعی ساقه نیست.")


# ────────────────────────────────────────────────────────── 2. فولیکول
def f_follicule():
    b = []
    # پوست
    b.append(rect(60, 150, 800, 34, "#e6d9c6"))
    b.append(rect(60, 184, 800, 120, "#f0e4d4"))
    b.append(rect(60, 304, 800, 74, "#f6ecdf"))
    b.append(txt(120, 173, "اپیدرم", 13, MUTED, "start"))
    b.append(txt(120, 250, "درم", 13, MUTED, "start"))
    b.append(txt(120, 348, "بافت زیرجلدی", 13, MUTED, "start"))
    # فولیکول
    cx = 460
    b.append(rect(cx - 26, 96, 52, 60, "#f7f2e9", 6, INK))
    b.append(line(cx - 26, 156, cx - 40, 300, INK, 2))
    b.append(line(cx + 26, 156, cx + 40, 300, INK, 2))
    b.append(rect(cx - 40, 296, 80, 66, "#f3e2d2", 26, COPPER))
    b.append(txt(cx, 88, "ساقهٔ مو (رشتهٔ مرده)", 13.5, INK))
    b.append(txt(cx, 60, "بیرون پوست", 12.5, MUTED))
    # برجستگی
    b.append(circle(cx + 52, 330, 17, "#e8cdb4", COPPER))
    b.append(line(cx + 66, 344, cx + 96, 372, COPPER, 1.2))
    b.append(txt(cx + 148, 384, "برجستگی", 12.5, COPPER))
    # غده سباسه
    b.append(circle(cx - 96, 214, 30, "#f6e7b8", GOLD))
    b.append(txt(cx - 96, 270, "غدهٔ سباسه", 13, GOLD))
    # غده عرق
    b.append(poly([(cx - 200, 200), (cx - 190, 260), (cx - 210, 340)], BLUE, 2.2))
    b.append(txt(cx - 210, 372, "غدهٔ عرق", 13, BLUE))
    # عضله راست‌کننده
    b.append(line(cx - 26, 176, cx - 150, 250, OLIVE, 3))
    b.append(txt(cx - 240, 240, "عضلهٔ راست‌کننده", 13, OLIVE))
    # عروق
    b.append(poly([(cx + 96, 300), (cx + 60, 330), (cx + 40, 360)], "#b5563f", 2.4))
    b.append(txt(cx + 30, 310, "مویرگ", 12.5, "#b5563f"))
    # ماتریکس و لایه‌ها
    b.append(rect(60, 396, 380, 128, "#ffffff", 12, LINE))
    b.append(txt(250, 424, "لایه‌های ساقه از داخل به بیرون", 14.5, INK, weight=True))
    b.append(txt(250, 452, "مدولا: مغز سست، در موی نازک ممکن است نباشد", 13, MUTED))
    b.append(txt(250, 476, "کورتکس: ۷۰ تا ۹۰ درصد جرم، کراتین و پیگمنت", 13, MUTED))
    b.append(txt(250, 500, "کوتیکول: ۵ تا ۱۰ لایهٔ پولک رو به بیرون", 13, MUTED))
    b.append(rect(480, 396, 380, 128, "#ffffff", 12, LINE))
    b.append(txt(670, 424, "سه ضمیمهٔ تعیین‌کننده", 14.5, INK, weight=True))
    b.append(txt(670, 452, "سبوم: چربی سطحی، توزیع ناهموار در موی فر", 13, MUTED))
    b.append(txt(670, 476, "برجستگی: تغذیه و تنظیم چرخهٔ رشد", 13, MUTED))
    b.append(txt(670, 500, "غدهٔ عرق: مسیر آبرسانی جدا از سبوم", 13, MUTED))
    save("sakhtar-follicul-va-saghe", "آناتومی فولیکول و ساقه", "".join(b),
         "فولیکول زنده در پوست؛ ساقهٔ مرده در بیرون",
         "شکل شماتیک است: نسبت‌ها و ژرفای واقعی فولیکول در نواحی مختلف پوست سر متفاوت است.")


# ────────────────────────────────────────────────────────── 3. پیوندها
def f_payvand():
    b = []
    b.append(rect(40, 100, 420, 400, "#ffffff", 12, LINE))
    b.append(txt(250, 130, "چهار پیوند، چهار رفتار", 16, INK, weight=True))
    rows = [("دی‌سولفید", "S–S", "قوی، شکل دائمی", RED),
            ("یونی", "NH3+ … COO–", "حساس به pH و نمک", BLUE),
            ("هیدروژنی", "O⋯H", "حساس به آب و گرما", OLIVE),
            ("آب‌گریز", "زنجیرهٔ چرب", "حساس به شوینده", GOLD)]
    for i, (name, sym, note, col) in enumerate(rows):
        y = 168 + i * 80
        b.append(rect(60, y, 380, 62, "#f7f4ee", 10, LINE))
        b.append(txt(410, y + 26, name, 14.5, col, weight=True))
        b.append(txt(410, y + 48, note, 12.5, MUTED))
        b.append(txt(150, y + 38, sym, 15, INK))
    # سمت راست: زنجیره‌ها
    b.append(rect(490, 100, 390, 400, "#f7f4ee", 12, LINE))
    b.append(txt(685, 130, "شکل فر از ناهمسانی پیوندها", 15, INK, weight=True))
    for side in (-1, 1):
        pts = [(685 + side * 46 + 6 * sin(k / 5), 160 + k * 4.6) for k in range(52)]
        b.append(poly(pts, INK if side < 0 else "#8a8f93", 2.2))
    for k in range(6):
        y = 196 + k * 36
        c = RED if k % 2 == 0 else OLIVE
        b.append(line(642, y, 728, y + 7, c, 1.8))
    b.append(txt(685, 450, "سمت پرمسیر (تیره) کوتاه‌تر می‌ماند ← انحنا", 12.5, MUTED))
    b.append(txt(685, 474, "خط سرخ: کووالان؛ خط زیتونی: قابل شکستن", 12.5, MUTED))
    save("payvandha-va-shakl-فر".replace("فر", "far"), "پیوندهای شیمیایی و شکل ساقه", "".join(b),
         "شکل موقت از پیوند ضعیف، شکل دائمی از پیوند قوی",
         "نمایش شماتیک؛ فاصلهٔ زنجیره‌ها و شمار پیوندها کمی است، نه اندازه‌گیری‌شده.")


# ────────────────────────────────────────────────────────── 4. چرخه رشد
def f_cycle():
    b = []
    cx, cy, r = 300, 320, 120
    phases = [("آناژن", "۲ تا ۶ سال\n۸۰ تا ۹۰ درصد", OLIVE),
              ("کاتاژن", "۲ تا ۳ هفته\n۱ تا ۲ درصد", GOLD),
              ("تلوژن", "۲ تا ۳ ماه\n۱۰ تا ۱۵ درصد", COPPER)]
    ang = [-pi / 2, pi / 6, 5 * pi / 6]
    for (name, note, col), a in zip(phases, ang):
        x, y = cx + r * 1.05 * cos(a), cy + r * 1.05 * sin(a)
        b.append(circle(x, y, 62, "#ffffff", col))
        b.append(txt(x, y - 8, name, 15, col, weight=True))
        for i, part in enumerate(note.split("\n")):
            b.append(txt(x, y + 14 + i * 18, part, 11.5, MUTED))
    for a1, a2 in [(-pi / 2 + 0.45, pi / 6 - 0.45), (pi / 6 + 0.45, 5 * pi / 6 - 0.45),
                   (5 * pi / 6 + 0.45, 3 * pi / 2 - 0.45)]:
        pts = [(cx + r * 1.5 * cos(a), cy + r * 1.5 * sin(a))
               for a in [a1 + (a2 - a1) * k / 12 for k in range(13)]]
        b.append(poly(pts, LINE, 2.0))
        b.append(arrow(pts[-4][0], pts[-4][1], pts[-1][0] - 2, pts[-1][1] - 2, COPPER, 2.0))
    b.append(rect(560, 108, 320, 250, "#ffffff", 12, LINE))
    b.append(txt(720, 138, "سه پیام برای فرمولاتور", 15, INK, weight=True))
    b.append(txt(720, 172, "۱) افت فصلی تلوژن طبیعی است", 13, MUTED))
    b.append(txt(720, 200, "۲) محصول ساقه، چرخه را تغییر نمی‌دهد", 13, MUTED))
    b.append(txt(720, 228, "۳) ریزش ناگهانی و ناحیه‌ای: ارجاع پزشکی", 13, RED))
    b.append(txt(720, 268, "شمار فولیکول‌ها در هر فاز،", 12.5, MUTED))
    b.append(txt(720, 292, "میانگین جمعیتی است، نه فردی.", 12.5, MUTED))
    b.append(txt(720, 330, "پیوستگی چرخه به ازای هر فولیکول مستقل است.", 12.5, MUTED))
    b.append(rect(560, 378, 320, 118, "#f7f4ee", 12, LINE))
    b.append(txt(720, 404, "جدا کردن دو پدیده", 14, INK, weight=True))
    b.append(txt(720, 430, "شکستگی ساقه: کوتاه، بدون ریشه", 12.5, MUTED))
    b.append(txt(720, 454, "ریزش از ریشه: با پیاز سفید", 12.5, MUTED))
    b.append(txt(720, 478, "هر دو دیده می‌شوند؛ درمان یکی است؟", 12.5, RED))
    save("charkheh-rowth-mo", "چرخهٔ رشد مو", "".join(b),
         "چرخهٔ فولیکول و پیام آن برای ادعای محصول",
         "درصدها حدود جمعیتی‌اند و با سن، فصل، ناحیهٔ پوست و جنسیت تغییر می‌کنند.")


# ────────────────────────────────────────────────────────── 5. مقطع ساقه
def f_maghta():
    b = []
    cases = [("صاف", 0.0, 1.0, BLUE), ("موج", 0.45, 1.25, OLIVE), ("فرفری", 1.0, 1.55, COPPER)]
    for i, (name, ecc, ratio, col) in enumerate(cases):
        x = 90 + i * 270
        b.append(rect(x, 108, 230, 200, "#ffffff", 12, LINE))
        b.append(txt(x + 115, 138, name, 16, col, weight=True))
        # مقطع بیضوی
        b.append(f'<ellipse cx="{x + 115}" cy="215" rx="{54 * ratio / 1.55:.1f}" ry="40" '
                 f'fill="#f4e9d8" stroke="{INK}" stroke-width="1.6"/>')
        for k in range(7):
            a = 2 * pi * k / 7
            b.append(circle(x + 115 + 40 * ratio / 1.55 * cos(a), 215 + 26 * sin(a), 3.2, MUTED))
        b.append(txt(x + 115, 286, f"نسبت محورها ≈ {ratio:.2f}", 12.5, MUTED))
        # نمای طولی
        pts = []
        for k in range(40):
            yy = 330 + k * 3.6
            amp = 0 if i == 0 else (14 if i == 1 else 26)
            pts.append((x + 115 + amp * sin(k / 4.2), yy))
        b.append(poly(pts, col, 2.4))
        lab = ["محور مستقیم", "خم ملایم", "پیچش حلقوی"][i]
        b.append(txt(x + 115, 500, lab, 12.5, MUTED))
    save("maghta-saghe-saf-farfari", "مقطع و هندسهٔ ساقه", "".join(b),
         "قطر یکسان، شکل متفاوت؛ شکل، رفتار را می‌سازد",
         "نماها شماتیک‌اند؛ در یک سرِ واحد، مقطع در طول ساقه تغییر می‌کند.")


# ────────────────────────────────────────────────────────── 6. تنش
def f_tension():
    b = []
    b.append(rect(40, 100, 530, 400, "#ffffff", 12, LINE))
    b.append(txt(305, 130, "منحنی تنش–کرنش: دو رفتار", 15.5, INK, weight=True))
    # محورها
    b.append(line(90, 450, 90, 170, INK, 1.6))
    b.append(line(90, 450, 520, 450, INK, 1.6))
    b.append(txt(305, 474, "کشش (کرنش)", 12.5, MUTED))
    b.append(txt(70, 300, "تنش", 12.5, MUTED))
    def curve(c0x, pts, col):
        return poly(pts, col, 2.4)
    a = [(90 + k * 4.0, 450 - (18 + 0.055 * k ** 2 + 2.6 * k)) for k in range(0, 62)]
    a = [(x, max(180, y)) for x, y in a]
    b.append(curve(0, a, OLIVE))
    c = [(90 + k * 3.4, 450 - (14 + 0.075 * k ** 2 + 2.2 * k)) for k in range(0, 52)]
    c = [(x, max(240, y)) for x, y in c]
    b.append(curve(0, c, COPPER))
    b.append(txt(360, 208, "موی صاف", 13, OLIVE))
    b.append(txt(300, 288, "موی فرفری", 13, COPPER))
    b.append(line(90, 240, 520, 240, LINE, 1.2, "5,4"))
    b.append(txt(505, 232, "نقطهٔ تسلیم", 11.5, MUTED, "end"))
    b.append(rect(590, 100, 290, 190, "#f7f4ee", 12, LINE))
    b.append(txt(735, 130, "تمرکز تنش در موی فر", 14.5, INK, weight=True))
    for i, s in enumerate(["خم بیرونی: کشش", "خم درونی: فشار و چین‌خوردگی",
                           "پیچش: اصطکاک دو تار", "نیروی شانه: نامتوازن"]):
        b.append(txt(735, 164 + i * 30, s, 12.5, MUTED))
    b.append(rect(590, 306, 290, 194, "#fdf6ef", 12, "#ddc9b1"))
    b.append(txt(735, 336, "قاعدهٔ کارگاهی", 14.5, COPPER, weight=True))
    for i, s in enumerate(["کشش آزمون: تک‌تار خیس", "نیرو آهسته و پیوسته",
                           "هر تار، یک نمونه؛ نه دسته", "ثبت دما و رطوبت اتاق"]):
        b.append(txt(735, 368 + i * 30, s, 12.5, MUTED))
    save("tanz-e-tanesh-va-shekast", "توزیع تنش و نقطهٔ شکست", "".join(b),
         "چرا موی فر زودتر «خسته» می‌شود",
         "منحنی‌ها شکل کیفی دارند و مقدار مطلق نیستند؛ اندازه‌گیری به روش و دستگاه وابسته است.")


# ────────────────────────────────────────────────────────── 7. سد کوتیکولی
def f_barrier():
    b = []
    b.append(rect(40, 96, 840, 216, "#ffffff", 12, LINE))
    b.append(txt(460, 124, "مسیر آب در سه وضعیت کوتیکول", 15, INK, weight=True))
    states = [("بسته", "#dfe9df", OLIVE, 0.35), ("نیمه‌باز", "#f3e9d4", GOLD, 0.7),
              ("آسیب‌دیده", "#f6e2d8", RED, 1.0)]
    for i, (name, fill, col, open_) in enumerate(states):
        x = 70 + i * 280
        b.append(rect(x, 140, 240, 150, fill, 10, LINE))
        b.append(txt(x + 120, 166, name, 14, col, weight=True))
        for k in range(5):
            y = 182 + k * 20
            dy = k * 7 * open_
            b.append(line(x + 40, y, x + 200, y + dy, "#9a8b76", 2.2))
        # قطرهٔ آب
        b.append(circle(x + 120, 262, 8, BLUE))
        b.append(arrow(x + 120, 252, x + 120, 222 + 20 * open_, BLUE, 1.8))
    b.append(rect(40, 330, 400, 170, "#f7f4ee", 12, LINE))
    b.append(txt(240, 358, "چه چیزی سد را می‌شکند", 14.5, INK, weight=True))
    for i, s in enumerate(["شست‌وشوی قلیایی مکرر", "کشش خیس روی موی درهم",
                           "حرارت بالای ۱۸۰ درجه", "رنگ و دکلره، پیاپی"]):
        b.append(txt(240, 388 + i * 28, s, 12.5, MUTED))
    b.append(rect(480, 330, 400, 170, "#ffffff", 12, LINE))
    b.append(txt(680, 358, "چه چیزی آن را نگه می‌دارد", 14.5, OLIVE, weight=True))
    for i, s in enumerate(["pH نزدیک به ایزوالکتریک", "امولینت سطحی و فیلم سبک",
                           "کاهش اصطکاک در شانه‌کردن", "حرارت کنترل‌شده و غیرمستقیم"]):
        b.append(txt(680, 388 + i * 28, s, 12.5, MUTED))
    save("sad-kuticol-va-ab", "سد کوتیکولی و مسیر آب", "".join(b),
         "تخلخل، رفتار سطح است نه یک عدد ثابت",
         "فاصلهٔ پولک‌ها در نمایش بزرگ‌نمایی شده است؛ اندازهٔ واقعی در حد میکرومتر است.")


# ────────────────────────────────────────────────────────── 8. وز و رطوبت
def f_frizz():
    b = []
    b.append(rect(40, 96, 840, 250, "#ffffff", 12, LINE))
    b.append(txt(460, 124, "رفتار ساقه در برابر رطوبت نسبی هوا", 15, INK, weight=True))
    b.append(line(110, 304, 830, 304, INK, 1.6))
    b.append(line(110, 304, 110, 152, INK, 1.6))
    b.append(txt(470, 328, "رطوبت نسبی هوا (درصد)", 12.5, MUTED))
    b.append(txt(92, 226, "تغییر", 12, MUTED))
    # محور افقی
    for i, v in enumerate([20, 40, 60, 80, 95]):
        x = 150 + i * 165
        b.append(line(x, 304, x, 308, INK, 1.4))
        b.append(txt(x, 326, f"{v}", 11.5, MUTED))
    # منحنی وز
    frizz = [(150, 168), (315, 190), (480, 226), (645, 262), (810, 288)]
    b.append(poly(frizz, COPPER, 2.6))
    for x, y in frizz:
        b.append(circle(x, y, 4, COPPER))
    b.append(txt(700, 246, "وز و پف", 13, COPPER, weight=True))
    # منحنی حفظ آب
    hyd = [(150, 292), (315, 286), (480, 268), (645, 232), (810, 186)]
    b.append(poly(hyd, OLIVE, 2.6))
    for x, y in hyd:
        b.append(circle(x, y, 4, OLIVE))
    b.append(txt(770, 172, "آب جذب‌شده", 13, OLIVE, weight=True))
    b.append(rect(870, 150, 0, 0, "#fff"))
    b.append(rect(40, 362, 400, 140, "#fdf6ef", 12, "#ddc9b1"))
    b.append(txt(240, 390, "اقلیم خشک (زیر ۴۰ درصد)", 14, COPPER, weight=True))
    b.append(txt(240, 418, "هومکتانت متعادل، فیلم سبک", 12.5, MUTED))
    b.append(txt(240, 444, "پرهیز از گلیسیرین بالا", 12.5, MUTED))
    b.append(txt(240, 470, "روغن سبک روی انتها", 12.5, MUTED))
    b.append(rect(480, 362, 400, 140, "#eef4ef", 12, "#b7cfc1"))
    b.append(txt(680, 390, "اقلیم مرطوب (بالای ۶۵ درصد)", 14, OLIVE, weight=True))
    b.append(txt(680, 418, "فیلم‌ساز قوی‌تر، هومکتانت کمتر", 12.5, MUTED))
    b.append(txt(680, 444, "ژل با رهولوژی بالا", 12.5, MUTED))
    b.append(txt(680, 470, "خشک‌کردن کامل پیش از بیرون‌رفتن", 12.5, MUTED))
    save("nemodar-vaz-rotubat", "وز، رطوبت و اقلیم", "".join(b),
         "دو منحنی، دو تصمیم فرمولی متفاوت",
         "روندها کیفی و برگرفته از رفتار شناخته‌شدهٔ کراتین‌اند؛ عدد دقیق به ساقهٔ هر فرد بسته است.")


# ────────────────────────────────────────────────────────── 9. گره و موخوره
def f_knots():
    b = []
    b.append(rect(40, 96, 400, 400, "#ffffff", 12, LINE))
    b.append(txt(240, 126, "سه آسیب مکانیکی رایج", 15, INK, weight=True))
    # گره تک‌رشته‌ای
    pts = []
    for k in range(90):
        a = k / 90 * 4 * pi
        pts.append((160 + 40 * cos(a) * (1 - k / 160), 220 + k * 1.5))
    b.append(poly(pts, COPPER, 2.2))
    b.append(txt(240, 380, "گره تک‌رشته‌ای (SSK)", 13, COPPER, weight=True))
    b.append(txt(240, 402, "گره‌ای که با کشیدن سفت می‌شود", 12, MUTED))
    # موخوره
    b.append(poly([(320, 400), (352, 440)], INK, 2.4))
    b.append(poly([(320, 400), (300, 446)], INK, 2.4))
    b.append(txt(330, 470, "موخوره (دوشاخگی)", 12, MUTED))
    # حلقه
    b.append(f'<ellipse cx="120" cy="440" rx="26" ry="12" fill="none" stroke="{GOLD}" stroke-width="2.2"/>')
    b.append(txt(120, 470, "حلقهٔ فشرده", 12, MUTED))
    b.append(rect(460, 96, 420, 190, "#f7f4ee", 12, LINE))
    b.append(txt(670, 124, "پروتکل بازکردن گره (خیس، پرمحصول)", 14, INK, weight=True))
    for i, s in enumerate(["۱) موی خیس و آغشته به نرم‌کننده",
                           "۲) از انتها به ریشه، با انگشت",
                           "۳) شانهٔ دندانه‌درشت، سه مرحله",
                           "۴) کشش کم، صبر زیاد"]):
        b.append(txt(670, 154 + i * 30, s, 12.5, MUTED))
    b.append(rect(460, 306, 420, 190, "#ffffff", 12, LINE))
    b.append(txt(670, 334, "هزینهٔ شانه‌کردن موی خشک", 14, RED, weight=True))
    for i, s in enumerate(["نیروی بیشتر در محل خم", "بلندشدن پولک و اصطکاک",
                           "شکستگی و کوتاه‌شدن تدریجی", "گره بیشتر در چرخهٔ بعد"]):
        b.append(txt(670, 364 + i * 30, s, 12.5, MUTED))
    save("gereh-va-mokhureh", "گره، موخوره و پروتکل بازکردن", "".join(b),
         "آسیب مکانیکی، بزرگ‌ترین سهم شکستگی",
         "الگوی گره‌ها شماتیک است؛ شکل واقعی به الگوی فر و طول ساقه بستگی دارد.")


# ────────────────────────────────────────────────────────── 10. پوست سر
def f_scalp():
    b = []
    b.append(rect(40, 96, 840, 230, "#ffffff", 12, LINE))
    b.append(txt(460, 124, "سه ناحیهٔ پوست سر و توزیع سبوم", 15, INK, weight=True))
    zones = [("پیشانی و تاج", "ترشح بالا، تجمع چربی", GOLD),
             ("میانهٔ سر", "متعادل", OLIVE),
             ("پشت سر و خط گردن", "ترشح کمتر، خشکی", BLUE)]
    for i, (name, note, col) in enumerate(zones):
        x = 70 + i * 275
        b.append(rect(x, 142, 255, 160, "#f7f4ee", 10, LINE))
        b.append(txt(x + 127, 172, name, 14, col, weight=True))
        b.append(txt(x + 127, 200, note, 12.5, MUTED))
        # تراکم سبوم
        for k in range(3 - i):
            b.append(circle(x + 60 + k * 66, 240, 18 - k * 2, "#f0e2c0"))
        b.append(txt(x + 127, 286, "چربی سطحی", 11.5, MUTED))
    b.append(rect(40, 344, 400, 158, "#fdf6ef", 12, "#ddc9b1"))
    b.append(txt(240, 372, "شوره: دو الگوی متفاوت", 14, COPPER, weight=True))
    b.append(txt(240, 400, "پوستهٔ خشک و ریز: اغلب مکانیکی", 12.5, MUTED))
    b.append(txt(240, 426, "پوستهٔ چرب و زرد: زمینهٔ قارچی", 12.5, MUTED))
    b.append(txt(240, 452, "خارش پایدار + قرمزی: ارجاع پزشکی", 12.5, RED))
    b.append(rect(480, 344, 400, 158, "#ffffff", 12, LINE))
    b.append(txt(680, 372, "تصمیم شوینده بر پایهٔ پوست", 14, INK, weight=True))
    b.append(txt(680, 400, "پوست چرب: سورفکتانت ملایم، تکرار بیشتر", 12.5, MUTED))
    b.append(txt(680, 426, "پوست خشک: شویندهٔ غیرسولفاتی", 12.5, MUTED))
    b.append(txt(680, 452, "پوست حساس: کمترین فهرست مواد", 12.5, MUTED))
    save("post-sar-va-sebum", "پوست سر و توزیع سبوم", "".join(b),
         "ساقه و پوست، دو مسئلهٔ جدا با یک روتین",
         "نقشهٔ نواحی تقریبی است؛ ترشح سبوم فردی و فصلی تغییر می‌کند.")


# ────────────────────────────────────────────────────────── 11. حرارت
def f_heat():
    b = []
    b.append(rect(40, 96, 840, 288, "#ffffff", 12, LINE))
    b.append(txt(460, 124, "دمای سطح ابزار و پنجرهٔ ایمنی", 15, INK, weight=True))
    x0, x1 = 90, 690
    tmax = 240.0

    def tx(t):
        return x0 + (x1 - x0) * t / tmax

    rows = [("دیفیوزر", 60, 90, OLIVE, "چگالی کم، حرارت ملایم"),
            ("سشوار", 70, 110, GOLD, "جریان هوا، کنترل با فاصله"),
            ("اتوی سرامیکی", 150, 180, COPPER, "یک گذر، محافظ حرارتی"),
            ("اتوی فلزی", 200, 240, RED, "پرخطر برای موی فر")]
    for i, (name, t1, t2, col, note) in enumerate(rows):
        y = 152 + i * 46
        b.append(txt(780, y + 6, name, 13, col, weight=True))
        b.append(txt(780, y + 26, note, 11, MUTED))
        b.append(line(tx(0), y, tx(tmax), y, "#e6dfd2", 8))
        b.append(line(tx(t1), y, tx(t2), y, col, 12))
        b.append(circle(tx(t1), y, 6, "#ffffff", col, 2))
        b.append(circle(tx(t2), y, 6, "#ffffff", col, 2))
        b.append(txt(tx(t1) - 16, y + 5, str(t1), 11, col))
    b.append(line(x0, 348, x1, 348, INK, 1.5))
    for t in range(0, 241, 40):
        b.append(line(tx(t), 348, tx(t), 354, INK, 1.3))
        b.append(txt(tx(t), 372, str(t), 11.5, MUTED))
    b.append(txt(390, 392, "دمای صفحهٔ ابزار (درجهٔ سلسیوس)", 11.5, MUTED))
    b.append(rect(40, 396, 400, 132, "#f7f4ee", 12, LINE))
    b.append(txt(240, 420, "پیوند هیدروژنی و آب", 13.5, INK, weight=True))
    for i, s_ in enumerate(["خشک: شکل با پیوند هیدروژنی قفل",
                            "خیس: پیوند باز، ساقه شکل‌پذیر",
                            "حرارت مرطوب: تغییر شکل مؤثرتر",
                            "حرارت خشک بالا: آسیب کوتیکول"]):
        b.append(txt(240, 446 + i * 22, s_, 11, MUTED))
    b.append(rect(480, 396, 400, 132, "#ffffff", 12, LINE))
    b.append(txt(680, 420, "سه قاعدهٔ کاهش آسیب", 13.5, OLIVE, weight=True))
    for i, s_ in enumerate(["یک گذر، نه سه گذر", "محافظ حرارتی روی موی خشک",
                            "دمای پایین‌تر، زمان بیشتر", "فاصلهٔ دو سانتی‌متر از ریشه"]):
        b.append(txt(680, 446 + i * 22, s_, 11, MUTED))
    save("panjereh-hararat", "حرارت: پنجرهٔ ایمنی و آسیب", "".join(b),
         "دما، زمان و رطوبت: سه متغیر یک معادله",
         "بازه‌ها تقریبی و وابسته به ابزارند؛ همیشه محدودهٔ سازندهٔ دستگاه ملاک است.")


# ────────────────────────────────────────────────────────── 12. شست‌وشو
def f_wash():
    b = []
    b.append(rect(40, 96, 840, 250, "#ffffff", 12, LINE))
    b.append(txt(460, 124, "تعادل پاک‌سازی: دو هدف، یک فرمول", 15, INK, weight=True))
    b.append(rect(90, 150, 320, 170, "#eef4ef", 12, "#b7cfc1"))
    b.append(txt(250, 180, "پوست سر", 14, OLIVE, weight=True))
    b.append(txt(250, 208, "هدف: حذف سبوم و باقی‌مانده", 12.5, MUTED))
    b.append(txt(250, 234, "ابزار: سورفکتانت با CMC مناسب", 12.5, MUTED))
    b.append(txt(250, 260, "ریسک: خشکی و تحریک", 12.5, RED))
    b.append(txt(250, 292, "مصرف: تماس کوتاه، آبکشی کامل", 12, MUTED))
    b.append(rect(510, 150, 320, 170, "#fdf6ef", 12, "#ddc9b1"))
    b.append(txt(670, 180, "ساقهٔ مو", 14, COPPER, weight=True))
    b.append(txt(670, 208, "هدف: حفظ چربی سطحی و پولک", 12.5, MUTED))
    b.append(txt(670, 234, "ابزار: شویندهٔ ملایم + نرم‌کننده", 12.5, MUTED))
    b.append(txt(670, 260, "ریسک: اصطکاک و درهم‌تنیدگی", 12.5, RED))
    b.append(txt(670, 292, "مصرف: از ریشه به نوک، بدون مالش", 12, MUTED))
    b.append(rect(40, 362, 840, 140, "#ffffff", 12, LINE))
    b.append(txt(460, 390, "پنج تصمیم پیش از انتخاب شامپو", 14, INK, weight=True))
    labels = ["نوع پوست", "بسامد", "سختی آب", "تجمع مواد", "بودجهٔ حسی"]
    for i, s in enumerate(labels):
        b.append(chip(60 + i * 164, 414, 148, 40, s, "#f2ece1", INK, 12.5))
        if i < 4:
            b.append(arrow(60 + i * 164 + 154, 434, 60 + i * 164 + 164, 434, LINE, 1.6))
    b.append(txt(460, 486, "پاسخ هر ستون، فرمول متفاوتی می‌سازد؛ نسخهٔ واحد وجود ندارد.", 12.5, MUTED))
    save("tarazou-paksazi", "تعادل پاک‌سازی", "".join(b),
         "یک محصول، دو بافت، دو انتظار",
         "همهٔ گزینه‌ها کیفی‌اند؛ انتخاب نهایی با آزمون حسی و پایداری همان فرمول تعیین می‌شود.")


# ────────────────────────────────────────────────────────── 13. Conditioning
def f_cond():
    b = []
    b.append(rect(40, 96, 840, 220, "#ffffff", 12, LINE))
    b.append(txt(460, 124, "سه سازوکار نرم‌کنندگی", 15, INK, weight=True))
    cols = [("جذب سطحی", "کاتیونیک روی کراتین آنیونی", OLIVE),
            ("روان‌سازی فیلم", "کاهش ضریب اصطکاک", GOLD),
            ("پرکردن فاصله", "استر و الکل چرب بین پولک‌ها", COPPER)]
    for i, (name, note, col) in enumerate(cols):
        x = 70 + i * 275
        b.append(rect(x, 140, 255, 156, "#f7f4ee", 10, LINE))
        b.append(txt(x + 127, 168, name, 14, col, weight=True))
        b.append(txt(x + 127, 194, note, 12, MUTED))
        # تصویر کوچک
        for k in range(4):
            b.append(line(x + 40, 220 + k * 16, x + 215, 236 + k * 16, "#9a8b76", 2))
        for k in range(4):
            b.append(circle(x + 55 + k * 46, 216 + k * 16, 5, col))
    b.append(rect(40, 332, 400, 170, "#ffffff", 12, LINE))
    b.append(txt(240, 360, "ترتیب مصرف", 14, INK, weight=True))
    for i, s in enumerate(["شامپو ← آبکشی", "ماسک/نرم‌کنندهٔ عمیق", "Leave-in روی موی نمناک",
                           "ژل یا کرم حالت‌دهنده"]):
        b.append(txt(240, 390 + i * 28, s, 12.5, MUTED))
    b.append(rect(480, 332, 400, 170, "#f7f4ee", 12, LINE))
    b.append(txt(680, 360, "ناسازگاری‌های رایج", 14, RED, weight=True))
    for i, s in enumerate(["کاتیونیک + آنیونیک قوی", "پلیمر کاتیونی + اسید غلیظ",
                           "سیلیکون + سورفکتانت پاک‌کننده", "پروتئین زیاد + موی خشک"]):
        b.append(txt(680, 390 + i * 28, s, 12.5, MUTED))
    save("mekanizm-conditioning", "سازوکار نرم‌کنندگی و لیزخوری", "".join(b),
         "لیزخوری، یک اندازهٔ فیزیکی است نه یک حس مبهم",
         "ضریب اصطکاک به روش، سرعت و رطوبت وابسته است؛ مقایسه فقط در شرایط یکسان معتبر است.")


# ────────────────────────────────────────────────────────── 14. هومکتانت
def f_humectant():
    b = []
    b.append(rect(40, 96, 840, 230, "#ffffff", 12, LINE))
    b.append(txt(460, 124, "سه نقش، سه رفتار در رطوبت نسبی", 15, INK, weight=True))
    rows = [("هومکتانت", "آب را می‌گیرد و نگه می‌دارد", "در هوای خشک می‌تواند آب بکشد", GOLD),
            ("امولینت", "سطح را نرم و منعطف می‌کند", "حس سنگینی در دوز بالا", OLIVE),
            ("اکلوزیو", "تبخیر را کند می‌کند", "مانع نفوذ آب و تجمع", GRAPH)]
    for i, (a, bb, c, col) in enumerate(rows):
        y = 142 + i * 56
        b.append(rect(70, y, 780, 46, "#f7f4ee" if i % 2 == 0 else "#ffffff", 8, LINE))
        b.append(txt(830, y + 29, a, 13.5, col, weight=True))
        b.append(txt(560, y + 29, bb, 12.5, MUTED))
        b.append(txt(210, y + 29, c, 12, RED if i == 0 else MUTED))
    b.append(rect(40, 344, 400, 158, "#fdf6ef", 12, "#ddc9b1"))
    b.append(txt(240, 372, "تعادل عملی", 14, COPPER, weight=True))
    b.append(txt(240, 400, "هومکتانت متعادل + امولینت سبک", 12.5, MUTED))
    b.append(txt(240, 426, "+ فیلم نازک = حفظ رطوبت", 12.5, MUTED))
    b.append(txt(240, 452, "هر جزء به‌تنهایی، مسئله را جابه‌جا می‌کند", 12.5, RED))
    b.append(rect(480, 344, 400, 158, "#ffffff", 12, LINE))
    b.append(txt(680, 372, "آنچه «Moisture Balance» نیست", 14, INK, weight=True))
    b.append(txt(680, 400, "یک عدد قابل اندازه‌گیری نیست", 12.5, MUTED))
    b.append(txt(680, 426, "شاخص بازاری برای ترکیب حس است", 12.5, MUTED))
    b.append(txt(680, 452, "جای آن: آزمون جذب آب + ارزیابی حسی", 12.5, OLIVE))
    save("tarazou-humectant-emollient", "رطوبت: سه نقش و یک تعادل", "".join(b),
         "آب، چربی و فیلم: سه اهرم مستقل",
         "رفتار هومکتانت به رطوبت نسبی محیط و ترکیب فرمول وابسته است؛ مقدار بهینه آزمون می‌خواهد.")


# ────────────────────────────────────────────────────────── 15. فیلم و Cast
def f_cast():
    b = []
    b.append(rect(40, 96, 400, 400, "#ffffff", 12, LINE))
    b.append(txt(240, 126, "معماری فیلم حالت‌دهنده", 15, INK, weight=True))
    # ساقه
    b.append(poly([(240, 440), (240, 170)], "#c9bfae", 12))
    # لایهٔ فیلم
    b.append(poly([(240, 430), (240, 180)], COPPER, 5))
    for k in range(7):
        y = 190 + k * 34
        b.append(circle(240, y, 7, "#f4d9b4", COPPER, 1))
    b.append(txt(240, 470, "پلیمر پیوسته + پیوند نقطه‌ای", 12.5, MUTED))
    b.append(txt(120, 150, "پولک", 12, MUTED))
    b.append(rect(460, 96, 420, 180, "#f7f4ee", 12, LINE))
    b.append(txt(670, 124, "سه متغیر سختی (Cast)", 14, INK, weight=True))
    for i, s in enumerate(["نوع فیلم‌ساز: PVP/VA نرم، VP/VA سخت",
                           "دوز پلیمر: ۱ تا ۵ درصد معمول",
                           "افزودنی نرم‌کننده: گلیسرین، پانتنول"]):
        b.append(txt(670, 156 + i * 32, s, 12.5, MUTED))
    b.append(rect(460, 296, 420, 200, "#ffffff", 12, LINE))
    b.append(txt(670, 324, "شکستن Cast: روش‌های ملایم", 14, COPPER, weight=True))
    for i, s in enumerate(["کف دست، فشار ملایم از پایین", "چند قطره روغن سبک روی کف دست",
                           "پارچهٔ نرم، بدون مالش", "هرگز شانه‌کردن موی خشک"]):
        b.append(txt(670, 356 + i * 30, s, 12.5, MUTED))
    save("sakhtar-film-jel", "فیلم حالت‌دهنده و پدیدهٔ Cast", "".join(b),
         "سختی ظاهری، نشانهٔ قدرت تثبیت است نه کیفیت",
         "ضخامت لایه در نمایش اغراق شده است؛ فیلم واقعی در حد چند میکرومتر است.")


# ────────────────────────────────────────────────────────── 16. خشک‌کردن
def f_dry():
    b = []
    b.append(rect(40, 96, 840, 236, "#ffffff", 12, LINE))
    b.append(txt(460, 124, "چهار روش، چهار نتیجه", 15, INK, weight=True))
    methods = [("دیفیوزر", "حرارت ملایم، جریان کم", "تعریف بالا", OLIVE),
               ("هوای آزاد", "زمان زیاد، بدون حرارت", "تعریف متوسط", GOLD),
               ("حولهٔ میکروفایبر", "فشار ملایم، جذب آب", "کاهش زمان", BLUE),
               ("سشوار مستقیم", "جریان قوی، جهت‌دار", "وز و پف", RED)]
    for i, (a, bb, c, col) in enumerate(methods):
        x = 70 + i * 210
        b.append(rect(x, 142, 190, 164, "#f7f4ee", 10, LINE))
        b.append(txt(x + 95, 170, a, 13.5, col, weight=True))
        b.append(txt(x + 95, 200, bb, 11.5, MUTED))
        b.append(txt(x + 95, 250, c, 12, INK))
        for k in range(3):
            b.append(line(x + 40, 272 + k * 10, x + 150, 272 + k * 10, col, 1.2))
    b.append(rect(40, 350, 400, 152, "#fdf6ef", 12, "#ddc9b1"))
    b.append(txt(240, 378, "قاعدهٔ طلایی", 14, COPPER, weight=True))
    b.append(txt(240, 406, "دست نزن تا کاملاً خشک شود", 13, INK))
    b.append(txt(240, 434, "هر لمس در حالت نیمه‌خشک = وز", 12.5, MUTED))
    b.append(txt(240, 460, "سرم/روغن فقط روی موی خشک", 12.5, MUTED))
    b.append(rect(480, 350, 400, 152, "#ffffff", 12, LINE))
    b.append(txt(680, 378, "نشانهٔ خشک‌شدن کامل", 14, INK, weight=True))
    b.append(txt(680, 406, "سختی فیلم در لمس", 12.5, MUTED))
    b.append(txt(680, 432, "نبود حس خنکی روی پوست سر", 12.5, MUTED))
    b.append(txt(680, 458, "برگشت فنر با فشار ملایم", 12.5, MUTED))
    save("raveshhaye-khoshk-kardan", "روش‌های خشک‌کردن و حفظ تعریف", "".join(b),
         "تعریف فر، در لحظهٔ خشک‌شدن ساخته می‌شود",
         "مقایسه‌ها کیفی‌اند؛ نتیجه به الگوی فر، طول و محصول مصرفی بستگی دارد.")


# ────────────────────────────────────────────────────────── 17. سورفکتانت
def f_surf():
    b = []
    b.append(rect(40, 96, 840, 300, "#ffffff", 12, LINE))
    b.append(txt(460, 124, "چهار خانوادهٔ سورفکتانت و بار سر", 15, INK, weight=True))
    cols = [("آنیونیک", "بار منفی\nپاک‌کنندهٔ قوی", "#f6e2d8", RED),
            ("آمفوتریک", "بار دوگانه\nملایم، هم‌کار", "#f3ecd9", GOLD),
            ("غیریونی", "بدون بار\nملایم، کف کم", "#eef4ef", OLIVE),
            ("کاتیونی", "بار مثبت\nنرم‌کننده", "#e8eef5", BLUE)]
    for i, (name, note, fill, col) in enumerate(cols):
        x = 70 + i * 210
        b.append(rect(x, 142, 190, 226, fill, 10, LINE))
        b.append(txt(x + 95, 170, name, 13.5, col, weight=True))
        for j, part in enumerate(note.split("\n")):
            b.append(txt(x + 95, 196 + j * 20, part, 11.5, MUTED))
        # نمایش سر و دم
        b.append(circle(x + 95, 268, 17, col))
        b.append(poly([(x + 95, 285), (x + 95, 320), (x + 80, 348)], col, 2.4))
        if i == 1:
            b.append(circle(x + 95, 268, 24, "none", col, 1.4))
        if i == 2:
            b.append(circle(x + 95, 268, 22, "none", col, 1.2))
    b.append(rect(40, 350, 840, 152, "#f7f4ee", 12, LINE))
    b.append(txt(460, 378, "سه پرسش پیش از انتخاب سیستم سورفکتانت", 14, INK, weight=True))
    qs = ["چه مقدار سبوم باید برداشته شود؟", "چه حسی پس از آبکشی انتظار می‌رود؟",
          "با چه کاتیونیک و پلیمری هم‌فرمول می‌شود؟"]
    for i, s in enumerate(qs):
        b.append(txt(240 + i * 300, 412, s, 12, MUTED))
        b.append(txt(240 + i * 300, 452, f"پرسش {i + 1}", 11.5, COPPER))
    save("khanevadeh-surfactant", "خانواده‌های سورفکتانت", "".join(b),
         "ملایمت، تابع ساختار است نه فقط برچسب",
         "نمایش سر و دم شماتیک است؛ رفتار واقعی به طول زنجیره، ضد‌یون و pH بستگی دارد.")


# ────────────────────────────────────────────────────────── 18. روغن‌ها
def f_oils():
    b = []
    b.append(rect(40, 96, 840, 260, "#ffffff", 12, LINE))
    b.append(txt(460, 124, "نفوذ روغن به ساقه: سه لایه، سه نتیجه", 15, INK, weight=True))
    oils = [("روغن نارگیل", "زنجیرهٔ کوتاه، نفوذ بیشتر", 0.9, OLIVE),
            ("روغن آرگان", "نفوذ متوسط، حس سبک", 0.55, GOLD),
            ("روغن جوجوبا", "واکس استر، سطحی", 0.3, COPPER),
            ("سیلیکون (دیمتیکون)", "فیلم سطحی، نفوذ کم", 0.12, GRAPH)]
    for i, (name, note, depth, col) in enumerate(oils):
        x = 70 + i * 205
        b.append(rect(x, 142, 190, 190, "#f7f4ee", 10, LINE))
        b.append(txt(x + 95, 170, name, 12.5, col, weight=True))
        # ساقه با لایه‌ها
        b.append(rect(x + 55, 186, 80, 110, "#efe4d3", 6, LINE))
        b.append(rect(x + 55, 186, 80, int(110 * depth), "#e7c9a4", 6, None))
        b.append(txt(x + 95, 316, note, 11, MUTED))
        b.append(txt(x + 95, 336, f"عمق نسبی ≈ {int(depth * 100)} درصد", 10.5, col))
    b.append(rect(40, 374, 400, 128, "#fdf6ef", 12, "#ddc9b1"))
    b.append(txt(240, 402, "محدودیت شواهد", 14, COPPER, weight=True))
    b.append(txt(240, 430, "بیشتر داده‌ها آزمایشگاهی‌اند", 12.5, MUTED))
    b.append(txt(240, 456, "نفوذ ≠ ترمیم ساختار", 12.5, RED))
    b.append(rect(480, 374, 400, 128, "#ffffff", 12, LINE))
    b.append(txt(680, 402, "کاربرد عملی", 14, INK, weight=True))
    b.append(txt(680, 430, "روغن = پیش از شست‌وشو یا انتها", 12.5, MUTED))
    b.append(txt(680, 456, "دوز بالا در موی کم‌تراکم: سنگینی", 12.5, MUTED))
    save("nofuz-roghan", "نفوذپذیری روغن‌ها و سیلیکون‌ها", "".join(b),
         "عمق نفوذ، معیار انتخاب است نه شهرت گیاه",
         "ارقام عمق نسبی، نمایشی برای مقایسه‌اند و اندازه‌گیری تجربی نیستند.")
    (DEST / "nofuz-roghan.svg").write_text(
        (DEST / "nofuz-roghan.svg").read_text(encoding="utf-8").replace("nofuz-roghan", "nofuz-roghan"),
        encoding="utf-8")


# ────────────────────────────────────────────────────────── 19. فلوچارت تولید
def f_proc():
    b = []
    steps = [("۱", "وزن‌کشی", "ترازوی کالیبره، دو شاهد"), ("۲", "فاز آبی", "آب، هومکتانت، پلیمر"),
             ("۳", "فاز روغنی", "ذوب ۶۵–۷۵ درجه"), ("۴", "امولسیون", "هم‌دما، برش کنترل‌شده"),
             ("۵", "سردکردن", "افزودن فعال‌ها زیر ۴۰"), ("۶", "pH و وارونه", "تنظیم نهایی، نمونه")]
    for i, (n, t, d) in enumerate(steps):
        x = 60 + (i % 3) * 275
        y = 108 + (i // 3) * 150
        b.append(rect(x, y, 240, 110, "#f7f4ee", 12, LINE))
        b.append(circle(x + 30, y + 30, 16, COPPER))
        b.append(txt(x + 30, y + 36, n, 14, "#ffffff"))
        b.append(txt(x + 150, y + 36, t, 14, INK, weight=True))
        b.append(txt(x + 150, y + 74, d, 11.5, MUTED))
    for i in range(2):
        b.append(arrow(300 + i * 275, 163, 335 + i * 275, 163, LINE, 2))
    b.append(arrow(735, 218, 735, 240, LINE, 2))
    b.append(poly([(735, 240), (180, 240), (180, 258)], LINE, 2))
    b.append(arrow(180, 240, 180, 258, LINE, 2))
    b.append(arrow(455, 218, 455, 258, LINE, 2))
    b.append(rect(40, 410, 840, 92, "#ffffff", 12, LINE))
    b.append(txt(460, 438, "نقطهٔ کنترل بحرانی: pH و ویسکوزیته پس از ۲۴ ساعت", 13.5, INK, weight=True))
    b.append(txt(460, 466, "هر بچ: کارت ساخت، نمونهٔ مرجع، و ثبت انحراف", 12.5, MUTED))
    save("jaryan-tolid", "جریان تولید محصول آبی مو", "".join(b),
         "شش گام، دو تاریخ، یک کارت بچ",
         "دماها بازهٔ عمومی‌اند؛ برای هر فرمول و تجهیز، اعتبارسنجی جدا لازم است.")


# ────────────────────────────────────────────────────────── 20. عیب‌یابی
def f_debug():
    b = []
    b.append(rect(40, 96, 840, 300, "#ffffff", 12, LINE))
    b.append(txt(460, 124, "درخت عیب‌یابی: از نشانه به علت", 15, INK, weight=True))
    b.append(rect(330, 140, 260, 46, "#f3ecd9", 10, GOLD))
    b.append(txt(460, 169, "نشانه در محصول نهایی", 13, INK, weight=True))
    causes = [("سنگینی", "دوز پلیمر/روغن بالا"), ("وز", "فیلم ناکافی، لمس زیاد"),
              ("افت حالت", "رطوبت بالا، فیلم نرم"), ("جداشدن فاز", "ناسازگاری یا pH")]
    for i, (a, c) in enumerate(causes):
        x = 60 + i * 210
        b.append(poly([(460, 186), (460, 210), (x + 95, 210), (x + 95, 240)], LINE, 1.6))
        b.append(rect(x, 240, 190, 120, "#f7f4ee", 10, LINE))
        b.append(txt(x + 95, 268, a, 13, COPPER, weight=True))
        b.append(txt(x + 95, 300, c, 11, MUTED))
        b.append(txt(x + 95, 334, "→ آزمون: ۸ هفته", 10.5, MUTED))
    b.append(rect(40, 414, 400, 88, "#fdf6ef", 12, "#ddc9b1"))
    b.append(txt(240, 442, "قاعدهٔ بازبینی", 13.5, COPPER, weight=True))
    b.append(txt(240, 468, "یک متغیر در هر نسخه", 12.5, MUTED))
    b.append(rect(480, 414, 400, 88, "#ffffff", 12, LINE))
    b.append(txt(680, 442, "قاعدهٔ ثبت", 13.5, INK, weight=True))
    b.append(txt(680, 468, "نسخه، تاریخ، متغیر، نتیجه", 12.5, MUTED))
    save("derakht-eibyabi", "درخت عیب‌یابی محصول", "".join(b),
         "چهار نشانه، چهار مسیر، یک قاعده",
         "علت‌ها رایج‌ترین‌اند، نه همهٔ علت‌ها؛ تشخیص نهایی با آزمون همان بچ است.")


# ────────────────────────────────────────────────────────── 21. تصمیم روتین
def f_routine():
    b = []
    b.append(rect(40, 96, 840, 300, "#ffffff", 12, LINE))
    b.append(txt(460, 124, "نقشهٔ تصمیم روتین بر پایهٔ سه پرسش", 15, INK, weight=True))
    qs = [("پوست سر چرب است؟", "بله: ۲ تا ۳ بار در هفته", "خیر: ۱ بار یا کمتر", 150),
          ("ساقه خشک و زبر است؟", "بله: ماسک هفتگی", "خیر: نرم‌کنندهٔ سبک", 250),
          ("الگو حفظ نمی‌شود؟", "بله: فیلم قوی‌تر", "خیر: فیلم سبک", 350)]
    for q, y1, y2, y in qs:
        b.append(rect(620, y - 26, 290, 52, "#f3ecd9", 8, GOLD))
        b.append(txt(765, y + 6, q, 12, INK, weight=True))
        b.append(arrow(620, y, 470, y - 34, LINE, 1.6))
        b.append(arrow(620, y, 470, y + 34, LINE, 1.6))
        b.append(rect(180, y - 58, 285, 44, "#eef4ef", 8, "#b7cfc1"))
        b.append(txt(322, y - 30, y1, 11.5, OLIVE))
        b.append(rect(180, y + 14, 285, 44, "#fdf6ef", 8, "#ddc9b1"))
        b.append(txt(322, y + 42, y2, 11.5, COPPER))
    b.append(rect(40, 410, 840, 92, "#ffffff", 12, LINE))
    b.append(txt(460, 438, "توالی ثابت: شست‌وشو ← نرم‌کننده ← Leave-in ← حالت‌دهنده ← خشک‌کردن", 13, INK, weight=True))
    b.append(txt(460, 466, "جزئیات هر مرحله در فصل‌های ۸ تا ۱۲ آمده است.", 12.5, MUTED))
    save("naghsheh-tasmim-rotin", "نقشهٔ تصمیم روتین", "".join(b),
         "سه پرسش، شش مسیر، یک توالی",
         "نقشه راهنمای گفت‌وگوست؛ روتین نهایی با آزمون فردی و تحمل پوست تعیین می‌شود.")


def main():
    f_spectre()
    f_follicule()
    f_payvand()
    f_cycle()
    f_maghta()
    f_tension()
    f_barrier()
    f_frizz()
    f_knots()
    f_scalp()
    f_heat()
    f_wash()
    f_cond()
    f_humectant()
    f_cast()
    f_dry()
    f_surf()
    f_oils()
    f_proc()
    f_debug()
    f_routine()
    print(f"{len(list(DEST.glob('*.svg')))} figures → {DEST}")


if __name__ == "__main__":
    main()
