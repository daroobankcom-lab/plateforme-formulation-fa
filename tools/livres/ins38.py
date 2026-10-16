# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #38
« روغن زیتون، آرگان و جوجوبا ». Idempotent : si l'image est deja referencee, rien n'est fait.
Chaque entree = (fichier, titre d'ancrage, image, legende).
"""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/roghan-zeytoon-argan-joojoba-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    # --- 16 figures SVG -------------------------------------------------------------
    ("01-chera-roghan-dar-formool.md", "## ۱-۱ شش نقش روغن در فرمول",
     SVG + "shish-naqsh-roghan.svg",
     "شش نقش روغن در فرمول: از نرم‌کننده و بازدارندهٔ تبخیر تا حلال، عامل حسی، مادهٔ اولیهٔ سامانه و روایت برند."),
    ("02-shimi-roghan-va-esid-charb.md", "## ۲-۱ آناتومی یک تری‌گلیسرید",
     SVG + "anatomie-triglyceride.svg",
     "آناتومی تری‌گلیسرید: گلیسرول به‌عنوان ستون مرکزی و سه اسید چرب با درجهٔ اشباع متفاوت."),
    ("02-shimi-roghan-va-esid-charb.md", "## ۲-۲ پنج اسید چرب کلیدی و معنای هر یک",
     SVG + "panj-esid-charb-keyfi.svg",
     "پنج اسید چرب کلیدی، نماد شیمیایی، اثر هر یک در فرمول و منبع نمونه."),
    ("02-shimi-roghan-va-esid-charb.md", "## ۲-۴ جوجوبا: چرا استر است، نه تری‌گلیسرید",
     SVG + "joojoba-ya-triglyceride.svg",
     "تفاوت ساختاری تری‌گلیسرید (زیتون و آرگان) با موم مایع (جوجوبا) و پیامد هر یک در فرمول."),
    ("03-zeytoon.md", "## ۳-۱ چهار درجهٔ تجاری روغن زیتون",
     SVG + "chahar-darajeh-zeytoon.svg",
     "چهار درجهٔ تجاری روغن زیتون و مشخصهٔ فرمولی هر درجه."),
    ("03-zeytoon.md", "## ۳-۳ اجزای جزئی: ارزش پنهان درجهٔ بکر",
     SVG + "ajzaye-jozii-zeytoon.svg",
     "اجزای جزئی روغن زیتون در درجهٔ بکر و تصفیه‌شده، و اثر هر جزء در فرمول."),
    ("04-argan.md", "## ۴-۱ گیاه و منبع",
     SVG + "zanjireh-arz-argan.svg",
     "زنجیرهٔ ارزش روغن آرگان: از برداشت میوه و شکستن مغز تا فشار سرد، صاف‌کردن و بستهٔ با سند اصالت."),
    ("04-argan.md", "## ۴-۵ پنج سنجهٔ کنترل اصالت",
     SVG + "panj-sanje-esalat-argan.svg",
     "پنج سنجهٔ کنترل اصالت روغن، روش هر سنجه و آنچه نشان می‌دهد (سه تحلیل + دو سند)."),
    ("05-joojoba.md", "## ۵-۸ جدول مقایسه با سبوم (کیفی)",
     SVG + "joojoba-va-sebum.svg",
     "مقایسهٔ کیفی جوجوبا با سبوم انسان: کلاس شیمیایی، حالت، حس و نقش فرمولی."),
    ("06-moghayeseh-amali.md", "## ۶-۲ پروفایل اسید چرب: نگاه یک‌نگاهی",
     SVG + "porofil-se-roghan.svg",
     "پروفایل سه روغن در یک نگاه: سهم نسبی اسیدهای چرب و جدول حس، پایداری و کاربرد شاخص."),
    ("07-oksidasion-torshidi.md", "## ۷-۱ سه مرحلهٔ اکسیداسیون",
     SVG + "se-marhaleh-oksidasion.svg",
     "سه مرحلهٔ اکسیداسیون روغن: آغاز، انتشار (بی‌بو اما فعال) و تجزیه (بوی کهنگی)."),
    ("07-oksidasion-torshidi.md", "## ۷-۸ معیار پذیرش: چگونه تصمیم بگیریم؟",
     SVG + "sanje-torshidi-tasmim.svg",
     "سنجه‌های ترشیدگی (PV، آنیسیدین، عدد اسید، توتوکس و ارزیابی بو) و نقش هر یک در تصمیم."),
    ("08-essarehgiri-ba-roghan.md", "## ۸-۵ پروتکل شش‌گامی ماسراسیون ایمن",
     SVG + "protokol-maserasion.svg",
     "پروتکل شش‌گامی ماسراسیون ایمن: از انتخاب گیاه خشک با شناسنامه تا آزمون و انبارش."),
    ("09-naqsh-roghan-dar-emulsion-va-saboon.md", "## ۹-۵ کدام روغن برای کدام سامانه؟",
     SVG + "roghan-dar-har-samaneh.svg",
     "جدول تصمیم روغن بر پایهٔ سامانه: امولسیون روغن-در-آب، آب-در-روغن، بی‌آب، صابون و شسته‌شو."),
    ("10-paedari-baste-omr-mofid.md", "## ۱۰-۳ آزمون پایداری: ایستگاه‌ها",
     SVG + "barnameh-paedari-roghan.svg",
     "برنامهٔ پایداری محصول روغنی: زمان، دما و سنجه‌های ضروری در هر ایستگاه آزمون."),
    ("15-natijegiri.md", "## ۱۵-۳ نقشهٔ تصمیم هفت‌گامی",
     SVG + "naghsheh-tasmim-roghan.svg",
     "نقشهٔ تصمیم هفت‌گامی روغن در فرمول: از هدف محصول تا ادعای روی بسته."),

    # --- 6 photos -------------------------------------------------------------------
    ("04-argan.md", "## ۴-۲ پروفایل اسید چرب آرگان",
     PH + "maghz-argan-kernel.jpg",
     "مغز دانهٔ آرگان (کرنل) در پوستهٔ شکسته‌شده، پیش از فشار سرد." + PH_NOTE),
    ("06-moghayeseh-amali.md", "## ۶-۱ جدول مقایسهٔ شش‌سنجه‌ای",
     PH + "botrihaye-se-roghan.jpg",
     "سه بطری روغن زیتون، آرگان و جوجوبا روی میز کار، برای مقایسهٔ رنگ، بو و روانی." + PH_NOTE),
    ("08-essarehgiri-ba-roghan.md", "## ۸-۲ سه روش ماسراسیون",
     PH + "zarf-maserasion-tire.jpg",
     "ظرف شیشه‌ای تیره با گیاه خشک و روغن پایه در ماسراسیون سرد." + PH_NOTE),
    ("10-paedari-baste-omr-mofid.md", "## ۱۰-۱ چهار سازوکار تغییر در محصول روغنی",
     PH + "nemuneh-paedari-40.jpg",
     "نمونه‌های پایداری در ۴۰ درجه، پیش از ارزیابی بو، رنگ و اندیس پراکسید." + PH_NOTE),
    ("11-imani-hassasiat-pach.md", "## ۱۱-۳ پروتکل پچ تست ۲۴ ساعته (گام‌به‌گام)",
     PH + "kart-pach-test.jpg",
     "برگهٔ ثبت پچ تست و نمونهٔ محصول، آمادهٔ آزمون روی بازوی داخلی." + PH_NOTE),
    ("12-kargah-panj-formool-roghani.md", "## ۱۲-۳ فرمول ۳: بالم بی‌آب بدن",
     PH + "balm-bi-ab-miz.jpg",
     "بالم بی‌آب بدن در قالب، همراه با روغن‌های پایه روی میز کار." + PH_NOTE),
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
        print(f"{r:18s} {path:46s} {os.path.basename(img)}")
    print("total:", len(PLAN), "| problemes:", ko)
    sys.exit(1 if ko else 0)


if __name__ == "__main__":
    main()
