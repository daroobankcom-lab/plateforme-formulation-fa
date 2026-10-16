# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #50
« ایمنی محصولات آرایشی و بهداشتی برای کودکان ». Idempotent."""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/imeni-mahsoolat-koodakan-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    ("01-pust-nozad-koodak.md", "## ۱-۳ سد پوستی", SVG + "boloogh-pust-nozad.svg",
     "پوست نوزاد در برابر بزرگ‌سال: شش ویژگی و پیامد هر یک برای فرمول (مقادیر تقریبی، آموزشی)."),
    ("02-koodak-bozorgsal-koochak-nist.md", "## ۲-۱ چهار تفاوت", SVG + "chahar-tafavot-movajeheh.svg",
     "چهار تفاوت که ارزیابی مواجههٔ کودک را عوض می‌کنند: سطح به وزن، سد نابالغ، متابولیسم، مسیرهای دیگر."),
    ("03-charchoob-moghararati-koodak.md", "## ۳-۱ نقشهٔ کلی", SVG + "naghsheh-moghararat-koodak.svg",
     "نقشهٔ مقرراتی محصولات کودک در پنج حوزه (طرح آموزشی؛ نسخهٔ جاری هر مرجع ملاک است)."),
    ("04-entekhab-mavad-koodak.md", "## ۴-۱ سه رنگ چراغ", SVG + "cheragh-mavad-koodak.svg",
     "چراغ راهنمای مواد برای زیر سه سال: قرمز، زرد، سبز — خلاصهٔ پیوست ۳-۱."),
    ("05-shoyandehaye-koodak.md", "## ۵-۵ کالبدشناسی یک شویندهٔ", SVG + "kalbod-shoyandeh-nozad.svg",
     "کالبدشناسی شویندهٔ سر و بدن نوزاد در پنج گروه ماده (آموزشی)."),
    ("06-martoobkonandeh-moraghebat-roozaneh.md", "## ۶-۲ امولینت پیشگیرانه", SVG + "nardeban-shavahed-emollient.svg",
     "نردبان شواهد مرطوب‌کننده: از پوست سالم نوزاد تا اگزما؛ «پیشگیری از اگزما» ادعای مجاز نیست."),
    ("07-nahiyeh-pooshak.md", "## ۷-۲ پیشگیری: ABCDE", SVG + "abcde-pooshak.svg",
     "ABCDE ناحیهٔ پوشک: هوا، سد، پاک‌سازی، پوشک، آموزش."),
    ("08-zedaftab-koodak.md", "## ۸-۲ سن: سه مرحله", SVG + "zedaftab-bar-asas-sen.svg",
     "ضدآفتاب بر اساس سن: زیر شش ماه سایه و لباس؛ شش ماه تا سه سال معدنی غیرنانو؛ بزرگ‌تر با گزینهٔ بیشتر."),
    ("09-mo-dahan-mavared-vizheh.md", "## ۹-۳ خمیردندان", SVG + "mavared-vizheh-koodak.svg",
     "فلوراید بر اساس سن و موارد ویژه: مرز با دارو و بیوساید."),
    ("10-formulnevisi-koodak-azmoonha.md", "## ۱۰-۶ آزمون‌های تحمل", SVG + "nardeban-azmoon-tahammol.svg",
     "نردبان آزمون تحمل در چهار پله: آزمایشگاه، بزرگ‌سال، کودک زیر نظر پزشک و کمیتهٔ اخلاق، بازار."),
    ("11-arzyabi-imeni-zir-seh-sal.md", "## ۱۱-۵ مثال محاسبه", SVG + "mohasebeh-mos-koodak.svg",
     "محاسبهٔ MoS برای شیرخوار شش ماهه: مثال آموزشی بنزیل الکل در لوسیون و اثر مواجههٔ تجمعی."),
    ("12-barchasb-hoshdar-edaa-koodak.md", "## ۱۲-۳ ادعاها: چهار سطل", SVG + "kalbod-barchasb-koodak.svg",
     "برچسب کودک: عناصر اجباری و افزوده در کنار چهار سطل ادعا."),
    ("13-kargah-panj-formul-koodak.md", "## ۱۳-۰ جدول راهنمای", SVG + "panj-formul-kargah-koodak.svg",
     "پنج فرمول کارگاه: شکل، شمار مواد، نگه‌داری، pH و درس هر یک (آموزشی)."),
    ("14-khatahaye-rayej-havades-rahnamaye-valedein.md", "## ۱۴-۱ حوادث و فراخوان‌های مستند", SVG + "havades-mostanad-koodak.svg",
     "حوادث مستند محصولات کودک از هگزاکلروفن تا بنزن: یک الگوی مشترک."),
    ("14-khatahaye-rayej-havades-rahnamaye-valedein.md", "## ۱۴-۵ خواندن برچسب در ۶۰ ثانیه", SVG + "khandan-barchasb-60-sanieh.svg",
     "خواندن برچسب در شصت ثانیه برای والد؛ سپس پچ تست روی بازوی خود و ساق کودک."),
    ("15-natijegiri.md", "# ", SVG + "dah-ghaedeh-ehtiat.svg",
     "ده قاعدهٔ احتیاط جلد پنجاهم؛ طول نوارها نمادین است."),

    # --- photos
    ("05-shoyandehaye-koodak.md", "## ۵-۱ هدف شستشو در نوزاد", PH + "miz-hammam-nozad-sadeh.jpg",
     "حمام سادهٔ نوزاد: وان کوچک، دماسنج آب، یک شویندهٔ بی‌عطر و حولهٔ نرم؛ دو تا سه بار در هفته کافی است."),
    ("07-nahiyeh-pooshak.md", "## ۷-۷ مقدار و روش", PH + "miz-tavez-pooshak-pomad-zinc.jpg",
     "میز تعویض پوشک: پماد اکسید روی با لایهٔ قابل‌دید، پارچهٔ نخی و آب؛ بدون دستمال معطر."),
    ("08-zedaftab-koodak.md", "## ۸-۸ لباس و سایه: خط نخست", PH + "zedaftab-madani-kolah-lebas.jpg",
     "خط نخست در برابر آفتاب: کلاه لبه‌دار، لباس آستین‌بلند، سایه؛ ضدآفتاب معدنی مکمل است، نه جایگزین."),
    ("10-formulnevisi-koodak-azmoonha.md", "## ۱۰-۵ چالش میکروبی", PH + "azmayeshgah-azmoon-ph-challenge.jpg",
     "میز آزمون لوسیون کودک: اندازه‌گیری pH، نمونه‌های پایداری و پلیت‌های آزمون چالش میکروبی."),
    ("13-kargah-panj-formul-koodak.md", "## ۱۳-۷ جدول مقایسه", PH + "panj-mahsool-koodak-kargah.jpg",
     "پنج محصول کارگاه در بسته‌های سادهٔ بی‌نام: شوینده، لوسیون، پماد پوشک، ضدآفتاب معدنی و بالم."),
    ("14-khatahaye-rayej-havades-rahnamaye-valedein.md", "## ۱۴-۴ راهنمای والدین در یک صفحه", PH + "kart-rahnamaye-valedein-jabeh.jpg",
     "کارت راهنمای والدین داخل بسته در کنار محصول: پچ تست، سن، هشدارها و راه تماس با برند."),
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
