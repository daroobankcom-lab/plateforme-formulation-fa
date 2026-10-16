# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #44
« pH در محصولات مراقبتی ». Idempotent."""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/ph-mahsoolat-moraghebati-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    ("01-ph-chist.md", "## ۱-۱ تعریف", SVG + "meghyas-logaritmi-ph.svg",
     "مقیاس لگاریتمی pH: هر واحد ده برابر غلظت یون هیدروژن؛ جایگاه آب‌لیمو، پوست، آب خالص، صابون و موبر روی مقیاس."),
    ("02-ph-poost.md", "## ۲-۱ عدد", SVG + "naghsheh-ph-badan.svg",
     "نقشهٔ pH پوست بدن بر حسب ناحیه و سن (مقادیر آموزشی بر پایهٔ Lambers 2006 و Proksch 2018)؛ پوست یک عدد ندارد."),
    ("02-ph-poost.md", "## ۲-۳ سه کار اسیدیته", SVG + "epiderm-va-anzimha.svg",
     "گرادیان pH از لایه‌های زنده (≈ ۷٫۴) تا سطح لایهٔ شاخی (≈ ۴٫۵ تا ۵) و آنزیم‌های وابسته به pH که سد، پوسته‌ریزی و میکروبیوم را می‌سازند."),
    ("03-ph-moo.md", "## ۳-۲ بار سطحی و نقطهٔ ایزوالکتریک", SVG + "moo-bar-sathi-iep.svg",
     "بار سطحی مو بر حسب pH: زیر نقطهٔ ایزوالکتریک (≈ ۳٫۷) مثبت، در ناحیهٔ مراقبت کمی منفی، در قلیا منفی و متورم."),
    ("04-baferha.md", "## ۴-۲ ظرفیت بافری", SVG + "monhani-titrasion-bafer.svg",
     "منحنی تیتراسیون شماتیک اسید استیک: ناحیهٔ بافری pKa ± ۱ که در آن افزودن باز، pH را کم جابه‌جا می‌کند."),
    ("04-baferha.md", "## ۴-۴ جفت‌های بافر مجاز در محصولات مراقبتی", SVG + "joftha-ye-bafer.svg",
     "جفت‌های بافر رایج محصولات مراقبتی با pKa، بازهٔ کار و یادداشت انتخاب (مقادیر مرجع در ۲۵ درجه)."),
    ("06-andazegiri.md", "## ۶-۲ الکترود شیشه‌ای ترکیبی در دو خط", SVG + "anatomi-elektrod-ph.svg",
     "آناتومی الکترود شیشه‌ای ترکیبی (شماتیک)، معیارهای پذیرش کالیبراسیون و خطاهای رایج اندازه‌گیری."),
    ("06-andazegiri.md", "## ۶-۵ اندازه‌گیری انواع محصول", SVG + "ravesh-andazegiri-anva.svg",
     "روش اندازه‌گیری pH بر حسب نوع محصول: محلول آبی، امولسیون O/W، W/O و بی‌آب، الکلی و پودر؛ روش همیشه همراه عدد گزارش می‌شود."),
    ("07-ph-va-mavad-faal.md", "## ۷-۱ چارچوب", SVG + "panjereh-ph-mavad-faal.svg",
     "پنجرهٔ pH مواد فعال رایج در برابر ناحیهٔ آسایش پوست (آموزشی)؛ ویتامین C خالص و نیاسینامید تقاطع مشترک ندارند."),
    ("07-ph-va-mavad-faal.md", "## ۷-۵ آلفا و بتا هیدروکسی اسیدها (مقدمهٔ فصل ۱۰)", SVG + "asid-azad-aha.svg",
     "درصد اسید آزاد (غیریونیزه) سالیسیلیک، گلیکولیک و سوربیک بر حسب pH طبق معادلهٔ هندرسون–هاسلباخ."),
    ("08-ph-surfaktant-polimer.md", "## ۸-۲ پلیمرهای قوام‌دهنده", SVG + "khonsasazi-karbomer.svg",
     "خنثی‌سازی کاربومر: ویسکوزیتهٔ نسبی بر حسب pH (شماتیک) و مقدار تقریبی خنثی‌ساز به ازای هر گرم کاربومر طبق دادهٔ فنی تأمین‌کننده."),
    ("10-formoolhaye-asidi.md", "## ۱۰-۱ دسته‌های محصول اسیدی", SVG + "naghsheh-asidi-ghaliayi.svg",
     "نقشهٔ دسته‌های محصول اسیدی و قلیایی روی مقیاس pH؛ محدوده‌های خارج از قلمرو خانگی و سقف ۱۲٫۷."),
    ("12-ranesh-ph.md", "## ۱۲-۱ جهت رانش، علت را لو می‌دهد", SVG + "ranesh-ph-zaman.svg",
     "سه سناریوی رانش pH در ۴۰ درجه (شماتیک): اورهٔ بدون بافر رو به بالا، استر و روغن رو به پایین، بافر سیترات پایدار."),
    ("13-kargah-panj-parvandeh.md", "## ۱۳-۰ جدول راهنمای پنج پرونده", SVG + "panj-parvandeh-ph.svg",
     "پنج پروندهٔ مرجع کارگاه: pH هدف، جفت بافر و نقطهٔ مراقبت هر یک (مقادیر آموزشی؛ نیازمند آزمون و پایداری)."),
    ("14-eybyabi-imani-edaa.md", "## ۱۴-۴ ادعاهای مرتبط با pH", SVG + "edaa-ha-ph.svg",
     "ادعاهای مرتبط با pH در سه ستون: قابل‌دفاع، مشروط یا مبهم، ناپذیرفتنی؛ طبق معیارهای مشترک ادعا."),
    ("15-natijegiri.md", "## ۱۵-۱ نقشهٔ تصمیم در ده پرسش", SVG + "naghsheh-tasmim-ph.svg",
     "نقشهٔ تصمیم pH در شش پله: از آب و محل کاربرد تا بافر، اندازه‌گیری و ادعا."),

    # --- 6 photos
    ("06-andazegiri.md", "## ۶-۱ ابزارها", PH + "ph-metr-dar-bashar.jpg",
     "pH‌متر رومیزی با الکترود شیشه‌ای در بشر محلول بافر روی میز آزمایشگاه."),
    ("06-andazegiri.md", "## ۶-۳ کالیبراسیون", PH + "kalibrasion-seh-bafer.jpg",
     "کالیبراسیون pH‌متر با سه بافر رنگی ۴، ۷ و ۱۰ در بشرهای کوچک برچسب‌دار."),
    ("06-andazegiri.md", "## ۶-۷ خطاهای رایج", PH + "navar-va-ph-metr.jpg",
     "نوارهای pH کنار pH‌متر: نوار برای غربالگری، pH‌متر کالیبره برای تصمیم."),
    ("08-ph-surfaktant-polimer.md", "## ۸-۳ امولسیون‌ها و امولسیفایرها", PH + "karbomer-pish-va-pas.jpg",
     "دو بشر ژل کاربومر: پیش از خنثی‌سازی (کدر و روان) و پس از آن (شفاف و غلیظ)."),
    ("05-tanzimkonandeha.md", "## ۵-۷ ایمنی اسیدها و بازهای غلیظ", PH + "botrihaye-asid-baz-imani.jpg",
     "ردیف بطری‌های برچسب‌دار اسید سیتریک، اسید لاکتیک و محلول سود کنار عینک ایمنی و دستکش نیتریل."),
    ("13-kargah-panj-parvandeh.md", "## ۱۳-۸ جدول پایش مشترک", PH + "panj-nemooneh-shenasnameh-ph.jpg",
     "پنج نمونهٔ برچسب‌دار کارگاه (تونیک، سرم، لوسیون، شامپو، کرم) کنار pH‌متر و برگهٔ شناسنامهٔ pH."),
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
