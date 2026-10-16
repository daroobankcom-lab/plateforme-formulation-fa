# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #27.

Deux modes :
  - "after-heading" : l'image est placee juste sous le titre de section indique ;
  - "before-summary" : l'image est placee a la fin du corps du chapitre, avant « ## خلاصه ».
Idempotent : une image deja presente n'est pas re-ajoutee.
"""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/mo-farfari-mojad-fa/chapitres"

SVG = "../images/svg/"
PH = "../images/photos/"

# (fichier, ancre, mode, chemin image, legende)
PLAN = [
    ("02-sakhtar-pich-mo-farfari.md", "## ۲-۱", "after-heading", SVG + "maghta-saghe-saf-farfari.svg",
     "مقطع و هندسهٔ ساقه: موی صاف در برابر موی فرفری؛ منشأ تفاوت رفتار."),
    ("02-sakhtar-pich-mo-farfari.md", "## ۲-۲", "after-heading", SVG + "taviz-payvandha-pich.svg",
     "چهار پیوند مو و نقش آن‌ها در شکل و پیچش؛ پیوند یونی و هیدروژنی، شکل موقت را می‌سازند."),
    ("03-olgohaye-farfari.md", "## ۳-۲", "after-heading", SVG + "naghsheh-olgohaye-farfari.svg",
     "چهار گروه توصیفی این کتاب: موج‌دار، فرفری، فرفری تنگ و زیگزاگ."),
    ("04-shushteshu-basamad-ravash.md", "## ۴-۱", "after-heading", SVG + "shekan-shekanesh-sazgari.svg",
     "سه منبع شکستن موی مجعد و راه‌حل هر یک؛ بیشترین آسیب در حالت نیمه‌خشک رخ می‌دهد."),
    ("04-shushteshu-basamad-ravash.md", "## ۴-۵", "after-heading", SVG + "rotin-roz-shushteshu.svg",
     "روتین شش‌گامی روز شست‌وشو با کمترین تماس دست."),
    ("05-abresani-glycerin-betaine.md", "## ۵-۴", "after-heading", SVG + "film-ya-narm-sabok.svg",
     "تنظیم آبرسان و فیلم بر پایهٔ اقلیم: خشک، متوسط و مرطوب."),
    ("06-protein-tavazon.md", "## ۶-۲", "after-heading", SVG + "tarazou-abresan-protein.svg",
     "دو کفهٔ ترازوی رطوبت و پروتئین: نشانه‌ها و راه‌حل کمبود و انباشت."),
    ("06-protein-tavazon.md", "## خلاصه", "before-summary", PH + "azmayesh-kesh-martub.jpg",
     "آزمون کشش مرطوب روی رشتهٔ مو در کارگاه: سنجش فنریت برای تخمین تعادل پروتئین و رطوبت. "
     "تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("07-narmkonandeh-slip.md", "## ۷-۱", "after-heading", SVG + "mekanizm-lizkhori.svg",
     "چهار منبع لیزخوری: پلیمر کاتیونی، سورفکتانت کاتیونی، امولینت و pH اسیدی."),
    ("08-controle-vaz-estatik.md", "## ۸-۱", "after-heading", SVG + "nemodar-vaz-rotubat.svg",
     "فریزوز و الکتریسیتهٔ ساکن در برابر رطوبت نسبی: دو مسئله با دو رفتار وارون."),
    ("08-controle-vaz-estatik.md", "## خلاصه", "before-summary", PH + "azmayesh-vaz-kontroll-rotubat.jpg",
     "ارزیابی وز در اتاقک با رطوبت کنترل‌شده و ثبت درصد رطوبت نسبی. تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("09-tarif-farif-jel-film.md", "## ۹-۲", "after-heading", SVG + "sakhtar-film-jel.svg",
     "ساختار لایه‌ای فیلم ژل از سطح ساقه تا لایهٔ نرم‌کننده و شکستن نرم فیلم."),
    ("09-tarif-farif-jel-film.md", "## خلاصه", "before-summary", PH + "azmayesh-viskozite-jel.jpg",
     "سنجش ویسکوزیتهٔ ژل تثبیت‌کننده با ویسکومتر چرخشی و اسپیندل مناسب. "
     "تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("10-ph-rang-hararat.md", "## ۱۰-۴", "after-heading", SVG + "zaman-dama-ph.svg",
     "سه محدودهٔ کلیدی: pH فرمول، دمای ساخت و بسامد شست‌وشو."),
    ("10-ph-rang-hararat.md", "## خلاصه", "before-summary", PH + "azmayesh-ph-karam.jpg",
     "اندازه‌گیری pH کرم Leave-in با pHمتر کالیبره، پیش و پس از ۲۴ ساعت. "
     "تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("11-kargah-panj-formool-farfari.md", "## ۱۱-۰", "after-heading", SVG + "moghaese-panj-formool-farfari.svg",
     "مقایسهٔ یک‌صفحه‌ای پنج فرمول موی مجعد: هدف، pH و معماری هر فرمول."),
    ("11-kargah-panj-formool-farfari.md", "## ۱۱-۲", "after-heading", SVG + "tasmim-layebandi.svg",
     "چهار پرسش پیش از افزودن هر لایهٔ تازه به روتین."),
    ("11-kargah-panj-formool-farfari.md", "## خلاصه", "before-summary", PH + "tozin-sakht-daste-farfari.jpg",
     "ساخت دستهٔ آزمایشی در کارگاه: توزین دقیق فازها پیش از اختلاط. تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("12-imani-avar-e-erja.md", "## ۱۲-۱", "after-heading", SVG + "charkheh-imani-erja.svg",
     "چرخهٔ ایمنی و ارجاع: از پچ تست تا مرز مسئولیت."),
    ("13-edaa-barchasb-moghararat.md", "## ۱۳-۲", "after-heading", SVG + "ghif-edaa.svg",
     "قیف ادعا: ادعای مجاز، ادعای مرزی مشروط و ادعای ممنوع."),
    ("14-natije-giri.md", "## ۱۴-۶", "after-heading", SVG + "naghsheh-tasmim-chahar-hafte.svg",
     "پروتکل چهار هفته‌ای شخصی‌سازی روتین با تغییر یک‌متغیری."),
    ("14-natije-giri.md", "## خلاصه", "before-summary", PH + "mahsool-nahayi-farfari.jpg",
     "بسته‌بندی نهایی محصول موی مجعد با برچسب روش مصرف و هشدارها. تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
]


def insert(path, anchor, mode, img, caption):
    full = os.path.join(ROOT, path)
    with open(full, encoding="utf-8") as f:
        lines = f.read().split("\n")
    if any(img in ln for ln in lines):
        return "deja"
    block = ["", f"![{caption}]({img})", ""]
    if mode == "after-heading":
        for i, ln in enumerate(lines):
            if ln.startswith(anchor):
                lines = lines[:i + 1] + block + lines[i + 1:]
                break
        else:
            return "ANCRE-INTROUVABLE"
    else:  # before-summary
        for i, ln in enumerate(lines):
            if ln.strip() == anchor:
                lines = lines[:i] + block + lines[i:]
                break
        else:
            return "ANCRE-INTROUVABLE"
    with open(full, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return "insere"


if __name__ == "__main__":
    for p, a, m, img, cap in PLAN:
        r = insert(p, a, m, img, cap)
        print(f"{r:20s} {os.path.basename(img):44s} -> {p}")
        if r == "ANCRE-INTROUVABLE":
            sys.exit(1)
