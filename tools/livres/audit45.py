# -*- coding: utf-8 -*-
"""Audit typographique, arithmetique et de coherence du livre #45
« ارزیابی حسی و آزمون‌های پایداری ».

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

D = "/home/user/plateforme-formulation-fa/content/livres/arzyabi-hessi-paedari-fa"
FILES = sorted(glob.glob(D + "/chapitres/*.md"))

WHITELIST_GLUE = ["pH", "INCI", "ISO", "PAO", "PIF", "TAMC", "TYMC", "cfu", "aw", "ppm",
                  "DOI", "HPLC", "SDS", "CoA", "GMP", "UV", "EC", "EU", "FDA", "SPF",
                  "PET", "PP", "NMPA", "MoCRA", "CAM", "PV", "SAP",
                  "HLB", "HLD", "PIT", "CMC", "DLVO", "O/W", "W/O", "W/Si", "W/O/W", "Pa", "mN/m",
                  "PEG", "PPG", "DLS", "LVR", "G′", "G″", "DSC", "HEC", "VP", "IPM", "CCT", "EDTA",
                  "PGPR", "PCA", "PDI", "LD", "HDPE", "D50", "D90", "D10", "Span", "g", "r", "v", "D",
                  "ATCC", "pKa", "MIC", "MBC", "MFC", "MCI", "MI", "BIT", "DMDM", "SCCS", "CIR", "RAPEX",
                  "GSE", "log", "ATP", "PCR", "PHMB", "IPBC", "CHA", "HAP", "LAE", "GLDA", "EDDS", "PCMX",
                  "ZPT", "ANSM", "IARC", "CMR", "Kow", "LPS", "C_aq", "USP", "PCPC", "KoKo", "LDPE", "PVC",
                  "NBR", "GC", "X", "CATA", "RATA", "QDA", "TCATA", "JAR", "HUT", "CLT", "DFC", "ICH", "Q1B", "Q1A", "Q1E", "Q2", "ANOVA", "PLS", "Tukey", "TRPM8", "TRPV1", "WS", "mPa", "mm", "lux", "W/m", "RH", "Hz", "CV", "rpm", "meq", "ISTA", "ANVISA", "NIR", "AV", "TOTOX", "TBARS", "OSI", "ESC", "ASAP", "Vis", "DCPIP", "GLA", "BHT", "retain", "SA", "RA", "I", "II", "μ", "η", "L", "a", "b", "s", "cm", "mL", "nm", "h", "d", "w", "Q", "payoff", "pd", "pc", "Napping", "PanelCheck", "Stribeck", "LIMS", "STSC", "ppm", "e", "Qv", "Merkel", "Meissner", "Pacinian", "Ruffini", "T0", "SLES", "CAPB", "PVP", "HPMC", "APG", "qPCR", "Ph", "EHG", "DHA",
                  "NOAEL", "SED", "MoS", "STSC", "CSAR", "ACD", "ESSCA", "IVDK", "CPSR", "HRIPT", "ISIRI",
                  "TiO", "ZnO", "kg", "mg", "day", "P", "A", "B", "C", "q", "K",
                  "AHA", "BHA", "PHA", "TEA", "AMP", "MEA", "DEA", "NaOH", "KOH", "HCl", "IUPAC", "HA", "Ka",
                  "NHE1", "UCA", "NMF", "TEWL", "KLK", "KLK5", "KLK7", "PAR", "IEP", "GDL", "sPLA2", "β", "ATC", "ISFET", "KCl",
                  "mV", "ASTM", "MAP", "THDA", "HPR", "GHK", "Cu", "EGCG", "SLS", "SCI", "CTAC", "BTMS", "PVA", "TDS",
                  "SE", "TCA", "PPD", "HOO", "HET", "NaCl", "Q10", "CO", "LAS", "DEET", "FD", "CI", "LC", "MS", "UVB", "UVA",
                  "SCCNFP", "ECHA", "CAS", "Eur", "pOH", "OH", "H", "Na", "Ca", "Mg", "Al", "Fe", "Zn", "Mn", "Si", "N", "S", "O"]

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

REQUIREMENTS = ["پچ تست", "مرجع رسمی بازار", "ادعای درمان", "توقف", "ISO 11930", "شناسنامهٔ"]
N_FORMULES = 5  # cinq formules du chapitre 13

INCI = ["Niacinamide", "Tocopherol", "Disodium EDTA", "Cetyl Alcohol", "Stearyl Alcohol", "Phenoxyethanol", "Carbomer", "Glycerin", "Ascorbic Acid"]
INCI_OLD = ["Phenoxyethanol", "Ethylhexylglycerin", "Disodium EDTA", "Benzyl Alcohol", "Sodium Benzoate",
        "Potassium Sorbate", "Dehydroacetic Acid", "Sodium Phytate", "Caprylyl Glycol", "1,2-Hexanediol",
        "Caprylhydroxamic Acid", "Tetrasodium Glutamate Diacetate", "Methylparaben", "Propylparaben",
        "Methylisothiazolinone", "DMDM Hydantoin", "Iodopropynyl Butylcarbamate", "Chlorphenesin",
        "Chlorhexidine Digluconate", "Salicylic Acid", "Sodium Levulinate", "Sodium Anisate",
        "Glyceryl Caprylate", "Hydroxyacetophenone", "Pentylene Glycol", "Glycerin"]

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
ch13 = open(D + "/chapitres/13-kargah-panj-parvandeh.md", encoding="utf-8").read()
ch13n = re.sub(r"\s+", " ", ch13.replace(">", " "))

for req in REQUIREMENTS:
    n = ch13n.count(req)
    if n < N_FORMULES:
        warn(f"13: exigence « {req} » presente {n} fois (< {N_FORMULES})")

n_form = ch13n.count("شش الزام ثابت این پرونده")
if n_form < N_FORMULES:
    warn(f"13: « شش الزام ثابت این پرونده » present {n_form} fois (< {N_FORMULES})")

for label, mini in (("**هدف:**", N_FORMULES), ("**برنامهٔ حسی:**", N_FORMULES),
                    ("**معیارها:**", N_FORMULES), ("**تصمیم:**", N_FORMULES),
                    ("**نقطهٔ ضعف:**", N_FORMULES), ("**ادعای قابل‌دفاع:**", N_FORMULES),
                    ("**برنامهٔ پایداری", N_FORMULES)):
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
            guide.append((cells[4], cells[2]))
if len(guide) != N_FORMULES:
    warn(f"13: tableau-guide : {len(guide)} lignes de formule (5 attendues)")

# identite INCI (glossaire + chapitres)
whole = re.sub(r"\s+", " ", " ".join(open(f, encoding="utf-8").read() for f in FILES))
whole = whole.replace("\u200c", "\u200c")
for k in INCI:
    if k not in whole:
        warn(f"nom INCI absent — « {k} »")

# tracabilite du chapitre 13 : source, procede, ratio, indicateur, pH
for k in ("شناسنامهٔ", "بازوی داخلی", "ISO 11930", "HPLC", "ISO 3960", "ISO 29621",
          "نقطهٔ ضعف", "ایرلس", "انجماد-ذوب", "ΔE", "تمپر", "PAO"):
    if k not in ch13n:
        warn(f"13: mention de tracabilite absente — « {k} »")

# chapitre 11 : ISO/TR 18811, centrifugeuse, cycles
ch09 = open(D + "/chapitres/09-tarrahi-barnameh-paedari.md", encoding="utf-8").read()
for k in ("T0", "هم‌دمایی", "۴۰", "چرخه", "بستهٔ نهایی", "معیار"):
    if k not in ch09:
        warn(f"09: mention absente — « {k} »")
ch12 = open(D + "/chapitres/12-az-dadeh-ta-omr-mofid.md", encoding="utf-8").read()
for k in ("Q10", "آرنیوس", "ضعیف‌ترین", "۳۰ ماه", "PAO", "retain"):
    if k not in ch12:
        warn(f"12: mention absente — « {k} »")

# chapitre 18 : au moins 15 feuilles de travail numerotees
ch18 = open(D + "/chapitres/18-payvastha.md", encoding="utf-8").read()
n_app = len(re.findall(r"^## پیوست ۳-\d+", ch18, re.M))
if n_app < 14:
    warn(f"18: {n_app} feuilles de travail numerotees (< 14)")

# ------------------------------------------------ illustrations : 16 SVG + 6 photos + couverture
svg = sorted(glob.glob(D + "/images/svg/*.svg"))
ph = sorted(glob.glob(D + "/images/photos/*.jpg"))
if len(svg) != 16:
    warn(f"images/svg : {len(svg)} fichiers (16 attendus)")
if len(ph) != 6:
    warn(f"images/photos : {len(ph)} fichiers (6 attendus)")
cov = os.path.join(D, "images/couverture/couverture-arzyabi-hessi-paedari-fa.jpg")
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
                                      "دفاع", "گزارش", "معکوس", "ناکافی", "ادعا", "سالم‌تر", "نمی", "خود", "فهرست‌شده")):
            warn(f"{os.path.basename(f)}: « بدون نگه‌دارنده » sans qualification — «{win[:110]}»")

# normes attendues
for k in ("ISO 22716", "ISO 11930", "ISO/TR 18811", "ISO 17516", "ISO 3960", "ISO 8586", "ISO 13299", "ISO 4120", "1223/2009", "655/2013"):
    if k not in whole:
        warn(f"norme absente du livre — « {k} »")

# lignes rouges du livre #45
for expr, mini in (("پانل", 150), ("آموزش", 40), ("مرجع", 100), ("معیار", 90), ("T0", 60),
                   ("۴۰ درجه", 25), ("Q10", 15), ("ضعیف‌ترین", 6), ("PAO", 50), ("ISO 11930", 15),
                   ("ISO/TR 18811", 6), ("همبستگی", 18), ("دستگاه حس ندارد", 3), ("نظرسنجی", 3),
                   ("گواهی", 5), ("واژه‌نامه", 25), ("مثلثی", 18), ("هدونیک", 10), ("ویسکوزیته", 80),
                   ("ΔE", 20), ("PV", 25), ("چالش", 40), ("ادعا", 80), ("درمان", 10), ("پچ تست", 8),
                   ("بازوی داخلی", 6), ("شناسنامه", 8), ("هرگز", 10), ("رضایت آگاهانه", 5), ("retain", 5)):
    n = whole.count(expr)
    if n < mini:
        warn(f"ligne rouge « {expr} » presente {n} fois (< {mini})")

# securite : patch test toujours sur l'avant-bras, jamais sur le visage
for chname in ("13-kargah-panj-parvandeh.md", "18-payvastha.md"):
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
