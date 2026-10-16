# -*- coding: utf-8 -*-
"""Insertion des illustrations (22 SVG + photos) dans les chapitres du livre #49
« برندسازی و فروش آنلاین ». Idempotent."""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/brandsazi-foroosh-online-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    ("01-eghtesad-brand-koochak.md", "## ۱-۳ سه مدل کسب‌وکار", SVG + "seh-model-kasbokar.svg",
     "سه مدل کسب‌وکار برند کوچک: فروش مستقیم، مارکت‌پلیس و عمده با حاشیهٔ سهم نمونه (آموزشی)."),
    ("01-eghtesad-brand-koochak.md", "## ۱-۶ اقتصاد واحد", SVG + "eghtesad-vahed.svg",
     "اقتصاد واحد: از قیمت فروش تا سود یا زیان سفارش اول؛ قاعدهٔ LTV ÷ CAC ≥ ۳."),
    ("02-moghiyatyabi-mokhatab.md", "## ۲-۴ نقشهٔ رقبا", SVG + "naghsheh-moghiyat.svg",
     "نقشهٔ موقعیت دومحوری (آموزشی): جای رقبا و برند نمونه؛ ربع خالی باید آزموده شود."),
    ("02-moghiyatyabi-mokhatab.md", "## ۲-۸ از موقعیت تا تصمیم‌های بعدی", SVG + "kart-persona-sara.svg",
     "کارت پرسونای «سارا» و تصمیم‌های برآمده از آن برای بسته، قهرمان، پیام، شواهد، کانال و محتوا."),
    ("03-hoviyat-brand.md", "## ۳-۱ هویت در برابر تصویر", SVG + "layehaye-hoviyat.svg",
     "شش لایهٔ هویت برند از هستهٔ ثابت تا نقاط تماس انعطاف‌پذیر."),
    ("03-hoviyat-brand.md", "## ۳-۲ نام: چهار آزمون", SVG + "chahar-azmoon-nam.svg",
     "چهار آزمون نام: تلفظ و املا، معنا، آزادی حقوقی، کشش برای سبد آینده."),
    ("04-memari-sabad-mahsool.md", "## ۴-۳ معماری روتین", SVG + "memari-sabad.svg",
     "معماری سبد با سه نقش قهرمان، روتین و مکمل و نقشهٔ راه ۱۸ ماهه (آموزشی)."),
    ("04-memari-sabad-mahsool.md", "## ۴-۴ SKU، MOQ و جریان نقد", SVG + "sku-naghd-mojoodi.svg",
     "رابطهٔ شمار SKU با نقد قفل‌شده در موجودی و قاعده‌های موجودی برند کوچک (نسبی، آموزشی)."),
    ("05-bastehbandi-resaneh.md", "## ۵-۲ لایه‌های بسته‌بندی", SVG + "layehaye-bastehbandi.svg",
     "پنج لایهٔ بسته‌بندی: اولیه، برچسب، ثانویه، ارسال و تجربهٔ باز کردن با تصمیم کلیدی هر لایه."),
    ("05-bastehbandi-resaneh.md", "## ۵-۶ ادعاهای زیست‌محیطی", SVG + "edaa-zistmohiti.svg",
     "ادعاهای زیست‌محیطی مبهم در برابر جایگزین قابل‌دفاع (نمونه‌های آموزشی بر پایهٔ ISO 14021 و Directive 2024/825)."),
    ("06-gheymatgozari.md", "## ۶-۱ سه مبنای قیمت", SVG + "mosallas-gheymat.svg",
     "سه مبنای قیمت: کف هزینه از کانال، محدودهٔ رقابتی و جایگاه، سقف ارزش؛ با مثال عددی آموزشی."),
    ("06-gheymatgozari.md", "## ۶-۶ تخفیف: قاعده‌ها", SVG + "hesab-takhfif.svg",
     "حساب تخفیف: کاهش حاشیهٔ سهم هر واحد و درصد فروش اضافی لازم برای حفظ همان سود (آموزشی)."),
    ("07-payam-edaa-sadeghaneh.md", "## ۷-۱ معماری پیام", SVG + "memari-payam.svg",
     "معماری پیام (منفعت، دلیل باور، شواهد، مرز) و واژه‌نامهٔ مجاز و ممنوع برای برند نمونه."),
    ("07-payam-edaa-sadeghaneh.md", "## ۷-۵ اینفلوئنسر و افشا", SVG + "ghavaed-influencer-nazar.svg",
     "قواعد همکاری با اینفلوئنسر، نظرهای مشتری و تصاویر قبل/بعد: افشا، واقعی‌بودن، مستندبودن."),
    ("08-kanalhaye-online.md", "## ۸-۲ الزامات قانونی", SVG + "panj-darvazeh-ghanooni.svg",
     "پنج دروازهٔ قانونی فروش آنلاین فراوردهٔ سلامت در ایران: پروانهٔ محصول، مجوز فروش، اطلاعات پیش از عقد، تبلیغ، داده (طرح کلی آموزشی)."),
    ("08-kanalhaye-online.md", "## ۸-۷ انتخاب کانال سال اول", SVG + "matris-kanal.svg",
     "ماتریس انتخاب کانال سال اول: هزینهٔ ورود، حاشیه، داده و رابطه، ریسک و مناسب‌بودن (آموزشی)."),
    ("09-safheh-mahsool.md", "## ۹-۱ کالبدشناسی صفحهٔ محصول", SVG + "kalbodshenasi-safheh-mahsool.svg",
     "کالبدشناسی صفحهٔ محصول در سیزده بلوک از بالا به پایین و شش اصل طراحی."),
    ("10-mohtava-jameeh.md", "## ۱۰-۲ ستون‌های محتوا", SVG + "sotoonhaye-mohtava.svg",
     "نسبت پیشنهادی ستون‌های محتوا و تقویم هفتگی یک نفر پاره‌وقت؛ سهم فروش مستقیم ۱۰ تا ۲۰ درصد."),
    ("11-logistic-khadamat.md", "## ۱۱-۱ لجستیک", SVG + "zanjireh-logistic.svg",
     "زنجیرهٔ لجستیک برند کوچک در پنج ایستگاه: انبار، آماده‌سازی، حمل، تحویل، پس از فروش تا کازمتوویژیلانس."),
    ("12-dadeh-sanjesh.md", "## ۱۲-۳ تحلیل گروهی", SVG + "ghif-cohort.svg",
     "قیف پنج‌مرحله‌ای با شاخص هر مرحله و جدول تحلیل گروهی نمونه (آموزشی)."),
    ("13-kargah-panj-brand.md", "## ۱۳-۰ جدول راهنمای", SVG + "panj-brand-kargah.svg",
     "پنج برند کارگاه: محصول، نقطهٔ شکست و تصمیم نجات‌دهندهٔ هر یک (نمونه‌های آموزشی)."),
    ("14-khatahaye-rayej-90-rooz.md", "## ۱۴-۲ برنامهٔ راه‌اندازی ۹۰ روزه", SVG + "barnameh-90-rooz.svg",
     "برنامهٔ ۹۰ روزه در سه فاز پایه، ساخت و عرضه با کارهای کلیدی هر فاز."),

    # --- photos
    ("03-hoviyat-brand.md", "## ۳-۴ زبان بصری", PH + "rahnamaye-hoviyat-miz-tarrahi.jpg",
     "میز طراحی هویت برند: نمونه‌های رنگ، چاپ آزمایشی لوگو، قلم‌ها و دو نمونهٔ بستهٔ خالی کنار راهنمای هویت."),
    ("05-bastehbandi-resaneh.md", "## ۵-۳ تجربهٔ باز کردن", PH + "jabeh-ersal-baz-shodeh.jpg",
     "جعبهٔ ارسال بازشده با پرکنندهٔ کاغذی، تیوب کرم در جای خود، کارت پچ تست و راهنمای روتین."),
    ("09-safheh-mahsool.md", "## ۹-۲ تصویر و ویدئو", PH + "akkasi-mahsool-studio-koochak.jpg",
     "استودیوی عکاسی کوچک خانگی: تیوب کرم روی سنگ روشن، نور پنجره، بازتابنده و نمونهٔ بافت روی شیشه."),
    ("11-logistic-khadamat.md", "## ۱۱-۲ انبار کوچک", PH + "anbar-koochak-fefo.jpg",
     "قفسهٔ انبار کوچک با کارتن‌های برچسب‌خوردهٔ شمارهٔ بچ و تاریخ، دماسنج دیجیتال و قفسهٔ جداگانهٔ قرنطینه."),
    ("12-dadeh-sanjesh.md", "## ۱۲-۷ داشبورد نمونه", PH + "dashboard-haftegi-miz-kar.jpg",
     "میز کار بنیان‌گذار با نمایشگر داشبورد ده شاخص، دفترچهٔ یادداشت و نمونهٔ محصول."),
    ("13-kargah-panj-brand.md", "## ۱۳-۳ برند ۲", PH + "routine-seh-ghalami-pust-hassas.jpg",
     "روتین سه‌قلمی برند نمونهٔ «آرامش»: پاک‌کننده، مرطوب‌کننده و ضدآفتاب با برچسب‌های ساده و بی‌عطر روی زمینهٔ روشن."),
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
    only_svg = "--svg" in sys.argv
    ko = 0
    for entry in PLAN:
        path, anchor, img, caption = entry[:4]
        if only_svg and img.startswith(PH):
            continue
        r = insert(path, anchor, img, caption)
        if r == "ANCRE-INTROUVABLE":
            ko += 1
        print(f"{r:18s} {path:40s} {os.path.basename(img)}")
    print("total:", len(PLAN), "| problemes:", ko)
    sys.exit(1 if ko else 0)


if __name__ == "__main__":
    main()
