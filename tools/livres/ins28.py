# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #28."""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/asib-shimiai-mo-bazsazi-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"

PLAN = [
    ("02-anatomi-asib-kotikol-korteks.md", "## ۲-۱", "after-heading", SVG + "sakhtar-se-laye-asib.svg",
     "نقشهٔ چهارلایهٔ مو و ناحیهٔ آسیب هر لایه."),
    ("02-anatomi-asib-kotikol-korteks.md", "## ۲-۳", "after-heading", SVG + "naghsheh-oksayesh-disolfid.svg",
     "زنجیرهٔ اکسایش پیوند دی‌سولفید و پیامدهای ساختاری آن."),
    ("02-anatomi-asib-kotikol-korteks.md", "## ۲-۴", "after-heading", SVG + "solsolesmorat-khoruj-lipid.svg",
     "سلسله‌مراتب خروج لیپیدهای داخلی در چهار درجه."),
    ("03-chahar-masir-asib.md", "## ۳-۱", "after-heading", SVG + "chahar-masir-asib.svg",
     "چهار مسیر آسیب روی یک ساقه و نشانهٔ اختصاصی هر مسیر."),
    ("03-chahar-masir-asib.md", "## ۳-۵", "after-heading", SVG + "nemodar-takhal-khol-vasib.svg",
     "منحنی تخلخل در برابر شدت آسیب تجمعی و نقطهٔ تصمیم فرمولی."),
    ("04-rangbari-mekanizm.md", "## ۴-۱", "after-heading", SVG + "baz-shodan-polk-ph.svg",
     "باز شدن و جمع شدن پولک کوتیکول بر پایهٔ pH."),
    ("04-rangbari-mekanizm.md", "## خلاصه", "before-summary", PH + "azmayesh-mo-pish-pas-rangbari.jpg",
     "نمونه‌های موی شاهد پیش و پس از رنگ‌بری در کارگاه: تغییر درخشش و افزایش تخلخل. "
     "تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("05-rang-daim-oksidan-ph.md", "## ۵-۴", "after-heading", SVG + "sakhtar-oksidan-ph.svg",
     "سه وظیفهٔ اکسیدان و زنجیرهٔ رخداد در رنگ دائم."),
    ("06-ehyakonandehaye-gholiyayi.md", "## ۶-۱", "after-heading", SVG + "moghaese-se-khanevadeh-ehya.svg",
     "مقایسهٔ سه خانوادهٔ احیاکننده: pH، مکانیزم و ریسک."),
    ("07-safkonandeh-keratin-formaldehyde.md", "## خلاصه", "before-summary", PH + "azmayesh-tehviyeh-salon.jpg",
     "تهویهٔ مکانیکی، دستکش نیتریل و محافظ تنفسی در کار با صاف‌کننده‌های حرارتی. "
     "تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("08-hararat-shishei-hababi.md", "## ۸-۱", "after-heading", SVG + "manhani-dama-shishei.svg",
     "سه محدودهٔ رفتاری مو در برابر گرما و مرز آسیب برگشت‌ناپذیر."),
    ("08-hararat-shishei-hababi.md", "## ۸-۳", "after-heading", SVG + "mui-hababi-vs-salem.svg",
     "ساختار موی حبابی در برابر موی سالم: آسیب نقطه‌ای کورتکس."),
    ("09-sanjesh-asib-hasht-azmoon.md", "## ۹-۱", "after-heading", SVG + "hasht-azmoon-sanjesh.svg",
     "هشت آزمون سنجش آسیب: چهار کارگاهی و چهار تخصصی."),
    ("09-sanjesh-asib-hasht-azmoon.md", "## خلاصه", "before-summary", PH + "dastgah-kesh-mo.jpg",
     "آزمون استحکام کششی روی رشتهٔ مو: ثبت نیروی شکست و ازدیاد طول. "
     "تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("10-bazsazi-sathi-peyvand.md", "## ۱۰-۱", "after-heading", SVG + "se-sath-bazsazi.svg",
     "سه سطح بازسازی: پوشش سطحی، پیوند سطحی و بازسازی درون‌ساختاری."),
    ("10-bazsazi-sathi-peyvand.md", "## ۱۰-۷", "after-heading", SVG + "memari-formool-pas-asib.svg",
     "معماری فرمول پس از آسیب: ترتیب فازها از پایه تا تنظیم pH."),
    ("11-kargah-panj-formool-pas-asib.md", "## ۱۱-۰", "after-heading", SVG + "jadval-tasmim-darman-rangbari.svg",
     "جدول تصمیم درمان پس از رنگ‌بری بر پایهٔ سطح روشن‌سازی."),
    ("11-kargah-panj-formool-pas-asib.md", "## ۱۱-۲", "after-heading", PH + "azmayesh-ph-mask-asidi.jpg",
     "اندازه‌گیری pH ماسک اسیدی با pHمتر کالیبره، پیش و پس از ۲۴ ساعت. "
     "تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("11-kargah-panj-formool-pas-asib.md", "## خلاصه", "before-summary", PH + "sakht-daste-mask-bazsaz.jpg",
     "ساخت دستهٔ آزمایشی ماسک بازسازی سطحی: توزین دقیق فازها پیش از اختلاط. "
     "تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("12-imani-mavad-shimiai-erja.md", "## ۱۲-۲", "after-heading", SVG + "ph-marz-tahrik.svg",
     "پنجرهٔ pH: کارآمدی فرمولی در برابر تحریک پوست سر."),
    ("14-natije-giri.md", "## ۱۴-۶", "after-heading", SVG + "naghsheh-tasmim-chahar-hafte-asib.svg",
     "نقشهٔ تصمیم چهار هفته‌ای بازگشت محافظت‌شده به روتین."),
    ("14-natije-giri.md", "## خلاصه", "before-summary", PH + "mahsool-nahayi-bazsaz.jpg",
     "بسته‌بندی بدون برچسب مجموعهٔ محصولات پس از آسیب. تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
]


def insert(path, anchor, mode, img, caption):
    full = os.path.join(ROOT, path)
    with open(full, encoding="utf-8") as f:
        lines = f.read().split("\n")
    if any(img in ln for ln in lines):
        return "deja"
    block = ["", f"![{caption}]({img})", ""]
    if mode == "after-heading":
        for i, ln in enumerate(lines):
            if ln.startswith(anchor):
                lines = lines[:i + 1] + block + lines[i + 1:]
                break
        else:
            return "ANCRE-INTROUVABLE"
    else:
        for i, ln in enumerate(lines):
            if ln.strip() == anchor:
                lines = lines[:i] + block + lines[i:]
                break
        else:
            return "ANCRE-INTROUVABLE"
    with open(full, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return "insere"


if __name__ == "__main__":
    for p, a, m, img, cap in PLAN:
        r = insert(p, a, m, img, cap)
        print(f"{r:20s} {os.path.basename(img):44s} -> {p}")
        if r == "ANCRE-INTROUVABLE":
            sys.exit(1)
