# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #34
« عطر و ادکلن: ترکیبات، حساسیت و ساخت ». Idempotent : si l'image est deja referencee, rien
n'est fait. Chaque entree = (fichier, titre d'ancrage, image, legende).
"""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/atr-odkolon-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    # --- 16 figures SVG -------------------------------------------------------------
    ("01-chahar-ghalzat.md", "## ۱-۱ چهار غلظت استاندارد",
     SVG + "chahar-ghalzat-atr.svg",
     "چهار ردهٔ غلظت مواد معطر و رفتار هر یک در ماندگاری و کاربرد."),
    ("02-mabani-boyayi.md", "## ۲-۱ هرم نت‌ها: یک مدل، نه یک قانون",
     SVG + "haram-not-boyayi.svg",
     "هرم نت بویایی: نت‌های سر، میانه و پایه، با زمان ادراک و نمونهٔ هر طبقه."),
    ("03-mavad-tabii.md", "## ۳-۱ پنج روش استخراج",
     SVG + "az-giah-ta-esans.svg",
     "چهار مسیر اصلی از گیاه تا مادهٔ معطر: تقطیر، پرس سرد، استخراج با حلال و CO₂ فوق‌بحرانی."),
    ("04-molekool-masnooi.md", "## ۴-۳ خانواده‌های بویایی: چرخ شش‌خانواده‌ای",
     SVG + "khanevadeh-boyayi.svg",
     "شش خانوادهٔ بویایی، شخصیت هر یک، مواد شاخص و نت غالب."),
    ("05-sakhtare-mahalool.md", "## ۵-۳ سه سامانهٔ متعارف",
     SVG + "sakhtare-mahalool-atr.svg",
     "ساختار محلول عطر: نقش الکل، آب و کو‌حلال در پخش‌شدگی، تندی و شفافیت."),
    ("02-mabani-boyayi.md", "## ۲-۶ از هرم تا «منحنی عمر» عطر",
     SVG + "monhani-tabkhir-not.svg",
     "منحنی شماتیک تبخیر نت‌ها در زمان: از اوج نت سر تا پایداری نت‌های پایه."),
    ("06-tasbit-mastishan.md", "## ۶-۴ زمان‌بندی بلوغ: چهار تصمیم عملی",
     SVG + "masir-mastishan.svg",
     "مسیر ماستیشن و ماستوریشن: پنج گام از ترکیب عطرمایه تا پرشدن و برچسب."),
    ("07-bastebandi-anbar.md", "## ۷-۱ شش خانوادهٔ بسته",
     SVG + "nofuz-nur-basteh.svg",
     "نفوذ نور و اکسیژن در شش خانوادهٔ بسته و کاربرد مناسب هر یک."),
    ("08-mandegari-prakandegi.md", "## ۸-۱ چهار متغیر پوست",
     SVG + "nofuz-atr-dar-post.svg",
     "مسیر نفوذ و نگه‌داشت عطر در پوست: از لایهٔ شاخی تا لایهٔ درم و سبوم."),
    ("09-hassasiat-posti.md", "## ۹-۱ سه پدیده، سه سازوکار",
     SVG + "se-padideh-vakonesh-posti.svg",
     "سه پدیدهٔ واکنش پوستی: تحریک، حساسیت تماسی و فوتوتوکسیسیتی، با زمان و سازوکار هر یک."),
    ("11-moghararat-barchasb.md", "## ۱۱-۲ مواد حساسیت‌زا: قواعد برچسب",
     SVG + "astaneh-mavad-hassasiatza.svg",
     "آستانهٔ نسبی مواد حساسیت‌زای عطری؛ نمودار آموزشی است و نه اعداد مقرراتی."),
    ("10-imani-estenshagh.md", "## ۱۰-۱ مسیر مواجهه و چهار متغیر",
     SVG + "imani-faza-tahviyeh.svg",
     "ایمنی استنشاق، فضا و محیط: چهار محور توصیهٔ مصرف بی‌خطر."),
    ("13-kontrol-keyfiat.md", "## ۱۳-۱ سه لایهٔ کنترل کیفیت",
     SVG + "naghsheh-farayand-tolid.svg",
     "نقشهٔ فرآیند تولید دسته‌ای عطر: شش گام از کنترل مواد ورودی تا نمونهٔ مرجع."),
    ("12-kargah-shesh-formool.md", "## ۱۲-۷ جدول مقایسهٔ شش فرمول",
     SVG + "moghayeseh-shesh-formool-atr.svg",
     "مقایسهٔ شش فرمول عطر: رده، سهم الکل، نیاز به نگه‌دارنده و ماندگاری نسبی."),
    ("13-kontrol-keyfiat.md", "## ۱۳-۴ آزمون پایداری: طرح چهار‌محوری",
     SVG + "zamanbandi-arzyabi-atr.svg",
     "زمان‌بندی ارزیابی محصول عطری: از پچ تست ۲۴ ساعته تا پایداری ۱۲ هفته و تعیین PAO."),
    ("14-rahnam-masrafkonandeh.md", "## ۱۴-۱ انتخاب بر پایهٔ نیاز",
     SVG + "naghsheh-tasmim-atr.svg",
     "نقشهٔ تصمیم انتخاب عطر: از نیاز مصرف‌کننده تا ملاحظهٔ ایمنی و شرایط پوست."),
    # --- 6 photos (IA) --------------------------------------------------------------
    ("03-mavad-tabii.md", "## ۳-۵ چهار نکتهٔ کنترل کیفیت برای مواد طبیعی",
     PH + "radif-esans-shishe-tire.jpg",
     "ردیف اسانس‌های خالص در شیشه‌های تیره با کارت‌های بی‌برچسب، پیش از آزمون شناسایی." + PH_NOTE),
    ("05-sakhtare-mahalool.md", "## ۵-۵ ترتیب ساخت: شش گام",
     PH + "poimaneh-otrmaye-kargah.jpg",
     "میز کار عطرسازی: ترازوی دقیق، پیپت‌های شیشه‌ای و ظرف عطرمایه، پیش از ترکیب با حلال." + PH_NOTE),
    ("06-tasbit-mastishan.md", "## ۶-۵ چهار خطای رایج در مرحلهٔ بلوغ",
     PH + "botrihaye-mastoorishan-qafase-tarik.jpg",
     "بطری‌های در حال ماستوریشن در قفسهٔ تاریک و خنک، با کارت‌های بی‌برچسب ثبت دسته." + PH_NOTE),
    ("02-mabani-boyayi.md", "## ۲-۴ ارزیابی بویایی استاندارد: از بلاتر تا پنل",
     PH + "karat-test-boyayi-blater.jpg",
     "کارت‌های تست بویایی (بلاتر) در ارزیابی حسی؛ نمونه‌ها پیش از داوری کدگذاری می‌شوند." + PH_NOTE),
    ("11-moghararat-barchasb.md", "## ۱۱-۱ ده قلم برچسب محصول عطری",
     PH + "basteh-bedoon-barchasb-edp.jpg",
     "بستهٔ بدون برچسب ادوپرفیوم، آمادهٔ آزمون و بازبینی برچسب پیش از انتشار." + PH_NOTE),
    ("13-kontrol-keyfiat.md", "## ۱۳-۲ آزمون‌های مواد ورودی",
     PH + "amadehsazi-mahalool-alkoli.jpg",
     "آماده‌سازی محلول الکلی در کارگاه: هم‌زدن ملایم و کنترل نسبت‌ها، بدون شعلهٔ باز." + PH_NOTE),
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
