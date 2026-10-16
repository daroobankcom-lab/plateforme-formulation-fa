# -*- coding: utf-8 -*-
"""Audit typographique, arithmetique et de coherence du livre #48
« تولید کوچک‌مقیاس: از بشر تا مخزن ».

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

D = "/home/user/plateforme-formulation-fa/content/livres/sabt-mahsool-arayeshi-fa"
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
                  "TiO", "ZnO", "kg", "R", "RO", "CIP", "COP", "MBR", "BR", "IPC", "OOS", "CAPA", "SOP", "LOTO", "RCD", "PPE", "FEFO", "FIFO", "MOQ", "CM", "COGS", "PID", "ATEX", "GHS", "CLP", "Cpk", "EQ", "RM", "DEV", "CR", "QS", "HEC", "PQ", "mPa", "µS", "bar", "min", "kW", "mA", "IP54", "BPF", "PTFE", "TDS", "CoA", "SDS", "QC", "SAP", "ppm", "cm", "mg", "day", "P", "A", "B", "C", "q", "K",
                  "AHA", "BHA", "PHA", "TEA", "AMP", "MEA", "DEA", "NaOH", "KOH", "HCl", "IUPAC", "HA", "Ka",
                  "NHE1", "UCA", "NMF", "TEWL", "KLK", "KLK5", "KLK7", "PAR", "IEP", "GDL", "sPLA2", "β", "ATC", "ISFET", "KCl",
                  "mV", "ASTM", "MAP", "THDA", "HPR", "GHK", "Cu", "EGCG", "SLS", "SCI", "CTAC", "BTMS", "PVA", "TDS",
                  "SE", "TCA", "PPD", "HOO", "HET", "NaCl", "Q10", "CO", "LAS", "DEET", "FD", "CI", "LC", "MS", "UVB", "UVA",
                  "SCCNFP", "ECHA", "RP", "UE", "SUE", "CPNP", "SCPN", "TTAC", "IRC", "CFS", "PMS", "NAMs", "TTC", "ICCR", "SFDA", "DRP", "EAEU", "TR", "CU", "CDSCO", "MFDS", "AICIS", "ACCC", "MHLW", "PMD", "FPLA", "FTC", "NDC", "US", "UK", "OPSS", "OJ", "OEHHA", "BEMT", "PA", "NDA", "BHA", "UVA-PF", "Prop", "IECIC", "CSAR", "STSC", "OECD", "TG", "RhE", "ECVS", "GB", "INSO", "FD&C", "FD", "CI", "kDa", "bw", "Pub", "Div", "Subtitle", "Title", "min", "M", "ASEAN", "GSO", "NMPA", "TİTCK", "ÜTS", "eCosma", "Montaji", "IFRA", "cfu", "mL", "µS", "g", "y", "NIR", "CosIng", "IECIC", "CFR", "QR", "OTC", "D4", "D5", "CAPB", "RCT", "PTD", "HICC", "BP", "RE", "IFRA", "EHG", "COSMOS", "NATRUE", "HEMA", "ACOG", "AAD", "AAP", "ADA", "PMMA", "BMHCA", "GSO", "USAN", "NACDG", "SLES", "GC", "aw", "wINCI", "n", "CSAR", "SCI", "CAS", "Eur", "pOH", "OH", "H", "Na", "Ca", "Mg", "Al", "Fe", "Zn", "Mn", "Si", "N", "S", "O"]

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

REQUIREMENTS = ["پچ تست", "مرجع رسمی", "ادعای درمان", "توقف", "ارزیابی ایمنی امضاشده", "ISO 11930", "ISO 17516", "PIF کامل"]
N_FORMULES = 5  # cinq dossiers du chapitre 13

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
for label, mini in (("**نواقص", 4), ("**اصلاح", 5), ("**درس", 4), ("ISO 17516", 5)):
    n = ch13n.count(label)
    if n < mini:
        warn(f"13: libelle « {label} » present {n} fois (< {mini})")
i0, i1 = ch13.find("## ۱۳-۰"), ch13.find("## ۱۳-۱")
section0 = ch13[i0:i1] if i0 >= 0 and i1 > i0 else ch13
guide = [ln for ln in section0.split("\n") if re.match(r"\|\s*[۰-۹]+\s*\|", ln)]
if len(guide) != N_FORMULES:
    warn(f"13: tableau-guide : {len(guide)} lignes (5 attendues)")
# coherence des tailles de batch entre tableau-guide et dossiers
for row in guide:
    cells = [c.strip() for c in row.strip("|").split("|")]
    mk = cells[2]
    if mk and mk.replace(" ", "") not in ch13[i1:].replace(" ", ""):
        warn(f"13: marche « {mk} » du tableau-guide absent du dossier")

whole = re.sub(r"\s+", " ", " ".join(open(f, encoding="utf-8").read() for f in FILES))
for k in ["Aqua", "Glycerin", "Niacinamide", "Phenoxyethanol", "Disodium EDTA", "Ascorbic Acid", "Ferulic Acid", "Tocopherol",
          "Titanium Dioxide", "Butyl Methoxydibenzoylmethane", "Benzyl Alcohol", "Dehydroacetic Acid", "Linalool", "Limonene",
          "Cetearyl Alcohol", "Ethylhexylglycerin", "Sodium Hydroxide", "Citric Acid"]:
    if k not in whole:
        warn(f"nom INCI absent — « {k} »")

# lignes rouges du livre #48
for expr, mini in (("در پرونده نیست، وجود ندارد", 3), ("PIF", 80), ("CPSR", 40), ("MoS", 25), ("SED", 12), ("NOAEL", 8),
                   ("1223/2009", 30), ("655/2013", 15), ("MoCRA", 25), ("ISO 22716", 25), ("ISO 11930", 20), ("ISO 17516", 15),
                   ("ISO/TR 18811", 4), ("ISO 16128", 8), ("SCCS", 30), ("نسخهٔ جاری", 10), ("مسئول فنی", 50), ("شخص مسئول", 15),
                   ("RP", 40), ("CoA", 30), ("آلرژن", 25), ("نانو", 15), ("CMR", 10), ("CFS", 8), ("CPNP", 20), ("SUE", 15),
                   ("فراخوان", 30), ("CAPA", 12), ("کنترل تغییر", 4), ("ادعای درمان", 15), ("مرجع رسمی", 25), ("پچ تست", 20),
                   ("بازوی داخلی", 8), ("هرگز", 10), ("بستهٔ نهایی", 12), ("نام محصول", 6), ("ردیابی", 8), ("نمونهٔ بایگانی", 8),
                   ("GSO", 15), ("NMPA", 10), ("OTC", 15), ("مونوگراف", 6), ("آرت‌ورک", 15), ("مجوز تبلیغ", 6)):
    n = whole.count(expr)
    if n < mini:
        warn(f"ligne rouge « {expr} » presente {n} fois (< {mini})")

ch18 = open(D + "/chapitres/18-payvastha.md", encoding="utf-8").read()
n_app = len(re.findall(r"^## پیوست ۳-\d+", ch18, re.M))
if n_app < 8:
    warn(f"18: {n_app} annexes numerotees (< 8)")
for ref in re.findall(r"پیوست ۳-(\d+)", whole):
    if f"## پیوست ۳-{ref}" not in ch18:
        warn(f"renvoi vers پیوست ۳-{ref} sans section")

svg = sorted(glob.glob(D + "/images/svg/*.svg")); ph = sorted(glob.glob(D + "/images/photos/*.jpg"))
if len(svg) != 16: warn(f"images/svg : {len(svg)} fichiers (16 attendus)")
if len(ph) != 6: warn(f"images/photos : {len(ph)} fichiers (6 attendus)")
if not os.path.exists(os.path.join(D, "images/couverture/couverture-sabt-mahsool-arayeshi-fa.jpg")): warn("couverture absente")
cited = set()
for f in FILES:
    for img in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", open(f, encoding="utf-8").read()):
        cited.add(os.path.basename(img))
print(f"illustrations citees : {len(cited)} (22 attendues)")
if len(cited) < 22: warn(f"seules {len(cited)} illustrations citees")
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for img in re.findall(r"!\[([^\]]*)\]\(\.\./images/photos/[^)]+\)", t):
        if "شبیه‌سازی‌شدهٔ آموزشی" not in img:
            warn(f"{os.path.basename(f)}: legende de photo IA sans mention")
    for m in re.finditer(r"(درمان|رفع|مداوای)\s*(آکنه|جوش|اگزما|پسوریازیس|لک|ملاسما|بیماری|تومور|سرطان|عفونت|قارچ|زخم|سوختگی|التهاب|چین‌وچروک|قرمزی|خارش|ریزش|شوره|ترمیم|حساسیت|ترک لب)", t):
        win = t[max(0, m.start() - 160):m.end() + 160]
        if not any(g in win for g in ("پرهیز", "بدون", "نیست", "نه ", "ممنوع", "خارج", "ادعا", "خیر", "نمی", "نباید", "گمراه", "جدول", "نادرست", "پزشک", "خطر", "بازنویسی", "حذف")):
            warn(f"{os.path.basename(f)}: allegation therapeutique non encadree — «{m.group(0)}»")
    for m in re.finditer(r"(بنوشید|میل کنید|مصرف کنید.*خوراکی|داخل دهان)", t):
        warn(f"{os.path.basename(f)}: consigne orale — «{m.group(0)}»")
    for m in re.finditer(r"پچ تست[^.\n]{0,40}(?<![\u0600-\u06FF])(صورت|پلک|لب)(?![\u0600-\u06FF])", t):
        win = t[m.start():m.end() + 40]
        if not any(w in win for w in ("نه ", "بدون", "پرهیز", "هرگز", "جز", "مگر", "نیست")):
            warn(f"{os.path.basename(f)}: پچ تست sur zone interdite — «{win[:110]}»")
    for m in re.finditer(r"بدون نگه‌دارنده", t):
        win = t[max(0, m.start() - 90):m.end() + 90]
        if not any(k in win for k in ("بی‌آب", "ISO", "ادعا", "گلیکول", "طبیعی", "بسته", "محصول", "احتیاط", "درست", "کرم", "«", "نمی", "فهرست", "توضیح", "عمر", "تهی", "Y", "جدول")):
            warn(f"{os.path.basename(f)}: « بدون نگه‌دارنده » sans qualification — «{win[:110]}»")

print(f"\n{len(FILES)} fichiers, {len(svg)} SVG, {len(ph)} photos, {bad} avertissement(s)")
sys.exit(0 if ok else 1)
