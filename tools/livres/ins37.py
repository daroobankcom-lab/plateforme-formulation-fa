# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #37
« گلاب و عصارهٔ گل محمدی ». Idempotent : si l'image est deja referencee, rien n'est fait.
Chaque entree = (fichier, titre d'ancrage, image, legende).
"""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/golab-gol-mohammadi-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    # --- 16 figures SVG -------------------------------------------------------------
    ("01-gol-mohammadi-giyah-sanaat.md", "## ۱-۴ سه ویژگی صنعت گلاب که بر فرمول اثر می‌گذارد",
     SVG + "zanjireh-arz-gol-mohammadi.svg",
     "زنجیرهٔ ارزش گل محمدی: پنج حلقه از گلستان تا بسته و بازار، و نکتهٔ بحرانی هر حلقه."),
    ("01-gol-mohammadi-giyah-sanaat.md", "## ۱-۱ شناسنامهٔ گیاه",
     SVG + "avamel-eqlimi-keyfiat-gol.svg",
     "شش عامل مؤثر بر کیفیت گل محمدی؛ جدول کیفی، بدون عدد عمومی."),
    ("02-shimi-gol-va-golab.md", "## ۲-۱ اسانس گل محمدی: چه ترکیب‌هایی دارد؟",
     SVG + "khanevadeh-tarkibat-esans.svg",
     "شش خانوادهٔ ترکیب‌های اسانس گل محمدی و نقش هر خانواده در بو، پایداری و ایمنی."),
    ("02-shimi-gol-va-golab.md", "## ۲-۲ گلاب: سه بخش شیمیایی",
     SVG + "se-bakhsh-golab.svg",
     "گلاب به‌عنوان مجموعه‌ای از سه بخش: فرار، قطبی غیرفرار و روغنی جزئی."),
    ("03-taqtir-az-gol-ta-golab.md", "## ۳-۱ برداشت و انتقال: دو ساعت طلایی",
     SVG + "zanjireh-taqtir-gol-ta-golab.svg",
     "زنجیرهٔ تقطیر از گل تا گلاب: پنج گام، از برداشت سپیده‌دمی تا انبارش و تخصیص."),
    ("03-taqtir-az-gol-ta-golab.md", "## ۳-۵ جداسازی اسانس و «دوآتشه» به زبان فنی",
     SVG + "fractionbandi-taqtir.svg",
     "فصل‌بندی تقطیر در سه بخش و تفکیک مسیر فنی «دوآتشه» از افزودن اسانس به گلاب."),
    ("04-kontrol-keyfiat-golab.md", "## ۴-۱ هفت سنجهٔ کنترل کیفیت",
     SVG + "haft-sanje-kontrol-keyfiat-golab.svg",
     "هفت سنجهٔ کنترل کیفیت گلاب با روش، بسامد آزمون و تفسیر تغییر."),
    ("05-standardsazi-shenasnameh.md", "## ۵-۳ برگهٔ مشخصات گلاب (نمونهٔ کارگاهی)",
     SVG + "shenasnameh-golab.svg",
     "شناسنامهٔ گلاب در هفت گام: از ثبت منبع و روش تقطیر تا نگهداری نمونهٔ مرجع."),
    ("06-imani-hassasiat-esans-gol.md", "## ۶-۱ چهار مسیر واکنش به فرآورده‌های گلی",
     SVG + "se-masir-imani-esans-gol.svg",
     "سه مسیر واکنش پوستی به اسانس گل (تحریکی، حساسیتی، فوتوتوکسیک) و ابزار پیشگیری هر یک."),
    ("07-moghararat-namgozari.md", "## ۷-۳ شش معیار توجیه ادعا در عمل",
     SVG + "masir-edaa-ta-barchasb.svg",
     "مسیر ادعا تا برچسب: پنج گام از توصیف واقعی کارکرد تا پایش رویداد نامطلوب."),
    ("08-mikrobiyologi-golab.md", "## ۸-۲ راه‌های ورود آلودگی",
     SVG + "manabe-va-noqat-kontrol-mikrobi.svg",
     "منابع و نقاط کنترل میکروبی گلاب: از آب فعال بالا تا شرایط نگهداری."),
    ("09-paedari-boo-rang-ph.md", "## ۹-۴ پروتکل پایداری گلاب و فرمول‌های گلی",
     SVG + "barnameh-paedari-golab.svg",
     "برنامهٔ پایداری: زمان، دما و سنجهٔ ضروری در هر ایستگاه آزمون."),
    ("10-karbord-golab-dar-formool.md", "## ۱۰-۲ درصد کاربرد: راهنمای تصمیم",
     SVG + "naqsh-golab-dar-formool.svg",
     "چهار نقش گلاب در فرمول، بازهٔ متداول درصد و سنجهٔ کنترل هر نقش."),
    ("11-esans-gol-mohammadi.md", "## ۱۱-۱ چرا گران است؟",
     SVG + "az-gol-ta-shishe-esans.svg",
     "از گل تا شیشهٔ اسانس: شش گام فرآیند و نکتهٔ بحرانی هر گام."),
    ("12-kargah-panj-formool-goli.md", "## ۱۲-۷ جدول مقایسهٔ پنج فرمول گلی",
     SVG + "panj-formool-goli.svg",
     "پنج فرمول گلی و گونهٔ مشتق: سامانه، pH و تصمیم نگه‌دارنده در یک نگاه."),
    ("13-barchasb-edaa.md", "## ۱۳-۳ جدول سه‌ستونی ادعا",
     SVG + "halqeh-edaa-barchasb.svg",
     "حلقهٔ ادعا و برچسب: شواهد، ادعا، متن بسته و پایش — چهار گام بستهٔ بازخورد."),

    # --- 6 photos -------------------------------------------------------------------
    ("01-gol-mohammadi-giyah-sanaat.md", "## ۱-۳ نگاه تاریخی کوتاه",
     PH + "gol-mohammadi-taze-sabad.jpg",
     "گلبرگ‌های تازهٔ گل محمدی در سبد حصیری، پیش از انتقال به کارگاه تقطیر." + PH_NOTE),
    ("03-taqtir-az-gol-ta-golab.md", "## ۳-۳ تقطیر: از دیگ سنتی تا دستگاه صناعی",
     PH + "dig-taqtir-mesi-kargah.jpg",
     "دیگ تقطیر و سردکن در کارگاه، آمادهٔ بارگیری گل تازه." + PH_NOTE),
    ("04-kontrol-keyfiat-golab.md", "## ۴-۲ بو: ارزیابی حرفه‌ای مسیر",
     PH + "kart-haye-blatter-boo.jpg",
     "کارت‌های بلاتر با کد نمونه، برای ارزیابی بو در پانل کارگاهی." + PH_NOTE),
    ("04-kontrol-keyfiat-golab.md", "## ۴-۳ pH: اندازه‌گیری و تفسیر",
     PH + "golab-shishe-tire-phmetr.jpg",
     "نمونهٔ گلاب در شیشهٔ تیره، در کنار pH متر کالیبره و برگهٔ ثبت آزمون." + PH_NOTE),
    ("11-esans-gol-mohammadi.md", "## ۱۱-۶ نگهداری اسانس: شش قاعده",
     PH + "viyal-esans-gol-jabeh.jpg",
     "ویال‌های کم‌حجم اسانس گل در جعبهٔ چوبی، دور از نور و گرما." + PH_NOTE),
    ("12-kargah-panj-formool-goli.md", "## ۱۲-۰ جدول راهنما",
     PH + "formoolhaye-goli-miz-marmar.jpg",
     "تونر، سرم و بالم بی‌آب گلی روی میز کار، آمادهٔ ارزیابی حسی و pH." + PH_NOTE),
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
