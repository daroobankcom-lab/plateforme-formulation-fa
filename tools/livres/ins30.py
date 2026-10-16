# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #29."""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/rimel-mozheh-imani-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"



PLAN = [
    ("01-rimel-mozheh-panj-porsesh.md", "## ۱-۶ آناتومی به‌زبان فرمول", "after-heading", SVG + "charkheh-roshd-mozheh.svg",
     "چرخهٔ رشد مژه در سه فاز و پیامد فرمولی کوتاه‌بودن آن."),
    ("02-cheshm-mozheh-anatomi-marz.md", "## ۲-۱ مژه: ساختاری که با موی سر فرق دارد", "after-heading", SVG + "anatomi-cheshm-labe-pelk.svg",
     "چهار ساختار کلیدی ناحیهٔ چشم: مژه و فولیکول، لبهٔ پلک و غدد "),
    ("02-cheshm-mozheh-anatomi-marz.md", "## ۲-۵ مرزهای pH و تحریک", "after-heading", SVG + "ph-ashk-ph-formool.svg",
     "pH اشک و pH فرمول: بازهٔ کم‌تحریک و دو ناحیهٔ پرخطر."),
    ("03-moomha-sotoon-fiziki.md", "## ۳-۳ نسبت موم به حلال: کلید سختی و نشستن", "after-heading", SVG + "naghsh-moom-halal.svg",
     "نقش موم و حلال در ساختار ریمل و اثر سهم موم بر حس و ماندگاری"),
    ("03-moomha-sotoon-fiziki.md", "## ۳-۱۰ پیام آموزشی", "after-heading", PH + "zob-moom-kargah.jpg",
     "ذوب و ترکیب موم‌ها در کارگاه، پیش از افزودن فاز آب و پیگمنت."),
    ("04-se-memari-rimel.md", "## ۴-۱ نمای کلی سه خانواده", "after-heading", SVG + "se-memari-rimel.svg",
     "سه معماری ریمل: امولسیونی مومی، پلیمری لوله‌شونده و بی‌آب سی"),
    ("04-se-memari-rimel.md", "## ۴-۲ معماری امولسیونی مومی: پایهٔ کلاسیک", "after-heading", SVG + "saboon-esterik-ph.svg",
     "صابون اسید استئاریک، بازهٔ pH قلیایی و مرز راحتی ناحیهٔ چشم."),
    ("05-pigment-rang-nazdik-cheshm.md", "## ۵-۱ خانواده‌های رنگی ریمل", "after-heading", SVG + "charchoob-mogharati-rang-cheshm.svg",
     "چارچوب مقرراتی رنگ نزدیک چشم: از فهرست مجاز و ارزیابی ایمنی "),
    ("06-polimerha-film-mandegari.md", "## ۶-۲ دو خانوادهٔ پلیمر و پیامد هر یک", "after-heading", SVG + "film-polimeri-luleh.svg",
     "پنج پلیمر فیلم‌ساز، رفتار فیلم و محدودیت هر یک."),
    ("07-hajm-bolandi-far.md", "## ۷-۱ حجم: چهار سازوکار و هزینهٔ هر یک", "after-heading", SVG + "fibre-bors-hajm.svg",
     "دو اهرم حجم: الیاف و برس، و نکات ایمنی هر یک."),
    ("07-hajm-bolandi-far.md", "## ۷-۵ اندازه‌گیری صادقانهٔ اثر", "after-heading", SVG + "jadval-chahar-noghte-arzyabi.svg",
     "چهار نقطهٔ ثبت در ارزیابی کارگاهی: ۰ دقیقه، ۳۰ دقیقه، ۲ ساعت"),
    ("07-hajm-bolandi-far.md", "## ۷-۹ پیام آموزشی", "after-heading", PH + "moghayeseh-push-rimel-mozheh-masnooi.jpg",
     "مقایسهٔ پوشش سه فرمول ریمل روی مژهٔ مصنوعی در شرایط ثبت‌شده."),
    ("08-zedab-zedashk-marz-adah.md", "## ۸-۲ آزمون: چه چیزی و چگونه؟", "after-heading", SVG + "arzyabi-zedab-zedashk.svg",
     "پروتکل شش‌گامی ارزیابی ضدآب و ضداشک در کارگاه."),
    ("08-zedab-zedashk-marz-adah.md", "## ۸-۹ پیام آموزشی", "after-heading", PH + "pakhsh-shodegi-pelk-masnooi.jpg",
     "آزمون پخش‌شدگی و پوشش روی برش مصنوعی پلک با مقدار وزن‌شدهٔ ث"),
    ("09-aloodegi-microbi.md", "## ۹-۱ چرا ریمل، پرخطرترین محصول آرایشی است؟", "after-heading", SVG + "charkheh-aloodegi-pao.svg",
     "چرخهٔ آلودگی بستهٔ برس‌دار و سه قاعدهٔ مصرف برای کاهش آن."),
    ("09-aloodegi-microbi.md", "## ۹-۹ پیام آموزشی", "after-heading", PH + "kargah-tehviyeh-dastkesh.jpg",
     "کار در کارگاه رنگ با تهویه، دستکش و محافظ تنفسی، به‌عنوان نم"),
    ("10-post-hassas-cheshm-khoshk-lenz.md", "## ۱۰-۲ فهرست حذفی ناحیهٔ چشم", "after-heading", SVG + "checklist-hazfi-cheshm-hassas.svg",
     "چک‌لیست حذفی هفت‌گامی برای ناحیهٔ چشم حساس."),
    ("11-limozhe-ekstenshen-chasb.md", "## ۱۱-۱ سه خدمت، سه ریسک متفاوت", "after-heading", SVG + "marz-limozhe-chasb.svg",
     "مرز ایمنی خدمات مژه: سازوکار، ریسک اصلی و قاعدهٔ ایمنی هر خد"),
    ("12-kargah-panj-formool-rimel.md", "## ۱۲-۶ جدول مقایسهٔ پنج فرمول", "after-heading", SVG + "moghayeseh-panj-formool-rimel.svg",
     "مقایسهٔ پنج فرمول ریمل: pH هدف، ماندگاری، روش ریموو و کاربرد"),
    ("12-kargah-panj-formool-rimel.md", "## ۱۲-۱۰ پیام آموزشی", "after-heading", PH + "viskoziteh-rimel.jpg",
     "اندازه‌گیری ویسکوزیتهٔ ریمل با ویسکومتر چرخشی، پیش از تصمیم "),
    ("13-edaa-barchasb-moghararat.md", "## ۱۳-۱۰ پیام آموزشی", "after-heading", PH + "basteh-bedoon-barchasb-rimel.jpg",
     "بستهٔ بدون برچسب ریمل و برس، آمادهٔ آزمون سواچ و ارزیابی حسی"),
    ("14-natije-giri.md", "## ۱۴-۲ نقشهٔ تصمیم: از نیاز به فرمول", "after-heading", SVG + "naghsheh-tasmim-entekhab-rimel.svg",
     "نقشهٔ تصمیم هفت‌گامی انتخاب و ساخت ریمل، از اثر هدف تا ایمنی"),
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
