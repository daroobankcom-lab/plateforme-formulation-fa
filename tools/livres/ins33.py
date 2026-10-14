# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #33
« آرایش ضد آب و ماندگار ». Idempotent : si l'image est deja referencee, rien n'est fait.
Chaque entree = (fichier, titre d'ancrage, image, legende).
"""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/arayesh-zedab-mandegar-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    # --- 16 figures SVG -------------------------------------------------------------
    ("01-zedab-chahar-vijegi.md", "## ۱-۱ چهار ویژگی، چهار تعریف دقیق",
     SVG + "chahar-vijegi-zedab.svg",
     "چهار ویژگی محصول ماندگار: ضد آب، ضد تعرق، ضد انتقال و ماندگار، و ادعای قابل آزمون هر یک."),
    ("02-se-sazokar-mandegari.md", "## ۲-۱ سازوکار اول: آب‌گریزی",
     SVG + "se-sazokar-mandegari.svg",
     "سه سازوکار ماندگاری: آب‌گریزی، فیلم پیوسته و اتصال سطحی، و ابزار هر سازوکار."),
    ("03-filmsazha.md", "## ۳-۱ پنج خانوادهٔ فیلم‌ساز",
     SVG + "khanevadeh-filmsaz.svg",
     "پنج خانوادهٔ فیلم‌ساز و ویژگی تعیین‌کنندهٔ هر یک در حس و ماندگاری."),
    ("04-abgorizkonandeha-silikon.md", "## ۴-۱ سیلیکون‌ها: خانوادهٔ پرکاربرد",
     SVG + "silikon-abgorizi.svg",
     "سیلیکون‌ها: سرعت تبخیر و نقش هر خانواده در آب‌گریزی و حس محصول."),
    ("05-halal-farar-memari-khoshk.md", "## ۵-۲ معماری خشک‌شونده: پنج جزء پایه",
     SVG + "memari-khoshshavande.svg",
     "معماری خشک‌شونده: پنج جزء پایه و سهم هر یک در فیلم، حس و ماندگاری."),
    ("06-pigment-paedari-rang.md", "## ۶-۴ پایداری رنگ: چه چیزی آن را می‌شکند؟",
     SVG + "paedari-rang-ab-charbi.svg",
     "پایداری شش پیگمنت پرکاربرد در آب و چربی، و ملاحظهٔ فرمولی هر یک."),
    ("07-mahsoolat-cheshm-marz-imani.md", "## ۷-۲ پنج قاعدهٔ فرمول برای ناحیهٔ چشم",
     SVG + "marz-imani-cheshm.svg",
     "مرزهای ایمنی ناحیهٔ چشم: فهرست رنگ، ذرهٔ آزاد، نگه‌دارنده و قاعدهٔ مصرف."),
    ("08-entegal-forushgah-mask-balish.md", "## ۸-۱ سه نوع انتقال",
     SVG + "se-noe-entegal.svg",
     "سه نوع انتقال (فشاری، اصطکاکی، حل‌شوندگی) و ابزار سنجش هر یک."),
    ("09-taarogh-rotubat-aghalim-garm.md", "## ۹-۵ افت ماندگاری: پنج علت رایج",
     SVG + "taarogh-oft-mandegari.svg",
     "پنج علت افت ماندگاری در گرما و رطوبت: از نرم‌شدن فیلم تا مالش برای پاک‌کردن عرق."),
    ("10-paksazi-imen.md", "## ۱۰-۱ چهار سامانهٔ پاک‌سازی",
     SVG + "samaneh-paksazi.svg",
     "چهار سامانهٔ پاک‌سازی محصول ماندگار و مرز کاربرد هر یک."),
    ("11-tahamol-post-cheshm.md", "## ۱۱-۲ عوامل فرمولی تحریک",
     SVG + "halqeh-tahamol-post.svg",
     "وزن نسبی عوامل مؤثر در تحمل ناحیهٔ چشم (نمودار آموزشی، نه دادهٔ بالینی)."),
    ("13-edaa-barchasb-moghararat.md", "## ۱۳-۱ قلمرو: محصول آرایشی، نه دارو",
     SVG + "charchoob-mogharati-cheshm.svg",
     "چارچوب مقرراتی محصول ماندگار و ناحیهٔ چشم: مراجع و موضوع هر یک."),
    ("12-kargah-panj-formool.md", "## ۱۲-۷ جدول مقایسهٔ پنج فرمول",
     SVG + "moghayeseh-panj-formool-zedab.svg",
     "مقایسهٔ پنج فرمول ماندگار: بار فیلم، pH، سطح انتقال و پروتکل پاک‌سازی."),
    ("11-tahamol-post-cheshm.md", "## ۱۱-۵ پروتکل ارزیابی تحمل",
     SVG + "zamanbandi-arzyabi-zedab.svg",
     "زمان‌بندی ارزیابی محصول ماندگار: از پچ تست ۲۴ ساعته تا پایداری ۱۲ هفته."),
    ("14-rahnam-masrafkonandeh.md", "## ۱۴-۱ انتخاب محصول بر پایهٔ نیاز",
     SVG + "naghsheh-tasmim-zedab.svg",
     "نقشهٔ تصمیم انتخاب محصول ماندگار: از نیاز مصرف‌کننده تا مصالحهٔ پذیرفته‌شده."),
    ("15-natijegiri.md", "## ۱۵-۴ چک‌لیست خلاصهٔ فرمولاتور",
     SVG + "halqeh-tanzim-mandegari-tahamol.svg",
     "حلقهٔ تنظیم ماندگاری و تحمل: اندازه‌گیری، تصمیم، اصلاح و تأیید."),
    # --- 6 photos (IA) --------------------------------------------------------------
    ("02-se-sazokar-mandegari.md", "## ۲-۶ آزمون سریع کارگاهی سه سازوکار",
     PH + "azmoon-zedab-abpash-svach.jpg",
     "آزمون مقاومت به آب با آب‌پاش روی سواچ محصول ماندگار؛ قطره‌ها روی فیلم آب‌گریز می‌ایستند." + PH_NOTE),
    ("03-filmsazha.md", "## ۳-۶ آزمون‌های کارگاهی فیلم",
     PH + "kargah-filmsazi-pigment.jpg",
     "کارگاه فیلم‌سازی: محلول فیلم‌ساز، پراکندگی پیگمنت و فیلم خشک‌شده روی صفحهٔ شیشه." + PH_NOTE),
    ("08-entegal-forushgah-mask-balish.md", "## ۸-۳ ابزار سنجش انتقال در کارگاه",
     PH + "azmoon-entegal-kaghaz-parcheh.jpg",
     "آزمون انتقال روی کاغذ و پارچهٔ استاندارد؛ ثبت لکه پیش از مقایسه با شاهد." + PH_NOTE),
    ("10-paksazi-imen.md", "## ۱۰-۶ آزمون کارگاهی پاک‌سازی",
     PH + "tasfieh-film-miselar.jpg",
     "تصفیهٔ فیلم با محلول میسلار روی پد پنبه‌ای؛ ارزیابی زمان و تعداد پاس پاک‌سازی." + PH_NOTE),
    ("11-tahamol-post-cheshm.md", "## ۱۱-۴ ناحیه‌های پرخطر و قاعدهٔ اختصاصی",
     PH + "arzyabi-hesi-kor-noor-standart.jpg",
     "ارزیابی حسی و کور در نور استاندارد، با بستهٔ بی‌برچسب برای حذف سوگیری برند." + PH_NOTE),
    ("13-edaa-barchasb-moghararat.md", "## ۱۳-۱۰ پیام آموزشی",
     PH + "basteh-bedoon-barchasb-zedab.jpg",
     "بستهٔ بدون برچسب محصول ماندگار، آمادهٔ آزمون و ارزیابی حسی پیش از چاپ برچسب." + PH_NOTE),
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
