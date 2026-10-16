# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #41
« کرم گیاهی خانگی: خطرهای میکروبی ». Idempotent.
Chaque entree = (fichier, titre d'ancrage, image, legende).
"""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/krem-giahi-khaneghi-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    # --- 16 figures SVG -------------------------------------------------------------
    ("01-krem-khaneghi-dar-yek-nega.md", "## ۱-۵ تفاوت «کرم خانگی» و «محصول»: چهار سند",
     SVG + "do-chehreh-krem-khaneghi.svg",
     "دو چهرهٔ کرم گیاهی خانگی: آنچه در شبکه‌ها دیده می‌شود و آنچه آزمایشگاه می‌بیند؛ چهار سند تفکیک «کرم خانگی» از «محصول»."),
    ("02-samaneh-abi.md", "## ۲-۳ چهار نیاز میکروب در کرم",
     SVG + "chahar-niaz-mikrob.svg",
     "چهار نیاز میکروب — آب آزاد، مواد مغذی، pH و دما — در هر کرم آب‌دار با هم فراهم است."),
    ("02-samaneh-abi.md", "## ۲-۲ فعالیت آبی (aw): عددی که خطر را می‌سنجد",
     SVG + "faaliat-abi.svg",
     "فعالیت آبی (aw) از آب خالص تا روغن بی‌آب؛ کرم خانگی در ناحیهٔ پرخطر قرار می‌گیرد (مقادیر آموزشی)."),
    ("03-khatarat-vaghei.md", "## ۳-۳ چهار پاتوژن ممنوع (مرزهای پذیرش)",
     SVG + "se-grooh-mikrobi.svg",
     "سه گروه میکروبی (باکتری، مخمر، کپک) با سرعت و نشانهٔ متفاوت، و چهار پاتوژنی که باید در ۱ گرم غایب باشند."),
    ("04-mavad-giahi.md", "## ۴-۱ پنج شکل مادهٔ گیاهی",
     SVG + "panj-shekl-made-giahi.svg",
     "پنج شکل مادهٔ گیاهی و خطر میکروبی هر یک: هرچه به «آب» نزدیک‌تر، پرخطرتر."),
    ("05-ab-dar-formool.md", "## ۵-۱ آب، بزرگ‌ترین جزء کرم",
     SVG + "kodam-ab.svg",
     "کدام آب برای کرم؟ از آب لوله و جوشیده (نامناسب) تا آب دیونیزهٔ فیلترشده (بهترین در دسترس)."),
    ("06-manabe-aludegi.md", "## ۶-۸ چرخهٔ آلودگی ثانویه",
     SVG + "charkheh-aludegi-sanavi.svg",
     "چرخهٔ آلودگی ثانویه در پنج مرحله؛ نگه‌دارنده مرحلهٔ رشد را قطع می‌کند و بستهٔ کم‌تماس، ورود را کم می‌کند."),
    ("07-formool-paye.md", "## ۷-۱ شش گروه جزء",
     SVG + "anatomi-krem-ow.svg",
     "آناتومی کرم روغن‌درآب: شش گروه جزء با محدوده‌های آموزشی و تفاوت O/W و W/O."),
    ("07-formool-paye.md", "## ۷-۴ ترتیب ساخت: هشت مرحله",
     SVG + "hasht-marhaleh-sakht.svg",
     "هشت مرحلهٔ ساخت کرم: از توزین دقیق و هم‌دمایی ۷۰ تا ۷۵ درجه تا افزودن سرد و پرکردن در دمای اتاق."),
    ("08-negahdarande.md", "## ۸-۲ آنچه نگه‌دارنده نیست",
     SVG + "anche-negahdarande-nist.svg",
     "آنچه نگه‌دارنده نیست (ویتامین E، اسانس، عصارهٔ گریپ‌فروت، روغن، عسل، الکل کم، یخچال) و چهار شرط نگه‌دارندهٔ واقعی."),
    ("08-negahdarande.md", "## ۸-۳ خانواده‌های نگه‌دارنده (نمای کلی)",
     SVG + "khanevadehaye-negahdarande.svg",
     "خانواده‌های نگه‌دارندهٔ رایج: طیف، pH کاری و ملاحظهٔ هر یک؛ همیشه طبق سند تأمین‌کننده."),
    ("09-ph-paedari-basteh.md", "## ۹-۵ ایستگاه‌های پایداری (الهام از ISO/TR 18811)",
     SVG + "istgahhaye-paedari.svg",
     "ایستگاه‌های پایداری: ۴۰ درجه، دمای اتاق، یخچال و چرخهٔ حرارتی؛ سینرزیس = آب آزاد = خطر میکروبی."),
    ("10-protokol-bahdasht.md", "## ۱۰-۱ چرا بهداشت، نگه‌دارنده را جایگزین نمی‌کند",
     SVG + "protokol-panj-marhaleh.svg",
     "پروتکل بهداشتی پنج‌مرحله‌ای ساخت در خانه: پیش از ساخت، آماده‌سازی ابزار، ساخت، پرکردن، پس از ساخت."),
    ("11-imani-poost.md", "## ۱۱-۲ پچ تست: رویهٔ ثابت این مجموعه",
     SVG + "patch-test-va-vakoneshha.svg",
     "پچ تست ۲۴ ساعتهٔ بازوی داخلی و سه نوع واکنش پوستی (تحریک، حساسیت تماسی، حساسیت نوری)."),
    ("12-azmayeshhaye-khaneghi.md", "## ۱۲-۱ سه رده از آزمون",
     SVG + "se-radeh-azmoon.svg",
     "سه ردهٔ آزمون: خانگی (چراغ اخطار)، آزمایشگاه پایه و آزمایشگاه تخصصی (گواهی سلامت)."),
    ("15-natijegiri.md", "## ۱۵-۱ نقشهٔ تصمیم در ده پرسش",
     SVG + "naghsheh-tasmim-besazam.svg",
     "نقشهٔ تصمیم «بسازم یا نسازم؟» در هفت پرسش کلیدی."),

    # --- 6 photos -------------------------------------------------------------------
    ("04-mavad-giahi.md", "## ۴-۳ عصارهٔ آبی: سریع‌ترین راه خراب‌شدن",
     PH + "jooshandeh-va-esare-tejari.jpg",
     "جوشاندهٔ گیاهی تازه در کنار بطری عصارهٔ تجاری برچسب‌دار: دو شکل مادهٔ گیاهی با دو سطح خطر.", ),
    ("07-formool-paye.md", "## ۷-۶ وزن، نه حجم",
     PH + "tarazoo-va-do-faz.jpg",
     "ترازوی دقیق و دو ظرف فاز آبی و فاز روغنی پیش از ترکیب؛ توزین، نه اندازه‌گیری حجمی."),
    ("07-formool-paye.md", "## ۷-۵ دمای مشترک: چرا ۷۰ تا ۷۵ درجه؟",
     PH + "hamzan-va-damasanj.jpg",
     "هم‌زن و دماسنج در بن‌ماری؛ هم‌دمایی دو فاز در ۷۰ تا ۷۵ درجه."),
    ("09-ph-paedari-basteh.md", "## ۹-۲ اندازه‌گیری pH در خانه",
     PH + "phsanj-rooye-krem.jpg",
     "pH‌سنج قلمی روی نمونهٔ کرم پس از کالیبراسیون با بافر ۴ و ۷؛ ثبت روش و دما کنار عدد."),
    ("09-ph-paedari-basteh.md", "## ۹-۷ بسته‌بندی: چهار معیار",
     PH + "do-zarf-basteh-bandi.jpg",
     "دو بستهٔ کم‌تماس (پمپ ایرلس و لولهٔ فشاری) در کنار یک قوطی دهان‌گشاد؛ بسته، دروازهٔ آلودگی ثانویه است."),
    ("12-azmayeshhaye-khaneghi.md", "## ۱۲-۷ برگهٔ پایش هفتگی",
     PH + "ghafaseh-namoonehaye-paedari.jpg",
     "قفسهٔ نمونه‌های پایداری با برچسب تاریخ و ایستگاه (۴۰ درجه، اتاق، یخچال)؛ پایش هفتگی رنگ، بو و pH."),
]


def insert(path, anchor, img, caption):
    full = os.path.join(ROOT, path)
    with open(full, encoding="utf-8") as f:
        lines = f.read().split("\n")
    if any(img in ln for ln in lines):
        return "deja"
    if img.startswith(PH) and PH_NOTE.strip() not in caption:
        caption = caption + PH_NOTE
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
    for entry in PLAN:
        path, anchor, img, caption = entry[:4]
        r = insert(path, anchor, img, caption)
        if r == "ANCRE-INTROUVABLE":
            ko += 1
        print(f"{r:18s} {path:40s} {os.path.basename(img)}")
    print("total:", len(PLAN), "| problemes:", ko)
    sys.exit(1 if ko else 0)


if __name__ == "__main__":
    main()
