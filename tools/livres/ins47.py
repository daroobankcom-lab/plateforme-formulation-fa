# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #47
« تولید کوچک‌مقیاس ». Idempotent."""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/tolid-koochak-meghyas-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    ("01-az-besher-ta-makhzan.md", "## ۱-۲ نسبت سطح به", SVG + "nesbat-sath-be-hajm.svg",
     "نسبت سطح به حجم در سه مقیاس (شماتیک): با ۲۰۰ برابر شدن حجم، سطح تبادل گرما فقط ۳۴ برابر می‌شود؛ گرم‌کردن، سردکردن و تبخیر دیگر مثل بشر نیستند."),
    ("02-seh-pelleh-meghyas.md", "## ۲-۳ معیار عبور ا", SVG + "seh-pelleh-meghyas.svg",
     "سه پلهٔ مقیاس و معیار عبور هر پله: بشر (فرمول تثبیت)، پایلوت (فرایند تثبیت و پایداری در بستهٔ نهایی)، تولید (سه بچ تأیید در مشخصات)."),
    ("03-faza-tasisat.md", "## ۳-۲ مناطق کارگاه و ج", SVG + "chidman-kargah-jaryan.svg",
     "چیدمان نمونهٔ یک کارگاه ۶۰ متر مربعی و جریان یک‌طرفهٔ مواد: ورود، توزین، ساخت، پرکردن، قرنطینه؛ شست‌وشو و رختکن جدا (شماتیک آموزشی)."),
    ("03-faza-tasisat.md", "## ۳-۴ آب: مهم‌ترین ما", SVG + "derakht-ab-tasfieh.svg",
     "درخت آب تصفیه‌شده: پیش‌تصفیه، اسمز معکوس، UV و مخزن دربسته، نقطهٔ مصرف با معیار هدایت و شمارش میکروبی."),
    ("04-tajhizat.md", "## ۴-۳ همزن‌ها: کدام الگ", SVG + "anva-hamzan-olgoo-jaryan.svg",
     "چهار نوع همزن و الگوی جریان آن‌ها: پروانه‌ای (محوری)، دیسک پراکنش (شعاعی)، لنگری با تراش (گردش کل حجم) و روتور–استاتور (برش بالا)؛ بازه‌های rpm نمونه‌اند."),
    ("05-mavad-avalieh.md", "## ۵-۴ پذیرش: از در ورو", SVG + "gardesh-paziresh-madeh.svg",
     "گردش پذیرش مادهٔ اولیه در پنج ایستگاه: ورود، قرنطینه، آزمون پذیرش، تصمیم آزاد/رد و انبارش با FEFO."),
    ("06-dastoor-sakht.md", "## ۶-۲ ساختار یک MBR کام", SVG + "sakhtar-master-batch-record.svg",
     "ساختار یک دستور ساخت اصلی (MBR) در شش بخش: سرصفحه، پیش‌نیازها، فرمول و توزین، مراحل ساخت با IPC و نقاط توقف، نمونه‌ها و تخلیه، تطبیق بازده و انحراف‌ها."),
    ("06-dastoor-sakht.md", "## ۶-۳ پارامترهای حیا", SVG + "nimrokh-dama-zaman-seh-meghyas.svg",
     "نیم‌رخ دما–زمان یک امولسیون O/W در سه مقیاس (مقادیر آموزشی): زمان بیشتر در دمای بالا و نرخ سردکردن متفاوت؛ خط ۶۰ درجه حد کاربرد هموژنایزر است."),
    ("06-dastoor-sakht.md", "## ۶-۶ وقتی IPC خارج از", SVG + "naghsheh-control-heyn-farayand.svg",
     "نقشهٔ کنترل‌های حین فرایند برای کرم O/W ۲۰ کیلوگرمی: نقطه، اندازه‌گیری، معیار و واکنش در صورت خروج از حد (نمونهٔ آموزشی)."),
    ("07-nezafat-zedofooni.md", "## ۷-۴ روش استاندار", SVG + "charkheh-nezafat-zedofooni.svg",
     "چرخهٔ نظافت و ضدعفونی تجهیز در شش گام، از تخلیه و پیش‌شست‌وشو تا برچسب «تمیز تا …»؛ اعتبارسنجی با سواب و هدایت آب‌کشی پایانی."),
    ("08-control-azadsazi.md", "## ۸-۶ درخت تصمیم آز", SVG + "derakht-tasmim-azadsazi.svg",
     "درخت تصمیم آزادسازی بچ: سابقهٔ بچ کامل، آزمون‌های فیزیکوشیمیایی، نتیجهٔ میکروبی ISO 17516، بسته و نمونهٔ بایگانی، امضای مسئول کیفیت."),
    ("10-mostanadsazi-iso22716.md", "## ۱۰-۲ هرم اسناد:", SVG + "haram-asnad-iso22716.svg",
     "هرم اسناد ISO 22716: سیاست کیفیت، روش‌های اجرایی (SOP)، دستور ساخت و مشخصات، و سوابق اجرا (BR، دفترها، انحراف و CAPA)."),
    ("11-eghtesad-tolid.md", "## ۱۱-۳ اندازهٔ بهینه", SVG + "monhani-hazineh-andazeh-batch.svg",
     "هزینهٔ واحد در برابر اندازهٔ بچ (مقادیر آموزشی): کاهش با تقسیم هزینه‌های ثابت، سپس افزایش با موجودی، انقضا و ریسک بچ مردود؛ ترکیب هزینهٔ واحد در مثال فصل."),
    ("12-eybyabi-meghyas.md", "## ۱۲-۱۰ جدول سریع: ن", SVG + "matris-eybyabi-neshaneh-ellat.svg",
     "ماتریس عیب‌یابی مقیاس: برای هر نشانه، سه بررسی نخست به ترتیب اولویت."),
    ("13-kargah-panj-parvandeh.md", "## ۱۳-۰ جدول راهنم", SVG + "panj-parvandeh-meghyas.svg",
     "پنج پروندهٔ افزایش مقیاس کارگاه: مقیاس، پارامتر حیاتی، مشکل پایلوت و اصلاح فرایندی (مقادیر آموزشی)."),
    ("15-natijegiri.md", "## ۱۵-۱ ده پرسش", SVG + "naghsheh-tasmim-dah-porsesh.svg",
     "نقشهٔ تصمیم در ده پرسش پیش از هر بچ؛ هر پاسخ منفی به فصل مربوط برمی‌گردد."),

    # --- 6 photos
    ("04-tajhizat.md", "## ۴-۲ مخزن ساخت", PH + "makhzan-dojedareh-hamzan-langari.jpg",
     "مخزن دوجدارهٔ استیل ۳۰ لیتری با همزن لنگری و تراش دیواره، شیر پایین مخروطی و نمایشگر دما در کارگاه کوچک."),
    ("05-mavad-avalieh.md", "## ۵-۷ توزین: روش کار ا", PH + "miz-tozin-tarazoo-zarfha.jpg",
     "میز توزین با ترازوی صنعتی، ظرف‌های استیل برچسب‌دار فازهای A و B و برگهٔ توزین کنار آن."),
    ("03-faza-tasisat.md", "## ۳-۸ نقشهٔ نمونهٔ ۶۰", PH + "istgah-ab-tasfieh.jpg",
     "ایستگاه آب تصفیه‌شدهٔ کارگاه: فیلترهای پیش‌تصفیه، دستگاه اسمز معکوس، لامپ UV و مخزن دربستهٔ استیل با هدایت‌سنج."),
    ("09-porkardan-bastehbandi.md", "## ۹-۴ روش‌های پر", PH + "porkon-nimeh-khodkar-botriha.jpg",
     "پرکن پیستونی نیمه‌خودکار رومیزی با قیف استیل، ردیف بطری‌های خالی و ترازوی کنترل وزن در کنار آن."),
    ("08-control-azadsazi.md", "## ۸-۴ نمونه‌برداری", PH + "ghafaseh-gharantineh-azad.jpg",
     "قفسهٔ قرنطینه و آزادسازی: جعبه‌های محصول با برچسب‌های زرد (قرنطینه)، سبز (آزاد) و قرمز (رد) و نمونه‌های بایگانی برچسب‌دار."),
    ("06-dastoor-sakht.md", "## ۶-۷ Batch Record حین کار:", PH + "batch-record-nemooneh-bayegani.jpg",
     "برگهٔ سابقهٔ بچ (Batch Record) پرشده با قلم، کنار دو تیوب نمونهٔ بایگانی برچسب‌دار و دماسنج دیجیتال روی میز کار."),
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
