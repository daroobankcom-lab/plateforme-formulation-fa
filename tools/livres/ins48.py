# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + photos) dans les chapitres du livre #48
« ثبت محصول آرایشی و پروندهٔ فنی ». Idempotent."""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/sabt-mahsool-arayeshi-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    ("01-naghsheh-nezamhaye-tanzimgari.md", "## ۱-۲ منطق مشترک", SVG + "manteq-moshtarak-nezamha.svg",
     "منطق مشترک نظام‌های تنظیم‌گری در پنج ستون: تعریف و طبقه، شخص مسئول، پروندهٔ محصول، ایمنی و ادعا، ثبت و پایش."),
    ("01-naghsheh-nezamhaye-tanzimgari.md", "## ۱-۸ جدول مقایسه", SVG + "pish-taeed-ya-ettela.svg",
     "پیش‌تأیید یا اطلاع‌رسانی: شش نظام (اروپا، ایران، آمریکا، GSO، ترکیه، چین) با سازوکار، الزام پیش از عرضه، سامانه و مبنای GMP."),
    ("02-tarif-mahsool-marzi.md", "## ۲-۷ درخت تصمیم", SVG + "derakht-tasmim-marzi.svg",
     "درخت تصمیم طبقه‌بندی: ادعای درمانی → دارو/OTC؛ هدف ضدمیکروبی سطح/دست → بیوساید؛ اثر مکانیکی با هدف پزشکی → تجهیز؛ در غیر این صورت آرایشی."),
    ("03-naghshha-masooliyatha.md", "## ۳-۴ جدول نقش‌ها", SVG + "naghsheh-naghshha.svg",
     "نقشهٔ نقش‌ها: صاحب پروانه/RP، مسئول فنی/ارزیاب، تولیدکنندهٔ قراردادی و واردکننده/توزیع‌کننده با وظایف کلیدی هر یک."),
    ("04-parvandeh-pif.md", "## ۴-۲ پنج بخش PIF", SVG + "sakhtar-pif.svg",
     "ساختار PIF: پنج بخش مادهٔ ۱۱ و تقسیم گزارش ایمنی به بخش A (ده قلم داده) و بخش B (چهار قلم ارزیابی و امضا)."),
    ("05-formul-mavad-dar-parvandeh.md", "## ۵-۲ فهرست‌های اروپا", SVG + "shesh-darvazeh-mavad.svg",
     "شش دروازهٔ بررسی هر ماده: پیوست‌های II (ممنوع)، III (محدود)، IV (رنگ)، V (نگه‌دارنده)، VI (فیلتر UV) و فهرست مرجع ایران."),
    ("06-arzyabi-imeni-cpsr.md", "## ۶-۴ محاسبهٔ SED و MoS", SVG + "jaryan-sed-mos.svg",
     "از مقدار مصرف تا حاشیهٔ ایمنی: مقدار مصرف × ضریب نگهداری × غلظت × جذب پوستی ÷ وزن بدن = SED؛ MoS = NOAEL ÷ SED."),
    ("07-azmoonhaye-elzami.md", "## ۷-۱ نقشهٔ آزمون‌ها", SVG + "naghsheh-azmoonha.svg",
     "نقشهٔ آزمون‌های پرونده: پایداری، سازگاری بسته، ISO 11930، ISO 17516، فلزات، پچ تست، چشمی، SPF/UVA و اثبات ادعا با جای هر گزارش در PIF."),
    ("07-azmoonhaye-elzami.md", "## ۷-۸ زمان‌بندی واقع‌بینانه", SVG + "barnameh-16-hafteh.svg",
     "برنامهٔ ۱۶ هفته‌ای آزمون‌ها (نمونهٔ آموزشی): پایداری سه‌ماهه مسیر بحرانی است و هر تغییر فرمول آن را از نو آغاز می‌کند."),
    ("08-gmp-dar-parvandeh.md", "## ۸-۴ تولید قراردادی", SVG + "gmp-dar-parvandeh-gharardad.svg",
     "GMP در پرونده: مدارک دوطرفهٔ برند و تولیدکنندهٔ قراردادی — فرمول و آرت‌ورک و معیارها در برابر بیانیهٔ ISO 22716، BR، CoA و نمونهٔ بایگانی."),
    ("09-barchasb-edaa-marja.md", "## ۹-۱ عناصر الزامی برچسب", SVG + "barchasb-noh-onsor-edaa.svg",
     "برچسب از نگاه مرجع: نه عنصر الزامی روی بستهٔ نمونه و پنج قاعدهٔ ادعا (واژگان ممنوع، شش معیار، «بدون X»، طبیعی/هیپوآلرژنیک، گردش آرت‌ورک)."),
    ("10-marahel-sabt-iran.md", "## ۱۰-۱ نقشهٔ کلی", SVG + "seh-layeh-parvaneh-iran.svg",
     "سه لایهٔ پروانه در ایران (واحد، شخص، محصول) و گردش پنج‌مرحله‌ای پرونده از ارسال در سامانه تا ثبت بچ و عرضه (طرح کلی؛ نسخهٔ جاری مرجع ملاک است)."),
    ("11-bazarhaye-saderati.md", "## ۱۱-۷ جدول تطبیق مدارک", SVG + "yek-parvandeh-chand-bazar.svg",
     "یک پرونده، چند بازار: تطبیق شخص مقیم، ثبت، ایمنی، آزمایش حیوانی، برچسب، ادعا و مهلت SUE در اروپا، آمریکا، GSO و چین."),
    ("12-payesh-pas-az-arzeh.md", "## ۱۲-۲ روال دریافت", SVG + "jaryan-cosmetovigilance.svg",
     "جریان کازمتوویژیلانس در پنج ایستگاه (دریافت، طبقه‌بندی، علیت، بررسی، گزارش و CAPA) و سه سطح پاسخ تا فراخوان."),
    ("13-kargah-panj-parvandeh.md", "## ۱۳-۰ جدول راهنمای", SVG + "panj-parvandeh-sabt.svg",
     "پنج پروندهٔ ثبت کارگاه: بازار هدف، نقطهٔ شکست و مدرک نجات‌دهندهٔ هر یک (نمونه‌های آموزشی)."),
    ("15-natijegiri.md", "## ۱۵-۱ ده پرسش", SVG + "naghsheh-tasmim-dah-porsesh-sabt.svg",
     "نقشهٔ تصمیم در ده پرسش پیش از هر پرونده؛ هر پاسخ منفی به فصل مربوط برمی‌گردد."),

    # --- photos
    ("04-parvandeh-pif.md", "## ۴-۵ ساختار پیشنهادی پوشه", PH + "pooshe-pif-miz-kar.jpg",
     "پوشهٔ فیزیکی PIF با جداکننده‌های رنگی پنج بخش، فهرست مدارک نسخه‌دار روی جلد و نمونهٔ محصول کنار آن."),
    ("07-azmoonhaye-elzami.md", "## ۷-۲ پایداری", PH + "gharabat-payedari-bastehaye-nahayi.jpg",
     "محفظهٔ پایداری ۴۰ درجه با تیوب‌ها و بطری‌های بستهٔ نهایی، برچسب تاریخ و نقطهٔ زمانی روی هر نمونه."),
    ("09-barchasb-edaa-marja.md", "## ۹-۷ گردش تأیید آرت‌ورک", PH + "artwork-barchasb-bazbini.jpg",
     "پروف چاپی آرت‌ورک برچسب روی میز بازبینی با ذره‌بین، خودکار قرمز و چک‌لیست عناصر الزامی."),
    ("10-marahel-sabt-iran.md", "## ۱۰-۴ پروانهٔ بهداشتی ساخت", PH + "madarek-parvandeh-sabt.jpg",
     "دستهٔ مدارک پروندهٔ پروانهٔ ساخت: فرم‌ها، گزارش‌های آزمون صحافی‌شده، پوشهٔ CoA و نمونهٔ محصول آمادهٔ ارسال."),
    ("12-payesh-pas-az-arzeh.md", "## ۱۲-۵ فراخوان", PH + "gharantineh-farakhan.jpg",
     "قفسهٔ قرنطینهٔ محصول بازگشتی از فراخوان: کارتن‌های برچسب‌خوردهٔ قرمز با شمارهٔ بچ و برگهٔ شمارش."),
    ("13-kargah-panj-parvandeh.md", "## ۱۳-۵ پروندهٔ ۴", PH + "serum-vitamin-c-airless.jpg",
     "دو نمونهٔ سرم ویتامین C پس از سه ماه پایداری: بطری شیشه‌ای با قطره‌چکان نارنجی‌شده در برابر بستهٔ ایرلس تیره با محتوای کم‌رنگ."),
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
