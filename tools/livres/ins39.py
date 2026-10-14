# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #39
« صابون سرد و صابون سنتی: آموزش ایمن ». Idempotent : si l'image est deja referencee,
rien n'est fait.
Chaque entree = (fichier, titre d'ancrage, image, legende).
"""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/saboon-sard-sonati-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    # --- 16 figures SVG -------------------------------------------------------------
    ("02-shimi-sabooni-shodan.md", "## ۲-۱ واکنش اصلی",
     SVG + "anatomie-sabooni-shodan.svg",
     "آناتومی واکنش صابونی‌شدن: تری‌گلیسرید، قلیای حل‌شده در آب و فراوردهٔ واکنش (نمک اسید چرب، گلیسرول، آب)."),
    ("03-mohasebeh-lim-va-ab.md", "## ۳-۱ سه ورودی محاسبه",
     SVG + "naghsheh-mohasebeh-lim-ab.svg",
     "نقشهٔ محاسبهٔ لیم و آب در چهار گام، همراه با منابع مجاز عدد صابونی و چهار خطای پرهزینه."),
    ("06-jadval-sap-va-formool.md", "## ۶-۱ جدول مرجع روغن‌ها برای صابون",
     SVG + "jadval-adad-sabooni.svg",
     "عدد صابونی ده روغن پرکاربرد (SAP NaOH) و ویژگی هر روغن در فرمول صابون."),
    ("04-sooparcharbi-va-molayat.md", "## ۴-۲ بازهٔ متداول سوپرچربی",
     SVG + "monhani-sooparcharbi.svg",
     "منحنی کیفی سوپرچربی: بالا رفتن ملایمت و پایین آمدن سرعت کف، و پنجرهٔ کاربردی ۳ تا ۷ درصد."),
    ("05-ravashhaye-sakht.md", "## ۵-۱ چهار روش در یک نگاه",
     SVG + "moghaayeseh-chahar-ravash.svg",
     "مقایسهٔ چهار روش ساخت صابون: سرد، گرم، ذوب‌وقالب و پیوسته."),
    ("09-trace-gel-cure.md", "## ۹-۱ مراحل ردیابی",
     SVG + "marhaleh-trace.svg",
     "چهار مرحلهٔ ردیابی: از امولسیون دوفازی تا فاز ژل، همراه با نشانه‌های دیدنی هر مرحله."),
    ("09-trace-gel-cure.md", "## ۹-۳ دورهٔ استراحت: چهار تغییر مهم",
     SVG + "faz-gel-va-esteraht.svg",
     "زمان‌بندی میلهٔ صابون از قالب تا عرضه: فاز ژل، برش، خشک‌شدن و پایان دورهٔ استراحت."),
    ("10-azmayeshhaye-keyfiat.md", "## ۱۰-۱ جدول شش آزمون",
     SVG + "shish-azmayesh-saboon.svg",
     "شش آزمون کیفیت صابون و سنجهٔ مختصر هر آزمون."),
    ("10-azmayeshhaye-keyfiat.md", "## ۱۰-۳ pH محلول در برابر pH میله",
     SVG + "nemudar-gholya-azad-ph.svg",
     "قلیای آزاد و pH محلول: دو سنجهٔ جدا با دو تصمیم جدا؛ جدول خواندن نتیجهٔ قلیای آزاد."),
    ("11-imani-kargah.md", "## ۱۱-۲ هفت قاعدهٔ طلایی",
     SVG + "naghsheh-imani-kargah.svg",
     "نقشهٔ ایمنی کارگاه: تجهیزات حداقلی، هفت قاعدهٔ طلایی و چهار سناریوی کمک‌های اولیه."),
    ("07-additive-ha.md", "## ۷-۱ سه دستهٔ افزودنی",
     SVG + "masir-additive-ha.svg",
     "مسیر افزودنی‌ها در سه دستهٔ مجاز (با سقف)، محدود و پرخطر/ممنوع."),
    ("08-rang-va-boo.md", "## ۸-۳ اسانس در صابون: چهار تصمیم",
     SVG + "saghf-esans-va-rang.svg",
     "سقف اسانس و شرط‌های رنگ مجاز در صابون؛ مرجع رسمی بازار، داور نهایی است."),
    ("12-mikrobiyologi-va-anbaresh.md", "## ۱۲-۶ انبار و حمل",
     SVG + "naghsheh-anbaresh-basteh.svg",
     "نقشهٔ انبارش و بسته‌بندی: انبار، قفسه، بسته و حمل."),
    ("06-jadval-sap-va-formool.md", "## ۶-۲ قاعدهٔ ترکیب سه‌گانه",
     SVG + "jadval-tasmim-roghan-kaf-sakhti.svg",
     "انتخاب روغن بر پایهٔ کف و سختی: کف از نارگیل و کرنل، سختی از پالم، شی و کاکائو، ملایمت از زیتون."),
    ("13-kargah-panj-formool-saboon.md", "## ۱۳-۰ جدول راهنما",
     SVG + "moghaayeseh-panj-formool-saboon.svg",
     "مقایسهٔ شش فرمول کارگاه: سوپرچربی، آب، دورهٔ استراحت و آزمون کلیدی هر فرمول."),
    ("15-natijegiri.md", "## ۱۵-۲ نقشهٔ تصمیم هفت‌گامی",
     SVG + "naghsheh-tasmim-saboon.svg",
     "نقشهٔ تصمیم هفت‌گامی صابون‌ساز: از تعیین کارکرد تا برچسب و ادعا."),

    # --- 6 photos -------------------------------------------------------------------
    ("03-mohasebeh-lim-va-ab.md", "## ۳-۷ وزن‌کردن حرفه‌ای: شش قاعده",
     PH + "tarazoo-va-zarf-lim.jpg",
     "ترازوی دقیق، ظرف محلول قلیایی و برگهٔ محاسبه روی سطح کار." + PH_NOTE),
    ("05-ravashhaye-sakht.md", "## ۵-۶ ابزارهای لازم کارگاه",
     PH + "ghalebh-va-barresh-tazeh.jpg",
     "قالب چوبی و میله‌های صابون تازه برش‌خورده با برچسب دسته." + PH_NOTE),
    ("09-trace-gel-cure.md", "## ۹-۲ فاز ژل: گرمای واکنش",
     PH + "damasanj-va-hamzan-trace.jpg",
     "دماسنج و هم‌زن در مرحلهٔ ردیابی؛ ثبت دما و زمان، بخشی از برگهٔ دسته است." + PH_NOTE),
    ("09-trace-gel-cure.md", "## ۹-۴ جدول زمان‌بندی کارگاه",
     PH + "namuneh-saboon-estraht-barchasb.jpg",
     "میله‌های صابون روی قفسهٔ استراحت با برچسب تاریخ ساخت و پایان دورهٔ استراحت." + PH_NOTE),
    ("10-azmayeshhaye-keyfiat.md", "## ۱۰-۲ آزمون قلیای آزاد (روش کارگاهی)",
     PH + "bargeh-azmayesh-gholya-azad.jpg",
     "برگهٔ آزمون قلیای آزاد با نتیجهٔ ثبت‌شدهٔ دسته، پیش از تصمیم عرضه." + PH_NOTE),
    ("12-mikrobiyologi-va-anbaresh.md", "## ۱۲-۴ نگهداری درست برای مصرف‌کننده",
     PH + "qafaseh-saboon-khoshk.jpg",
     "قفسهٔ صابون خشک با فاصلهٔ تهویه میان میله‌ها و برچسب دسته." + PH_NOTE),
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
        print(f"{r:18s} {path:44s} {os.path.basename(img)}")
    print("total:", len(PLAN), "| problemes:", ko)
    sys.exit(1 if ko else 0)


if __name__ == "__main__":
    main()
