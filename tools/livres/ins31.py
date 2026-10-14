# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #31
« رژلب بدون خشکی » (روج لب بدون خشکی). Idempotent : si l'image est deja referencee,
rien n'est fait. Chaque entree = (fichier, titre d'ancrage, mode, image, legende).
"""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/rojleb-bedoon-khoshki-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    # --- 16 figures SVG -------------------------------------------------------------
    ("01-rojleb-panj-porsesh.md", "## ۱-۲ چهار وظیفهٔ رژلب و هزینهٔ هر یک",
     SVG + "chahar-niroo-formool-rojleb.svg",
     "چهار نیروی فرمول رژلب: ساختار، نرمی، رنگ و ماندگاری — و اثر افزایش هر یک بر دیگری."),
    ("02-anatomi-lab-marz-imani.md", "## ۲-۱ ساختار لب: سه ناحیهٔ متفاوت",
     SVG + "anatomi-lab-sotoon-push.svg",
     "سه ناحیهٔ لب (پوست لب، مرز ورمیلیون و مخاط) در مقایسه با پوست صورت."),
    ("02-anatomi-lab-marz-imani.md", "## ۲-۲ از دست رفتن آب: چرا لب سریع‌تر خشک می‌شود",
     SVG + "charkheh-ab-lab-tewl.svg",
     "از دست رفتن آب از لب (مفهومی): از ذخیرهٔ بافتی تا حس خشکی و ترک."),
    ("03-moomha-sazeh-dehandeh.md", "## ۳-۲ خانواده‌های موم و رفتار هر یک",
     SVG + "naghsh-moom-noghteh-zoob.svg",
     "نقش موم و نقطهٔ ذوب: از پارافین نرم تا پلی‌اتیلن سخت، و اثر بر سختی و ماندگاری."),
    ("04-se-khanevadeh-rojleb.md", "## ۴-۱ نمای کلی سه خانواده",
     SVG + "se-khanevadeh-rojleb.svg",
     "سه خانوادهٔ رژلب: مومی جامد، کرمی/امولسیونی و مایع، با فاز پیوسته و حس هر یک."),
    ("05-pigment-rang-lab.md", "## ۵-۱ سه خانوادهٔ رنگی در رژلب",
     SVG + "raftar-pigment-pushesh.svg",
     "سه خانوادهٔ رنگی در محصول لب: اکسید معدنی، رنگ دریاچه‌ای و رنگ محلول."),
    ("06-roghan-emolient-abresani.md", "## ۶-۶ پروتکل کارگاهی ارزیابی خشکی",
     SVG + "zamanbandi-arzyabi-lab.svg",
     "زمان‌بندی ارزیابی محصول لب: از پچ تست ۲۴ ساعته تا پایداری ۱۲ هفته."),
    ("08-mandegari-entegal.md", "## ۸-۲ فیلم‌سازها در محصول لب",
     SVG + "naghsh-film-entegal.svg",
     "نقش فیلم‌ساز در انتقال: رنگ آزاد روی لایهٔ چربی در برابر فیلم پیوسته."),
    ("08-mandegari-entegal.md", "## ۸-۳ انتقال: چرا اتفاق می‌افتد؟",
     SVG + "entegal-bar-roghan.svg",
     "انتقال در برابر بار روغن سطحی: رابطهٔ معکوس انتقال و نرمی."),
    ("08-mandegari-entegal.md", "## ۸-۴ پنج اهرم فرمولی کاهش انتقال",
     SVG + "mekanizm-bedoon-entegal.svg",
     "مکانیزم «بدون انتقال» در چهار گام و سه هزینهٔ پنهان آن."),
    ("09-hefazat-lab-spf.md", "## ۹-۳ مقدار مصرف: مسئلهٔ اصلی SPF در محصول لب",
     SVG + "hefazat-lab-marz-spf.svg",
     "حفاظت لب و مرز SPF: تفاوت مقدار آزمون با مقدار مصرف روزمره و لزوم تجدید."),
    ("10-lab-khoshk-tark-hassas.md", "## ۱۰-۲ فهرست حذفی لب حساس",
     SVG + "checklist-hazfi-lab-hassas.svg",
     "فهرست حذفی لب حساس و جای‌گزین ایمن‌تر هر جزء."),
    ("11-imani-bal-moghararat.md", "## ۱۱-۲ مواجههٔ بلع: چرا مسئلهٔ اصلی است",
     SVG + "charchoob-mogharati-rang-bal.svg",
     "چارچوب مقرراتی رنگ و بلع: از فهرست مجاز و سقف ماده تا پروندهٔ محصول."),
    ("12-kargah-panj-formool-rojleb.md", "## ۱۲-۷ جدول مقایسهٔ پنج فرمول",
     SVG + "moghayeseh-panj-formool-rojleb.svg",
     "مقایسهٔ پنج فرمول رژلب: پوشش، حس، انتقال و نیاز به نگه‌دارنده."),
    ("14-rahnam-masrafkonandeh.md", "## ۱۴-۱ انتخاب محصول بر پایهٔ وضعیت لب",
     SVG + "naghsheh-tasmim-entekhab-rojleb.svg",
     "نقشهٔ تصمیم انتخاب رژلب: از وضعیت لب تا ادعای قابل دفاع."),
    ("15-natijegiri.md", "## ۱۵-۳ چک‌لیست خلاصهٔ فرمولاتور",
     SVG + "halqeh-tanzim-khoshki.svg",
     "حلقهٔ تنظیم خشکی: اندازه‌گیری، اصلاح فرمول و اندازه‌گیری دوباره."),
    # --- 6 photos (IA) --------------------------------------------------------------
    ("03-moomha-sazeh-dehandeh.md", "## ۳-۹ پیام آموزشی",
     PH + "zob-moom-roghan-kargah.jpg",
     "ذوب و ترکیب موم و روغن در کارگاه، پیش از افزودن رنگ." + PH_NOTE),
    ("05-pigment-rang-lab.md", "## ۵-۹ پیام آموزشی",
     PH + "homogen-sazi-rang-asijab-seghaltake.jpg",
     "همگن‌سازی پیگمنت در آسیاب سه‌غلتکه، پیش از افزودن به ماتریس موم." + PH_NOTE),
    ("06-roghan-emolient-abresani.md", "## ۶-۹ پیام آموزشی",
     PH + "azmoon-hesi-nur-standart.jpg",
     "ارزیابی حسی کور در نور استاندارد، برای سنجش حس نرمی و پخش‌شدگی." + PH_NOTE),
    ("08-mandegari-entegal.md", "## ۸-۹ پیام آموزشی",
     PH + "azmoon-entegal-kaghaz-jazeb.jpg",
     "آزمون انتقال روی کاغذ جاذب با فشار و مقدار وزن‌شدهٔ ثابت." + PH_NOTE),
    ("12-kargah-panj-formool-rojleb.md", "## ۱۲-۱۱ پیام آموزشی",
     PH + "moghayeseh-svach-rang-lab.jpg",
     "مقایسهٔ سواچ رنگ‌های لب در شرایط نوری یکسان، برای کنترل تُن دسته." + PH_NOTE),
    ("13-edaa-barchasb-moghararat.md", "## ۱۳-۱۰ پیام آموزشی",
     PH + "basteh-bedoon-barchasb-rojleb.jpg",
     "بستهٔ بدون برچسب رژلب، آمادهٔ آزمون سواچ و ارزیابی حسی." + PH_NOTE),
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
