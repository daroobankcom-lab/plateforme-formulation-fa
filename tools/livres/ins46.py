# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #46
« خواندن فهرست مواد اولیه (INCI) ». Idempotent."""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/khandan-fehrest-inci-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    ("01-inci-chist.md", "## ۱-۴ چهار نام برای یک م", SVG + "chahar-nam-yek-madeh.svg",
     "چهار نام برای یک ماده: نام تجاری، INCI، شیمیایی (IUPAC/CAS) و رایج؛ فقط نام INCI روی فهرست مواد می‌نشیند."),
    ("02-ghavaed-barchasb.md", "## ۲-۲ قاعدهٔ ۱٪", SVG + "kalbod-shenasi-barchasb.svg",
     "کالبدشناسی یک برچسب اروپایی (نمونهٔ آموزشی): بالای مرز ۱٪ ترتیب نزولی واقعی، مرز با نگه‌دارنده، زیر مرز ترتیب آزاد، و رنگ‌ها و آلرژن‌ها در انتها."),
    ("03-dastoor-zaban-namha.md", "## ۳-۴ پسوندهای گرو", SVG + "dastoor-zaban-yek-nam.svg",
     "دستور زبان یک نام INCI: شش نمونه که به ریشه، گروه عاملی، شمارنده و شکل تجزیه شده‌اند."),
    ("04-ab-halal-emolient.md", "## ۴-۴ از نام به حس و", SVG + "teyf-emolienthaa.svg",
     "طیف امولینت‌ها از نام (شماتیک): از فرّارهای سبک (Isododecane) تا بسته‌کننده‌های سنگین (Petrolatum)؛ جایگاه نسبی آموزشی است."),
    ("05-surfaktant-emulsifier.md", "## ۵-۲ سورفکتانت‌", SVG + "bar-surfaktant-az-nam.svg",
     "بار سورفکتانت از پسوند نام: آنیونی، آمفوتری، غیریونی، کاتیونی و صابون؛ بار، سازگاری و ملایمت نسبی را پیش‌بینی می‌کند."),
    ("05-surfaktant-emulsifier.md", "## ۵-۴ عدد PEG و قاع", SVG + "hlb-az-adad-peg.svg",
     "HLB از عدد PEG (منحنی گریفین برای الکل C16، آموزشی): n کوچک چربی‌دوست و n بزرگ آب‌دوست؛ عدد، آب‌دوستی را می‌گوید نه درصد را."),
    ("06-ghavam-ph-kilat-negahdarande.md", "## ۶-۳ تنظیم‌", SVG + "khandan-ph-az-namha.svg",
     "خواندن pH تقریبی از نام‌ها: نگه‌دارندهٔ اسیدی، خنثی‌ساز، صابون و رنگ مو هر یک ناحیه‌ای از محور pH را نشان می‌دهند؛ حدس است، اندازه‌گیری نیست."),
    ("07-mavad-faal.md", "## ۷-۱ درخت مشتقات ویتام", SVG + "derakht-vitamin-c.svg",
     "درخت مشتقات ویتامین C: پنج نام INCI رایج با ویژگی حلالیت، پایداری و بازهٔ کاربرد؛ حجم شواهد نسبی آموزشی است."),
    ("08-filter-rang-atr.md", "## ۸-۱ فیلترهای UV: نام ", SVG + "filterhaye-uv-teyf.svg",
     "فیلترهای UV و ناحیهٔ طیف (شماتیک): فیلترهای UVB، UVA و پهن‌طیف؛ SPF و نماد UVA فقط از آزمون ISO 24444/24443 می‌آیند."),
    ("09-khandan-jaygah.md", "## ۹-۱ منحنی غلظت–ترت", SVG + "monhani-ghelzat-tartib.svg",
     "منحنی غلظت–ترتیب برای کرم نمونهٔ فصل ۱۲ (محور لگاریتمی): سقوط نمایی غلظت، لنگر فنوکسی‌اتانول و ناحیهٔ ≤ ۱٪ با ترتیب آزاد."),
    ("10-edaahaye-bedoon-tabiei.md", "## ۱۰-۲ جدول راست", SVG + "bedoon-x-ba-y.svg",
     "«بدون X» یعنی «با Y»: برای شش ادعای رایج، جایگزینی که پشت بسته می‌نشیند و پرسش درستی که باید پرسید."),
    ("10-edaahaye-bedoon-tabiei.md", "## ۱۰-۳ «طبیعی» و ", SVG + "tabiei-seh-mana.svg",
     "«طبیعی» در سه معنا: شاخص محاسباتی ISO 16128، گواهی COSMOS/NATRUE با لوگو و شماره، و واژهٔ بازاریابی بدون تعریف."),
    ("11-imani-az-fehrest.md", "## ۱۱-۱ خطر در برابر ", SVG + "khatar-risk-fehrest.svg",
     "خطر، مواجهه، ریسک و فهرست: فهرست مواد حضور را می‌گوید، نه دوز و نه ریسک؛ MoS ≥ ۱۰۰ معیار پذیرش ارزیابی ایمنی است."),
    ("12-inci-baraye-formulator.md", "## ۱۲-۱ گردش کار ه", SVG + "gardesh-kar-formul-ta-barchasb.svg",
     "از فرمول تا برچسب در هفت گام: اعلامیه‌ها، شکستن مواد مرکب، جمع هم‌نام‌ها، مرتب‌سازی، تطبیق نام، نسخهٔ بازار و شناسنامهٔ برچسب."),
    ("13-kargah-panj-barchasb.md", "## ۱۳-۰ جدول راهنما", SVG + "panj-barchasb-marja.svg",
     "پنج برچسب مرجع کارگاه: لنگر، درس خواندن و درس نوشتن هر پرونده (مقادیر آموزشی)."),
    ("15-natijegiri.md", "## ۱۵-۱ نقشهٔ خواندن در د", SVG + "naghsheh-dah-porsesh.svg",
     "نقشهٔ خواندن فهرست در ده پرسش: از پایه و ساختار تا قانون، تناقض و تصمیم."),

    # --- 6 photos
    ("02-ghavaed-barchasb.md", "## ۲-۶ سایر عناصر الز", PH + "posht-basteh-barchasb-inci.jpg",
     "پشت یک بستهٔ کرم با فهرست مواد INCI، نماد PAO، شمارهٔ بچ و مقدار اسمی، زیر ذره‌بین روی میز کار."),
    ("03-dastoor-zaban-namha.md", "## ۳-۲ نام‌های گیا", PH + "giyahan-va-nam-latin.jpg",
     "مواد اولیهٔ گیاهی (دانهٔ آرگان، کرهٔ شی، برگ آلوئه، گل رز) هر یک با برچسب کاغذی نام لاتین لینه‌ای و اندام گیاهی."),
    ("06-ghavam-ph-kilat-negahdarande.md", "## ۶-۶ نگه‌دا", PH + "negahdarandeha-va-ph-metr.jpg",
     "بطری‌های نگه‌دارندهٔ آزمایشگاهی با برچسب INCI (Phenoxyethanol، Sodium Benzoate، Benzyl Alcohol) کنار pH‌متر و نوار pH."),
    ("09-khandan-jaygah.md", "## ۹-۳ یک برآورد نمونه", PH + "fehrest-ba-khatkeshi-yek-darsad.jpg",
     "فهرست مواد چاپ‌شده روی کاغذ با خط‌کشی دستی مرز ۱٪ زیر فنوکسی‌اتانول و یادداشت بازه‌های برآوردی در حاشیه."),
    ("12-inci-baraye-formulator.md", "## ۱۲-۴ مثال کامل:", PH + "safheh-gostardeh-mohasebeh-barchasb.jpg",
     "میز فرمولاتور: صفحهٔ گستردهٔ محاسبهٔ برچسب روی نمایشگر، اعلامیه‌های INCI تأمین‌کنندگان، ماشین‌حساب و نمونهٔ کرم."),
    ("13-kargah-panj-barchasb.md", "## ۱۳-۱ شش الزام ثا", PH + "panj-mahsool-kargah-inci.jpg",
     "پنج محصول کارگاه (کرم روز، شامپو، سرم ویتامین C در بطری کهربایی، ضدآفتاب، بالم لب) کنار برگهٔ شناسنامهٔ برچسب و ذره‌بین."),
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
