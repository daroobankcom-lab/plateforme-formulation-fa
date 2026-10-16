# -*- coding: utf-8 -*-
"""Insertion des illustrations (16 SVG + 6 photos) dans les chapitres du livre #42
« امولسیون‌ها: پایداری و جداشدگی ». Idempotent.
Chaque entree = (fichier, titre d'ancrage, image, legende).
"""
import os
import sys

ROOT = "/home/user/plateforme-formulation-fa/content/livres/emulsionha-paedari-fa/chapitres"
SVG = "../images/svg/"
PH = "../images/photos/"
PH_NOTE = " تصویر شبیه‌سازی‌شدهٔ آموزشی است."

PLAN = [
    # --- 16 figures SVG -------------------------------------------------------------
    ("01-emulsion-dar-yek-nega.md", "## ۱-۲ چهار نوع اصلی",
     SVG + "chahar-noe-emulsion.svg",
     "چهار نوع اصلی امولسیون (O/W، W/O، W/Si، W/O/W): فاز خارجی، فاز پراکنده و کاربرد."),
    ("02-fizik-sath-moshtarak.md", "## ۲-۵ ویژگی‌های یک فیلم پایدار",
     SVG + "film-va-se-sad.svg",
     "فیلم امولسیفایر بر سطح قطرهٔ روغن و سه سد در برابر جداشدن: دافعهٔ الکترواستاتیک، دافعهٔ فضایی و سد رئولوژیک."),
    ("03-emulsifayerha-hlb.md", "## ۳-۳ ترکیب دو امولسیفایر برای رسیدن به HLB هدف",
     SVG + "meghyas-hlb.svg",
     "مقیاس HLB از ۰ تا ۲۰ با ناحیه‌های کاربرد و نمونهٔ محاسبهٔ HLB مخلوط دو امولسیفایر."),
    ("04-panj-sazokar-napaedari.md", "## ۴-۱ نقشهٔ پنج سازوکار",
     SVG + "panj-sazokar.svg",
     "پنج سازوکار ناپایداری: کرمینگ و رسوب، فلوکولاسیون، کوالسانس، رسیدگی استوالد و وارونگی فاز."),
    ("04-panj-sazokar-napaedari.md", "## ۴-۲ کرمینگ و رسوب",
     SVG + "ghanoon-stokes.svg",
     "قانون استوکس: سرعت نسبی کرمینگ با توان دوم اندازهٔ قطره؛ فلوکولاسیون شعاع مؤثر را چند برابر می‌کند (مقادیر آموزشی)."),
    ("05-faz-roghani.md", "## ۵-۲ طبقه‌بندی روغن‌ها بر پایهٔ قطبیت",
     SVG + "ghotbiat-roghan-hlb.svg",
     "شش گروه روغن بر پایهٔ قطبیت، HLB مورد نیاز تقریبی و ملاحظهٔ هر گروه."),
    ("06-faz-abi.md", "## ۶-۴ پلیمرهای قوام‌دهنده و پایدارکننده",
     SVG + "electrolit-va-polimer.svg",
     "تحمل تقریبی پلیمرهای قوام‌دهنده به الکترولیت و منابع پنهان نمک در فاز آبی."),
    ("07-reolozhi.md", "## ۷-۳ گرانروی در برابر تنش تسلیم",
     SVG + "granravi-vs-tanesh-taslim.svg",
     "گرانروی بالا بدون تنش تسلیم در برابر تنش تسلیم واقعی: چرا لوسیون رقیق می‌تواند پایدارتر از کرم غلیظ باشد."),
    ("07-reolozhi.md", "## ۷-۶ سه منبع ساختار در کرم O/W",
     SVG + "shabakeh-zhel-lamelar.svg",
     "شبکهٔ ژل لاملار (شماتیک): دولایه‌های الکل چرب و امولسیفایر با آب بین‌لایه‌ای؛ نسبت ۲ تا ۴ به ۱."),
    ("08-farayand-sakht.md", "## ۸-۷ برگهٔ فرایند",
     SVG + "bargeh-farayand.svg",
     "برگهٔ فرایند در شش گام: گرم‌کردن، ترکیب، هموژنایز، خنک‌سازی، افزودنی‌های سرد، pH و استراحت."),
    ("09-emulsionhaye-vizheh.md", "## ۹-۶ روش PIT (دمای وارونگی فاز)",
     SVG + "wo-va-pit.svg",
     "دو منطق متفاوت: W/O پایدار با HLB پایین و الکترولیت، و روش PIT با امولسیفایر اتوکسیله و خنک‌سازی سریع."),
    ("10-andazeh-ghatreh.md", "## ۱۰-۱ چرا اندازه مهم است",
     SVG + "andazeh-ghatreh-zaher.svg",
     "اندازهٔ قطره و ظاهر: از ماکروامولسیون سفید تا میکروامولسیون شفاف؛ شاخص‌های میانگین ساوتر، میانگین حجمی و Span."),
    ("11-azmoonhaye-paedari.md", "## ۱۱-۲ ایستگاه‌های دمایی",
     SVG + "barnameh-paedari.svg",
     "برنامهٔ پایداری: ایستگاه‌های ۴، ۲۵ و ۴۰ درجه، چرخهٔ حرارتی و سانتریفیوژ با معیارهای پذیرش از پیش."),
    ("12-eybyabi.md", "## ۱۲-۲ درخت عیب‌یابی",
     SVG + "derakht-eybyabi.svg",
     "درخت عیب‌یابی: شش نشانهٔ رایج، سازوکار محتمل و اصلاح نخست."),
    ("13-kargah-panj-emulsion.md", "## ۱۳-۰ جدول راهنمای پنج فرمول",
     SVG + "panj-formool.svg",
     "پنج فرمول مرجع کارگاه: نوع، درصد روغن، HLB مخلوط محاسبه‌شده و نکتهٔ کلیدی هر یک."),
    ("15-natijegiri.md", "## ۱۵-۱ نقشهٔ ده‌مرحله‌ای",
     SVG + "naghsheh-dah-marhaleh.svg",
     "نقشهٔ ده‌مرحله‌ای طراحی امولسیون پایدار: از هدف و فاز روغنی تا مستندسازی."),

    # --- 6 photos -------------------------------------------------------------------
    ("01-emulsion-dar-yek-nega.md", "## ۱-۶ امولسیون در محصول واقعی",
     PH + "do-bashar-ow-wo.jpg",
     "دو بشر آزمایشگاهی با لوسیون روغن‌درآب و کرم آب‌درروغن کنار رسانایی‌سنج؛ تشخیص نوع امولسیون."),
    ("08-farayand-sakht.md", "## ۸-۴ هم‌زدن",
     PH + "homozhenayzer-va-bonmari.jpg",
     "هموژنایزر دستی و دو بشر در بن‌ماری با دماسنج؛ هم‌دمایی ۷۰ تا ۷۵ درجه پیش از ترکیب."),
    ("10-andazeh-ghatreh.md", "## ۱۰-۴ میکروسکوپ در کارگاه کوچک",
     PH + "mikroskop-va-lam.jpg",
     "میکروسکوپ نوری رومیزی با لام امولسیون و مقیاس میکرومتر؛ ابزار پایهٔ دیدن قطره، خوشه و بلور."),
    ("11-azmoonhaye-paedari.md", "## ۱۱-۴ سانتریفیوژ",
     PH + "santrifiozh-va-loolehha.jpg",
     "سانتریفیوژ رومیزی و لوله‌های نمونهٔ امولسیون پس از ۳۰ دقیقه در ۳۰۰۰ g؛ مقایسهٔ لایه‌ها با نمونهٔ مرجع."),
    ("11-azmoonhaye-paedari.md", "## ۱۱-۷ برنامهٔ حداقلی برای کارگاه کوچک",
     PH + "ghafaseh-istgahha.jpg",
     "قفسهٔ نمونه‌های پایداری با برچسب تاریخ و ایستگاه (۴۰ درجه، ۲۵ درجه، یخچال) کنار گرانروی‌سنج."),
    ("14-mostanadsazi-basteh-edaa.md", "## ۱۴-۲ سازگاری بسته",
     PH + "basteh-ha-va-shenasnameh.jpg",
     "سه بستهٔ آزمون سازگاری (پمپ ایرلس، لولهٔ فشاری، شیشه) روی میز کنار برگهٔ شناسنامهٔ امولسیون."),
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
