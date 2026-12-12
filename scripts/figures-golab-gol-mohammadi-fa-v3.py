#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SVGهای مکمل کتاب گلاب — صفحه‌های شماتیک پیوست‌ها."""
import sys, os
import importlib.util
spec = importlib.util.spec_from_file_location(
    "fig2", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "figures-golab-gol-mohammadi-fa-v2.py"))
fig2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig2)
SVG = fig2.SVG
flow_rows = fig2.flow_rows
wrap = fig2.wrap


def zanjireh_tolid_golab():
    s = SVG("زنجیرهٔ ارزش گل محمدی: از گلستان تا فرمول",
            "هر حلقه، سند و آزمون خودش را می‌خواهد", "zanjireh-tolid-golab.svg")
    steps = [
        ("گلستان", "برداشت + شناسنامه", "#eef4ef", "#9dc4ab"),
        ("تقطیر", "یک‌آتشه/دوآتشه + بچ رکورد", "#f4f0e8", "#d8c39a"),
        ("کنترل", "COA + آزمون‌ها", "#eef1f5", "#a9bcd0"),
        ("فرمولاسیون", "فصل ۱۸ + محاسبهٔ IFRA", "#f7efec", "#dfbdb4"),
        ("بسته‌بندی", "سازگاری + برچسب", "#eef4ef", "#9dc4ab"),
        ("بازار", "ردیابی + شکایت", "#f4f0e8", "#d8c39a"),
    ]
    n = len(steps)
    bw, gap = 128, 12
    x0 = (900 - (n * bw + (n - 1) * gap)) / 2
    for i, (t, d, fill, stroke) in enumerate(steps):
        x = 900 - x0 - (i + 1) * bw - i * gap
        s.rect(x, 120, bw, 110, fill=fill, stroke=stroke, rx=12)
        s.text(x + bw / 2, 152, t, size=12, bold=True)
        yy = 180
        for ln in wrap(d, 14):
            s.text(x + bw / 2, yy, ln, size=8.8, fill="#5b6b64")
            yy += 13
        if i < n - 1:
            s.arrow(x - gap - 2, 175, x - bw + 2 - gap + bw - bw + 2, 175)
    s.rect(120, 280, 660, 120, fill="#ffffff", stroke="#e2dcd2")
    s.text(450, 316, "شکست هر حلقه، کل زنجیره را می‌شکند؛ «کیفیت» در هیچ یک از حلقه‌ها", size=11)
    s.text(450, 346, "به‌تنهایی ساخته نمی‌شود. سند هر حلقه، ورودی حلقهٔ بعد است.", size=11)
    s.text(450, 378, "مبنای فصل‌های ۲، ۱۱ و ۱۶", size=10, fill="#a1563f")
    s.save()


def namoodar_gc():
    s = SVG("شکل‌وارهٔ کروماتوگرام GC اسانس گل محمدی",
            "جای تقریبی پیک‌های اصلی؛ روابط کیفی‌اند", "namoodar-gc.svg")
    # axes
    s.line(120, 380, 800, 380, stroke="#8a978f", sw=2)
    s.line(120, 380, 120, 110, stroke="#8a978f", sw=2)
    s.text(460, 420, "زمان بازداری (RI) →", size=11, fill="#5b6b64")
    s.text(105, 240, "سیگنال", size=11, fill="#5b6b64")
    peaks = [
        (190, "لینالول", 120), (240, "اکسید رز", 80), (330, "سیترونلول", 220),
        (385, "نرول", 130), (430, "ژرانیول", 190), (520, "فنیل‌اتانول", 160),
        (620, "متیل اوژنول", 90), (720, "نونادکان", 110),
    ]
    import math
    pts = []
    for x, name, h in peaks:
        pts.append((x, 380 - h))
    # draw simple line through peaks
    prev = (120, 380)
    for x, y in pts:
        s.line(prev[0], prev[1], x, y, stroke="#6a4f8a", sw=2)
        s.line(x, y, x + 40, 380, stroke="#6a4f8a", sw=2)
        prev = (x + 40, 380)
    for (x, name, h), (px, py) in zip(peaks, pts):
        s.text(px + 18, py - 12, name, size=9)
    s.rect(560, 110, 280, 90, fill="#f4f0e8", stroke="#d8c39a")
    s.text(700, 138, "سه‌قلوی اصلی: سیترونلول، نرول، ژرانیول", size=9.6)
    s.text(700, 160, "شاخص‌های سنگین: نونادکان/هنئیکوزان (بازهٔ ISO)", size=9.2)
    s.text(700, 182, "متیل اوژنول: محدودشدهٔ IFRA (فصل ۱۷)", size=9.2)
    s.text(450, 460, "این شکل، آموزشی است؛ کروماتوگرام واقعی، پیک‌های بیشتر و نویز دارد", size=10, fill="#a1563f")
    s.save()


def se_no_golab():
    s = SVG("سه «گلاب» متفاوت در یک قاب",
            "یک‌آتشه، دوآتشه-تفاله، دوآتشه-تقطیر مجدد", "se-no-golab.svg")
    header = ["ویژگی", "یک‌آتشه", "دوآتشه (تفاله)", "دوآتشه (تقطیر مجدد)"]
    rows = [
        ["مادهٔ ورودی", "گل تازه", "تفالهٔ تقطیر", "گلاب یک‌آتشه"],
        ["پروفایل", "متعادل", "اکسیده‌تر", "فنیل‌اتانولی‌تر"],
        ["ریسک", "کنترل‌شده", "بالاتر", "متوسط"],
        ["قیمت", "بالا", "پایین", "متوسط"],
        ["کاربرد فرمول", "محصولات اصلی", "عمومی/شوینده", "با تعریف صریح"],
    ]
    flow_rows(s, 55, 92, 790, header, rows, col_fracs=[0.20, 0.24, 0.28, 0.28], row_h=50)
    s.text(450, 460, "بدون تعریف صریح، هر سه می‌توانند «گلاب» نامیده شوند — و این مشکل است (فصل ۶)", size=10.4, fill="#a1563f")
    s.save()


def masir_namoneh():
    s = SVG("زنجیرهٔ حفاظت نمونه (chain of custody)",
            "از برداشت تا آرشیو؛ هر انتقال، امضا می‌خواهد", "masir-namoneh.svg")
    header = ["گام", "سند", "امضا/تاریخ"]
    rows = [
        ["نمونه‌برداری مزرعه", "برگهٔ نمونه (پیوست ۱)", "نمونه‌بردار"],
        ["تحویل کارگاه", "رسید انبار", "انباردار"],
        ["تقسیم آزمایشگاهی", "برگهٔ تقسیم نمونه", "آزمایشگاه"],
        ["آزمون", "برگهٔ نتیجه", "اپراتور"],
        ["آرشیو مرجع", "برگهٔ نگهداری (ریتنشن)", "مسئول QC"],
    ]
    flow_rows(s, 70, 92, 760, header, rows, col_fracs=[0.30, 0.42, 0.28], row_h=52)
    s.text(450, 462, "نمونه‌ای که زنجیره‌اش ناقص است، در اختلافات قابل استناد نیست", size=10.6, fill="#a1563f")
    s.save()


def pyramide_kontroul():
    s = SVG("هرم چندلایهٔ کنترل: عمق آزمون بر اساس ریسک",
            "همه چیز برای همه، نه لازم است و نه اقتصادی", "pyramide-kontroul.svg")
    rows_data = [
        (120, 660, "لایهٔ ۴ — روش‌های قطعی (کایرال/ایزوتوپ) در شکایت و ریسک بالا", "#f7efec", "#dfbdb4"),
        (190, 540, "لایهٔ ۳ — آزمون کامل فصلی (GC-MS + فیزیکی + میکروب)", "#f4f0e8", "#d8c39a"),
        (260, 420, "لایهٔ ۲ — غربالگری هر بچ (GC ساده/FT-IR + pH + ظاهر)", "#eef4ef", "#9dc4ab"),
        (330, 300, "لایههٔ ۱ — سند (COA، شناسنامه، قیمت، منطق)", "#eef1f5", "#a9bcd0"),
    ]
    for y, w, t, fill, stroke in rows_data:
        x = (900 - w) / 2
        s.rect(x, y, w, 52, fill=fill, stroke=stroke, rx=10)
        s.text(450, y + 32, t, size=11)
    s.text(450, 440, "ریسک بالاتر ← آزمون عمیق‌تر؛ منطق فصل ۱۲ و ۱۰", size=10.6, fill="#a1563f")
    s.save()


def charkh_bastebandi():
    s = SVG("چرخهٔ پایداری: چهار عامل، چهار نشانه",
            "تشخیص عامل از روی نشانه، نیمی از راه‌حل است", "charkh-bastebandi.svg")
    items = [
        (700, "دما", "تغییر تدریجی بو/رنگ", "کاهش دما، انبار <۲۵°C"),
        (520, "اکسیژن", "پراکسید، تیزی بو", "نیتروژن، ظرف کوچک"),
        (340, "نور", "تیرگی، فتواکسیداسیون", "شیشهٔ کهربایی، جعبه"),
        (160, "میکروب", "کدورت، تورم، بوی تخمیر", "نگهدارنده، بهداشت"),
    ]
    for cx, t, sign, fix in items:
        s.rect(cx - 95, 110, 190, 160, fill="#ffffff", stroke="#9dc4ab", rx=14)
        s.rect(cx - 95, 110, 190, 40, fill="#eef4ef", stroke="#9dc4ab", rx=14)
        s.text(cx, 137, t, size=13, bold=True)
        s.text(cx, 182, "نشانه:", size=9.4, fill="#5b6b64")
        for j, ln in enumerate(wrap(sign, 16)):
            s.text(cx, 202 + j * 13, ln, size=9.2)
        s.text(cx, 248, "درمان: " + fix, size=8.8, fill="#a1563f")
    s.rect(150, 310, 600, 110, fill="#f4f0e8", stroke="#d8c39a")
    s.text(450, 346, "در عمل، عوامل با هم می‌آیند: گرما + نور + اکسیژن = سقوط سریع کیفیت", size=11)
    s.text(450, 376, "برنامهٔ پایداری (پیوست ۱۶) دقیقاً همین چهار عامل را می‌پاید", size=11)
    s.save()


if __name__ == "__main__":
    zanjireh_tolid_golab()
    namoodar_gc()
    se_no_golab()
    masir_namoneh()
    pyramide_kontroul()
    charkh_bastebandi()
    print("done")
