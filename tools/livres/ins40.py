# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #40
« آلوئه‌ورا: کاربرد و هشدارها ». Idempotent : si l'image est deja referencee,
rien n'est fait.
Chaque entree = (fichier, titre d'ancrage, image, legende).
"""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/aloe-vera-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    # --- 16 figures SVG -------------------------------------------------------------
    ("01-aloe-dar-yek-nega.md", "## ۱-۲ یک برگ، دو فراورده",
     SVG + "barg-va-do-faravarde.svg",
     "یک برگ، دو فراورده: ژل مرکزی برای پوست و لاتکس زرد زیر پوست؛ اشتباه گرفتن این دو، خطای بنیادی است."),
    ("03-zhel-ya-latex.md", "## ۳-۱ آناتومی برگ و مسیر دو فراورده",
     SVG + "anatomie-barg.svg",
     "آناتومی برگ آلوئه‌ورا: پوست مومی، لایهٔ آوندی حاوی لاتکس و پارانشیم مرکزی (ژل)."),
    ("02-shimi-zhel.md", "## ۲-۲ پلی‌ساکاریدهای کلیدی",
     SVG + "polisakharidha.svg",
     "پلی‌ساکاریدهای کلیدی ژل، ساختار و نقش هر یک در قوام و حفظ آب."),
    ("06-esklhaye-tejari.md", "## ۶-۶ برگ کامل در برابر فیلهٔ شسته‌شده",
     SVG + "zhel-shooste-va-esare-kamel.svg",
     "تفکیک «ژل شسته‌شده» از «عصارهٔ کامل برگ»: روش آماده‌سازی و پیامد ایمنی هر یک."),
    ("06-esklhaye-tejari.md", "## ۶-۱ چهار شکل تجاری در یک نگاه",
     SVG + "chahar-eskl-tajari.svg",
     "چهار شکل تجاری آلوئه‌ورا: ژل تازه، کنسانتره، آب آلوئه‌ورا و پودر؛ مادهٔ خشک، عمر مفید و کاربرد."),
    ("04-shavahed-poost.md", "## ۴-۱ چگونه یک ادعا را بخوانیم؟",
     SVG + "naghsheh-shavahed.svg",
     "نقشهٔ شواهد کاربرد بر پوست: سوختگی سطحی، خشکی، خارش و آکنه، با مرز ادعای هر یک."),
    ("14-barchasb-edaa.md", "## ۱۴-۳ جدول سه‌ستونی ادعا",
     SVG + "edaaha-mamnoe.svg",
     "ادعاهای پرخطر آلوئه‌ورا و بازنویسی قابل دفاع: از «ترمیم سوختگی» تا «حس لطیف»."),
    ("07-formoolasion-1.md", "## ۷-۱ قالب یک ژل آبی (اسکلت فرمول)",
     SVG + "naghsheh-formool-zhel.svg",
     "نقشهٔ ساخت ژل آلوئه‌ورا: هفت گام از ضدعفونی و فاز آبی تا pH، نگه‌دارنده و برچسب."),
    ("07-formoolasion-1.md", "## ۷-۴ سازگاری یونی: دشمن خاموش ژل",
     SVG + "jadval-sazegari-yoni.svg",
     "سازگاری پلیمر، نمک و pH: چرا ژل شل می‌شود و کدام پلیمر مقاوم‌تر است."),
    ("08-formoolasion-2.md", "## ۸-۴ سه سازوکار ناپایداری ژل",
     SVG + "paedari-va-neshaneha.svg",
     "چهار سازوکار ناپایداری ژل: سینرزیس، افت قوام، تغییر رنگ و بو، رسوب و کدری."),
    ("09-zhel-khaneghi-iman.md", "## ۹-۲ پروتکل شش‌گامی ژل خانگی",
     SVG + "protokol-zhel-khaneghi.svg",
     "پروتکل شش‌گامی ژل خانگی: از انتخاب برگ بالغ تا ظرف استریل و یخچال."),
    ("12-imani-2-mikrobi.md", "## ۱۲-۲ پنج منبع آلودگی در زنجیره",
     SVG + "naghsheh-khatar-mikrobi.svg",
     "نقشهٔ خطر میکروبی ژل: پنج منبع آلودگی و مرزهای پذیرش میکروبی."),
    ("10-aloe-dar-samanehha.md", "## ۱۰-۱ چهار سامانه و جای آلوئه‌ورا",
     SVG + "aloe-dar-samanehha.svg",
     "آلوئه‌ورا در سامانه‌های مختلف: کجا جا می‌شود، کجا نه و با چه قیدهایی."),
    ("14-barchasb-edaa.md", "## ۱۴-۱ دوازده قلم برچسب محصول آلوئه‌ورا",
     SVG + "saghf-va-barchasb.svg",
     "برچسب و سقف‌ها: شش قلم حیاتی برچسب و پنج پرسش پیش از چاپ."),
    ("04-shavahed-poost.md", "## ۴-۱۰ چهار پرسش دربارهٔ ژل پس از آفتاب",
     SVG + "zhel-pas-az-aftab.svg",
     "ژل پس از آفتاب: اجزا، درصدها و چهار مرز آن (ضدآفتاب نیست؛ تاول‌دار: پزشک)."),
    ("15-natijegiri.md", "## ۱۵-۲ نقشهٔ تصمیم هفت‌گامی",
     SVG + "naghsheh-tasmim-aloe.svg",
     "نقشهٔ تصمیم هفت‌گامی آلوئه‌ورا: از تعیین کاربرد تا آزمون‌ها، برچسب و ادعا."),

    # --- 6 photos -------------------------------------------------------------------
    ("03-zhel-ya-latex.md", "## ۳-۱۰ آناتومی برش: چهار ابزار و چهار خطا",
     PH + "barg-taze-va-borresh.jpg",
     "برگ تازه و برش عرضی آن روی تخته: ژل شفاف مرکزی و پوست سبز مومی." + PH_NOTE),
    ("03-zhel-ya-latex.md", "## ۳-۳ ژل شسته‌شده: پروتکل شش‌گامی",
     PH + "zarf-zhel-shooste.jpg",
     "ظرف ژل شسته‌شده با قاشق و صافی تمیز؛ شست‌وشو با آب جوشیدهٔ خنک." + PH_NOTE),
    ("08-formoolasion-2.md", "## ۸-۵ برنامهٔ پایداری کارگاهی",
     PH + "phsanj-va-kaghaz-ph.jpg",
     "pH‌سنج و کاغذ pH روی نمونهٔ ژل؛ ثبت pH در ایستگاه‌های پایش پایداری." + PH_NOTE),
    ("08-formoolasion-2.md", "## ۸-۱۱ جدول پایش پایداری: چه چیزی، کجا، چه زمانی",
     PH + "namoonehaye-paedari-yakhchal.jpg",
     "نمونه‌های پایداری در یخچال و دمای اتاق، با برچسب تاریخ و شرایط نگهداری." + PH_NOTE),
    ("12-imani-2-mikrobi.md", "## ۱۲-۷ بسته‌بندی و ریسک آلودگی",
     PH + "ghafaseh-moghayeseh-rang-boo.jpg",
     "قفسهٔ نگهداری با فاصلهٔ مناسب میان ظرف‌ها برای مقایسهٔ رنگ و بو." + PH_NOTE),
    ("14-barchasb-edaa.md", "## ۱۴-۴ دو نمونهٔ برچسب کامل",
     PH + "botrihaye-zhel-barchasb.jpg",
     "بطری‌های ژل با برچسب تاریخ ساخت و شمارهٔ دسته؛ برچسب، بخشی از محصول است." + PH_NOTE),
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
        print(f"{r:18s} {path:44s} {os.path.basename(img)}")
    print("total:", len(PLAN), "| problemes:", ko)
    sys.exit(1 if ko else 0)


if __name__ == "__main__":
    main()
