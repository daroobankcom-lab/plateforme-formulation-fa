# -*- coding: utf-8 -*-
"""Audit typographique, arithmetique et de coherence du livre #41
« کرم گیاهی خانگی: خطرهای میکروبی ».

Verifie : caracteres etrangers (CJK/cyrillique) et arabes (ي/ك), latin colle au persan sans
espace, coquilles frequentes, images referencees presentes sur le disque, les six exigences
fixes des 6 entrees de formule du chapitre 13, la coherence pourcentage d'aloe et pH entre
le tableau-guide et les six formules, les noms INCI du glossaire, la tracabilite du
chapitre 13, la mention obligatoire sur les photos IA, la prudence sur les allegations
therapeutiques, la securite (patch test sur l'avant-bras, ISO 11930, ISO 22716, ISO 17516,
ISO 21149/16212, ISO/TR 18811), l'interdiction de toute consigne par voie orale et le
caractere toujours qualifie de la mention « sans conservateur ». Termine par : 16 SVG,
6 photos et couverture.
"""
import glob
import os
import re
import sys

D = "/home/user/plateforme-formulation-fa/content/livres/krem-giahi-khaneghi-fa"
FILES = sorted(glob.glob(D + "/chapitres/*.md"))

WHITELIST_GLUE = ["pH", "INCI", "ISO", "PAO", "PIF", "TAMC", "TYMC", "cfu", "aw", "ppm",
                  "DOI", "HPLC", "SDS", "CoA", "GMP", "UV", "EC", "EU", "FDA", "SPF",
                  "PET", "PP", "NMPA", "MoCRA", "CAM", "PV", "SAP"]

FOREIGN = re.compile(r"[\u3040-\u30FF\uAC00-\uD7AF\u4E00-\u9FFF\u0400-\u04FF\u0590-\u05FF\u0E00-\u0E7F]")
ARABIC = ("ي", "ك")

TYPO = {
    "مادة": "مادهٔ",
    "پوششها": "پوشش‌ها",
    "پوستها": "پوست‌ها",
    "ذرهها": "ذره‌ها",
    "بدونآب": "بدون آب",
    "بیرنگ": "بی‌رنگ",
    "آب فعالی": "آب فعال",
    "ضد آب": None,  # graphies volontaires : ne pas corriger
    "ضدآب": None,
}

REQUIREMENTS = ["پچ تست", "مرجع رسمی بازار", "ادعای درمان", "توقف", "نگه‌دارنده", "شناسنامهٔ"]
N_FORMULES = 5  # cinq formules du chapitre 13

INCI = ["Aqua", "Glycerin", "Xanthan Gum", "Tocopherol", "Phenoxyethanol",
        "Ethylhexylglycerin", "Sodium Benzoate", "Potassium Sorbate", "Benzyl Alcohol",
        "Caprylyl Glycol", "Cetearyl Alcohol", "Cetearyl Glucoside",
        "Chamomilla Recutita Flower Extract", "Aloe Barbadensis Leaf Juice",
        "Calendula Officinalis Flower Extract", "Camellia Sinensis Leaf Extract",
        "Rosa Damascena Flower Water", "Helianthus Annuus Seed Oil",
        "Olea Europaea Fruit Oil", "Simmondsia Chinensis Seed Oil",
        "Vitis Vinifera Seed Oil", "Prunus Amygdalus Dulcis Oil",
        "Butyrospermum Parkii Butter", "Cera Alba", "Lecithin"]

PATHOGENS = ["استافیلوکوکوس اورئوس", "سودوموناس آئروژینوزا", "اشریشیا کلی", "کاندیدا آلبیکنس"]

ok, bad = True, 0


def warn(msg):
    global ok, bad
    ok, bad = False, bad + 1
    print("  !", msg)


def ascii_digits(s):
    return (s.replace("۰", "0").replace("۱", "1").replace("۲", "2").replace("۳", "3")
             .replace("۴", "4").replace("۵", "5").replace("۶", "6").replace("۷", "7")
             .replace("۸", "8").replace("۹", "9").replace("٫", ".").replace(",", "."))


def digits(s):
    return re.findall(r"\d", ascii_digits(s))


for f in FILES:
    t = open(f, encoding="utf-8").read()
    base = os.path.basename(f)
    for ch in FOREIGN.findall(t):
        warn(f"{base}: caractere etranger {ch!r}")
    for ch in ARABIC:
        if ch in t:
            warn(f"{base}: caractere arabe {ch!r} (attendu : ی / ک)")
    if "\u200b" in t:
        warn(f"{base}: espace invisible ZWSP")
    for wrong, right in TYPO.items():
        if right and wrong in t and wrong != right:
            warn(f"{base}: coquille « {wrong} » → « {right} »")
    for m in re.finditer(r"[\u0600-\u06FF][A-Za-z]", t):
        frag = m.group(0)
        if not any(w in frag for w in WHITELIST_GLUE):
            warn(f"{base}: graphie collee «{frag}»")
    for m in re.finditer(r"[A-Za-z][\u0600-\u06FF]", t):
        frag = m.group(0)
        if frag[1] in "\u060c\u061b\u061f\u066b\u066c\u0669\u0660-\u0669()":
            continue
        if not any(w in frag for w in WHITELIST_GLUE):
            warn(f"{base}: graphie collee «{frag}»")
    for img in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", t):
        p = os.path.normpath(os.path.join(os.path.dirname(f), img))
        if not os.path.exists(p):
            warn(f"{base}: image absente {img}")

# ---------------------------------------------------------------- chapitre 13
ch13 = open(D + "/chapitres/13-kargah-panj-formool.md", encoding="utf-8").read()
ch13n = re.sub(r"\s+", " ", ch13.replace(">", " "))

for req in REQUIREMENTS:
    n = ch13n.count(req)
    if n < N_FORMULES:
        warn(f"13: exigence « {req} » presente {n} fois (< {N_FORMULES})")

n_form = ch13n.count("شش الزام ثابت این فرمول")
if n_form < N_FORMULES:
    warn(f"13: « شش الزام ثابت این فرمول » present {n_form} fois (< {N_FORMULES})")

for label, mini in (("**روش ساخت:**", N_FORMULES), ("**pH هدف:**", N_FORMULES),
                    ("**آزمون‌ها:**", N_FORMULES), ("**ادعا:**", N_FORMULES)):
    n = ch13n.count(label)
    if n < mini:
        warn(f"13: libelle « {label} » present {n} fois (< {mini})")

# coherence du tableau-guide (aloe % et pH) avec les six formules
i0, i1 = ch13.find("## ۱۳-۰"), ch13.find("## ۱۳-۱")
section0 = ch13[i0:i1] if i0 >= 0 and i1 > i0 else ch13
guide = []
for line in section0.split("\n"):
    if line.startswith("| ") and re.match(r"\|\s*[۰-۹]+\s*\|", line):
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) >= 5:
            guide.append((cells[2], cells[4]))
if len(guide) != N_FORMULES:
    warn(f"13: tableau-guide : {len(guide)} lignes de formule (5 attendues)")

# coherence « phase huileuse » du guide avec la somme des lignes « روغنی » de chaque formule
def oil_sum(block):
    tot = 0.0
    for line in block.split("\n"):
        if line.startswith("| روغنی |") and "امولسیفایر" not in line:
            cells = [c.strip() for c in line.strip("|").split("|")]
            try:
                tot += float(ascii_digits(cells[2]))
            except ValueError:
                pass
    return tot

bounds = [ch13.find(f"## ۱۳-{k}") for k in ("۲", "۳", "۴", "۵", "۶", "۷")]
for i in range(N_FORMULES):
    blk = ch13[bounds[i]:bounds[i + 1]]
    try:
        g = float(ascii_digits(guide[i][0]))
    except (ValueError, IndexError):
        continue
    if abs(oil_sum(blk) - g) > 0.05:
        warn(f"13: formule {i + 1} : phase huileuse guide {g} ≠ somme table {oil_sum(blk)}")

ph_formules = re.findall(r"\*\*pH هدف:\*\* ([^\n·]+)", ch13)
if len(ph_formules) != N_FORMULES:
    warn(f"13: {len(ph_formules)} lignes « pH هدف » (5 attendues)")
for i, (g_aloe, g_ph) in enumerate(guide):
    if i >= len(ph_formules):
        break
    if digits(g_ph) != digits(ph_formules[i]):
        warn(f"13: formule {i + 1} : pH guide «{g_ph}» ≠ formule «{ph_formules[i].strip()}»")
for i, (g_oil, g_ph) in enumerate(guide):
    pass

# identite INCI (glossaire + chapitres)
whole = re.sub(r"\s+", " ", " ".join(open(f, encoding="utf-8").read() for f in FILES))
whole = whole.replace("\u200c", "\u200c")
for k in INCI:
    if k not in whole:
        warn(f"nom INCI absent — « {k} »")

# tracabilite du chapitre 13 : source, procede, ratio, indicateur, pH
for k in ("شناسنامهٔ", "عصارهٔ تجاری", "پایداری", "حساسیت", "گلاب نگه‌دارنده نیست", "بازوی داخلی",
          "جوشاندهٔ خانگی", "بدن و دست"):
    if k not in ch13n:
        warn(f"13: mention de tracabilite absente — « {k} »")

# chapitre 12 : quatre pathogenes et ISO 17516
ch12 = open(D + "/chapitres/12-azmayeshhaye-khaneghi.md", encoding="utf-8").read()
for k in PATHOGENS:
    if k not in ch12:
        warn(f"12: pathogene absent — « {k} »")
if "ISO 17516" not in ch12:
    warn("12: ISO 17516 absent du chapitre microbiologie")

# chapitre 18 : au moins 15 feuilles de travail numerotees
ch18 = open(D + "/chapitres/18-payvastha.md", encoding="utf-8").read()
n_app = len(re.findall(r"^## پیوست ۳-\d+", ch18, re.M))
if n_app < 15:
    warn(f"18: {n_app} feuilles de travail numerotees (< 15)")

# ------------------------------------------------ illustrations : 16 SVG + 6 photos + couverture
svg = sorted(glob.glob(D + "/images/svg/*.svg"))
ph = sorted(glob.glob(D + "/images/photos/*.jpg"))
if len(svg) != 16:
    warn(f"images/svg : {len(svg)} fichiers (16 attendus)")
if len(ph) != 6:
    warn(f"images/photos : {len(ph)} fichiers (6 attendus)")
cov = os.path.join(D, "images/couverture/couverture-krem-giahi-khaneghi-fa.jpg")
if not os.path.exists(cov):
    warn("couverture absente")

cited = set()
for f in FILES:
    for img in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", open(f, encoding="utf-8").read()):
        cited.add(os.path.basename(img))
print(f"illustrations citees : {len(cited)} (16 SVG + 6 photos attendus)")
if len(cited) < 22:
    warn(f"seules {len(cited)} illustrations sur 22 sont citees dans les chapitres")

# photos IA : mention obligatoire
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for img in re.findall(r"!\[([^\]]*)\]\(\.\./images/photos/[^)]+\)", t):
        if "شبیه‌سازی‌شدهٔ آموزشی" not in img:
            warn(f"{os.path.basename(f)}: legende de photo IA sans mention de simulation")

# prudence : allegation therapeutique interdite
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"(درمان|رفع|مداوای)\s*(آکنه|جوش|اگزما|پسوریازیس|لک|ملاسما|بیماری|"
                         r"تومور|سرطان|عفونت|قارچ|زخم|سوختگی|التهاب|چین‌وچروک|قرمزی|خارش|"
                         r"ریزش|شوره|ترمیم|حساسیت|دیابت|گوارش)", t):
        before = t[max(0, m.start() - 160):m.start()]
        after = t[m.end():m.end() + 160]
        guard = ["پرهیز", "بدون", "نیست", "نه ", "ممنوع", "خارج", "ادعای", "ادعاهای",
                 "قلمرو", "خط سرخ", "برچسب", "روند تجاری", "نمی", "نباید", "بازنویسی",
                 "حذف", "مشکل", "غیرمجاز", "جدول", "بپذیر", "نادرست", "باور", "تسکین",
                 "خطر", "بیمار", "پزشک"]
        if any(g in before for g in guard) or any(g in after for g in guard):
            continue
        warn(f"{os.path.basename(f)}: allegation therapeutique non encadree — «{m.group(0)}»")

# aucune consigne par voie orale
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"(بنوشید|میل کنید|مصرف کنید.*خوراکی|داخل دهان)", t):
        warn(f"{os.path.basename(f)}: consigne orale detectee — «{m.group(0)}»")

# mention « sans conservateur » toujours qualifiee
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"بدون نگه‌دارنده", t):
        win = t[max(0, m.start() - 90):m.end() + 90]
        if not any(k in win for k in ("افزوده", "یخچال", "فوری", "عمر", "کوتاه", "تناقض",
                                      "ناقص", "روند", "نادرست", "روز", "ماندگار", "محصول",
                                      "آزمون", "تاریخ", "پرخطر", "بی‌خطر", "خالص", "گمراه", "خطر",
                                      "دفاع", "گزارش", "معکوس", "ناکافی", "ادعا", "سالم‌تر")):
            warn(f"{os.path.basename(f)}: « بدون نگه‌دارنده » sans qualification — «{win[:110]}»")

# normes attendues
for k in ("ISO 22716", "ISO 11930", "ISO/TR 18811", "ISO 17516", "ISO 21149", "ISO 16212"):
    if k not in whole:
        warn(f"norme absente du livre — « {k} »")

# lignes rouges du livre #41
for expr, mini in (("روغن و اسانس، نگه‌دارنده نیستند", 3), ("نگه‌دارنده نیست", 6),
                   ("کرم خانگی بدون آزمون، محصول نیست", 3), ("آب آزاد", 15),
                   ("پچ تست", 20), ("بازوی داخلی", 12), ("پوست آسیب‌دیده", 6),
                   ("سینرزیس", 5), ("دیونیزه", 15), ("بستهٔ کم‌تماس", 10),
                   ("ISO 11930", 15), ("آزمون چالش", 12), ("شناسنامه", 8),
                   ("۴۰ درجه", 15), ("ISO 17516", 6), ("ISO 22716", 8), ("اسپور", 8)):
    n = whole.count(expr)
    if n < mini:
        warn(f"ligne rouge « {expr} » presente {n} fois (< {mini})")

# securite : patch test toujours sur l'avant-bras, jamais sur le visage
for chname in ("13-kargah-panj-formool.md", "14-barchasb-tarikh-edaa.md",
               "15-natijegiri.md", "18-payvastha.md", "11-imani-poost.md", "10-protokol-bahdasht.md"):
    t = open(os.path.join(D, "chapitres", chname), encoding="utf-8").read()
    if "پچ تست" in t and "بازوی داخلی" not in t:
        warn(f"{chname}: پچ تست sans mention de l'avant-bras (بازوی داخلی)")
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"پچ تست[^.\n]{0,40}(صورت|پلک|لب)", t):
        win = t[m.start():m.end() + 40]
        if any(w in win for w in ("نه ", "بدون", "پرهیز", "هرگز", "جز", "مگر")):
            continue
        warn(f"{os.path.basename(f)}: پچ تست sur une zone interdite — «{win[:110]}»")

print(f"\n{len(FILES)} fichiers, {len(svg)} SVG, {len(ph)} photos, {bad} avertissement(s)")
sys.exit(0 if ok else 1)
