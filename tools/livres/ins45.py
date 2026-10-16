# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #45
« ارزیابی حسی و آزمون‌های پایداری ». Idempotent."""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/arzyabi-hessi-paedari-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    ("01-chera-besanjim.md", "## ۱-۳ از صفت تا عدد", SVG + "az-sefat-ta-adad.svg",
     "از صفت تا عدد در پنج گام: تعریف ویژگی، روش، معیار پیش از آزمون و گزارش قابل‌بازسازی؛ «بافت خوب» بدون این زنجیره، نظر است."),
    ("02-elm-hes.md", "## ۲-۱ گیرنده‌های لمس", SVG + "girandehaye-lams.svg",
     "گیرنده‌های لمس و دما (مرکل، مایسنر، پاچینی، روفینی، TRPM8، TRPV1) و ویژگی حسی محصول که هر یک می‌سازد."),
    ("02-elm-hes.md", "## ۲-۳ اصطکاک و تریبولوژی پوست", SVG + "monhani-stribeck.svg",
     "منحنی استرایبک (شماتیک): سه ناحیهٔ مرزی، مخلوط و هیدرودینامیک و ترجمهٔ حسی هر یک برای محصول روی پوست."),
    ("03-vazhegan-hessi.md", "## ۳-۲ ساختار سه‌مرحله‌ای", SVG + "vazhehnameh-seh-marhaleh.svg",
     "واژه‌نامهٔ حسی سه‌مرحله‌ای محصولات پوست: ۲۴ ویژگی پیش، حین و پس از کاربرد."),
    ("04-panel-amoozeshdideh.md", "## ۴-۲ انتخاب: غربالگری", SVG + "khat-tolid-panel.svg",
     "از داوطلب تا پانل معتبر در پنج مرحله: غربال، آموزش، اعتبارسنجی، اجرا و پایش (ISO 8586 و ISO 11132)."),
    ("04-panel-amoozeshdideh.md", "## ۴-۵ تحلیل توصیفی کمّی", SVG + "radar-qda.svg",
     "نمودار رادار پروفایل QDA دو نمونهٔ آموزشی: لوسیون سبک در برابر کرم غنی؛ رادار شدت را نشان می‌دهد، نه برتری را."),
    ("05-azmoon-tamayoz-tarjih.md", "## ۵-۱ درخت انتخاب آزمون", SVG + "derakht-entekhab-azmoon.svg",
     "درخت انتخاب آزمون حسی: چهار پرسش (فرق دارد؟ در چه؟ چقدر؟ می‌پسندند؟) و خانوادهٔ روش، ارزیاب و n هر یک."),
    ("06-sanjesh-dastgahi.md", "## ۶-۱ نقشهٔ دستگاه", SVG + "naghsheh-dastgah-hes.svg",
     "نقشهٔ دستگاه ↔ حس: برای هر ویژگی حسی، دستگاه، شرایط و بازهٔ همبستگی گزارش‌شده در ادبیات (آموزشی)."),
    ("06-sanjesh-dastgahi.md", "## ۶-۲ رئولوژی به زبان حس", SVG + "monhani-jaryan-hessi.svg",
     "منحنی جریان سه محصول (شماتیک) و نرخ برش هر مرحلهٔ حسی: ظاهر، برداشتن، پخش؛ یک عدد ویسکوزیته یک نقطه است."),
    ("08-paedari-chist.md", "## ۸-۲ شش خانوادهٔ ناپایداری", SVG + "shesh-khanevadeh-napaedari.svg",
     "شش خانوادهٔ ناپایداری: فیزیکی، شیمیایی، میکروبی، حسی، بسته و عملکردی."),
    ("09-tarrahi-barnameh-paedari.md", "## ۹-۳ ایستگاه‌ها و نقاط زمانی", SVG + "istgahha-noghat-paedari.svg",
     "ایستگاه‌ها و نقاط زمانی برنامهٔ تأیید پایداری (آموزشی، بر پایهٔ ISO/TR 18811 و راهنمای Cosmetics Europe 2004)."),
    ("10-azmoonhaye-vizheh.md", "## ۱۰-۱ نورپایداری", SVG + "zendegi-mahsool.svg",
     "زندگی محصول از کارخانه تا حمام: هر آزمون ویژه یک مرحله از این مسیر را شبیه‌سازی می‌کند."),
    ("11-paedari-shimiayi-tahlili.md", "## ۱۱-۳ شاخص‌های اکسیداسیون لیپید", SVG + "pv-av-zaman.svg",
     "عدد پراکسید و آنیزیدین در زمان (شماتیک): PV بالا می‌رود و می‌افتد، AV دیرتر و پایدار بالا می‌رود؛ فقط با هر دو می‌توان خواند."),
    ("12-az-dadeh-ta-omr-mofid.md", "## ۱۲-۳ Q10 و آرنیوس", SVG + "q10-omr-mofid.svg",
     "Q10 و منطق عمر مفید: معادل ۲۵ درجهٔ یک، سه و شش ماه ۴۰ درجه برای Q10 دو و سه؛ ضعیف‌ترین حلقه، گرد به پایین، قاعدهٔ برچسب."),
    ("13-kargah-panj-parvandeh.md", "## ۱۳-۰ جدول راهنمای پنج پرونده", SVG + "panj-parvandeh-paedari.svg",
     "پنج پروندهٔ مرجع کارگاه: بسته، پارامتر حیاتی، نتیجهٔ برنامه و اقدام اصلاحی (مقادیر آموزشی)."),
    ("15-natijegiri.md", "## ۱۵-۱ نقشهٔ تصمیم در ده پرسش", SVG + "naghsheh-tasmim-sanjesh.svg",
     "نقشهٔ تصمیم سنجش در شش پله: از پرسش و معیار تا تصمیم، ادعا و پرونده."),

    # --- 6 photos
    ("04-panel-amoozeshdideh.md", "## ۴-۶ طراحی جلسهٔ ارزیابی پوست", PH + "otagh-panel-hessi.jpg",
     "اتاقک ارزیابی حسی: نور خنثی، نمونه‌های کدگذاری‌شدهٔ سه‌رقمی، برگهٔ امتیاز و آب برای پاک‌سازی حس."),
    ("06-sanjesh-dastgahi.md", "## ۶-۳ تحلیل‌گر بافت", PH + "tahlilgar-baft-va-reometr.jpg",
     "تحلیل‌گر بافت با پروب استوانه‌ای در ظرف کرم و رئومتر مخروط-صفحه روی میز آزمایشگاه."),
    ("09-tarrahi-barnameh-paedari.md", "## ۹-۶ نمونه، بسته و تعداد", PH + "istgahhaye-paedari.jpg",
     "ایستگاه‌های پایداری: اتاقک اقلیمی با نمونه‌های برچسب‌دار در بستهٔ نهایی، یخچال مرجع و دما-رطوبت‌سنج."),
    ("10-azmoonhaye-vizheh.md", "## ۱۰-۲ انجماد-ذوب و سرما", PH + "noorpaedari-ba-control-tarik.jpg",
     "آزمون نورپایداری: بطری‌های ژل شوینده زیر لامپ روز در کنار نمونه‌های پیچیده در فویل به‌عنوان کنترل تاریک؛ لوکس‌متر روی میز."),
    ("11-paedari-shimiayi-tahlili.md", "## ۱۱-۴ رنگ", PH + "titrasion-adad-peroksid.jpg",
     "تیتراسیون عدد پراکسید (ISO 3960): بورت، ارلن با نقطهٔ پایانی نشاسته و بطری کهربایی روغن سرم."),
    ("13-kargah-panj-parvandeh.md", "## ۱۳-۱ شش الزام ثابت برای همهٔ پرونده‌ها", PH + "panj-nemooneh-kargah-paedari.jpg",
     "پنج نمونهٔ کارگاه (کرم روز ایرلس، ژل شوینده، نرم‌کنندهٔ مو، روغن سرم، بالم لب) کنار برگهٔ ثبت پایداری، pH‌متر و دماسنج."),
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
