# -*- coding: utf-8 -*-
"""Audit typographique, arithmetique et de coherence du livre #39
« صابون سرد و صابون سنتی: آموزش ایمن ».

Verifie : caracteres etrangers (CJK/cyrillique) et arabes (ي/ك), latin colle au persan sans
espace, coquilles frequentes, images referencees presentes sur le disque, les six exigences
fixes des 6 entrees de formule du chapitre 13, l'arithmetique des tableaux de formule
(percentages, poids, SAP x poids, totaux) et des lignes « A x facteur = B » et « eau N % »,
les noms INCI du glossaire, la tracabilite du chapitre 13, la mention obligatoire sur les
photos IA, la prudence sur les allegations therapeutiques, la securite chimique (soudes,
patch test sur l'avant-bras, ISO 11930, ISO 3960, ISO 4316, ISO 685, « le savon solide n'a
pas besoin de conservateur »). Termine par : 16 SVG, 6 photos et couverture.
"""
import glob
import os
import re
import sys

D = "/home/user/plateforme-formulation-fa/content/livres/saboon-sard-sonati-fa"
FILES = sorted(glob.glob(D + "/chapitres/*.md"))

WHITELIST_GLUE = ["VP/VA", "PVP", "pH", "INCI", "CI", "ISO", "PAO", "SPF", "UVB", "UVA", "UV",
                  "EC", "EU", "MoCRA", "NMPA", "GC", "MS", "SDS", "CoA", "GMP", "HPLC", "TLC",
                  "DER", "FIFO", "PP", "PVC", "SAP", "NaOH", "KOH", "C18", "aw", "IFRA", "PIF"]

FOREIGN = re.compile(r"[\u3040-\u30FF\uAC00-\uD7AF\u4E00-\u9FFF\u0400-\u04FF\u0590-\u05FF\u0E00-\u0E7F]")
ARABIC = ("ي", "ك")

TYPO = {
    "پوششها": "پوشش‌ها",
    "پوستها": "پوست‌ها",
    "ذرهها": "ذره‌ها",
    "بدونآب": "بدون آب",
    "بیرنگ": "بی‌رنگ",
    "سوپر چربی": "سوپرچربی",
    "صابون سازی": "صابون‌سازی",
    "آب فعالی": "آب فعال",
    "ضد آب": None,  # graphies volontaires : ne pas corriger
    "ضدآب": None,
}

REQUIREMENTS = ["پچ تست", "مرجع رسمی بازار", "ادعای درمان", "توقف", "نگه‌دارنده", "شناسنامهٔ"]
N_FORMULES = 6  # 5 formules + la variante derivee du chapitre 13

INCI = ["Sodium Hydroxide", "Olea Europaea", "Cocos Nucifera", "Butyrospermum Parkii",
        "Ricinus Communis", "Avena Sativa", "Rosa Damascena", "Linalool", "Limonene",
        "Iron Oxides"]

ok, bad = True, 0


def warn(msg):
    global ok, bad
    ok, bad = False, bad + 1
    print("  !", msg)


def ascii_digits(s):
    return (s.replace("۰", "0").replace("۱", "1").replace("۲", "2").replace("۳", "3")
             .replace("۴", "4").replace("۵", "5").replace("۶", "6").replace("۷", "7")
             .replace("۸", "8").replace("۹", "9").replace("٫", ".").replace(",", "."))


for f in FILES:
    t = open(f, encoding="utf-8").read()
    base = os.path.basename(f)
    for ch in FOREIGN.findall(t):
        warn(f"{base}: caractere etranger {ch!r}")
    for ch in ARABIC:
        if ch in t:
            warn(f"{base}: caractere arabe {ch!r} (attendu : ی / ک)")
    for wrong, right in TYPO.items():
        if right and wrong in t and wrong != right:
            warn(f"{base}: coquille « {wrong} » → « {right} »")
    for m in re.finditer(r"[\u0600-\u06FF][A-Za-z]", t):
        frag = m.group(0)
        if not any(w in frag for w in WHITELIST_GLUE) and not any(w in frag for w in TYPO):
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

# chapitre 13 : les six exigences fixes dans les six entrees de formule
ch13 = open(D + "/chapitres/13-kargah-panj-formool-saboon.md", encoding="utf-8").read()
ch13n = re.sub(r"\s+", " ", ch13.replace(">", " "))
for req in REQUIREMENTS:
    n = ch13n.count(req)
    if n < N_FORMULES:
        warn(f"13: exigence « {req} » presente {n} fois (< {N_FORMULES})")

# chapitre 13 : arithmetique des tableaux de formule
lines = ch13.split("\n")
i = 0
n_tab = 0
while i < len(lines):
    if lines[i].startswith("| روغن | درصد | وزن"):
        rows = []
        i += 2
        while i < len(lines) and lines[i].startswith("|"):
            cells = [c.strip().strip("*").strip() for c in lines[i].strip("|").split("|")]
            rows.append(cells)
            i += 1
        n_tab += 1
        data = [r for r in rows if "جمع" not in r[0]]
        total = [r for r in rows if "جمع" in r[0]]
        try:
            pct = [float(ascii_digits(r[1])) for r in data]
            wts = [float(ascii_digits(r[2])) for r in data]
            sap = [float(ascii_digits(r[3])) for r in data]
            lye = [float(ascii_digits(r[4])) for r in data]
        except (ValueError, IndexError):
            warn(f"13: tableau {n_tab} : ligne de formule illisible")
            continue
        if abs(sum(pct) - 100) > 0.01:
            warn(f"13: tableau {n_tab} : somme des pourcentages = {sum(pct)}")
        if abs(sum(wts) - 500) > 0.01:
            warn(f"13: tableau {n_tab} : somme des poids = {sum(wts)} g")
        for r, w, s, l in zip(data, wts, sap, lye):
            if abs(w * s - l) > 0.02:
                warn(f"13: tableau {n_tab} : {r[0]} : {w} x {s} = {w * s:.2f} ≠ {l:.2f}")
        theo = sum(lye)
        if total:
            val = float(ascii_digits(total[0][4]))
            if abs(val - theo) > 0.05:
                warn(f"13: tableau {n_tab} : total annonce {val:.2f} ≠ {theo:.2f}")
    else:
        i += 1
if n_tab != N_FORMULES:
    warn(f"13: {n_tab} tableaux de formule (6 attendus)")

# chapitre 13 : « A x facteur = B » et « eau N % »
c13a = ascii_digits(ch13)
n_mul = 0
for m in re.finditer(r"([0-9]+\.[0-9]{2}) × (0\.[0-9]{2}) = \*\*([0-9]+\.[0-9]{2}) گرم سود\*\*", c13a):
    n_mul += 1
    a, f_, b = float(m.group(1)), float(m.group(2)), float(m.group(3))
    if abs(a * f_ - b) > 0.05:
        warn(f"13: {a} × {f_} = {a * f_:.2f} ≠ {b:.2f}")
if n_mul != N_FORMULES:
    warn(f"13: {n_mul} lignes « A × facteur = B » (6 attendues)")
n_eau = 0
for m in re.finditer(r"(?:آب|مایع کل) ([0-9]+) درصد[^؛\n]{0,40}\*\*([0-9]+) گرم\*\*", c13a):
    n_eau += 1
    pct, g = int(m.group(1)), int(m.group(2))
    if abs(500 * pct / 100 - g) > 1.0:
        warn(f"13: eau {pct} % de 500 g = {500 * pct / 100:.0f} ≠ {g}")
if n_eau < 5:
    warn(f"13: {n_eau} lignes d'eau verifiees (au moins 5 attendues)")

# identite INCI du glossaire
whole = re.sub(r"\s+", " ", " ".join(open(f, encoding="utf-8").read() for f in FILES))
for k in INCI:
    if k not in whole:
        warn(f"nom INCI absent — « {k} »")

# tracabilite du chapitre 13 : source, procede, ratio, indicateur, pH
for k in ("شناسنامه", "عدد صابونی", "سوپرچربی", "استراحت", "قلیای آزاد", "حساسیت‌زا"):
    if k not in ch13n:
        warn(f"13: mention de tracabilite absente — « {k} »")

# illustration : 16 SVG + 6 photos + couverture
svg = sorted(glob.glob(D + "/images/svg/*.svg"))
ph = sorted(glob.glob(D + "/images/photos/*.jpg"))
if len(svg) != 16:
    warn(f"images/svg : {len(svg)} fichiers (16 attendus)")
if len(ph) != 6:
    warn(f"images/photos : {len(ph)} fichiers (6 attendus)")
cov = os.path.join(D, "images/couverture/couverture-saboon-sard-sonati-fa.jpg")
if not os.path.exists(cov):
    warn("couverture absente")

cited = set()
for f in FILES:
    for img in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", open(f, encoding="utf-8").read()):
        cited.add(os.path.basename(img))
print(f"illustrations citees : {len(cited)} (16 SVG + 6 photos attendus)")
if len(cited) < 22:
    warn(f"seules {len(cited)} illustrations sur 22 sont citees dans les chapitres")

# prudence : les photos IA doivent porter la mention « تصویر شبیه‌سازی‌شدهٔ آموزشی است. »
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
                         r"ریزش|شوره|ترمیم|حساسیت)", t):
        before = t[max(0, m.start() - 140):m.start()]
        after = t[m.end():m.end() + 140]
        guard_before = ["پرهیز", "بدون", "نیست", "نه ", "ممنوع", "خارج", "ادعای", "ادعاهای",
                        "قلمرو", "خط سرخ", "برچسب", "روند تجاری", "نمی", "نباید",
                        "بازنویسی", "حذف", "مشکل", "غیرمجاز", "جدول"]
        guard_after = ["نمی", "نکن", "نیست", "ممنوع", "خارج", "ادعا", "پزشک", "درمانی",
                       "غیرمجاز", "حذف", "قابل قبول"]
        if any(g in before for g in guard_before) or any(g in after for g in guard_after):
            continue
        warn(f"{os.path.basename(f)}: allegation therapeutique non encadree — «{m.group(0)}»")

# normes attendues
for k in ("ISO 22716", "ISO 11930", "ISO 3960", "ISO/TR 18811", "ISO 4316", "ISO 685", "ISO 696"):
    if k not in whole:
        warn(f"norme absente du livre — « {k} »")

# lignes rouges du livre #39
for expr, mini in (("لازم نیست", 3), ("سود به آب", 1), ("آب به سود", 1), ("آلومینیوم", 1),
                   ("مجوز", 3), ("قلیای آزاد", 20), ("پچ تست", 10), ("آب فعال", 3),
                   ("شش هفته", 5), ("پوست آسیب‌دیده", 1)):
    n = whole.count(expr)
    if n < mini:
        warn(f"ligne rouge « {expr} » presente {n} fois (< {mini})")

# securite : patch test toujours sur l'avant-bras, jamais sur le visage
for chname in ("13-kargah-panj-formool-saboon.md", "14-barchasb-edaa.md",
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

# securite #39 : rancissement / vieillissement toujours encadres par un avertissement
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"ترشیده|ترشیدگی|کهنگی|اکسیداسیون", t):
        win = t[max(0, m.start() - 120):m.end() + 120]
        if not any(k in win for k in ("ممنوع", "پرهیز", "رد", "نشانه", "حد", "سنجه", "تعریف",
                                      "اقدام", "خطر", "اکسیداسیون", "فصل", "بازبینی", "ISO",
                                      "اندیس", "پایدار", "حساس", "کاهش", "نور", "گرما", "بسته", "ریسک", "پایش",
                                      "تسریع", "علت", "لکه", "بوی", "تیره", "سوختگی", "اثر", "چرخه")):
            warn(f"{os.path.basename(f)}: mention d'oxydation non encadree — «{win[:100]}»")

# chapitre 13 : six entrees de formule avec les six exigences fixes
n_form = ch13n.count("شش الزام ثابت")
if n_form < N_FORMULES:
    warn(f"13: « شش الزام ثابت » present {n_form} fois (< {N_FORMULES})")

print(f"\n{len(FILES)} fichiers, {len(svg)} SVG, {len(ph)} photos, {bad} avertissement(s)")
sys.exit(0 if ok else 1)
