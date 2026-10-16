# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #32
« پودر و کانسیلر: ساختار و ماندگاری ». Idempotent : si l'image est deja referencee, rien n'est
fait. Chaque entree = (fichier, titre d'ancrage, image, legende).
"""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/poodr-kansiler-mandegari-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    # --- 16 figures SVG -------------------------------------------------------------
    ("02-post-soorat-noahi-toon.md", "## ۲-۱ پنج ناحیهٔ صورت و رفتار متفاوت آن‌ها",
     SVG + "noahi-post-sorat-pushesh.svg",
     "پنج ناحیهٔ صورت و رفتار متفاوت آن‌ها در برابر پوشش و پودر."),
    ("03-khanevadeh-poodr.md", "## ۳-۱ چهار خانوادهٔ پودر",
     SVG + "se-khanevadeh-poodr.svg",
     "چهار خانوادهٔ پودر: آزاد، فشرده، مینرال و پخته، با مزیت و محدودیت هر یک."),
    ("04-se-khanevadeh-kansiler.md", "## ۴-۱ نمای کلی سه خانواده",
     SVG + "se-khanevadeh-kansiler.svg",
     "سه خانوادهٔ کانسیلر: مایع، کرمی و جامد، با فاز پیوسته و ناحیهٔ مناسب هر یک."),
    ("05-zarreh-andazeh-sath.md", "## ۵-۱ چهار کمیت کلیدی",
     SVG + "zarreh-andazeh-sath.svg",
     "اندازه، توزیع، سطح ویژه و شکل ذره؛ و مقایسهٔ نسبی سطح ویژهٔ پرکننده‌ها و جاذب‌ها."),
    ("05-zarreh-andazeh-sath.md", "## ۵-۴ آب‌گریزکردن سطحی ذره",
     SVG + "ab-goriz-kardan-zarreh.svg",
     "آب‌گریزکردن سطحی ذره: رفتار پودر بدون پوشش و با پوشش سطحی در رطوبت."),
    ("05-zarreh-andazeh-sath.md", "## ۵-۵ فیزیک کیک‌شدن و «خط افتادن»",
     SVG + "charkheh-kik-shodan.svg",
     "چرخهٔ کیک‌شدن و نشستن پودر: از چربی سطح تا تصمیم فرمولی."),
    ("06-pigment-zirtoon.md", "## ۶-۲ حلقهٔ رنگ و اصلاح زیرتُن",
     SVG + "halqeh-rang-zirtoon.svg",
     "حلقهٔ رنگ و اصلاح زیرتُن: فام مکمل، کاربرد و بار معمول هر اصلاح‌کننده."),
    ("07-jazb-charbi-mandegari.md", "## ۷-۱ چهار منبع چربی روی پوست",
     SVG + "charbi-mandegari.svg",
     "چهار منبع چربی روی پوست و پیامد هر یک برای ماندگاری آرایش."),
    ("07-jazb-charbi-mandegari.md", "## ۷-۳ تعادل جذب چربی و حس خشکی",
     SVG + "jazb-charbi-khoshki.svg",
     "جذب چربی در برابر خشکی ظاهری: تعادلی که بر پایهٔ نوع پوست و اقلیم تنظیم می‌شود."),
    ("08-pushesh-soft-focus.md", "## ۸-۱ سه سازوکار اثر بصری",
     SVG + "pushesh-soft-focus.svg",
     "سه سازوکار اثر بصری: پوشش، پخش نور و بازتاب — و هزینهٔ هر یک."),
    ("09-zir-cheshm-noahi-khis.md", "## ۹-۱ چرا زیر چشم متفاوت است؟",
     SVG + "noahi-hassas-zir-cheshm.svg",
     "ناحیهٔ زیر چشم: سه ویژگی ساختاری و پنج خطای رایج در طراحی و مصرف."),
    ("11-imani-estenshagh-moghararat.md", "## ۱۱-۲ استنشاق پودر: الزام ویژهٔ این محصول",
     SVG + "charchoob-mogharati-poodr.svg",
     "چارچوب مقرراتی پودر و نانومواد: از فهرست مجاز رنگ تا پروندهٔ محصول."),
    ("11-imani-estenshagh-moghararat.md", "## ۱۱-۵ پایداری و انبار",
     SVG + "zamanbandi-arzyabi-poodr.svg",
     "زمان‌بندی ارزیابی محصول: از پچ تست ۲۴ ساعته تا پایداری ۱۲ هفته."),
    ("12-kargah-panj-formool.md", "## ۱۲-۷ جدول مقایسهٔ پنج فرمول",
     SVG + "moghayeseh-panj-formool-poodr.svg",
     "مقایسهٔ پنج فرمول پودر و کانسیلر: پوشش، کنترل درخشش، ناحیهٔ متحرک و نگه‌دارنده."),
    ("14-rahnam-masrafkonandeh.md", "## ۱۴-۱ انتخاب پودر بر پایهٔ نیاز",
     SVG + "naghsheh-tasmim-kansiler.svg",
     "نقشهٔ تصمیم انتخاب پودر و کانسیلر: از نیاز تا ادعای قابل دفاع."),
    ("15-natijegiri.md", "## ۱۵-۴ چک‌لیست خلاصهٔ فرمولاتور",
     SVG + "halqeh-tanzim-mandegari.svg",
     "حلقهٔ تنظیم ماندگاری: اندازه‌گیری، اصلاح فرمول و اندازه‌گیری دوباره."),
    # --- 6 photos (IA) --------------------------------------------------------------
    ("03-khanevadeh-poodr.md", "## ۳-۵ پودر فشرده: چسب‌ها و ریسک‌ها",
     PH + "pres-poodr-feshorde.jpg",
     "پرس پودر در قالب و بررسی سطح پس از پرس، پیش از آزمون پایداری." + PH_NOTE),
    ("03-khanevadeh-poodr.md", "## ۳-۱۰ پیام آموزشی",
     PH + "asijab-alak-poodr-kargah.jpg",
     "آسیاب و الک پودر در کارگاه، پیش از مخلوط‌کردن با چسب و پیگمنت." + PH_NOTE),
    ("06-pigment-zirtoon.md", "## ۶-۱۰ پیام آموزشی",
     PH + "moghayeseh-svach-kansiler.jpg",
     "مقایسهٔ سواچ کانسیلر و اصلاح‌کنندهٔ رنگ روی ساعد، در شرایط نوری یکسان." + PH_NOTE),
    ("07-jazb-charbi-mandegari.md", "## ۷-۹ پیام آموزشی",
     PH + "azmoon-jazb-charbi-kaghaz.jpg",
     "آزمون جذب چربی با مقدار وزن‌شدهٔ پودر و چکاندن روغن شاهد." + PH_NOTE),
    ("08-pushesh-soft-focus.md", "## ۸-۸ پیام آموزشی",
     PH + "arzyabi-hesi-nur-standart.jpg",
     "ارزیابی حسی و کور در نور استاندارد، برای سنجش پوشش و ظاهر نوری." + PH_NOTE),
    ("13-edaa-barchasb-moghararat.md", "## ۱۳-۱۰ پیام آموزشی",
     PH + "basteh-poodr-kansiler-bedoone-barchasb.jpg",
     "بستهٔ بدون برچسب پودر و کانسیلر، آمادهٔ آزمون سواچ و ارزیابی حسی." + PH_NOTE),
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
        print(f"{r:18s} {path:34s} {os.path.basename(img)}")
    print("total:", len(PLAN), "| problemes:", ko)
    sys.exit(1 if ko else 0)


if __name__ == "__main__":
    main()
