# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #35
« آرایش در هوای گرم و مرطوب ». Idempotent : si l'image est deja referencee, rien n'est fait.
Chaque entree = (fichier, titre d'ancrage, image, legende).
"""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/arayesh-havaye-garm-rotubat-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    # --- 16 figures SVG -------------------------------------------------------------
    ("01-se-feshar-eqlim.md", "## ۱-۱ فشار اول: رطوبت نسبی",
     SVG + "se-feshar-eqlim.svg",
     "سه فشار اقلیم (رطوبت، تعریق، آفتاب) و دو عامل جانبی، با پدیدهٔ حاصل از هر یک."),
    ("02-post-dar-garma-rotubat.md", "## ۲-۱ چهار تغییر پوست در گرما و رطوبت",
     SVG + "post-dar-garma-rotubat.svg",
     "چهار تغییر پوستی در گرما و رطوبت: سبوم، منافذ، دمای سطح و رطوبت سطحی."),
    ("03-shimi-taarogh.md", "## ۳-۱ ترکیب عرق: اجزای مؤثر بر آرایش",
     SVG + "shimi-taarogh-mandegari.svg",
     "زنجیرهٔ اثر عرق بر فیلم: از ورود یون‌ها تا افت ماندگاری و لزوم آزمون عرق."),
    ("04-paedari-rang-tiregi.md", "## ۴-۱ سه مسیر تیره‌شدگی",
     SVG + "se-masir-tiregi.svg",
     "سه مسیر تیره‌شدگی رنگ پایه: اکسیداسیون، جذب سبوم و تغییر pH، با راه‌حل هر مسیر."),
    ("05-moghavemat-ab-aragh-rotubat.md", "## ۵-۱ سه آزمون اقلیمی و سازوکار هر یک",
     SVG + "se-azmoon-eqlimi.svg",
     "سه آزمون اقلیمی (آب، عرق، رطوبت) و آزمون ترکیبی، با سنجهٔ کلیدی هر یک."),
    ("06-paye-arayesh-eqlim.md", "## ۶-۱ پنج خانوادهٔ پایه و رفتار اقلیمی",
     SVG + "entekhab-paye-eqlim.svg",
     "انتخاب پایه بر پایهٔ نوع پوست در اقلیم گرم: چرب، مختلط و خشک."),
    ("07-mahsoolat-poodri-rotubat.md", "## ۷-۱ سه مرحلهٔ کیک‌شدگی",
     SVG + "charkheh-kik-shodan-rotubat.svg",
     "چرخهٔ کیک‌شدگی پودر در رطوبت: جذب سطحی، پل‌سازی، ورق‌شدگی و راه‌حل فرمولی."),
    ("08-cheshm-lab-garma.md", "## ۸-۱ چشم: پنج منبع رطوبت و آسیب",
     SVG + "cheshm-lab-dar-garma.svg",
     "چشم و لب در گرما: آبریزش، تعریق پلک و گرمای لب، با راه‌حل هر یک."),
    ("09-zedaftab-arayeshi.md", "## ۹-۱ دو ردهٔ محصول دوکاره",
     SVG + "zedaftab-arayeshi-layeh.svg",
     "دو ردهٔ محصول دوکاره (ضدآفتاب رنگی و پایه با SPF) و قاعدهٔ مقدار مصرف."),
    ("10-rotin-panj-gam.md", "## ۱۰-۱ پنج گام روتین اقلیمی",
     SVG + "rotin-panj-gam-eqlim.svg",
     "روتین پنج‌گامی کم‌لایه: آماده‌سازی، محافظت، پایهٔ نازک، تثبیت، نقطه‌گذاری."),
    ("11-tajdid-arayesh.md", "## ۱۱-۱ چرخهٔ چهارگامی تجدید",
     SVG + "charkheh-tajdid-arayesh.svg",
     "چرخهٔ چهارگامی تجدید آرایش: تمیزکردن، جذب، تجدید موضعی و تثبیت."),
    ("12-kargah-panj-formool.md", "## ۱۲-۷ جدول مقایسهٔ پنج فرمول",
     SVG + "moghayeseh-panj-formool-eqlim.svg",
     "مقایسهٔ پنج فرمول اقلیمی و گونهٔ مشتق: نگه‌دارنده، pH و مقاومت رطوبت."),
    ("12-kargah-panj-formool.md", "## ۱۲-۹ فهرست کنترل هشت‌گانهٔ پیش از پرشدن",
     SVG + "zamanbandi-arzyabi-eqlim.svg",
     "زمان‌بندی ارزیابی اقلیمی: از پچ تست ۲۴ ساعته تا ارزیابی مصرف‌کنندهٔ محدود."),
    ("13-edaa-barchasb.md", "## ۱۳-۱ ده ادعای پرتکرار و بازنویسی آن‌ها",
     SVG + "charchoob-adaa-eqlimi.svg",
     "چارچوب ادعا و مراجع مقرراتی محصول اقلیمی، از مقررهٔ اروپا تا استانداردهای ISO."),
    ("14-rahnam-masrafkonandeh.md", "## ۱۴-۴ شش قاعدهٔ بهداشت در گرما (الزام ویژهٔ اقلیم)",
     SVG + "shesh-ghaedeh-behdasht.svg",
     "شش قاعدهٔ بهداشت در گرما: ابزار شخصی، شست‌وشو، عمر چشمی و ذخیره‌سازی."),
    ("15-natijegiri.md", "## ۱۵-۳ نقشهٔ تصمیم اقلیمی: هفت گام",
     SVG + "naghsheh-tasmim-eqlimi.svg",
     "نقشهٔ تصمیم اقلیمی: از پدیدهٔ هدف تا انتخاب محصول و پروتکل تجدید."),
    # --- 6 photos (IA) --------------------------------------------------------------
    ("02-post-dar-garma-rotubat.md", "## ۲-۵ اندازه‌گیری در کارگاه: چهار سنجهٔ ساده",
     PH + "tarazo-kargah-nemuneh-eqlimi.jpg",
     "ترازوی کارگاه و نمونه‌های اقلیمی آمادهٔ ثبت مقدار در آزمون مقایسه‌ای." + PH_NOTE),
    ("07-mahsoolat-poodri-rotubat.md", "## ۷-۵ پروتکل آزمون رطوبت پودر (کارگاهی، شش گام)",
     PH + "azmoon-rotubat-poodr-feshorde.jpg",
     "آزمون رطوبت روی پودر فشرده در محفظهٔ رطوبت بالا، پیش از ارزیابی کیک‌شدگی." + PH_NOTE),
    ("08-cheshm-lab-garma.md", "## ۸-۶ پروتکل آزمون آبریزش (کارگاهی)",
     PH + "azmoon-abrizesh-svach-cheshm.jpg",
     "آزمون آبریزش روی سواچ ناحیهٔ چشم، با ارزیابی ریزش و لکه‌داری زیر چشم." + PH_NOTE),
    ("11-tajdid-arayesh.md", "## ۱۱-۳ چهار قاعدهٔ تجدید",
     PH + "tajdid-arayesh-nur-rooz.jpg",
     "تجدید آرایش روی پوست در نور روز: تمیزکردن ملایم، سپس تجدید موضعی." + PH_NOTE),
    ("11-tajdid-arayesh.md", "## ۱۱-۵ جعبهٔ اقلیمی: چه چیزی همراه داشته باشیم؟",
     PH + "kit-safar-arayesh-moghawem.jpg",
     "کیت همراه آرایش مقاوم به گرما: دستمال ملایم، کاغذ جاذب، پودر سبک و ضدآفتاب." + PH_NOTE),
    ("13-edaa-barchasb.md", "## ۱۳-۲ ده قلم برچسب محصول اقلیمی",
     PH + "basteh-bedoon-barchasb-paye-sabok.jpg",
     "بستهٔ بدون برچسب پایهٔ سبک اقلیمی، آمادهٔ بازبینی برچسب و آزمون پیش از انتشار." + PH_NOTE),
]


def insert(path, anchor, img, caption):
    full = os.path.join(ROOT, path)
    with open(full, encoding="utf-8") as f:
        lines = f.read().split("\n")
    if any(img in ln for ln in lines):
        return "deja"
    block = ["", f"![{caption}]({img})", ""]
    for i, ln in enumerate(lines):
        if ln.startswith(anchor):
            lines = lines[:i + 1] + block + lines[i + 1:]
            with open(full, "w", encoding="utf-8") as f:
                f.write("\n".join(lines))
            return "ok"
    return "ANCRE-INTROUVABLE"


def main():
    ko = 0
    for path, anchor, img, caption in PLAN:
        r = insert(path, anchor, img, caption)
        if r == "ANCRE-INTROUVABLE":
            ko += 1
        print(f"{r:18s} {path:38s} {os.path.basename(img)}")
    print("total:", len(PLAN), "| problemes:", ko)
    sys.exit(1 if ko else 0)


if __name__ == "__main__":
    main()
