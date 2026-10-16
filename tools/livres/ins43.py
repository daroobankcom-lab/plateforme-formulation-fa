# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #43
« نگه‌دارنده‌ها: انتخاب، غلظت و ایمنی ». Idempotent.
Chaque entree = (fichier, titre d'ancrage, image, legende).
"""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/negahdarandeha-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    # --- 16 figures SVG -------------------------------------------------------------
    ("01-chera-negahdarande.md", "## ۱-۲ چرا بدون آن نمی‌شود: زنجیرهٔ آلودگی",
     SVG + "zanjireh-aloodegi.svg",
     "زنجیرهٔ آلودگی از مواد اولیه و تولید تا بسته و مصرف؛ نگه‌دارنده برای مرحلهٔ مصرف است، نه جبران تولید آلوده."),
    ("02-mikrobiolozhi-mahsool.md", "## ۲-۲ پنج میکروارگانیسم آزمون چالش",
     SVG + "panj-soyeh-iso11930.svg",
     "پنج سویهٔ استاندارد آزمون چالش ISO 11930 با شمارهٔ کلکسیون، گروه و دلیل حضور هر یک."),
    ("03-avamel-dakheli-khareji.md", "## ۳-۸ فناوری مانع‌های چندگانه (Hurdle)",
     SVG + "manehaye-chandganeh.svg",
     "فناوری مانع‌های چندگانه (شماتیک): aw، pH، کیلیت‌کننده، بسته و نگه‌دارنده؛ هر مانع کوچک، دوز لازم را کم می‌کند."),
    ("04-shimi-asar-zeddemikrobi.md", "## ۴-۲ pKa و شکل فعال اسیدهای ضعیف",
     SVG + "pka-shekl-faal.svg",
     "درصد شکل فعال (غیریونیزه) اسید بنزوئیک، سوربیک و دهیدرواستیک بر حسب pH طبق معادلهٔ هندرسون–هاسلباخ."),
    ("05-asidhaye-ali.md", "## ۵-۶ جدول عملیاتی: کدام اسید، کدام فرمول",
     SVG + "asidhaye-ali.svg",
     "اسیدهای آلی در یک نگاه: pKa، pH کار، نقطهٔ قوت و ملاحظهٔ هر یک (مقادیر آموزشی)."),
    ("06-alkolha-glikolha.md", "## ۶-۶ طراحی با این خانواده: الگوهای رایج",
     SVG + "alkolha-glikolha.svg",
     "خانوادهٔ الکل‌ها و گلیکول‌ها: فنوکسی‌اتانول، بنزیل الکل، هگزان‌دیول، کاپریلیل گلیکول و اتانول؛ ستون‌های pH-مستقل."),
    ("07-khanevadehaye-pormonaghesheh.md", "## ۷-۶ چگونه دربارهٔ این خانواده‌ها تصمیم بگیریم",
     SVG + "khanevadehaye-pormonaghesheh.svg",
     "خانواده‌های پرمناقشه: وضعیت قانونی اتحادیهٔ اروپا (آموزشی) در برابر پروفایل نسبی حساسیت تماسی بر پایهٔ داده‌های ESSCA."),
    ("08-chandkarehha.md", "## ۸-۸ طراحی سامانهٔ «نگه‌دارندهٔ کم» با چندکاره‌ها",
     SVG + "chandkarehha-taghviat.svg",
     "چندکاره‌ها و تقویت‌کننده‌ها پیرامون ستون سامانه: کیلیت‌کننده، اتیل‌هگزیل‌گلیسرین، HAP، گلیسریل کاپریلات، aw و pH، CHA."),
    ("09-asar-formool-bar-karayi.md", "## ۹-۱ نقشهٔ پنج «دزد» کارایی",
     SVG + "panj-dozd-karayi.svg",
     "پنج دزد کارایی نگه‌دارنده: روغن (تقسیم فاز)، میسل، پلیمر و پروتئین، ذرات جامد، pH و عصاره."),
    ("09-asar-formool-bar-karayi.md", "## ۹-۹ برگهٔ پیش‌بینی بار نگه‌دارنده",
     SVG + "bargeh-pishbini-bar.svg",
     "برگهٔ پیش‌بینی بار نگه‌دارنده: هشت عامل با امتیاز ۰ تا ۳ و سه ناحیهٔ تصمیم (استاندارد، تقویت‌شده، بازطراحی)."),
    ("10-tarrahi-samaneh-tarkibi.md", "## ۱۰-۸ شش الگوی مرجع",
     SVG + "haft-gam-tarrahi.svg",
     "هفت گام طراحی سامانهٔ نگه‌دارنده: محدودیت‌ها، زمین بازی، پیش‌بینی بار، ستون ضد گرم‌منفی، شریک ضدقارچ، تقویت‌کننده، سازگاری."),
    ("11-azmoon-chalesh.md", "## ۱۱-۳ معیارهای پذیرش",
     SVG + "iso11930-meyarha.svg",
     "آزمون چالش ISO 11930: تلقیح روز صفر، نقاط زمانی ۷، ۱۴ و ۲۸ و معیار A برای باکتری‌ها، کاندیدا و آسپرژیلوس."),
    ("12-paedari-shimiayi-basteh.md", "## ۱۲-۱ مسیرهای افت",
     SVG + "masirhaye-oft.svg",
     "پنج مسیر افت نگه‌دارنده در طول عمر محصول: هیدرولیز، تبخیر، اکسیداسیون، جذب به بسته و تجزیهٔ زیستی."),
    ("13-kargah-panj-samaneh.md", "## ۱۳-۰ جدول راهنمای پنج سامانه",
     SVG + "panj-samaneh.svg",
     "پنج سامانهٔ مرجع کارگاه: pH هدف، اجزا با درصد و نقطهٔ مراقبت هر یک (مقادیر آموزشی؛ نیازمند آزمون چالش)."),
    ("14-mogharrarat-imani-edaa.md", "## ۱۴-۲ چگونه سقف تعیین می‌شود: حاشیهٔ ایمنی",
     SVG + "mos-va-edaa.svg",
     "حاشیهٔ ایمنی (NOAEL، SED، MoS ≥ ۱۰۰) و ارزیابی ادعاهای «بدون …» طبق معیارهای مشترک ادعا."),
    ("15-natijegiri.md", "## ۱۵-۱ نقشهٔ تصمیم در ده پرسش",
     SVG + "naghsheh-tasmim.svg",
     "نقشهٔ تصمیم انتخاب نگه‌دارنده در شش پله: از آب و محدودیت‌ها تا برچسب و ادعا."),

    # --- 6 photos -------------------------------------------------------------------
    ("02-mikrobiolozhi-mahsool.md", "## ۲-۷ آنچه در گزارش میکروبی می‌خوانید",
     PH + "petri-va-shomaresh.jpg",
     "پلیت‌های پتری با کلنی‌های باکتری و کپک کنار شمارشگر کلنی؛ شمارش cfu پایهٔ هر گزارش میکروبی است."),
    ("04-shimi-asar-zeddemikrobi.md", "## ۴-۲ pKa و شکل فعال اسیدهای ضعیف",
     PH + "ph-metr-va-asid.jpg",
     "pH‌متر رومیزی و بشر محلول سوربات پتاسیم روی میز آزمایشگاه؛ pH، شکل فعال اسید را تعیین می‌کند."),
    ("10-tarrahi-samaneh-tarkibi.md", "## ۱۰-۱۰ ترتیب افزودن",
     PH + "tarazoo-va-negahdarandeha.jpg",
     "ترازوی دقیق و ظرف‌های برچسب‌دار فنوکسی‌اتانول، سوربات پتاسیم و EDTA؛ توزین دقیق و ترتیب افزودن."),
    ("11-azmoon-chalesh.md", "## ۱۱-۲ طرح آزمون ISO 11930",
     PH + "hood-va-talghih.jpg",
     "هود میکروبیولوژی با لوله‌های نمونه، پیپت و پلیت‌ها؛ تلقیح نمونه برای آزمون چالش."),
    ("12-paedari-shimiayi-basteh.md", "## ۱۲-۴ سازگاری با بسته",
     PH + "basteh-ha-va-hplc.jpg",
     "سه بسته (ایرلس، لولهٔ پلاستیکی، شیشه) و ویال‌های HPLC کنار آون ۴۰ درجه؛ پایش غلظت نگه‌دارنده در زمان."),
    ("13-kargah-panj-samaneh.md", "## ۱۳-۸ جدول پایش مشترک",
     PH + "panj-nemooneh-va-shenasnameh.jpg",
     "پنج نمونهٔ برچسب‌دار کارگاه (لوسیون، کرم، شامپو، ژل، ماسک) روی میز کنار برگهٔ شناسنامهٔ سامانهٔ نگه‌دارنده."),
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
