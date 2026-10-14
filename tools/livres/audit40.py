# -*- coding: utf-8 -*-
"""Audit typographique, arithmetique et de coherence du livre #40
« آلوئه‌ورا: کاربرد و هشدارها ».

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

D = "/home/user/plateforme-formulation-fa/content/livres/aloe-vera-fa"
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
N_FORMULES = 6  # 5 formules + la variante derivee du chapitre 13

INCI = ["Aloe Barbadensis Leaf Juice", "Xanthan Gum", "Glycerin", "Panthenol",
        "Phenoxyethanol", "Ethylhexylglycerin", "Sodium Benzoate", "Potassium Sorbate",
        "Sodium Dehydroacetate", "Simmondsia Chinensis Seed Oil",
        "Argania Spinosa Kernel Oil", "Cetearyl Alcohol", "Cetearyl Glucoside",
        "Benzyl Alcohol"]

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
    if line.startswith("| ") and re.match(r"\|\s*[۰-۹]\.", line):
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) >= 4:
            guide.append((cells[2], cells[3]))
if len(guide) != N_FORMULES:
    warn(f"13: tableau-guide : {len(guide)} lignes de formule (6 attendues)")

aloe_formules = re.findall(r"Aloe Barbadensis Leaf Juice \| ([۰-۹٫]+)", ch13)
if len(aloe_formules) != N_FORMULES:
    warn(f"13: {len(aloe_formules)} lignes « Aloe Barbadensis Leaf Juice » (6 attendues)")
for i, (g_aloe, g_ph) in enumerate(guide):
    if i >= len(aloe_formules):
        break
    if digits(g_aloe) != digits(aloe_formules[i]):
        warn(f"13: formule {i + 1} : aloe guide {g_aloe} ≠ table {aloe_formules[i]}")

ph_formules = re.findall(r"\*\*pH هدف:\*\* ([^\n·]+)", ch13)
if len(ph_formules) != N_FORMULES:
    warn(f"13: {len(ph_formules)} lignes « pH هدف » (6 attendues)")
for i, (g_aloe, g_ph) in enumerate(guide):
    if i >= len(ph_formules):
        break
    if digits(g_ph) != digits(ph_formules[i]):
        warn(f"13: formule {i + 1} : pH guide «{g_ph}» ≠ formule «{ph_formules[i].strip()}»")

# identite INCI (glossaire + chapitres)
whole = re.sub(r"\s+", " ", " ".join(open(f, encoding="utf-8").read() for f in FILES))
whole = whole.replace("\u200c", "\u200c")
for k in INCI:
    if k not in whole:
        warn(f"nom INCI absent — « {k} »")

# tracabilite du chapitre 13 : source, procede, ratio, indicateur, pH
for k in ("شناسنامهٔ", "آلوئه‌ورا در فاز آبی", "پایداری", "حساسیت‌زا", "خط سرخ", "بازوی داخلی"):
    if k not in ch13n:
        warn(f"13: mention de tracabilite absente — « {k} »")

# chapitre 12 : quatre pathogenes et ISO 17516
ch12 = open(D + "/chapitres/12-imani-2-mikrobi.md", encoding="utf-8").read()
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
cov = os.path.join(D, "images/couverture/couverture-aloe-vera-fa.jpg")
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
if "هیچ دستور خوراکی" not in whole:
    warn("l'interdiction « هیچ دستور خوراکی » est absente")
if whole.count("خوراکی") < 20:
    warn(f"mention « خوراکی » presente {whole.count('خوراکی')} fois (< 20)")

# mention « sans conservateur » toujours qualifiee
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"بدون نگه‌دارنده", t):
        win = t[max(0, m.start() - 90):m.end() + 90]
        if not any(k in win for k in ("افزوده", "یخچال", "فوری", "عمر", "کوتاه", "تناقض",
                                      "ناقص", "روند", "نادرست", "روز", "ماندگار", "محصول",
                                      "آزمون", "تاریخ", "پرخطر", "بی‌خطر", "خالص")):
            warn(f"{os.path.basename(f)}: « بدون نگه‌دارنده » sans qualification — «{win[:110]}»")

# normes attendues
for k in ("ISO 22716", "ISO 11930", "ISO/TR 18811", "ISO 17516", "ISO 21149", "ISO 16212"):
    if k not in whole:
        warn(f"norme absente du livre — « {k} »")

# lignes rouges du livre #40
for expr, mini in (("نگه‌دارنده نیست", 2), ("آنتی‌بیوتیک نیست", 2), ("لاتکس", 20),
                   ("پچ تست", 20), ("بازوی داخلی", 10), ("پوست آسیب‌دیده", 5),
                   ("آلوئین", 10), ("مادهٔ خشک", 20), ("خط سرخ", 5), ("ISO 11930", 10),
                   ("آزمون چالش", 8), ("شناسنامه", 8), ("یخچال", 10)):
    n = whole.count(expr)
    if n < mini:
        warn(f"ligne rouge « {expr} » presente {n} fois (< {mini})")

# securite : patch test toujours sur l'avant-bras, jamais sur le visage
for chname in ("13-kargah-panj-formool.md", "14-barchasb-edaa.md",
               "15-natijegiri.md", "18-payvastha.md"):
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
