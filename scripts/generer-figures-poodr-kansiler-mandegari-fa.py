#!/usr/bin/env python3
"""شکل‌های SVG کتاب «پودر و کانسیلر: ساختار و ماندگاری».

هر شکل با طرح تخت (900×H) و بدون CDN ساخته می‌شود تا در HTML و در PDF
(از مسیر scripts/svg_figure.py) با فونت وزیرمتن و راست‌به‌چپ درست نمایش
داده شود. قاعدهٔ چیدمان: هر خط متن، کادر پس‌زمینهٔ خودش را دارد؛
بنابراین موتور PDF برای هر متن یک کادر مستقل می‌بیند و متن هرگز از
قاب بیرون نمی‌زند.
"""
from __future__ import annotations

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "content/livres/poodr-kansiler-mandegari-fa/images/svg"

BG = "#faf7f2"
INK = "#22302b"
MUT = "#5b6b64"
GOLD = "#8a5a12"
GREEN = "#2f6b45"
BLUE = "#3d5a7a"
RED = "#8c3b2e"
CARD = "#ffffff"
LINE = "#dcd5c6"
W = 900


def _numfont(size: float) -> float:
    return size


def tx(x, y, s, size=11.0, color=INK, anchor="middle", weight=None):
    w = f' font-weight="{weight}"' if weight else ""
    return (
        f'<text direction="rtl" x="{x:.1f}" y="{y:.1f}" font-size="{size:.1f}" '
        f'text-anchor="{anchor}" fill="{color}"{w}>{escape(s)}</text>'
    )


def _fit(s: str, size: float, maxw: float) -> float:
    """کوچک‌کردن اندازهٔ قلم تا متن در کادر جا شود (تخمین فارسی)."""
    if not s:
        return size
    est = 0.52 * size * len(s)
    while est > maxw and size > 6.4:
        size *= 0.94
        est = 0.52 * size * len(s)
    return size


def box(x, y, w, h, fill=CARD, stroke=None, rx=7, sw=1.0, opacity=None):
    stroke_attr = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    op = f' fill-opacity="{opacity}"' if opacity is not None else ""
    return (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
        f'fill="{fill}"{stroke_attr}{op}/>'
    )


def cell(x, y, w, h, s, size=10.4, color=INK, bg=CARD, weight=None, pad=8.0):
    """یک خط متن در کادر خودش (کادر پس‌زمینه = container موتور PDF)."""
    fs = _fit(s, size, w - 2 * pad)
    base = y + h * 0.5 + fs * 0.36
    return box(x, y, w, h, fill=bg, rx=4) + tx(x + w / 2, base, s, fs, color, weight=weight)


def section(y, title, subtitle=None):
    out = tx(W / 2, y, title, 21.0, INK, weight="800")
    if subtitle:
        out += tx(W / 2, y + 22, subtitle, 11.6, MUT)
    return out


def card(x, y, w, title, lines, fill=CARD, stroke=LINE, title_color=INK,
         tsize=12.4, lsize=10.2, lh=None, badge=None):
    lh = lh if lh else tsize * 1.95
    head = tsize * 1.9
    h = 10 + head + 6 + len(lines) * lh + 9
    out = box(x, y, w, h, fill, stroke)
    out += cell(x + 8, y + 8, w - 16, head, title, tsize, title_color, fill, weight="800")
    yy = y + 8 + head + 3
    for t in lines:
        out += cell(x + 8, yy, w - 16, lh, t, lsize, MUT, fill)
        yy += lh
    if badge:
        out += cell(x + w - 74, y - 9, 68, 20, badge, 8.6, "#ffffff", GOLD, weight="800")
    return out, h


def cards_row(y, items, cols=3, gap=14, x0=32, x1=W - 32, fill=CARD, stroke=LINE):
    """items: [(title, [lines...]), ...] در یک ردیف با ارتفاع یکسان."""
    w = (x1 - x0 - gap * (cols - 1)) / cols
    out = ""
    hmax = 0
    for i, (t, lines) in enumerate(items):
        cx = x0 + (cols - 1 - i) * (w + gap)  # راست‌به‌چپ
        o, h = card(cx, y, w, t, lines, fill, stroke)
        out += o
        hmax = max(hmax, h)
    cards_row.last = hmax
    return out


def arrow(x1, y1, x2, y2, color=GOLD, sw=1.8, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" stroke="{color}" '
        f'stroke-width="{sw}" fill="none"{d} marker-end="url(#ar)"/>'
    )


def save(name: str, title: str, subtitle: str, body: str, height: int, foot: str | None = None):
    foot = foot or "طرح آموزشی — نسبی و بدون مقیاس؛ جای اندازه‌گیری مطلق را نمی‌گیرد."
    svg = (
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" '
        f'width="{W}" height="{height}" '
        f"font-family=\"Vazirmatn, Tahoma, 'Noto Naskh Arabic', 'DejaVu Sans', sans-serif\">\n"
        f"<title>{escape(name)}</title>\n"
        f'<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
        f'markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{GOLD}"/></marker></defs>\n'
        + box(0, 0, W, height, BG, rx=0)
        + box(0, 0, W, 3.5, GOLD, rx=0)
        + section(42, title, subtitle)
        + body
        + f'<rect x="32" y="{height - 30}" width="{W - 64}" height="0.9" fill="{LINE}"/>\n'
        + tx(W / 2, height - 12, foot, 9.4, MUT)
        + "\n</svg>\n"
    )
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
    print(f"  {name}.svg  ({height}px)")


# ─────────────────────────────────────────────────────────── شکل ۱: دو خانواده
def f_do_khanevadeh():
    y = 84
    b = cards_row(y, [
        ("پودر آرایشی", ["فاز پیوسته: جامد پودری", "سازوکار: جذب + پخش نور",
                         "بدون آب (جز فرمول‌های ویژه)", "کنترل: اندازهٔ ذره، پرس"]),
        ("کانسیلر / پوشاننده", ["فاز پیوسته: مایع، کرم، جامد", "سازوکار: پوشش + اصلاح رنگ",
                                "فرمول آبی: نگه‌دارنده الزامی", "کنترل: رئولوژی، انتقال"]),
        ("فیزیک مشترک", ["اندازهٔ ذره و توزیع آن", "سطح ویژه و جذب چربی",
                         "ضریب شکست و پوشش نوری", "پیگمنت و پراکنش"]),
    ], cols=3)
    y2 = 330
    rows = [
        ("هدف اصلی", "تثبیت، مات‌کردن، یکدست‌کردن ظاهر", "پوشاندن موضعی و اصلاح فام"),
        ("سطح مصرف", "تمام صورت یا ناحیهٔ T", "نقطه، زیر چشم، لکه و قرمزی"),
        ("بار پیگمنت", "پایین‌تر، با پخش سطحی", "بالاتر، با تمرکز موضعی"),
        ("آزمون کلیدی", "جذب چربی، کیک‌شدن، انتقال", "خط افتادن، جدایش فاز، ثبات رنگ"),
        ("بسته‌بندی رایج", "قوطی، پودر آزاد، پالت", "تیوب، قلم، استیک، پمپ"),
    ]
    yy = 336
    b += box(32, yy, W - 64, 30, "#f2ece0", LINE)
    b += cell(32, yy, (W - 64) * 0.26, 30, "محور مقایسه", 11.0, GOLD, "#f2ece0", weight="800")
    b += cell(32 + (W - 64) * 0.26, yy, (W - 64) * 0.37, 30, "پودر", 11.0, INK, "#f2ece0", weight="800")
    b += cell(32 + (W - 64) * 0.63, yy, (W - 64) * 0.37, 30, "کانسیلر", 11.0, INK, "#f2ece0", weight="800")
    yy += 30
    for i, (a, c, d) in enumerate(rows):
        bg = "#ffffff" if i % 2 == 0 else "#fbf8f2"
        b += box(32, yy, W - 64, 34, bg, LINE, rx=0)
        b += cell(32, yy, (W - 64) * 0.26, 34, a, 10.4, MUT, bg, weight="800")
        b += cell(32 + (W - 64) * 0.26, yy, (W - 64) * 0.37, 34, c, 10.2, INK, bg)
        b += cell(32 + (W - 64) * 0.63, yy, (W - 64) * 0.37, 34, d, 10.2, INK, bg)
        yy += 34
    save("do-khanevadeh-poodr-kansiler", "دو خانوادهٔ محصول، یک فیزیک مشترک",
         "تفکیک ساختاری پودر و کانسیلر، پیش از هر بحث فرمولی", b, int(yy + 46))


# ─────────────────────────────────────────────────── شکل ۲: پنج پرسش بنیادی
def f_panj_porsesh():
    y = 88
    b = ""
    items = [
        ("۱. چه کاری می‌کند؟", ["تثبیت / مات‌کردن / پوشش", "تفکیک هدف، پیش از انتخاب ماده"]),
        ("۲. روی چه سطحی؟", ["ناحیه، سبوم، حرکت، رطوبت", "بستر، بخشی از فرمول است"]),
        ("۳. ساختارش از چیست؟", ["ذره + چسب، یا فاز پیوسته", "معماری، رفتار را تعیین می‌کند"]),
        ("۴. چرا می‌نشیند؟", ["چربی، حرکت لایه، رطوبت", "هر علت، اصلاح جداگانه دارد"]),
        ("۵. با چه آزمونی؟", ["ماندگاری، انتقال، رنگ", "ادعا بدون آزمون، ادعا نیست"]),
    ]
    x = 60
    step = (W - 120) / 5
    for i, (t, lines) in enumerate(items):
        cx = W - 60 - (i + 1) * step + 8
        o, h = card(cx, y, step - 18, t, lines, CARD, LINE, tsize=11.4, lsize=9.8)
        b += o
        if i < 4:
            b += arrow(cx - 4, y + 56, cx - 20, y + 56, GOLD, 1.6)
    b += box(60, y + 168, W - 120, 44, "#f7f1e4", LINE)
    b += cell(60, y + 168, W - 120, 44,
              "هر پاسخ، یک قید فرمولی است؛ نه یک توصیهٔ سلیقه‌ای.", 11.6, GOLD, "#f7f1e4", weight="800")
    save("panj-porsesh-formool", "پنج پرسش بنیادی، پیش از هر درصد و هر رنگ",
         "قالب تصمیم‌گیری که در تمام فصل‌های کتاب تکرار می‌شود", b, 350)


# ───────────────────────────────────────────── شکل ۳: سبوم و TEWL در نواحی صورت
def f_sebum_novahi():
    y = 92
    b = ""
    rows = [
        ("پیشانی", 0.92, 0.78, "#e8d9b8"),
        ("بینی و اطراف", 1.00, 0.70, "#e3d1a8"),
        ("چانه", 0.84, 0.72, "#e8dcc4"),
        ("گونه", 0.55, 0.88, "#eef0e6"),
        ("اطراف چشم", 0.28, 1.00, "#e7eef0"),
        ("دور لب", 0.34, 0.94, "#efe9dd"),
    ]
    bx, bw = 210, 470
    for i, (name, seb, tewl, col) in enumerate(rows):
        yy = y + i * 47
        b += cell(40, yy, 150, 30, name, 11.0, INK, BG, weight="800")
        b += box(bx, yy + 8, bw, 14, "#eee8da", LINE, rx=3)
        b += box(bx, yy + 8, bw * seb, 14, "#c99b4e", rx=3)
        b += box(bx, yy + 25, bw, 14, "#eee8da", LINE, rx=3)
        b += box(bx, yy + 25, bw * tewl, 14, "#7f9fb5", rx=3)
        b += cell(bx + bw + 6, yy, 90, 46, "چربی بالا" if seb > 0.8 else ("خشکی نسبی" if tewl > 0.9 else "متعادل"), 9.6, MUT, BG)
    b += box(40, y + 6 * 47 + 2, 150, 22, BG, None)
    b += cell(40, y + 6 * 47 + 2, 150, 22, "ناحیه", 9.2, MUT, BG)
    b += cell(bx, y + 6 * 47 + 2, bw, 22, "سبوم (نوار طلایی) / TEWL (نوار آبی) — نسبی", 9.6, MUT, BG)
    b += box(40, y + 6 * 47 + 34, W - 80, 52, "#f7f1e4", LINE)
    b += cell(40, y + 6 * 47 + 34, W - 80, 52,
              "نوارها نسبی‌اند و عدد مطلق نیستند: الگوی تفاوت نواحی، پایهٔ انتخاب پایهٔ محصول و ناحیهٔ آزمون است.",
              10.6, GOLD, "#f7f1e4")
    save("sebum-tewl-novahi", "نواحی صورت: چربی و افت آب، دو محور مستقل",
         "پیشانی و بینی چرب‌تر؛ اطراف چشم نازک‌تر و کم‌چرب‌تر", b, int(y + 6 * 47 + 110))


# ───────────────────────────────────────────── شکل ۴: مقیاس اندازهٔ ذره
def f_scale_zarreh():
    b = ""
    y = 96
    xs0, xs1 = 70, W - 150
    # محور لگاریتمی از ۰٫۱ تا ۲۰۰ میکرومتر
    import math

    def px(v):
        return xs0 + (math.log10(v) - math.log10(0.1)) / (math.log10(200) - math.log10(0.1)) * (xs1 - xs0)

    b += box(xs0, y, xs1 - xs0, 2.2, "#c9c1ae", rx=0)
    for v in (0.1, 1, 5, 10, 20, 45, 100, 200):
        b += box(px(v) - 0.1, y - 7, 1.7, 16, "#c9c1ae", rx=0)
        b += cell(px(v) - 34, y + 14, 68, 20, ("%g" % v).replace(".", "٫"), 9.6, MUT, BG)
    bands = [
        (0.1, 1.5, "#e7d7cf", "نانو / استنشاق‌پذیر"),
        (1.5, 6, "#e9dfcb", "پوشش بالا، ریسک ریه"),
        (6, 12, "#dfe8d8", "پودر فشرده"),
        (12, 25, "#dfe8ee", "حس لغزنده"),
        (25, 60, "#ece5d5", "درخشش صدفی"),
        (60, 200, "#e8e2da", "حس شنی"),
    ]
    yy = y + 48
    for i, (a, c, label) in enumerate([(x[0], x[1], x[3]) for x in bands]):
        x1, x2 = px(a), px(c)
        b += box(x1, yy, max(6, x2 - x1), 26, c, LINE, rx=4)
        b += cell(x1, yy + 26, max(70, x2 - x1), 20, label, 9.2, MUT, BG)
        yy += 56
    notes = [
        ("زیر ۱۰ میکرومتر", "نرمی و پوشش بالا؛ ممنوعیت عملی در پودر آزاد به دلیل استنشاق"),
        ("۱۰ تا ۲۵ میکرومتر", "بازهٔ کاری متعادل برای پودر فشرده و آزاد"),
        ("بالای ۴۵ میکرومتر", "درخشش و لغزندگی؛ خطر حس شنی در بار بالا"),
    ]
    yy += 6
    b += cards_row(yy, [(t, [d]) for t, d in notes], cols=3, x0=48, x1=W - 48)
    save("manzumeh-andazeh-zarreh", "اندازهٔ ذره: مقیاس لگاریتمی و پیامد هر بازه",
         "مرزها تقریبی‌اند؛ گرید واقعی هر تأمین‌کننده با توزیع اندازهٔ خودش تعریف می‌شود", b, int(yy + 130))


# ─────────────────────────────── شکل ۵: جریان‌پذیری در برابر تراکم‌پذیری
def f_jaryan_tarakom():
    b = ""
    x0, y0, w, h = 110, 96, 520, 300
    b += box(x0, y0, w, h, "#ffffff", LINE)
    for i in range(1, 5):
        b += box(x0, y0 + h * i / 5, w, 0.7, "#efeadd", rx=0)
        b += box(x0 + w * i / 5, y0, 0.7, h, "#efeadd", rx=0)
    b += box(x0, y0 + h, w, 1.6, "#a9a192", rx=0)
    b += box(x0, y0, 1.6, h, "#a9a192", rx=0)
    pts = [("میکای صفحه‌ای", 0.72, 0.30, "#3d5a7a"),
           ("سیلیکای متخلخل", 0.28, 0.86, "#8c3b2e"),
           ("تالک", 0.62, 0.52, "#2f6b45"),
           ("میکروکرهٔ PMMA", 0.84, 0.22, "#8a5a12"),
           ("نشاسته", 0.46, 0.72, "#6b4f7a")]
    for name, fx, fy, col in pts:
        cx = x0 + w * fx
        cy = y0 + h * (1 - fy)
        b += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="8" fill="{col}" fill-opacity="0.85"/>'
        b += cell(cx - 78, cy - 26, 156, 20, name, 9.6, INK, "#ffffff")
    b += cell(x0, y0 + h + 8, w, 24, "جریان‌پذیری  ←  بهتر", 10.4, MUT, BG)
    b += f'<text direction="rtl" x="{x0 - 14}" y="{y0 + h / 2}" font-size="10.4" fill="{MUT}" transform="rotate(-90 {x0 - 14} {y0 + h / 2})" text-anchor="middle">تراکم‌پذیری  ←  بیشتر</text>'
    side = [
        ("جریان خوب + تراکم کم", ["پخش یکنواخت در پودر آزاد", "پرس ضعیف در پودر فشرده"]),
        ("تراکم بالا", ["پرس محکم و کیک سخت", "خطر hard pan در انبار"]),
        ("تعادل کاری", ["ذرهٔ کروی + لغزندهٔ جامد", "پرس یکنواخت و پخش روان"]),
    ]
    yy = 120
    for t, lines in side:
        o, hh = card(650, yy, 220, t, lines, CARD, LINE, tsize=10.8, lsize=9.4)
        b += o
        yy += hh + 12
    save("jaryan-tarakom", "جریان‌پذیری و تراکم‌پذیری: دو محور، نه یک عدد",
         "شاخص‌های Carr و Hausner همین دو محور را می‌سنجند", b, 470)


# ─────────────────────────── شکل ۶: سطح ویژه، جذب چربی و منطق انتخاب
def f_sath_jazb():
    b = ""
    y = 96
    rows = [
        ("سیلیکای رسوبی / ژل سیلیکا", "بسیار بالا", "بسیار بالا", "مات‌کنندهٔ قوی، بار کم", "#8c3b2e"),
        ("سیلیکای دود (fumed)", "بالا", "بالا", "کنترل درخشش، پخش‌شدگی", "#a35a3d"),
        ("کائولن", "متوسط", "متوسط", "جاذب اقتصادی", "#8a5a12"),
        ("نشاستهٔ اصلاح‌شده", "متوسط", "متوسط", "حساس به رطوبت", "#6b4f7a"),
        ("میکا", "پایین", "کم", "لغزندگی و درخشش", "#3d5a7a"),
        ("تالک", "پایین", "کم", "پرکنندهٔ اصلی", "#2f6b45"),
    ]
    width = W - 96
    b += box(48, y, width, 28, "#f2ece0", LINE)
    heads = ["ماده", "سطح ویژه", "جذب چربی", "نقش در فرمول"]
    fr = [0.36, 0.16, 0.16, 0.32]
    acc = 0
    for hh, f in zip(heads, fr):
        b += cell(48 + acc, y, width * f, 28, hh, 10.4, GOLD, "#f2ece0", weight="800")
        acc += width * f
    yy = y + 28
    for i, (n, s, o, role, col) in enumerate(rows):
        bg = "#ffffff" if i % 2 == 0 else "#fbf8f2"
        b += box(48, yy, width, 34, bg, LINE, rx=0)
        b += box(48 + width * 0.995 - 6, yy + 13, 6, 8, col, rx=0)
        acc = 0
        for val, f in zip((n, s, o, role), fr):
            b += cell(48 + acc, yy, width * f, 34, val, 10.2, INK if f in (fr[0], fr[3]) else MUT, bg,
                      weight="800" if f == fr[0] else None)
            acc += width * f
        yy += 34
    b += box(48, yy + 12, width, 44, "#f7f1e4", LINE)
    b += cell(48, yy + 12, width, 44,
              "جذب چربی به سطح در دسترس بستگی دارد، نه به وزن: ۵٪ سیلیکا می‌تواند از ۲۰٪ تالک مؤثرتر باشد.",
              10.8, GOLD, "#f7f1e4", weight="800")
    save("sath-vizheh-jazb", "سطح ویژه، جذب چربی و نقش هر پرکننده",
         "مقایسهٔ کیفی از منابع فنی؛ عدد BET هر گرید را از CoA بخواهید", b, int(yy + 74))


# ─────────────────────────── شکل ۷: خانوادهٔ پرکننده‌ها و نقش سه‌گانه
def f_khanevadeh_par():
    b = ""
    y = 96
    groups = [
        ("پرکنندهٔ پایه", ["Talc", "Mica", "Kaolin", "Calcium Carbonate"], "#2f6b45"),
        ("جاذب چربی", ["Silica", "Zinc Stearate", "Modified Starch", "Magnesium Stearate"], "#8a5a12"),
        ("حس و لغزش", ["Boron Nitride", "Nylon-12", "PMMA", "Sericite"], "#3d5a7a"),
        ("رنگ و پوشش", ["Iron Oxides", "Titanium Dioxide", "Zinc Oxide", "Mica (pearlescent)"], "#8c3b2e"),
        ("چسب فشرده‌سازی", ["Esters", "Dimethicone", "Metallic Soaps", "Vegetable Waxes"], "#6b4f7a"),
    ]
    cols = 5
    w = (W - 64 - 12 * (cols - 1)) / cols
    for i, (t, lines, col) in enumerate(groups):
        cx = W - 32 - (i + 1) * (w + 12) + 12
        b += box(cx, y, w, 34, col, rx=8)
        b += cell(cx, y, w, 34, t, 11.2, "#ffffff", col, weight="800")
        yy = y + 42
        for ln in lines:
            b += box(cx, yy, w, 30, "#ffffff", LINE)
            b += cell(cx, yy, w, 30, ln, 9.6, INK, "#ffffff")
            yy += 34
        b += box(cx, yy + 2, w, 30, "#f2ece0", LINE)
        b += cell(cx, yy + 2, w, 30, "گرید و CoA", 9.0, MUT, "#f2ece0")
    b += box(32, 400, W - 64, 46, "#f7f1e4", LINE)
    b += cell(32, 400, W - 64, 46,
              "یک ماده می‌تواند هم‌زمان در دو نقش باشد (میکا: پرکننده و درخشش)؛ نقش را با بار و گرید تعیین کنید.",
              10.6, GOLD, "#f7f1e4")
    save("khanevadeh-par-konandeh", "پنج خانوادهٔ مواد اولیه و نقش عملکردی",
         "از پرکنندهٔ پایه تا چسب فشرده‌سازی", b, 470)


# ─────────────────────────── شکل ۸: جانشینی تالک، تصمیم مرحله‌ای
def f_jaygozin_talc():
    b = ""
    y = 100
    steps = [
        ("۱", "آیا تالک لازم است؟", ["اگر هدف فقط حجم است:", "میکا/کائولن/کربنات کلسیم"]),
        ("۲", "جبران لغزندگی", ["میکا ریز + نیترید بور", "استئارات فلزی کم‌بار"]),
        ("۳", "جبران جذب", ["سیلیکا یا نشاستهٔ اصلاح‌شده", "با کنترل رطوبت"]),
        ("۴", "جبران پرس", ["چسب مایع بیشتر", "فشار پرس بازتنظیم‌شده"]),
        ("۵", "آزمون دوباره", ["سختی، ریزش، hard pan", "پایداری رنگ و حس"]),
    ]
    x = 40
    step = (W - 80) / 5
    for i, (n, t, lines) in enumerate(steps):
        cx = W - 40 - (i + 1) * step + 8
        b += box(cx, y, step - 16, 34, GOLD if i == 0 else "#f2ece0", LINE)
        b += cell(cx, y, step - 16, 34, t, 10.6, "#ffffff" if i == 0 else INK,
                  GOLD if i == 0 else "#f2ece0", weight="800")
        yy = y + 40
        for ln in lines:
            b += box(cx, yy, step - 16, 34, "#ffffff", LINE)
            b += cell(cx, yy, step - 16, 34, ln, 9.4, MUT, "#ffffff")
            yy += 38
        if i < 4:
            b += arrow(cx - 6, y + 17, cx - 22, y + 17, GOLD, 1.6)
    b += box(40, 300, W - 80, 46, "#fbf1ec", "#e0c7bd")
    b += cell(40, 300, W - 80, 46,
              "«بدون تالک» ادعای ترکیب است، نه ادعای ایمنی: ناخالصی جانشین‌ها هم باید کنترل شود.",
              10.6, RED, "#fbf1ec", weight="800")
    b += box(40, 356, W - 80, 40, "#ffffff", LINE)
    b += cell(40, 356, W - 80, 40, "هر جانشینی، آزمون پرس و پایداری تازه می‌خواهد؛ نسبت‌ها را از آزمون بگیرید، نه از نسبت تالک.",
              10.2, MUT, "#ffffff")
    save("jaygozin-talc", "جانشینی تالک: پنج گام و آزمون دوباره",
         "هر تغییر، یک زنجیرهٔ اثر دارد", b, 430)


# ───────────────────────── شکل ۹: پراکنش نور، اندازه و پوشش
def f_photo_size():
    b = ""
    y = 100
    panels = [
        ("ذرهٔ ریز (زیر ۰٫۳ میکرومتر)", "پراکندگی نوری ضعیف در نور مرئی؛ شفافیت بیشتر", "#dfe8ee"),
        ("ذرهٔ بهینه (حدود ۰٫۲ تا ۰٫۴ میکرومتر)", "بیشترین پراکندگی؛ پوشش بالا با بار کم", "#e6ecdf"),
        ("ذرهٔ درشت (بالای ۱ میکرومتر)", "پراکندگی کمتر، حس زبری و درخشش نقطهای", "#efe6d8"),
    ]
    w = (W - 64 - 24) / 3
    for i, (t, d, col) in enumerate(panels):
        cx = W - 32 - (i + 1) * (w + 12) + 12
        b += box(cx, y, w, 210, "#ffffff", LINE)
        b += cell(cx + 8, y + 8, w - 16, 34, t, 10.6, INK, "#ffffff", weight="800")
        # نمایش شماتیک ذره‌ها
        import math
        r = (5, 11, 20)[i]
        n = (26, 12, 5)[i]
        for k in range(n):
            ang = k * 2.399
            rr = 24 + 12 * math.sqrt(k)
            px = cx + w / 2 + rr * math.cos(ang) * 0.85
            py = y + 120 + rr * math.sin(ang) * 0.62
            if y + 56 < py < y + 190:
                b += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r}" fill="{col}" stroke="#b9b0a0" stroke-width="0.8"/>'
        b += cell(cx + 8, y + 172, w - 16, 30, d, 9.4, MUT, "#ffffff")
    b += box(32, 330, W - 64, 40, "#ffffff", LINE)
    b += cell(32, 330, W - 64, 40, "قدرت پنهان‌سازی، تابع تفاوت ضریب شکست و اندازهٔ ذره است؛ نه فقط درصد TiO2 در فرمول.",
              10.4, MUT, "#ffffff")
    b += box(32, 380, W - 64, 46, "#f7f1e4", LINE)
    b += cell(32, 380, W - 64, 46,
              "در پودر، همین منطق با فاصلهٔ ذره‌ها در لایه ترکیب می‌شود: پخش نایکنواخت، پوشش نقطه‌ای می‌دهد.",
              10.4, GOLD, "#f7f1e4")
    save("pushesh-andazeh-nour", "اندازهٔ ذره و پوشش نوری: سه رژیم",
         "شماتیک؛ اندازهٔ بهینه به ضریب شکست ماده و محیط بستگی دارد", b, 450)


# ───────────────────────── شکل ۱۰: ساختار قرص پودر فشرده
def f_tablet_structure():
    b = ""
    x, y, w, h = 90, 100, 520, 250
    b += box(x, y, w, h, "#ffffff", LINE)
    b += box(x + 12, y + 12, w - 24, 26, "#e8dcc4", LINE)
    b += cell(x + 12, y + 12, w - 24, 26, "لایهٔ سطحی: ذره‌های ریز و چسب مهاجرت‌کرده", 10.0, MUT, "#e8dcc4")
    b += box(x + 12, y + 46, w - 24, 150, "#efe7d6", LINE)
    b += cell(x + 12, y + 46, w - 24, 26, "بدنهٔ قرص: پل‌های چسب بین ذره‌ها", 10.2, INK, "#efe7d6", weight="800")
    import math
    for k in range(46):
        ang = k * 2.399
        rr = 8 + 9.6 * math.sqrt(k)
        px = x + w / 2 + rr * math.cos(ang) * 2.1
        py = y + 128 + rr * math.sin(ang) * 0.62
        if x + 30 < px < x + w - 30 and y + 78 < py < y + 188:
            b += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.4" fill="#c8b592" stroke="#a89a7c" stroke-width="0.6"/>'
    b += cell(x + 12, y + 200, w - 24, 30, "پایین قرص: تراکم کمتر و هوای محبوس", 9.8, MUT, "#efe7d6")
    labels = [
        ("چسب مایع (استر/سیلیکون)", ["پل‌های مویین بین ذره‌ها", "زیاد: خمیری و کیک‌شدن"]),
        ("چسب جامد (استئارات)", ["لغزش و پرس‌پذیری", "زیاد: پوشش صابونی و کدری"]),
        ("فشار پرس", ["افزایش سطح تماس", "زیاد: سخت‌شدن سطح و شکنندگی"]),
        ("رطوبت مواد", ["اثر بر انسجام و کیک", "بالا: کپک و کلوخه"]),
    ]
    yy = y
    for t, lines in labels:
        o, hh = card(640, yy, 226, t, lines, CARD, LINE, tsize=10.4, lsize=9.2)
        b += o
        yy += hh + 8
    save("sakhtar-ghors-poodr", "ساختار مکانیکی قرص پودر فشرده",
         "سطح، بدنه و کف: سه ناحیهٔ متفاوت در یک قرص", b, 470)


# ───────────────────────── شکل ۱۱: hard pan و کیک‌شدن
def f_hardpan():
    b = ""
    y = 100
    causes = [
        ("چسب بیش از حد", ["مهاجرت به سطح", "پوستهٔ براق و سخت"]),
        ("رطوبت بالا", ["جذب آب در انبار", "کلوخه و پرس نایکنواخت"]),
        ("فشار زیاد", ["تراکم بیش از حد", "سختی و ریزش ضعیف"]),
        ("ذرهٔ ریز زیاد", ["سطح ویژهٔ بالا", "انسجام زودرس"]),
    ]
    b += cards_row(y, [(t, l) for t, l in causes], cols=4, x0=40, x1=W - 40)
    b += box(40, y + 150, W - 80, 34, "#f2ece0", LINE)
    b += cell(40, y + 150, W - 80, 34, "نتیجه: لایهٔ سطحی سخت، برداشت نایکنواخت، پودر نایکنواخت روی پوست", 10.8, GOLD, "#f2ece0", weight="800")
    fixes = [
        ("کاهش چسب مایع", "۲ تا ۳ درصد نسبت به فرمول پایه"),
        ("پوشش آب‌گریز سیلیکا", "کاهش جذب رطوبت در سطح"),
        ("بازبینی فشار پرس", "پرس ملایم‌تر، ضخامت یکنواخت"),
        ("بستهٔ محکم و ژل سیلیکا", "کنترل رطوبت انبار"),
    ]
    yy = y + 200
    for t, d in fixes:
        b += box(40, yy, W - 80, 34, "#ffffff", LINE)
        b += cell(40 + (W - 80) * 0.62, yy, (W - 80) * 0.38, 34, t, 10.2, GREEN, "#ffffff", weight="800")
        b += cell(40, yy, (W - 80) * 0.62, 34, d, 10.0, MUT, "#ffffff")
        yy += 38
    save("hard-pan", "hard pan: زنجیرهٔ علت و چهار اصلاح",
         "کیک‌شدن سطح، نتیجهٔ مهاجرت چسب و رطوبت است", b, int(yy + 40))


# ───────────────────────── شکل ۱۲: سه سیستم کانسیلر و انتخاب
def f_kansiler_tasmim():
    b = ""
    y = 96
    cols_ = [
        ("مایع (O/W یا W/O)", ["حس سبک و پخش راحت", "پوشش سبک تا متوسط", "ریسک جدایش و نگه‌دارنده"]),
        ("کرمی (امولسیون غلیظ)", ["پوشش متوسط تا بالا", "انعطاف برای ناحیهٔ متحرک", "ریسک سنگینی و تجمع"]),
        ("استیک / بی‌آب", ["پوشش بالا و ماندگار", "کنترل دقیق مقدار", "ریسک خط افتادن و کشش"]),
        ("پودری / فشرده", ["مات و تثبیت‌کننده", "مناسب تجدید", "پوشش محدود روی تیرگی"]),
    ]
    w = (W - 64 - 36) / 4
    for i, (t, lines) in enumerate(cols_):
        cx = W - 32 - (i + 1) * (w + 12) + 12
        b += box(cx, y, w, 36, "#f2ece0", LINE)
        b += cell(cx, y, w, 36, t, 10.4, GOLD, "#f2ece0", weight="800")
        yy = y + 40
        for ln in lines:
            b += box(cx, yy, w, 34, "#ffffff", LINE)
            b += cell(cx, yy, w, 34, ln, 9.4, MUT, "#ffffff")
            yy += 38
    qs = [
        ("ناحیهٔ متحرک (زیر چشم)", "مایع یا کرمی سبک + فیلم‌ساز نرم"),
        ("تیرگی شدید و موضعی", "کرمی یا استیک با پوشش بالا، لایهٔ نازک"),
        ("قرمزی و لکه", "استیک با پیگمنت اصلاح‌کنندهٔ سبز، فقط روی نقطه"),
        ("پوست چرب و روز بلند", "مایع مات با جاذب سبک + فیکس پودری"),
    ]
    yy = 270
    for t, d in qs:
        b += box(40, yy, W - 80, 36, "#ffffff", LINE)
        b += cell(40 + (W - 80) * 0.44, yy, (W - 80) * 0.56, 36, t, 10.2, INK, "#ffffff", weight="800")
        b += cell(40, yy, (W - 80) * 0.44, 36, d, 10.0, MUT, "#ffffff")
        yy += 40
    save("kansiler-entekhab", "چهار سیستم کانسیلر و منطق انتخاب",
         "ساختار را از ناحیهٔ مصرف و سطح پوشش لازم انتخاب کنید", b, int(yy + 36))


# ───────────────────────── شکل ۱۳: منحنی جریان و تیکسوتروپی
def f_reology_curve():
    b = ""
    x0, y0, w, h = 120, 96, 480, 290
    b += box(x0, y0, w, h, "#ffffff", LINE)
    b += box(x0, y0 + h, w, 1.6, "#a9a192", rx=0)
    b += box(x0, y0, 1.6, h, "#a9a192", rx=0)
    # منحنی شبه‌پلاستیک با تنش تسلیم
    path_up = []
    path_down = []
    import math
    tau0 = 0.18
    for k in range(41):
        t = k / 40
        g = t
        tau = tau0 + 0.72 * (g ** 0.55)
        path_up.append((x0 + g * (w - 30), y0 + h - tau * h * 0.92 - 8))
        tau_d = tau0 * 0.55 + 0.72 * ((g * 0.92) ** 0.62)
        path_down.append((x0 + g * (w - 30), y0 + h - tau_d * h * 0.92 - 8))
    b += '<path d="M' + " L".join(f"{px:.1f} {py:.1f}" for px, py in path_up) + f'" stroke="{RED}" stroke-width="2.4" fill="none"/>'
    b += '<path d="M' + " L".join(f"{px:.1f} {py:.1f}" for px, py in path_down) + f'" stroke="{BLUE}" stroke-width="2.0" fill="none" stroke-dasharray="6 4"/>'
    b += cell(x0, y0 + h + 6, w, 24, "نرخ برش  →", 10.0, MUT, BG)
    b += f'<text direction="rtl" x="{x0 - 18}" y="{y0 + h / 2}" font-size="10" fill="{MUT}" transform="rotate(-90 {x0 - 18} {y0 + h / 2})" text-anchor="middle">تنش برشی</text>'
    b += cell(x0 + w - 150, y0 + 14, 140, 22, "بالا: منحنی صعود", 9.4, RED, "#ffffff")
    b += cell(x0 + w - 170, y0 + 42, 160, 22, "خط‌چین: بازگشت", 9.4, BLUE, "#ffffff")
    b += cell(x0 + 20, y0 + h - 70, 150, 24, "تنش تسلیم", 9.8, GOLD, "#ffffff", weight="800")
    b += f'<path d="M{x0 + 6} {y0 + h - tau0 * h * 0.92 - 8:.1f} h40" stroke="{GOLD}" stroke-width="1.2" stroke-dasharray="4 3"/>'
    side = [
        ("تنش تسلیم", ["آستانهٔ شروع جریان", "بالا: کانسیلر نمی‌نشیند، سخت پخش می‌شود"]),
        ("تیکسوتروپی", ["افت ویسکوزیته با برش", "بازگشت کند: پخش خوب، نشست کم"]),
        ("پس‌دادن", ["بازگشت پس از برش", "سریع: خط افتادن دوباره"]),
    ]
    yy = y0
    for t, lines in side:
        o, hh = card(624, yy, 244, t, lines, CARD, LINE, tsize=10.6, lsize=9.2)
        b += o
        yy += hh + 10
    save("reoloji-kansiler", "منحنی جریان کانسیلر: تنش تسلیم، تیکسوتروپی، بازگشت",
         "شکل منحنی، رفتار مصرف و ماندگاری را می‌سازد", b, 440)


# ───────────────────────── شکل ۱۴: آزمون انتقال، زمان‌بندی
def f_entegal_timeline():
    b = ""
    y = 120
    x0, x1 = 70, W - 70
    b += box(x0, y, x1 - x0, 3, "#c9c1ae", rx=0)
    steps = [
        ("۰ ساعت", "اعمال لایهٔ ثابت", "جرم و سطح ثبت"),
        ("۳۰ دقیقه", "خط پایه", "عکس در نور ثابت"),
        ("۲ ساعت", "تماس کنترل‌شده", "کاغذ/پارچه با فشار ثابت"),
        ("۴ ساعت", "خوانش میانی", "درخشش و تغییر رنگ"),
        ("۸ ساعت", "پایان آزمون", "مقایسه با شاهد"),
    ]
    for i, (t, a, c) in enumerate(steps):
        cx = x1 - (i + 0.5) * (x1 - x0) / len(steps)
        b += f'<circle cx="{cx:.1f}" cy="{y + 1.5}" r="7" fill="{GOLD}"/>'
        b += cell(cx - 78, y - 40, 156, 24, t, 10.4, GOLD, BG, weight="800")
        b += cell(cx - 82, y + 18, 164, 30, a, 9.8, INK, BG)
        b += cell(cx - 82, y + 48, 164, 40, c, 9.2, MUT, BG)
    b += box(70, 246, W - 140, 48, "#f7f1e4", LINE)
    b += cell(70, 246, W - 140, 48,
              "زمان‌ها پیشنهادی‌اند: پیش از آزمون، زمان‌های خوانش را با هدف ادعا تعیین و ثبت کنید.",
              10.4, GOLD, "#f7f1e4")
    b += cards_row(310, [
        ("متغیرهای ثابت", ["جرم لایه", "سطح تماس", "فشار", "دما و رطوبت"]),
        ("خوانش‌های عددی", ["ΔE رنگ", "درخشش", "جرم منتقل‌شده", "نمرهٔ ارزیاب"]),
        ("شاهد", ["همان پایه بدون محصول", "همان محصول روی سطح دیگر", "محصول مرجع بازار"]),
    ], cols=3, x0=40, x1=W - 40)
    save("entegal-zamanbandi", "آزمون انتقال: زمان‌بندی و متغیرهای ثابت",
         "بدون ثبت شرایط، عدد انتقال معنا ندارد", b, 470)


# ───────────────────────── شکل ۱۵: مکانیسم‌های نوری soft focus
def f_soft_focus():
    b = ""
    y = 100
    panels = [
        ("پخش نور (Scattering)", ["ذرهٔ ریز با ضریب شکست متفاوت", "کاهش کنتراست سایه و لک"], "#e6ecdf"),
        ("بازتاب نرم (Soft Reflection)", ["سطح مات و ریزبافت", "درخشش کنترل‌شده بدون براقی"], "#efe6d8"),
        ("پوشش انتخابی", ["پیگمنت با اندازهٔ بهینه", "کاهش دیده‌شدن رنگ زیرین"], "#e7eef0"),
    ]
    w = (W - 64 - 24) / 3
    for i, (t, lines, col) in enumerate(panels):
        cx = W - 32 - (i + 1) * (w + 12) + 12
        b += box(cx, y, w, 44, col, LINE)
        b += cell(cx, y, w, 44, t, 11.0, INK, col, weight="800")
        yy = y + 50
        for ln in lines:
            b += box(cx, yy, w, 34, "#ffffff", LINE)
            b += cell(cx, yy, w, 34, ln, 9.6, MUT, "#ffffff")
            yy += 38
    b += box(32, 300, W - 64, 52, "#fbf1ec", "#e0c7bd")
    b += cell(32, 300, W - 64, 52,
              "soft focus یک اثر نوری است، نه درمان: کاهش کنتراست سطح، ساختار پوست را تغییر نمی‌دهد.",
              10.6, RED, "#fbf1ec", weight="800")
    b += box(32, 362, W - 64, 40, "#ffffff", LINE)
    b += cell(32, 362, W - 64, 40, "برای اثبات، عکس در نور استاندارد و ارزیابی کور لازم است؛ حس «صافی» تنها کافی نیست.",
              10.2, MUT, "#ffffff")
    save("soft-focus-mekanizm", "سه سازوکار اثر نوری در پوشش",
         "پخش، بازتاب و پوشش انتخابی", b, 430)


# ───────────────────────── شکل ۱۶: خط تولید خشک
def f_process_dry():
    b = ""
    y = 110
    steps = [
        ("۱", "توزین", "ترازوی کالیبره، ثبت بچ"),
        ("۲", "الک و آسیاب", "کنترل کلوخه و توزیع"),
        ("۳", "مخلوط خشک", "ترتیب: پرکننده ← جاذب ← پیگمنت"),
        ("۴", "پیش‌پخش پیگمنت", "ترشوندگی و شکست کلوخه"),
        ("۵", "افزودن چسب", "پاشش یکنواخت، اختلاط کم‌شدت"),
        ("۶", "الک نهایی", "یکنواختی و حذف ذرهٔ درشت"),
        ("۷", "پرس", "فشار و ضخامت ثبت‌شده"),
        ("۸", "بسته‌بندی", "کنترل رطوبت و بهداشت"),
    ]
    w = (W - 80 - 7 * 8) / 8
    for i, (n, t, d) in enumerate(steps):
        cx = W - 40 - (i + 1) * (w + 8) + 8
        b += box(cx, y, w, 30, "#f2ece0", LINE)
        b += cell(cx, y, w, 30, n + ". " + t, 9.6, GOLD, "#f2ece0", weight="800")
        b += box(cx, y + 34, w, 62, "#ffffff", LINE)
        b += cell(cx, y + 34, w, 62, d, 8.8, MUT, "#ffffff", pad=5)
        if i < 7:
            b += arrow(cx - 2, y + 15, cx - 7, y + 15, GOLD, 1.4)
    b += box(40, 236, W - 80, 40, "#ffffff", LINE)
    b += cell(40, 236, W - 80, 40, "کنترل حین فرایند: رطوبت، توزیع اندازه، یکنواختی رنگ — پیش از پرس، نه بعد از آن.",
              10.2, MUT, "#ffffff")
    b += box(40, 288, W - 80, 44, "#f7f1e4", LINE)
    b += cell(40, 288, W - 80, 44, "آسیاب بیش از حد، ذرهٔ ریز و سطح ویژهٔ بالا می‌سازد: کیک‌شدن و ریزش ضعیف.", 10.4, GOLD, "#f7f1e4")
    save("farayand-khoshk", "خط تولید پودر (مسیر خشک): هشت ایستگاه",
         "ترتیب افزودن، بخشی از فرمول است", b, 380)


# ───────────────────────── شکل ۱۷: خط تولید تر
def f_process_wet():
    b = ""
    y = 104
    left = ["آب + مرطوب‌کننده + غلیظ‌کننده", "حرارت و اختلاط تا یکنواختی", "افزودن فاز چرب آماده‌شده",
            "امولسیون‌سازی کنترل‌شده", "سردکردن تدریجی با اختلاط کم‌شدت"]
    right = ["پیش‌پخش پیگمنت در فاز چرب", "افزودن پیگمنت پس از سردشدن", "تنظیم pH", "نگه‌دارنده در دمای مجاز",
             "همگن‌سازی نهایی و تخلیه"]
    for i, t in enumerate(left):
        yy = y + i * 46
        b += box(470, yy, 390, 38, "#eef2ee", LINE)
        b += cell(470, yy, 390, 38, t, 10.2, INK, "#eef2ee")
        if i < 4:
            b += arrow(665, yy - 6, 665, yy - 2, GREEN, 1.3)
    for i, t in enumerate(right):
        yy = y + i * 46
        b += box(40, yy, 390, 38, "#f4efe3", LINE)
        b += cell(40, yy, 390, 38, t, 10.2, INK, "#f4efe3")
    b += tx(665, y - 12, "فاز آبی", 10.4, GREEN, weight="800")
    b += tx(235, y - 12, "فاز چرب و پیگمنت", 10.4, GOLD, weight="800")
    b += tx(450, y + 232, "ادغام", 10.4, MUT, weight="800")
    b += box(40, 360, W - 80, 60, "#ffffff", LINE)
    b += cell(40, 360, W - 80, 60,
              "ترتیب افزودن نگه‌دارنده و پیگمنت، به دمای مجاز هر ماده وابسته است؛ افزودن دیرهنگام در دمای پایین، ایمن‌تر است.",
              10.4, MUT, "#ffffff")
    save("farayand-tar", "خط تولید کانسیلر (مسیر تر): دو فاز و ادغام",
         "دمای هر مرحله را ثبت کنید؛ بازتولیدپذیری از همین ثبت می‌آید", b, 450)


# ───────────────────────── شکل ۱۸: مقیاس‌پذیری
def f_scaleup():
    b = ""
    y = 110
    stages = [
        ("آزمایشگاه", ["۱۰۰ تا ۵۰۰ گرم", "همزن قاشقی/آسیاب کوچک", "هدف: اثبات مفهوم"]),
        ("پایلوت", ["۱ تا ۲۰ کیلوگرم", "همزن با کنترل دما", "هدف: پارامترهای فرایند"]),
        ("صنعتی", ["۵۰ کیلوگرم و بیشتر", "میکسر صنعتی، پرس دوار", "هدف: تکرارپذیری بچ"]),
    ]
    w = (W - 64 - 24) / 3
    for i, (t, lines) in enumerate(stages):
        cx = W - 32 - (i + 1) * (w + 12) + 12
        b += box(cx, y, w, 36, GOLD if i == 2 else "#f2ece0", LINE)
        b += cell(cx, y, w, 36, t, 11.4, "#ffffff" if i == 2 else GOLD,
                  GOLD if i == 2 else "#f2ece0", weight="800")
        yy = y + 42
        for ln in lines:
            b += box(cx, yy, w, 34, "#ffffff", LINE)
            b += cell(cx, yy, w, 34, ln, 9.6, INK, "#ffffff")
            yy += 38
    b += box(32, 262, W - 64, 34, "#f2ece0", LINE)
    b += cell(32, 262, W - 64, 34, "پارامترهایی که در مقیاس تغییر می‌کنند و باید دوباره تعیین شوند", 10.6, GOLD, "#f2ece0", weight="800")
    params = [
        ("زمان اختلاط", "افزایش لگاریتمی"),
        ("انتقال حرارت", "سطح/حجم تغییر می‌کند"),
        ("فشار پرس", "یکنواختی در قالب بزرگ"),
        ("پراکندگی پیگمنت", "انرژی برشی متفاوت"),
        ("تبخیر", "سطح آزاد و تهویه"),
    ]
    yy = 300
    for t, d in params:
        b += box(32, yy, W - 64, 32, "#ffffff", LINE)
        b += cell(32 + (W - 64) * 0.68, yy, (W - 64) * 0.32, 32, t, 10.2, INK, "#ffffff", weight="800")
        b += cell(32, yy, (W - 64) * 0.68, 32, d, 10.0, MUT, "#ffffff")
        yy += 36
    save("scale-up", "از آزمایشگاه تا صنعت: چه چیزی تغییر می‌کند",
         "سه پله و پنج پارامتر کلیدی", b, int(yy + 34))


# ───────────────────────── شکل ۱۹: ماتریس آزمون
def f_test_matrix():
    b = ""
    y = 104
    cols_ = ["آزمون", "پودر آزاد", "پودر فشرده", "کانسیلر مایع", "کانسیلر استیک"]
    rows = [
        ("توزیع اندازهٔ ذره", "لازم", "لازم", "لازم", "لازم"),
        ("چگالی توده و تپ", "لازم", "لازم", "—", "—"),
        ("جریان‌پذیری", "لازم", "لازم", "—", "—"),
        ("جذب چربی", "لازم", "لازم", "مفید", "مفید"),
        ("رطوبت", "لازم", "لازم", "—", "—"),
        ("سختی و ریزش پرس", "—", "لازم", "—", "—"),
        ("ویسکوزیته و تنش تسلیم", "—", "—", "لازم", "مفید"),
        ("پایداری (چرخه/۴۰°)", "لازم", "لازم", "لازم", "لازم"),
        ("انتقال و ماندگاری", "لازم", "لازم", "لازم", "لازم"),
        ("آزمون میکروبی", "مواد اولیه", "مواد اولیه", "لازم", "مواد اولیه"),
        ("سازگاری بسته", "لازم", "لازم", "لازم", "لازم"),
    ]
    width = W - 64
    fr = [0.32, 0.17, 0.17, 0.17, 0.17]
    b += box(32, y, width, 30, "#f2ece0", LINE)
    acc = 0
    for hh, f in zip(cols_, fr):
        b += cell(32 + acc, y, width * f, 30, hh, 9.8, GOLD, "#f2ece0", weight="800")
        acc += width * f
    yy = y + 30
    for i, r in enumerate(rows):
        bg = "#ffffff" if i % 2 == 0 else "#fbf8f2"
        b += box(32, yy, width, 30, bg, LINE, rx=0)
        acc = 0
        for j, (val, f) in enumerate(zip(r, fr)):
            color = INK if j == 0 else (MUT if val in ("لازم", "—") else MUT)
            b += cell(32 + acc, yy, width * f, 30, val, 9.4, color, bg, weight="800" if j == 0 else None)
            acc += width * f
        yy += 30
    b += box(32, yy + 10, width, 36, "#f7f1e4", LINE)
    b += cell(32, yy + 10, width, 36, "«لازم» یعنی در پروندهٔ محصول مستند می‌شود؛ «مفید» یعنی بسته به ادعا و ریسک.",
              9.8, GOLD, "#f7f1e4")
    save("matris-azmayesh", "ماتریس آزمون بر پایهٔ نوع محصول",
         "هر ستون، مجموعهٔ حداقلی آزمون‌های همان فرم است", b, int(yy + 60))


# ───────────────────────── شکل ۲۰: پایداری، زمان‌بندی
def f_stability():
    b = ""
    y = 108
    rows = [
        ("زمان صفر", "ظاهر، رنگ، بو، pH، ویسکوزیته، سختی، توزیع", "#ffffff"),
        ("۲ هفته / ۴۰ درجه", "جدایش، کلوخه، تغییر رنگ، افت برداشت", "#ffffff"),
        ("۴ هفته / ۴۰ درجه", "تکرار خوانش‌ها + عکس استاندارد", "#ffffff"),
        ("۸ هفته / ۳۰ و ۴۰ درجه", "روند تغییر؛ تصمیم دربارهٔ عمر مفید", "#ffffff"),
        ("۱۲ هفته / چرخهٔ حرارتی", "ترک، شکستگی، خروج فاز", "#ffffff"),
        ("نور (اختیاری)", "کم‌رنگی، زردی، تغییر بوی چربی", "#ffffff"),
        ("سازگاری بسته", "مهاجرت، خوردگی، تغییر ظاهر بسته", "#ffffff"),
    ]
    for i, (t, d, bg) in enumerate(rows):
        yy = y + i * 42
        b += box(40, yy, W - 80, 38, bg, LINE)
        b += cell(40 + (W - 80) * 0.70, yy, (W - 80) * 0.30, 38, t, 10.2, INK, bg, weight="800")
        b += cell(40, yy, (W - 80) * 0.70, 38, d, 9.8, MUT, bg)
    b += box(40, y + 7 * 42 + 10, W - 80, 44, "#f7f1e4", LINE)
    b += cell(40, y + 7 * 42 + 10, W - 80, 44,
              "زمان‌بندی پیشنهادی داخلی است؛ تعداد نقطه‌ها و مدت، با عمر مفید هدف و ریسک محصول تعیین می‌شود.",
              10.2, GOLD, "#f7f1e4")
    save("paydari-zamanbandi", "برنامهٔ پایداری: هفت ایستگاه خوانش",
         "پیش از شروع، معیار پذیرش هر قلم را عددی کنید", b, int(y + 7 * 42 + 66))


# ───────────────────────── شکل ۲۱: نقشهٔ مقرراتی
def f_regulatory_map():
    b = ""
    y = 104
    blocks = [
        ("مواد و رنگ", ["فهرست‌های مجاز و محدود", "Annex II/III/IV اتحادیهٔ اروپا", "فهرست رنگ FDA (ناحیهٔ مصرف)"]),
        ("محصول", ["گزارش ایمنی (CPSR)", "پروندهٔ اطلاعات محصول (PIF)", "GMP: ISO 22716"]),
        ("ادعا", ["(EU) 655/2013", "شواهد قابل اثبات", "تفکیک آرایشی از دارویی"]),
        ("بازار", ["ثبت/اطلاع‌رسانی", "برچسب زبان محلی", "مسئول پاسخ‌گو در بازار"]),
    ]
    w = (W - 64 - 36) / 4
    for i, (t, lines) in enumerate(blocks):
        cx = W - 32 - (i + 1) * (w + 12) + 12
        b += box(cx, y, w, 36, "#f2ece0", LINE)
        b += cell(cx, y, w, 36, t, 11.0, GOLD, "#f2ece0", weight="800")
        yy = y + 42
        for ln in lines:
            b += box(cx, yy, w, 44, "#ffffff", LINE)
            b += cell(cx, yy, w, 44, ln, 9.2, MUT, "#ffffff")
            yy += 48
    notes = [
        ("اتحادیهٔ اروپا", ["1223/2009 + اصلاحیه‌ها", "2023/1545: حساس‌زای عطری", "2023/2055: میکروپلاستیک"]),
        ("آمریکا", ["FD&C Act + MoCRA (2022)", "رنگ‌های مجاز 21 CFR 73/74", "ثبت تأسیسات و فهرست محصول"]),
        ("ایران", ["ضوابط سازمان غذا و دارو", "پروانه و برچسب فارسی", "فهرست مواد رنگی مجاز"]),
    ]
    yy = 330
    for i, (t, lines) in enumerate(notes):
        col = [BLUE, RED, GREEN][i]
        cx = W - 32 - (i + 1) * ((W - 64 - 24) / 3 + 12) + 12
        b += box(cx, yy, (W - 64 - 24) / 3, 34, "#ffffff", LINE)
        b += cell(cx, yy, (W - 64 - 24) / 3, 34, t, 10.6, col, "#ffffff", weight="800")
        yyy = yy + 38
        for ln in lines:
            b += box(cx, yyy, (W - 64 - 24) / 3, 32, "#ffffff", LINE)
            b += cell(cx, yyy, (W - 64 - 24) / 3, 32, ln, 9.2, MUT, "#ffffff")
            yyy += 36
    save("naghsheh-moghararat", "نقشهٔ مقرراتی: مواد، محصول، ادعا، بازار",
         "برای هر بازار، مرجع رسمی همان بازار تعیین‌کننده است", b, 490)


# ───────────────────────── شکل ۲۲: مجوز رنگ، مسیر پرونده
def f_color_authorization():
    b = ""
    y = 112
    steps = [
        ("۱. شناسهٔ رنگ", ["CI number", "نام INCI", "نوع: آلی/معدنی/دریاچه‌ای"]),
        ("۲. ناحیهٔ مصرف", ["چشم، لب، صورت", "هر ناحیه، فهرست جدا"]),
        ("۳. شرط و سقف", ["حداکثر غلظت", "خلوص و ناخالصی", "سایر محدودیت‌ها"]),
        ("۴. سند", ["CoA و مشخصات", "گواهی عدم آزبست/فلز", "تاریخ و نسخه"]),
        ("۵. پرونده", ["ارجاع به مدخل قانونی", "تاریخ بررسی", "مسئول تأیید"]),
    ]
    w = (W - 64 - 4 * 10) / 5
    for i, (t, lines) in enumerate(steps):
        cx = W - 32 - (i + 1) * (w + 10) + 10
        b += box(cx, y, w, 34, GOLD if i == 0 else "#f2ece0", LINE)
        b += cell(cx, y, w, 34, t, 9.8, "#ffffff" if i == 0 else GOLD,
                  GOLD if i == 0 else "#f2ece0", weight="800")
        yy = y + 38
        for ln in lines:
            b += box(cx, yy, w, 32, "#ffffff", LINE)
            b += cell(cx, yy, w, 32, ln, 8.8, MUT, "#ffffff", pad=5)
            yy += 36
        if i < 4:
            b += arrow(cx - 4, y + 17, cx - 12, y + 17, GOLD, 1.4)
    b += box(32, 300, W - 64, 52, "#fbf1ec", "#e0c7bd")
    b += cell(32, 300, W - 64, 52,
              "CoA به‌تنهایی مجوز مصرف نیست: مجوز از فهرست قانونی بازار می‌آید، CoA فقط مشخصات همان بچ را تأیید می‌کند.",
              10.2, RED, "#fbf1ec", weight="800")
    b += box(32, 362, W - 64, 40, "#ffffff", LINE)
    b += cell(32, 362, W - 64, 40, "هر رنگ در هر ناحیه، مدخل مستقل دارد؛ یک «CI» در چشم و صورت می‌تواند شرایط متفاوت داشته باشد.",
              10.0, MUT, "#ffffff")
    save("masir-mojaz-rang", "مسیر پروندهٔ رنگ: از شناسه تا سند",
         "پنج گام قابل حسابرسی", b, 440)


# ───────────────────────── شکل ۲۳: ادعا و مدرک
def f_claim_matrix():
    b = ""
    y = 104
    rows = [
        ("حس سبک", "ارزیابی حسی کور با شاهد", "کم", "مجاز"),
        ("پوشش یکنواخت", "ارزیابی تصویری/سواچ استاندارد", "کم", "مجاز"),
        ("کنترل درخشش ۸ ساعت", "اندازه‌گیری درخشش + شرایط ثابت", "متوسط", "مشروط"),
        ("ماندگاری ۱۲ ساعت", "آزمون انتقال و پایداری رنگ", "متوسط", "مشروط"),
        ("بدون تالک", "فهرست مواد و CoA جانشین‌ها", "کم", "مشروط"),
        ("غیر کومدوژن", "پروندهٔ آزمون اختصاصی", "بالا", "مشروط"),
        ("مناسب پوست حساس", "آزمون تحریک و پچ", "بالا", "مشروط"),
        ("رفع لک / جوش‌زدایی", "—", "—", "ممنوع (درمانی)"),
    ]
    width = W - 64
    fr = [0.30, 0.36, 0.12, 0.22]
    b += box(32, y, width, 30, "#f2ece0", LINE)
    acc = 0
    for hh, f in zip(["ادعا", "مدرک لازم", "بار آزمون", "وضعیت"], fr):
        b += cell(32 + acc, y, width * f, 30, hh, 9.8, GOLD, "#f2ece0", weight="800")
        acc += width * f
    yy = y + 30
    for i, r in enumerate(rows):
        bg = "#ffffff" if i % 2 == 0 else "#fbf8f2"
        b += box(32, yy, width, 32, bg, LINE, rx=0)
        acc = 0
        for j, (val, f) in enumerate(zip(r, fr)):
            col = INK if j == 0 else MUT
            if j == 3:
                col = {"مجاز": GREEN, "مشروط": GOLD, "ممنوع (درمانی)": RED}.get(val, MUT)
            b += cell(32 + acc, yy, width * f, 32, val, 9.4, col, bg, weight="800" if j in (0, 3) else None)
            acc += width * f
        yy += 32
    b += box(32, yy + 10, width, 40, "#f7f1e4", LINE)
    b += cell(32, yy + 10, width, 40, "بار آزمون = هزینه و زمان مستندسازی؛ ادعای بدون مدرک، ریسک مقرراتی است.", 10.0, GOLD, "#f7f1e4")
    save("matris-edaa", "ادعا و مدرک: چهار ستون تصمیم",
         "هر ادعا، یک روش و یک حد پذیرش می‌خواهد", b, int(yy + 62))


# ───────────────────────── شکل ۲۴: نقشهٔ تصمیم پایانی
def f_final_decision():
    b = ""
    y = 100
    q = [
        ("گام ۱: ناحیه", ["تمام صورت؟", "نقطه و زیر چشم؟", "ناحیهٔ متحرک؟"]),
        ("گام ۲: هدف", ["مات و تثبیت", "پوشش و اصلاح", "هر دو، در دو محصول"]),
        ("گام ۳: معماری", ["پودر آزاد/فشرده", "مایع/کرمی/استیک", "ترکیب: کانسیلر + پودر"]),
        ("گام ۴: مواد کلیدی", ["جاذب + پرکننده + پیگمنت", "فیلم‌ساز + امولینت + پیگمنت", "پوشش سطحی ذره"]),
        ("گام ۵: آزمون", ["جذب، پرس، انتقال", "رئولوژی، جدایش، خط", "پایداری و سازگاری"]),
        ("گام ۶: ادعا", ["فقط آنچه آزمون شد", "محدودهٔ شرایط", "تفکیک از ادعای درمانی"]),
    ]
    cols = 3
    w = (W - 64 - 24) / 3
    for i, (t, lines) in enumerate(q):
        row = i // cols
        col = i % cols
        cx = W - 32 - (col + 1) * (w + 12) + 12
        yy = y + row * 170
        b += box(cx, yy, w, 34, "#f2ece0", LINE)
        b += cell(cx, yy, w, 34, t, 10.6, GOLD, "#f2ece0", weight="800")
        yyy = yy + 38
        for ln in lines:
            b += box(cx, yyy, w, 32, "#ffffff", LINE)
            b += cell(cx, yyy, w, 32, ln, 9.4, MUT, "#ffffff")
            yyy += 36
    save("naghsheh-tasmim-nahayi", "نقشهٔ تصمیم: از ناحیه تا ادعا",
         "شش گام؛ هر گام یک قید برای گام بعد", b, 460)


ALL = [
    f_do_khanevadeh, f_panj_porsesh, f_sebum_novahi, f_scale_zarreh, f_jaryan_tarakom,
    f_sath_jazb, f_khanevadeh_par, f_jaygozin_talc, f_photo_size, f_tablet_structure,
    f_hardpan, f_kansiler_tasmim, f_reology_curve, f_entegal_timeline, f_soft_focus,
    f_process_dry, f_process_wet, f_scaleup, f_test_matrix, f_stability,
    f_regulatory_map, f_color_authorization, f_claim_matrix, f_final_decision,
]

if __name__ == "__main__":
    for fn in ALL:
        fn()
    print(f"{len(ALL)} figure(s) written to {OUT}")


# ───────────────────────── شکل ۲۵: حلقهٔ رنگ و اصلاح فام
def f_halqeh_rang():
    import math
    b = ""
    cx, cy, R, r = 420, 250, 150, 106
    segs = [
        ("قرمز", -90, -30, "#b0453a"), ("نارنجی", -30, 30, "#c07a34"),
        ("زرد", 30, 90, "#c8a93c"), ("سبز", 90, 150, "#4f7d4a"),
        ("آبی", 150, 210, "#3d5a7a"), ("بنفش", 210, 270, "#6b4f7a"),
    ]
    for name, a1, a2, col in segs:
        pts = []
        n = 12
        for k in range(n + 1):
            a = math.radians(a1 + (a2 - a1) * k / n)
            pts.append(f"{cx + R*math.cos(a):.1f} {cy + R*math.sin(a):.1f}")
        for k in range(n, -1, -1):
            a = math.radians(a1 + (a2 - a1) * k / n)
            pts.append(f"{cx + r*math.cos(a):.1f} {cy + r*math.sin(a):.1f}")
        b += f'<polygon points="{" ".join(pts)}" fill="{col}"/>'
        am = math.radians((a1 + a2) / 2)
        b += cell(cx + 128 * math.cos(am) - 34, cy + 128 * math.sin(am) - 11, 68, 22, name, 9.6, "#ffffff", col)
    b += cell(cx - 92, cy - 26, 184, 24, "حلقهٔ رنگ", 10.6, INK, "#ffffff", weight="800")
    b += cell(cx - 92, cy + 2, 184, 22, "رنگ مقابل، خنثی‌کننده است", 9.2, MUT, "#ffffff")
    rows = [
        ("قرمزی ← سبز", "۱ تا ۳٪ موضعی"),
        ("آبی/بنفش ← هلویی", "۲ تا ۵٪ نازک"),
        ("زردی ← بنفش", "۱ تا ۲٪"),
        ("خاکستری ← گرم", "۱ تا ۳٪"),
    ]
    yy = 122
    for t, d in rows:
        b += box(596, yy, 274, 34, "#ffffff", LINE)
        b += cell(596 + 140, yy, 134, 34, t, 10.0, INK, "#ffffff", weight="800")
        b += cell(596, yy, 140, 34, d, 9.4, MUT, "#ffffff")
        yy += 38
    b += box(32, 396, W - 64, 40, "#ffffff", LINE)
    b += cell(32, 396, W - 64, 40, "بار زیاد اصلاح‌کننده، فام را خاکستری یا تصنعی می‌کند: کمترین بار مؤثر، در لایهٔ نازک.", 10.0, MUT, "#ffffff")
    b += box(32, 446, W - 64, 44, "#f7f1e4", LINE)
    b += cell(32, 446, W - 64, 44, "مجاز بودن هر رنگ در هر ناحیه، مستقل از حلقهٔ رنگ، از فهرست رسمی بازار بررسی می‌شود.", 10.0, GOLD, "#f7f1e4", weight="800")
    save("halqeh-rang-islah", "حلقهٔ رنگ و اصلاح فام در پوشش موضعی",
         "کمترین بار مؤثر، لایهٔ نازک، هم‌خوانی با تُن پایه", b, 520)


ALL.append(f_halqeh_rang)
if __name__ == "__main__":
    pass
