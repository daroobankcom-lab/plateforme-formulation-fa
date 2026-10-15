# -*- coding: utf-8 -*-
"""Generateur des 16 SVG du livre #46 « خواندن فهرست مواد اولیه (INCI) »."""
import os
import sys
import math

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _fig46_head import (  # noqa: E402
    Svg, card, band, chain, ladder, bars, table, cols,
    INK, MUTED, PAL, BRASS, W,
)

FIGS = []


def fig(name, title, sub, build):
    FIGS.append((name, title, sub, build))


def axes(s, x, y, w, h, xlab, ylab):
    s.box(x, y, w, h, "#ffffff", "#d9d2c6", rx=10)
    s.line(x + 40, y + h - 36, x + w - 20, y + h - 36, MUTED, 1.2)
    s.line(x + 40, y + 20, x + 40, y + h - 36, MUTED, 1.2)
    s.text(x + w / 2, y + h - 12, xlab, 10.5, MUTED, "middle", 0)
    s.text(x + 20, y + 14, ylab, 10.0, MUTED, "middle", 0)


def polyline(s, pts, col, w=2.2, dash=None):
    d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts)
    if dash:
        s.parts.append(f'  <path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" '
                       f'stroke-dasharray="{dash}" stroke-linecap="round"/>')
    else:
        s.path(d, col, w)


# ---------------------------------------------- 1. ch.1 : quatre noms pour une substance
def f01(s):
    chain(s, 96, 230, [
        ("نام تجاری", ["Olivem 1000", "نام تأمین‌کننده", "روی برچسب ممنوع"]),
        ("نام INCI", ["Cetearyl Olivate,", "Sorbitan Olivate", "زبان برچسب"]),
        ("نام شیمیایی", ["IUPAC / CAS", "شناسهٔ یکتا", "SDS و ثبت"]),
        ("نام رایج", ["امولسیفایر زیتون", "زبان بازاریابی", "مترادف، نه جایگزین"]),
    ], w=180, gap=26)
    band(s, [("یک ماده، چهار نام: فقط INCI روی فهرست می‌نشیند؛ CAS آن را یکتا می‌کند؛ نام تجاری و رایج برای برچسب نیستند.", 11.0, INK)],
         y=360, h=60)


# ---------------------------------------------- 2. ch.2 : anatomie d'une etiquette EU
def f02(s):
    light, mid, dark = PAL["green"]
    s.box(60, 84, 500, 330, "#ffffff", mid, rx=12)
    s.text(540, 110, "Ingredients:", 13.0, dark, "start", 0)
    rows = [
        ("Aqua, Glycerin, Caprylic/Capric Triglyceride,", PAL["blue"][2]),
        ("Cetearyl Alcohol, Niacinamide, Butyrospermum Parkii", PAL["blue"][2]),
        ("Butter, Ceteareth-20, Dimethicone,", PAL["blue"][2]),
        ("Phenoxyethanol, Panthenol, Carbomer, Tocopherol,", PAL["sand"][2]),
        ("Sodium Hyaluronate, Parfum, Sodium Hydroxide,", PAL["sand"][2]),
        ("Disodium EDTA, Ethylhexylglycerin,", PAL["sand"][2]),
        ("Linalool, Limonene, CI 77891", PAL["rose"][2]),
    ]
    for i, (t, c) in enumerate(rows):
        s.text(310, 142 + i * 28, t, 12.0, c, "middle", 0, maxw=460)
    s.line(80, 226, 540, 226, BRASS, 1.4, dash="6 4")
    s.text(90, 222, "مرز ۱٪", 10.5, BRASS, "middle", 0)
    s.text(310, 360, "30 mL e  ·  LOT 2406A  ·  PAO 12M  ·  Made in …", 11.0, MUTED, "middle", 0)
    s.text(310, 392, "Responsible Person: … · ضوابط برچسب ماده ۱۹", 10.5, MUTED, "middle", 0)
    card(s, 590, 84, 270, 330, "sand", "چهار ناحیهٔ خواندن", [
        "بالای مرز: ترتیب نزولی واقعی",
        "مرز ۱٪: نگه‌دارنده = لنگر",
        "زیر مرز: هر ترتیبی مجاز",
        "انتها: آلرژن‌ها و رنگ‌ها (CI)",
        "Parfum = ترکیب محرمانه",
        "بچ، PAO، مقدار، مسئول",
    ])
    band(s, [("فهرست، چهار ناحیه دارد؛ ناحیهٔ زیر مرز ۱٪ «ترتیب» نیست، فقط «حضور» است.", 10.8, INK)], y=430, h=56)


# ---------------------------------------------- 3. ch.3 : grammaire d'un nom
def f03(s):
    ladder(s, 60, 86, 800, 320, [
        ("Sodium Laureth Sulfate", "Sodium = کاتیون نمک · Laur = زنجیرهٔ C12 · -eth = اتوکسیله · Sulfate = گروه آنیونی"),
        ("Cocamidopropyl Betaine", "Coc = نارگیل · amido = آمید · propyl = پل سه‌کربنه · Betaine = آمفوتری"),
        ("Argania Spinosa Kernel Oil", "Argania = جنس · Spinosa = گونه · Kernel = اندام · Oil = شکل"),
        ("Polyglyceryl-4 Caprate", "Polyglyceryl = چندگلیسرول · 4 = شمار واحد · Caprate = استر C10"),
        ("Palmitoyl Tripeptide-1", "Palmitoyl = دم چرب · Tripeptide = ۳ آمینواسید · 1 = شمارهٔ ثبت"),
        ("CI 77891", "Colour Index · 77xxx = معدنی · 891 = دی‌اکسید تیتانیوم"),
    ], pal="blue")
    band(s, [("هر نام INCI جمله‌ای کوتاه است: ریشه، گروه عاملی، شمارنده، اندام/شکل؛ با همین چهار تکه، خانواده و نقش حدس زده می‌شود.", 10.8, INK)],
         y=420, h=58)


# ---------------------------------------------- 4. ch.4 : spectre des emollients
def f04(s):
    axes(s, 60, 86, 800, 240, "← سبک و فرّار                 سنگین و ماندگار →", "")
    items = [
        ("Isododecane", 0.04, "blue"), ("Cyclopentasiloxane", 0.12, "blue"), ("Dicaprylyl Carbonate", 0.24, "green"),
        ("C12-15 Alkyl Benzoate", 0.34, "green"), ("Caprylic/Capric Triglyceride", 0.46, "green"),
        ("Dimethicone 350", 0.56, "blue"), ("Helianthus Annuus Seed Oil", 0.66, "sand"),
        ("Butyrospermum Parkii Butter", 0.78, "sand"), ("Paraffinum Liquidum", 0.87, "rose"), ("Petrolatum", 0.96, "rose"),
    ]
    x0, x1 = 110, 830
    for i, (lab, t, pal) in enumerate(items):
        x = x0 + t * (x1 - x0)
        y = 150 + (i % 3) * 48
        light, mid, dark = PAL[pal]
        s.circle(x, 275, 7, mid, dark)
        s.line(x, 268, x, y + 10, "#d9d2c6", 1)
        s.text(x, y, lab, 9.6, dark, "middle", 0, maxw=130)
    card(s, 60, 340, 390, 100, "sand", "خانواده از نام", [
        "-ane / -siloxane: فرّار، سبک", "Triglyceride / Oil: گیاهی، متوسط", "Butter / Petrolatum: بسته‌کننده",
    ], row_fs=9.8)
    card(s, 470, 340, 390, 100, "blue", "قاعدهٔ خواندن", [
        "جایگاه ۲ تا ۴ = شخصیت حس", "ترتیب امولینت‌ها = ترتیب سنگینی تقریبی", "کومدون‌زایی از نام قطعی نیست",
    ], row_fs=9.8)


# ---------------------------------------------- 5. ch.5 : charge du surfactant depuis le nom
def f05(s):
    rows = [
        ("Sulfate / Sulfonate / Isethionate / Glutamate", "آنیونی (−)", "شویندهٔ اصلی؛ کف؛ ملایمت از ملایم تا متوسط"),
        ("Betaine / Sultaine / Amphoacetate", "آمفوتری (±)", "کمکی؛ کف‌پایدار؛ کاهش تحریک آنیونی"),
        ("Glucoside / Polysorbate / PEG-n / -eth-n", "غیریونی (۰)", "ملایم؛ حل‌کننده؛ امولسیفایر"),
        ("-monium Chloride / Methosulfate / Polyquaternium", "کاتیونی (+)", "نرم‌کنندهٔ مو؛ با آنیونی ناسازگار (جز پلیمری)"),
        ("Sodium/Potassium …-ate اسید چرب", "صابون (−، قلیایی)", "pH ۹ تا ۱۰؛ شویندهٔ جامد"),
    ]
    table(s, 40, 86, 820, ["نشانه در نام", "بار", "نقش و خوانش"], rows, widths=[330, 150, 340], pal="green",
          row_h=44, head_h=32, fs=10.2)
    band(s, [("پسوند، بار را می‌گوید؛ بار، سازگاری و ملایمت را: آنیونی + کاتیونی مونومری در یک فرمول، نشانهٔ خطای نویسنده است.", 10.8, INK)],
         y=350, h=58)


# ---------------------------------------------- 6. ch.5 : HLB depuis le numero PEG
def f06(s):
    axes(s, 60, 86, 540, 300, "شمار واحد اکسید اتیلن (n) →", "HLB")
    x0, y0 = 100, 350
    pts = []
    for i in range(0, 41):
        n = i * 2.5
        hlb = 20 * (44 * n) / (44 * n + 260)  # Griffin, alcool C16 ~ 260 g/mol
        pts.append((x0 + n / 100 * 460, y0 - hlb / 20 * 240))
    polyline(s, pts, PAL["blue"][2], 2.6)
    for lab, n, hlb in (("Ceteth-2", 2, 5.1), ("Ceteareth-12", 12, 13.4), ("Ceteareth-20", 20, 15.4), ("Steareth-100", 100, 18.8)):
        px, py = x0 + n / 100 * 460, y0 - hlb / 20 * 240
        s.circle(px, py, 5, BRASS, INK)
        s.text(px, py - 12, lab, 9.8, INK, "middle", 0)
    s.line(x0, y0 - 8 / 20 * 240, x0 + 460, y0 - 8 / 20 * 240, "#d9d2c6", 1, dash="4 4")
    s.text(x0 + 60, y0 - 8 / 20 * 240 - 6, "W/O ≈ ۳ تا ۸", 9.8, MUTED, "middle", 0)
    s.text(x0 + 60, y0 - 14 / 20 * 240 - 6, "O/W ≈ ۸ تا ۱۸", 9.8, MUTED, "middle", 0)
    card(s, 620, 86, 240, 300, "sand", "قاعدهٔ خواندن", [
        "n کوچک → چربی‌دوست → W/O یا هم‌امولسیفایر",
        "n بزرگ → آب‌دوست → O/W یا حل‌کننده",
        "جفت کم/زیاد (Ceteth-2 + Ceteareth-20) = سامانهٔ O/W کلاسیک",
        "Polyglyceryl-n و Glucoside: HLB از n و زنجیره",
        "عدد، آب‌دوستی را می‌گوید نه درصد را",
    ], row_fs=9.8)
    band(s, [("منحنی گریفین (آموزشی، الکل C16): HLB با n بالا می‌رود و اشباع می‌شود؛ عدد PEG یک قطب‌نمای ساختار است.", 10.6, INK)], y=404, h=56)


# ---------------------------------------------- 7. ch.6 : lire le pH depuis les noms
def f07(s):
    light, mid, dark = PAL["blue"]
    x0, x1, y = 90, 830, 230
    s.box(60, 86, 800, 260, "#ffffff", "#d9d2c6", rx=12)
    for i in range(0, 15):
        px = x0 + i / 14 * (x1 - x0)
        s.line(px, y - 6, px, y + 6, MUTED, 1)
        s.text(px, y + 22, str(i), 9.5, MUTED, "middle", 0)
    s.line(x0, y, x1, y, INK, 2)
    s.text(460, 110, "محور pH و نشانه‌های نام", 12.0, dark, "middle", 0)
    marks = [
        (3.0, "Ascorbic Acid + Sodium Hydroxide", "rose", -1),
        (3.8, "Glycolic Acid + NaOH", "rose", 1),
        (4.8, "Sodium Benzoate / Potassium Sorbate", "sand", -1),
        (5.5, "Phenoxyethanol (هر pH)", "green", 1),
        (6.2, "Carbomer + TEA/NaOH", "green", -1),
        (7.5, "Niacinamide بدون اسید", "blue", 1),
        (9.5, "Sodium Olivate / Palmate (صابون)", "plum", -1),
        (10.5, "Ammonium Hydroxide + Ethanolamine (رنگ مو)", "plum", 1),
    ]
    for v, lab, pal, side in marks:
        px = x0 + v / 14 * (x1 - x0)
        l_, m_, d_ = PAL[pal]
        s.circle(px, y, 6, m_, d_)
        ty = y - 40 if side < 0 else y + 56
        s.line(px, y + (-8 if side < 0 else 8), px, ty + (6 if side < 0 else -12), "#d9d2c6", 1)
        s.text(px, ty, lab, 9.4, d_, "middle", 0, maxw=170)
    s.box(x0 + 4.0 / 14 * (x1 - x0), 300, (2.5 / 14) * (x1 - x0), 18, PAL["green"][0], PAL["green"][1], rx=6)
    s.text(x0 + 5.25 / 14 * (x1 - x0), 313, "ناحیهٔ پوست ۴ تا ۶٫۵", 9.8, PAL["green"][2], "middle", 0)
    band(s, [("نگه‌دارنده و خنثی‌ساز، pH را لو می‌دهند: بنزوات/سوربات = اسیدی؛ صابون = قلیایی؛ فنوکسی‌اتانول = بی‌طرف. حدس است، اندازه‌گیری نیست.", 10.6, INK)],
         y=362, h=58)


# ---------------------------------------------- 8. ch.7 : arbre vitamine C
def f08(s):
    chain(s, 96, 110, [
        ("Ascorbic Acid", ["خالص، اسیدی", "pH ≈ ۳", "ناپایدار، ۱۰ تا ۲۰٪"]),
        ("… Ascorbyl Phosphate", ["SAP / MAP", "آب‌دوست، پایدار", "pH ۶ تا ۷، ۱ تا ۳٪"]),
        ("Ascorbyl Glucoside", ["قندی، آب‌دوست", "تبدیل آنزیمی", "۲٪"]),
        ("3-O-Ethyl Ascorbic Acid", ["اتری، دوگانه", "پایدار", "۱ تا ۳٪"]),
        ("Tetrahexyldecyl Ascorbate", ["استر چرب", "روغن‌دوست", "۰٫۵ تا ۳٪"]),
    ], w=152, gap=18)
    rows = [("شاهد بالینی", 0.95), ("SAP/MAP", 0.55), ("Ascorbyl Glucoside", 0.45), ("Ethyl Ascorbic", 0.35), ("THDA", 0.40)]
    bars(s, 60, 240, 380, 200, rows, pal="rose")
    s.text(250, 258, "حجم شواهد نسبی (آموزشی)", 10.4, MUTED, "middle", 0)
    card(s, 460, 240, 400, 200, "sand", "قاعدهٔ خواندن", [
        "«ویتامین C» روی جلو = یکی از پنج نام پشت",
        "درصد ادعایی باید با همان شکل خوانده شود",
        "شکل خالص نیاز به pH پایین و بستهٔ تیره دارد",
        "مشتق پایدار ≠ هم‌ارز خالص در اثر",
    ], row_fs=9.8)


# ---------------------------------------------- 9. ch.8 : filtres UV et spectre
def f09(s):
    axes(s, 60, 86, 540, 300, "طول موج (nm) →", "")
    x0, x1 = 100, 560
    def X(nm):
        return x0 + (nm - 280) / (400 - 280) * (x1 - x0)
    s.box(X(280), 106, X(320) - X(280), 18, PAL["rose"][0], PAL["rose"][1], rx=4)
    s.text((X(280) + X(320)) / 2, 119, "UVB 280–320", 9.6, PAL["rose"][2], "middle", 0)
    s.box(X(320), 106, X(400) - X(320), 18, PAL["plum"][0], PAL["plum"][1], rx=4)
    s.text((X(320) + X(400)) / 2, 119, "UVA 320–400", 9.6, PAL["plum"][2], "middle", 0)
    filters = [
        ("Ethylhexyl Methoxycinnamate", 290, 320, "rose"),
        ("Ethylhexyl Salicylate / Homosalate", 290, 315, "rose"),
        ("Ethylhexyl Triazone", 285, 320, "rose"),
        ("Butyl Methoxydibenzoylmethane", 330, 380, "plum"),
        ("Diethylamino Hydroxybenzoyl Hexyl Benzoate", 330, 390, "plum"),
        ("Bis-Ethylhexyloxyphenol Methoxyphenyl Triazine", 290, 370, "green"),
        ("Methylene Bis-Benzotriazolyl Tetramethylbutylphenol", 290, 380, "green"),
        ("Zinc Oxide", 290, 400, "green"),
        ("Titanium Dioxide", 290, 350, "green"),
    ]
    for i, (lab, a, b, pal) in enumerate(filters):
        y = 142 + i * 25
        l_, m_, d_ = PAL[pal]
        s.box(X(a), y, X(b) - X(a), 12, m_, d_, rx=4)
        s.text(X(a) + (X(b) - X(a)) / 2, y + 10, lab, 8.6, "#ffffff" if pal != "green" else INK, "middle", 0, maxw=X(b) - X(a) - 6)
    card(s, 620, 86, 240, 300, "sand", "خوانش فهرست", [
        "فقط UVB → پوشش ناقص UVA",
        "آووبنزون بدون پایدارکننده → اثر می‌افتد",
        "Tinosorb / ZnO = پهن‌طیف",
        "(nano) اعلام شود",
        "SPF از فهرست خوانده نمی‌شود",
    ], row_fs=9.8)
    band(s, [("نام فیلتر، ناحیهٔ طیف را می‌گوید (شماتیک)؛ عدد SPF و نماد UVA فقط از آزمون ISO 24444/24443 می‌آیند.", 10.6, INK)], y=404, h=56)


# ---------------------------------------------- 10. ch.9 : courbe concentration-position
def f10(s):
    axes(s, 60, 86, 540, 300, "جایگاه در فهرست →", "٪")
    x0, y0 = 100, 350
    vals = [73, 8, 5, 4, 4, 3, 1.5, 1, 0.9, 0.5, 0.3, 0.2, 0.2, 0.1, 0.1, 0.05, 0.01, 0.006, 0.004]
    n = len(vals)
    pts = []
    for i, v in enumerate(vals):
        px = x0 + 20 + i * (440 / (n - 1))
        py = y0 - math.log10(v * 100 + 1) / math.log10(7301) * 240
        pts.append((px, py))
        col = PAL["blue"][2] if v > 1 else (BRASS if v >= 0.9 else PAL["rose"][2])
        s.box(px - 6, py, 12, y0 - py, col, None, rx=3)
    s.text(x0 + 20 + 8 * (440 / (n - 1)), 118, "لنگر: Phenoxyethanol ۰٫۹٪", 10.0, BRASS, "middle", 0)
    s.line(x0 + 20 + 8 * (440 / (n - 1)), 126, x0 + 20 + 8 * (440 / (n - 1)), y0, BRASS, 1.2, dash="5 4")
    s.text(x0 + 60, 170, "آب ۶۰ تا ۸۰٪", 9.8, PAL["blue"][2], "middle", 0)
    s.text(x0 + 370, 300, "ناحیهٔ ≤ ۱٪: ترتیب آزاد", 9.8, PAL["rose"][2], "middle", 0)
    s.text(330, 338, "(محور عمودی لگاریتمی، کرم نمونهٔ فصل ۱۲)", 9.2, MUTED, "middle", 0)
    card(s, 620, 86, 240, 300, "sand", "روش سه‌گامی", [
        "۱. لنگر را پیدا کن (نگه‌دارنده)",
        "۲. بالای لنگر: نزولی واقعی؛ جایگاه ۲ معمولاً ≤ ۱۰٪",
        "۳. زیر لنگر: فقط «≤ ۱٪»؛ ترتیب بی‌معنا",
        "ده مادهٔ فعال پس از لنگر = غبار فرشته",
    ], row_fs=9.8)
    band(s, [("غلظت با جایگاه، نمایی می‌افتد؛ ترتیب، بازه می‌دهد نه عدد.", 11.0, PAL["blue"][2])], y=404, h=54)


# ---------------------------------------------- 11. ch.10 : « sans X » implique « avec Y »
def f11(s):
    rows = [
        ("بدون پارابن", "Phenoxyethanol · Benzoate/Sorbate · MI", "جایگزین برای من بهتر است؟"),
        ("بدون سولفات", "Olefin Sulfonate · Isethionate · Glucoside", "ملایمت واقعی، نه لفظ"),
        ("بدون سیلیکون", "استرها · Polyisobutene · روغن", "حس و کومدون‌زایی؟"),
        ("بدون عطر", "«fragrance-free» ≠ «unscented»؛ عصاره‌های بودار", "آلرژن طبیعی؟"),
        ("بدون الکل", "Propanediol · Glycol؛ الکل چرب می‌ماند", "کدام الکل؟"),
        ("بدون نگه‌دارنده", "گلیکول‌ها · بی‌آب · بستهٔ خاص", "ISO 11930 و عمر؟"),
    ]
    table(s, 40, 86, 820, ["ادعای جلو", "آنچه پشت می‌نشیند (Y)", "پرسش درست"], rows, widths=[180, 380, 260], pal="rose",
          row_h=40, head_h=32, fs=10.2)
    band(s, [("سند فنی ادعاها (۲۰۱۷): «بدون X» وقتی X قانونی و ایمن است، گمراه‌کننده است؛ خواننده همیشه Y را می‌گردد.", 10.8, INK)],
         y=372, h=58)


# ---------------------------------------------- 12. ch.10 : ISO 16128 vs certification
def f12(s):
    c = cols(3, y=96, h=270)
    card(s, *c[0], "green", "ISO 16128 (محاسبه)", [
        "شاخص طبیعی = کسر وزنی", "آب حساب می‌شود", "بدون سقف، بدون گواهی", "بدون ممنوعیت ماده", "عدد روی بسته: «۹۸٪»",
    ], row_fs=9.8)
    card(s, *c[1], "sand", "COSMOS / NATRUE (گواهی)", [
        "فهرست مواد ممنوع", "ارگانیک ≥ ۲۰٪ (COSMOS Organic)", "≥ ۹۵٪ از مواد کشاورزی ارگانیک", "بازرسی سالانه + لوگو + شماره", "آب در درصد ارگانیک نیست",
    ], row_fs=9.8)
    card(s, *c[2], "rose", "واژهٔ تنها (بازاریابی)", [
        "«طبیعی»، «کلین»، «گیاهی»", "بدون تعریف قانونی", "اسانس = طبیعی و آلرژن", "گلیسرین سنتزی = گلیسرین", "ارزش اطلاعاتی: صفر",
    ], row_fs=9.8)
    band(s, [("«طبیعی» سه معنا دارد: عدد ISO، لوگوی گواهی، یا واژهٔ تهی؛ فهرست تنها می‌گوید چه چیزی هست، نه از کجا آمده.", 10.8, INK)],
         y=390, h=58)


# ---------------------------------------------- 13. ch.11 : danger vs risque
def f13(s):
    chain(s, 96, 200, [
        ("خطر (Hazard)", ["توان ذاتی آسیب", "NOAEL از مطالعه", "ویژگی ماده"]),
        ("مواجهه", ["درصد در فرمول", "مقدار روزانه", "سطح پوست، جذب"]),
        ("ریسک", ["MoS = NOAEL ÷ SED", "MoS ≥ ۱۰۰ = پذیرفتنی", "CPSR در PIF"]),
        ("فهرست", ["حضور را می‌گوید", "دوز را نمی‌گوید", "ریسک را نمی‌گوید"]),
    ], w=180, gap=26)
    band(s, [("فهرست مواد، خطر را فهرست می‌کند نه ریسک را: همان ماده در ۰٫۰۱٪ و ۵٪ دو محصول متفاوت است. آلرژی فردی، تنها استثنای واقعی است.", 10.8, INK)],
         y=330, h=62)


# ---------------------------------------------- 14. ch.12 : workflow formule -> etiquette
def f14(s):
    ladder(s, 60, 86, 800, 330, [
        ("۱. اعلامیهٔ INCI هر مادهٔ تجاری", "اجزا و درصد؛ نگه‌دارندهٔ مادهٔ اولیه؛ نانو؛ آلرژن عطر (IFRA)"),
        ("۲. شکستن مواد مرکب", "هر جزء × درصد ماده در فرمول → ردیف جداگانه"),
        ("۳. جمع هم‌نام‌ها", "آب از همهٔ منابع؛ گلیسرین از دو ماده؛ نگه‌دارنده‌های تکراری"),
        ("۴. مرتب‌سازی نزولی تا ۱٪", "زیر ۱٪ آزاد؛ رنگ‌ها در انتها؛ آلرژن‌ها > ۰٫۰۰۱/۰٫۰۱٪"),
        ("۵. تطبیق نام‌ها", "CosIng / PCPC / مرجع ملی؛ املا؛ (nano)؛ نمک درجا"),
        ("۶. نسخهٔ بازار", "EU: Aqua/Parfum · US: Water/Fragrance + Active/Inactive · ایران: INCI + فارسی"),
        ("۷. شناسنامهٔ برچسب", "نسخه، تاریخ، منبع، مسئول فنی، تاریخ بازبینی"),
    ], pal="green")
    band(s, [("از فرمول تا فهرست، هفت گام مکتوب؛ خطای رایج در گام ۱ و ۳ است: اعلامیهٔ ناقص و آب جمع‌نشده.", 10.8, INK)], y=430, h=56)


# ---------------------------------------------- 15. ch.13 : cinq etiquettes
def f15(s):
    rows = [
        ("کرم روز O/W", "Phenoxyethanol", "نیاسینامید پیش از لنگر = ۴٪ سازگار", "شکستن موم و عصاره"),
        ("شامپوی «بدون سولفات»", "Sodium Benzoate", "سولفونات ≠ سولفات", "آب محلول‌های سورفکتانت"),
        ("سرم ویتامین C", "—", "شکل و جایگاه؛ بسته", "سود خالص؛ سولفیت"),
        ("ضدآفتاب SPF 50", "Phenoxyethanol", "۵ فیلتر، UVA، (nano)", "سقف‌ها؛ Active/Inactive"),
        ("بالم لب بی‌آب", "—", "Aroma؛ آلرژن؛ بدون SPF", "ترتیب موم‌ها؛ TiO₂ رنگ"),
    ]
    table(s, 40, 86, 820, ["پرونده", "لنگر", "درس خواندن", "درس نوشتن"], rows, widths=[180, 150, 260, 230], pal="blue",
          row_h=40, head_h=32, fs=10.2)
    band(s, [("پنج برچسب مرجع: خواننده از ترتیب بازه می‌سازد، نویسنده از فرمول ترتیب؛ شش الزام ثابت در هر پرونده.", 10.8, INK)],
         y=340, h=58)


# ---------------------------------------------- 16. ch.15 : carte en dix questions
def f16(s):
    ladder(s, 60, 86, 800, 320, [
        ("۱ تا ۲. پایه و ساختار", "سه نام اول؛ امولسیفایر / سورفکتانت؛ قوام‌دهنده"),
        ("۳ تا ۴. مرز و ادعا", "نگه‌دارنده = مرز ۱٪؛ مادهٔ ادعایی پیش یا پس از مرز، به چه شکلی"),
        ("۵ تا ۶. pH و ایمنی من", "اسید/باز/نگه‌دارنده → pH تقریبی؛ آلرژن‌های من، عطر، الکل، سقف‌دارها"),
        ("۷ تا ۸. ادعاها", "«بدون X» → Y؟ «طبیعی/ارگانیک» → لوگو و شماره؟"),
        ("۹ تا ۱۰. قانون و تناقض", "INCI لاتین، (nano)، CI، بچ، مسئول؛ جلو در برابر پشت"),
        ("تصمیم", "مناسب من / نیاز به پرسش / نه — و پچ تست روی بازوی داخلی"),
    ], pal="green")
    band(s, [("فهرست مواد، صادق‌ترین جملهٔ روی بسته است — و حالا زبانش را می‌دانید.", 12.0, PAL["green"][2])], y=420, h=56)


fig("chahar-nam-yek-madeh.svg", "چهار نام برای یک ماده", "فقط INCI روی برچسب می‌نشیند", f01)
fig("kalbod-shenasi-barchasb.svg", "کالبدشناسی یک برچسب اروپایی", "چهار ناحیهٔ خواندن", f02)
fig("dastoor-zaban-yek-nam.svg", "دستور زبان یک نام INCI", "ریشه، گروه عاملی، شمارنده، شکل", f03)
fig("teyf-emolienthaa.svg", "طیف امولینت‌ها از نام", "از فرّار تا بسته‌کننده (شماتیک)", f04)
fig("bar-surfaktant-az-nam.svg", "بار سورفکتانت از پسوند نام", "آنیونی، آمفوتری، غیریونی، کاتیونی، صابون", f05)
fig("hlb-az-adad-peg.svg", "HLB از عدد PEG", "منحنی گریفین (آموزشی)", f06)
fig("khandan-ph-az-namha.svg", "خواندن pH تقریبی از نام‌ها", "نگه‌دارنده و خنثی‌ساز، pH را لو می‌دهند", f07)
fig("derakht-vitamin-c.svg", "درخت مشتقات ویتامین C", "پنج نام، یک ادعا", f08)
fig("filterhaye-uv-teyf.svg", "فیلترهای UV و ناحیهٔ طیف", "شماتیک؛ SPF از آزمون می‌آید", f09)
fig("monhani-ghelzat-tartib.svg", "منحنی غلظت–ترتیب", "لنگر و ناحیهٔ ≤ ۱٪", f10)
fig("bedoon-x-ba-y.svg", "«بدون X» یعنی «با Y»", "جایگزین را بگردید", f11)
fig("tabiei-seh-mana.svg", "«طبیعی» در سه معنا", "ISO 16128، گواهی، واژهٔ تنها", f12)
fig("khatar-risk-fehrest.svg", "خطر، مواجهه، ریسک و فهرست", "فهرست حضور را می‌گوید، نه ریسک را", f13)
fig("gardesh-kar-formul-ta-barchasb.svg", "از فرمول تا برچسب در هفت گام", "گردش کار فرمولاتور", f14)
fig("panj-barchasb-marja.svg", "پنج برچسب مرجع کارگاه", "لنگر، درس خواندن، درس نوشتن", f15)
fig("naghsheh-dah-porsesh.svg", "نقشهٔ خواندن در ده پرسش", "از پایه تا تصمیم", f16)


def main():
    made = []
    for name, title, sub, build in FIGS:
        s = Svg(title, sub)
        build(s)
        s.save(name)
        made.append(name)
    print(f"{len(made)} SVG ecrits")
    for m in made:
        print(" -", m)


if __name__ == "__main__":
    main()
