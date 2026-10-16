# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #29."""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/kerm-powder-pooshesh-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"


PLAN = [
    ("01-kerm-powder-panj-porsesh.md", "## ۱-۲", "after-heading", SVG + "posto-laye-arayesh.svg",
     "لایه‌های پوست و سرنوشت لایهٔ آرایش: پوشش در سطح می‌ماند و هر عامل سطحی، آن را تغییر می‌دهد."),
    ("02-rang-tehrang-pooshesh.md", "## ۲-۱", "after-heading", SVG + "se-mehvar-rang.svg",
     "سه محور توصیف رنگ پوست: روشنی، ته‌رنگ و اشباع؛ دو پرسش مستقل با دو تصمیم فرمولی جدا."),
    ("02-rang-tehrang-pooshesh.md", "## ۲-۴", "after-heading", SVG + "jadval-ita-toon.svg",
     "جدول ITA و اقدام فرمولی متناظر در انتخاب تُن پایه."),
    ("02-rang-tehrang-pooshesh.md", "## خلاصه", "before-summary", PH + "moghayeseh-swatch-toon.jpg",
     "مقایسهٔ سواچ تُن‌ها روی پوست مصنوعی در نور استاندارد و فاصلهٔ بصری هر نمونه. "
     "تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("03-memari-formool-emulsion.md", "## ۳-۱", "after-heading", SVG + "chahar-khanevadeh-memari.svg",
     "چهار خانوادهٔ معماری فرمول و مرزهای pH و نگه‌دارندهٔ هر خانواده."),
    ("03-memari-formool-emulsion.md", "## ۳-۶", "after-heading", SVG + "ph-vinneh-imani.svg",
     "پنجرهٔ pH: مرزهای پوست، کارآمدی نگه‌دارنده و پایداری رنگ‌ها."),
    ("03-memari-formool-emulsion.md", "## خلاصه", "before-summary", PH + "viskoziteh-flooid.jpg",
     "اندازه‌گیری ویسکوزیتهٔ فلوئید کرم پودر با ویسکومتر چرخشی، پیش از تصمیم دربارهٔ رئولوژی. "
     "تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("04-faz-rangi-pigment.md", "## ۴-۲", "after-heading", SVG + "manhani-pooshesh-andazeh-zarreh.svg",
     "منحنی پوشش در برابر اندازهٔ ذره: بازهٔ بهینهٔ پراکندگی و دو ناحیهٔ خطا."),
    ("04-faz-rangi-pigment.md", "## ۴-۳", "after-heading", SVG + "naghsh-tio2-porkonande.svg",
     "نقش TiO2، اکسید روی و پرکننده‌ها در پوشش، شفافیت و حس محصول."),
    ("04-faz-rangi-pigment.md", "## خلاصه", "before-summary", PH + "hammgen-sazi-pigment.jpg",
     "پیش‌پخش و همگن‌سازی پیگمنت در فاز روغن: کنترل نبود گرهٔ رنگی پیش از امولسیون‌سازی. "
     "تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("05-mekanizm-pooshesh.md", "## ۵-۵", "after-heading", SVG + "jadval-zamani-arzyabi.svg",
     "چهار نقطهٔ ثبت در ارزیابی حس و پوشش: ۰ دقیقه، ۳۰ دقیقه، ۲ ساعت و ۸ ساعت."),
    ("05-mekanizm-pooshesh.md", "## خلاصه", "before-summary", PH + "pakhsh-shodegi-post-masnooi.jpg",
     "آزمون پخش‌شدگی روی پوست مصنوعی با مقدار وزن‌شدهٔ ثابت، در مقایسهٔ نمونه و شاهد. "
     "تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("06-mat-ya-derakhshan-charbi.md", "## ۶-۲", "after-heading", SVG + "mekanizm-matkonande.svg",
     "دو مکانیزم مات‌کنندگی: کاهش بازتاب نوری و جذب چربی، و بار پیشنهادی جاذب‌ها."),
    ("07-mandegari-film-charbi.md", "## ۷-۲", "after-heading", SVG + "film-moghavem-charbi.svg",
     "سه ترکیب فیلم و پلاستی‌سایزر و رفتار هر یک در برابر آب، چربی و حرکت پوست."),
    ("08-spf-kerm-powder.md", "## ۸-۱", "after-heading", SVG + "naghsh-spf-kerm-powder.svg",
     "مقدار آزمون در برابر مقدار مصرف روزمره و چهار راهبرد صادقانه برای محصول رنگی با SPF."),
    ("09-post-khosh-charb-mokhtalat-baligh.md", "## ۹-۱", "after-heading", SVG + "chahar-profile-tanzim-formool.svg",
     "چهار پروفایل پوستی و تنظیم متناظر جاذب، آبرسان، سطح پوشش و pH."),
    ("10-post-hassas-aghek.md", "## ۱۰-۲", "after-heading", SVG + "checklist-hazfi-post-hassas.svg",
     "چک‌لیست حذفی هفت‌گامی برای پوست حساس و مستعد آکنه."),
    ("11-mavad-rangi-imani-moghararat.md", "## ۱۱-۵", "after-heading", SVG + "charchoob-mogharati-rangha.svg",
     "چارچوب مقرراتی رنگ‌ها: از فهرست‌های رسمی و ارزیابی ایمنی تا زنجیرهٔ تأمین و برچسب."),
    ("12-kargah-panj-formool-kerm-powder.md", "## ۱۲-۷", "after-heading", SVG + "moghayeseh-panj-formool.svg",
     "مقایسهٔ پنج فرمول کارگاهی: سطح پوشش، حس غالب، ماندگاری و کاربرد."),
    ("12-kargah-panj-formool-kerm-powder.md", "## خلاصه", "before-summary", PH + "basteh-bedoon-barchasb.jpg",
     "بستهٔ بدون برچسب نمونه‌های کارگاهی کرم پودر، آمادهٔ آزمون سواچ و ارزیابی حسی. "
     "تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("13-edaa-barchasb-moghararat.md", "## خلاصه", "before-summary", PH + "arzyabi-hesi-noor-estandard.jpg",
     "ارزیابی حسی کور در نور استاندارد: پایهٔ عملی پروندهٔ ادعا و شرط لازم ادعای مقایسه‌ای. "
     "تصویر شبیه‌سازی‌شدهٔ آموزشی است."),
    ("14-natije-giri.md", "## ۱۴-۲", "after-heading", SVG + "naghsheh-tasmim-kerm-powder.svg",
     "نقشهٔ تصمیم هفت‌گامی انتخاب و ساخت کرم پودر، از پروفایل پوست تا آزمون نهایی."),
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
    else:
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
