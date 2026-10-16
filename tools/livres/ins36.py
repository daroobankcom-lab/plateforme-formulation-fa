# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #36
« گیاهان دارویی در محصولات آرایشی ». Idempotent : si l'image est deja referencee, rien n'est fait.
Chaque entree = (fichier, titre d'ancrage, image, legende).
"""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/giyahan-darouei-mahsoolat-arayeshi-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    # --- 16 figures SVG -------------------------------------------------------------
    ("01-chera-giyah-dar-arayesh.md", "## ۱-۱ چهار نقش گیاه در فرمول",
     SVG + "chahar-naqsh-giyah.svg",
     "چهار نقش گیاه در فرمول آرایشی: مادهٔ مؤثره، عامل حسی/کارکردی، بافت‌دهنده و روایت برند."),
    ("02-shimi-mavad-moasser.md", "## ۲-۱ نقشهٔ هفت‌گانهٔ مواد مؤثره",
     SVG + "haft-khanevadeh-mavad.svg",
     "هفت خانوادهٔ مواد مؤثرهٔ گیاهی و ویژگی فرمولی هر یک."),
    ("03-essarehgiri-halal.md", "## ۳-۴ سینتیک: چرا عصاره‌گیری در زمان کوتاه کامل نمی‌شود؟",
     SVG + "zanjireh-essarehgiri.svg",
     "زنجیرهٔ انتقال جرم در عصاره‌گیری: از خیس‌شدن ذرهٔ گیاه تا رسیدن به تعادل."),
    ("03-essarehgiri-halal.md", "## ۳-۲ حلال: قطبی یا غیرقطبی",
     SVG + "qotbiyat-halal.svg",
     "قطبیت حلال‌ها و آنچه هر حلال از گیاه جدا می‌کند."),
    ("03-essarehgiri-halal.md", "## ۳-۵ انواع عصاره و نسبت DER",
     SVG + "anoa-essareh-der.svg",
     "انواع عصاره (تنتور، مایع، نرم، خشک) و نسبت گیاه به عصاره."),
    ("04-standardsazi-shenasnameh.md", "## ۴-۳ روش‌های آزمون: از ساده به پیشرفته",
     SVG + "naghsheh-standardsazi.svg",
     "نقشهٔ استانداردسازی عصاره: از تعریف نشانگر تا نگهداری نمونهٔ مرجع."),
    ("05-shavahed-azmayeshgah-ensan.md", "## ۵-۱ هرم شش‌پله‌ای شواهد",
     SVG + "haram-shavahed.svg",
     "هرم شش‌پله‌ای شواهد: از آزمون آزمایشگاهی تا کارآزمایی بالینی."),
    ("06-imani-hassasiat-fototoksik.md", "## ۶-۱ پنج مسیر واکنش پوستی به مواد گیاهی",
     SVG + "se-masir-vakonesh-giyahi.svg",
     "سه مسیر اصلی واکنش پوستی به مواد گیاهی و ابزار پیشگیری هر یک."),
    ("06-imani-hassasiat-fototoksik.md", "## ۶-۵ آلکالوئیدهای پیرولیزیدینی: منطقهٔ سرخ",
     SVG + "giyahan-mahdoud-mamnou.svg",
     "گیاهان محدود و ممنوع (نمونه) با دلیل محدودیت و اقدام جایگزین."),
    ("08-mikrobiyologi-giyahi.md", "## ۸-۲ آب فعال",
     SVG + "charkheh-aloodegi-mikrobi.svg",
     "چرخهٔ آلودگی میکروبی در سامانهٔ آبی گیاهی و نقطهٔ تصمیم آزمون."),
    ("09-paedari-nasazgari.md", "## ۹-۴ جدول ناسازگاری‌های شناخته‌شده",
     SVG + "naghsheh-nasazgari.svg",
     "نقشهٔ ناسازگاری‌های شناخته‌شدهٔ اجزای گیاهی و راه‌حل هر یک."),
    ("10-entekhab-giyah-bar-paye-hadaf.md", "## ۱۰-۲ نقشهٔ پنج‌گامی انتخاب گیاه",
     SVG + "naghsheh-entekhab-giyah.svg",
     "نقشهٔ پنج‌گامی انتخاب گیاه: از کارکرد هدف تا سازگاری و تأمین."),
    ("11-esans-araghiat.md", "## ۱۱-۴ جدول رقیق‌سازی: درصد و قطره",
     SVG + "sath-imani-esans.svg",
     "کمینهٔ سه سقف برای غلظت اسانس: مقررات، استاندارد صنفی و مرز پذیرش در آزمون."),
    ("12-kargah-panj-formool-giyahi.md", "## ۱۲-۷ جدول مقایسهٔ پنج فرمول گیاهی",
     SVG + "moghayeseh-shesh-formool-giyahi.svg",
     "مقایسهٔ پنج فرمول گیاهی و گونهٔ مشتق: سامانه، pH، نگه‌دارنده و نشانگر کلیدی."),
    ("12-kargah-panj-formool-giyahi.md", "## ۱۲-۹ فهرست کنترل ده‌گانهٔ پیش از پرشدن",
     SVG + "zamanbandi-arzyabi-giyahi.svg",
     "زمان‌بندی ارزیابی محصول گیاهی: از پچ تست تا آزمون مصرف محدود."),
    ("15-natijegiri.md", "## ۱۵-۳ نقشهٔ تصمیم هفت‌گامی «گیاه در فرمول»",
     SVG + "naghsheh-tasmim-giyahi.svg",
     "نقشهٔ تصمیم «گیاه در فرمول»: از هدف فرمولی تا ملاحظهٔ کلیدی هر انتخاب."),
    # --- 6 photos (IA) --------------------------------------------------------------
    ("01-chera-giyah-dar-arayesh.md", "## ۱-۶ سه پرسش پیش از افزودن هر گیاه به فرمول",
     PH + "giyah-khoshk-tarazoo-kargah.jpg",
     "میز کارگاه با گیاهان خشک، ترازوی دقیق و ظرف‌های نمونهٔ عصاره." + PH_NOTE),
    ("03-essarehgiri-halal.md", "## ۳-۳ روش‌های عصاره‌گیری",
     PH + "zarf-maserasion-halal.jpg",
     "ظرف ماسراسیون شیشه‌ای و دستگاه عصاره‌گیری روی میز کارگاه." + PH_NOTE),
    ("04-standardsazi-shenasnameh.md", "## ۴-۴ اثر انگشت TLC: ارزان‌ترین بیمهٔ کیفیت",
     PH + "safeh-tlc-nur-uv.jpg",
     "صفحه‌های کروماتوگرافی لایه‌نازک زیر نور فرابنفش برای مقایسهٔ الگوی عصاره‌ها." + PH_NOTE),
    ("09-paedari-nasazgari.md", "## ۹-۵ پروتکل پایداری برای فرمول گیاهی",
     PH + "nemuneh-paedari-40-darajeh.jpg",
     "نمونه‌های پایداری در آون ۴۰ درجه، پیش از ارزیابی رنگ، بو و pH." + PH_NOTE),
    ("13-barchasb-edaa-namgozari.md", "## ۱۳-۵ دو نمونهٔ برچسب کامل",
     PH + "basteh-bedoon-barchasb-serm-giyahi.jpg",
     "بستهٔ بدون برچسب سرم گیاهی، آمادهٔ بازبینی برچسب و ثبت پروندهٔ محصول." + PH_NOTE),
    ("14-manabeyabi-esalat.md", "## ۱۴-۳ آزمون اصالت: پنج سطح",
     PH + "botrihaye-essareh-shenasnameh.jpg",
     "بطری‌های عصارهٔ گیاهی با برگهٔ شناسنامهٔ گیاهی روی میز آزمایشگاه." + PH_NOTE),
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
