# -*- coding: utf-8 -*-
"""Audit typographique et de coherence du livre #37
« گلاب و عصارهٔ گل محمدی: از تقطیر تا فرمول ».

Verifie : caracteres etrangers (CJK/cyrillique) et arabes (ي/ك), latin colle au persan sans
espace, coquilles frequentes, images referencees presentes sur le disque, les six exigences
fixes des 6 entrees de formule du chapitre 12, la mention obligatoire sur les photos IA,
prudence sur les allegations therapeutiques, securite (patch test sur l'avant-bras, ISO 11930,
pH, ligne rouge « گلاب نگه‌دارنده نیست »), identite botanique et tracabilite du chapitre 12.
Termine par : 16 SVG, 6 photos et couverture.
"""
import glob
import os
import re
import sys

D = "/home/user/plateforme-formulation-fa/content/livres/golab-gol-mohammadi-fa"
FILES = sorted(glob.glob(D + "/chapitres/*.md"))

WHITELIST_GLUE = ["VP/VA", "PVP", "pH", "INCI", "CI", "ISO", "PAO", "SPF", "UVB", "UVA", "UV",
                  "EC", "EU", "MoCRA", "NMPA", "GC", "MS", "SDS", "CoA", "Hم", "DER", "FCF",
                  "TLC", "HPLC", "GMP", "NIR", "COSMOS", "PIF", "aw", "IFRA", "CITES", "FIFO",
                  "C6", "C10", "C15", "C30", "C40", "GSO"]

FOREIGN = re.compile(r"[\u3040-\u30FF\uAC00-\uD7AF\u4E00-\u9FFF\u0400-\u04FF]")
ARABIC = ("ي", "ك")

TYPO = {
    "پوششها": "پوشش‌ها",
    "پوستها": "پوست‌ها",
    "ذرهها": "ذره‌ها",
    "بدونآب": "بدون آب",
    "بیرنگ": "بی‌رنگ",
    "سبک‌ت‌رین": "سبک‌ترین",
    "خوش‌بینانه‌ی": "خوش‌بینانهٔ",
    "حساسیت‌زاه‌ای": "حساسیت‌زاهای",
    "دو‌آتشه": "دوآتشه",
    "ضد آب": None,  # graphies volontaires : ne pas corriger
    "ضدآب": None,
}

REQUIREMENTS = ["پچ تست", "مرجع رسمی بازار", "ادعای درمان", "توقف", "نگه‌دارنده", "شناسنامهٔ گلاب"]
N_FORMULES = 6  # 5 formules + la variante derivee du chapitre 12

ok, bad = True, 0


def warn(msg):
    global ok, bad
    ok, bad = False, bad + 1
    print("  !", msg)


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
        if frag[1] in "\u060c\u061b\u061f\u066b\u066c\u0669\u0660-\u0669()\u2039\u203a":
            continue
        if not any(w in frag for w in WHITELIST_GLUE):
            warn(f"{base}: graphie collee «{frag}»")
    for img in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", t):
        p = os.path.normpath(os.path.join(os.path.dirname(f), img))
        if not os.path.exists(p):
            warn(f"{base}: image absente {img}")

# chapitre 12 : les six exigences fixes dans les six entrees de formule
ch12 = open(D + "/chapitres/12-kargah-panj-formool-goli.md", encoding="utf-8").read()
ch12n = re.sub(r"\s+", " ", ch12.replace(">", " "))
for req in REQUIREMENTS:
    n = ch12n.count(req)
    if n < N_FORMULES:
        warn(f"12: exigence « {req} » presente {n} fois (< {N_FORMULES})")

# identite botanique et INCI du chapitre 12
for k in ("Rosa Damascena Flower Water", "Rosa Damascena Flower Oil",
          "Rosa Damascena Flower Extract", "Rosa Damascena Flower Wax",
          "Butyrospermum Parkii Butter", "Caprylic/Capric Triglyceride",
          "Rosmarinus Officinalis", "Tocopherol"):
    if k not in ch12:
        warn(f"12: nom INCI absent — « {k} »")

# tracabilite du chapitre 12 : source, procede, ratio, indicateur, charge microbienne
for k in ("منبع گل", "روش تقطیر", "نسبت گل به آب", "نشانگر", "بار میکروبی"):
    if k not in ch12n:
        warn(f"12: mention de tracabilite absente — « {k} »")

# illustration : 16 SVG + 6 photos + couverture
svg = sorted(glob.glob(D + "/images/svg/*.svg"))
ph = sorted(glob.glob(D + "/images/photos/*.jpg"))
if len(svg) != 16:
    warn(f"images/svg : {len(svg)} fichiers (16 attendus)")
if len(ph) != 6:
    warn(f"images/photos : {len(ph)} fichiers (6 attendus)")
cov = os.path.join(D, "images/couverture/couverture-golab-gol-mohammadi-fa.jpg")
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

# prudence : allegation therapeutique interdite (dont sommeil, anxiete, migraine, taches)
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"(درمان|رفع|مداوای)\s*(افسردگی|اضطراب|بی‌خوابی|بی خوابی|خواب|میگرن|"
                         r"آکنه|جوش|لک|ملاسما|اگزما|پسوریازیس|بیماری|تومور|سرطان|ریزش|زخم|"
                         r"سوختگی|التهاب|چین‌وچروک|قرمزی|خارش|ترمیم)", t):
        before = t[max(0, m.start() - 140):m.start()]
        after = t[m.end():m.end() + 140]
        guard_before = ["پرهیز", "بدون", "نیست", "نه ", "ممنوع", "خارج", "ادعای", "ادعاهای",
                        "قلمرو", "خط سرخ", "برچسب", "روند تجاری", "نمی", "نباید",
                        "بازنویسی", "حذف", "مشکل", "غیرمجاز", "جدول", "کنار گذاشتن"]
        guard_after = ["نمی", "نکن", "نیست", "ممنوع", "خارج", "ادعا", "پزشک", "درمانی",
                       "غیرمجاز", "حذف", "قابل قبول"]
        if any(g in before for g in guard_before) or any(g in after for g in guard_after):
            continue
        warn(f"{os.path.basename(f)}: allegation therapeutique non encadree — «{m.group(0)}»")

# securite : toute mention « ضدعفونی » doit etre encadree (le golab n'est pas un antiseptique)
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"ضدعفونی", t):
        win = t[max(0, m.start() - 120):m.end() + 120]
        if not any(k in win for k in ("نیست", "ممنوع", "بدون", "نه ", "پرهیز", "قلمرو", "نمی",
                                       "واقعیت", "ندار", "قابل اتکا")):
            warn(f"{os.path.basename(f)}: mention de desinfection non encadree — «{win[:110]}»")

# securite : « دوآتشه » doit toujours etre defini techniquement
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"دوآتشه", t):
        win = t[max(0, m.start() - 160):m.end() + 160]
        if not any(k in win for k in ("فنی", "تعریف", "نسبت", "تقطیر دوباره", "سند", "نیازمند")):
            warn(f"{os.path.basename(f)}: «دوآتشه» sans definition technique — «{win[:110]}»")

# securite : ISO 11930, ISO 3960, ISO 22716 et valeurs de pH dans le chapitre 12
for k in ("ISO 11930", "۵ تا ۵٫۵", "۴٫۸ تا ۵٫۲"):
    if k not in ch12n:
        warn(f"12: valeur de securite absente — « {k} »")
whole = " ".join(open(f, encoding="utf-8").read() for f in FILES)
# la definition technique de « دوآتشه » doit exister quelque part dans le livre (ch.3 et ch.13)
if not any(term in whole for term in ("دوباره تقطیر", "تقطیر دوباره", "به معنای فنی")):
    warn("definition technique de « دوآتشه » absente du livre")
for k in ("ISO 11930", "ISO 3960", "ISO 22716", "ISO 21149", "ISO 16212"):
    if k not in whole:
        warn(f"norme absente du livre — « {k} »")

# securite : ligne rouge « le golab n'est pas un conservateur »
if whole.count("نگه‌دارنده نیست") < 3:
    warn("ligne rouge « گلاب نگه‌دارنده نیست » trop peu repetee")

# securite : patch test toujours sur l'avant-bras, jamais sur le visage
for chname in ("12-kargah-panj-formool-goli.md", "13-barchasb-edaa.md",
               "15-natijegiri.md", "18-payvastha.md"):
    t = open(os.path.join(D, "chapitres", chname), encoding="utf-8").read()
    if "پچ تست" in t and "بازوی داخلی" not in t:
        warn(f"{chname}: پچ تست sans mention de l'avant-bras (بازوی داخلی)")
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"پچ تست[^.\n]{0,40}(صورت|پلک|لب)", t):
        win = t[m.start():m.end() + 40]
        if "نه" in win or "بدون" in win or "پرهیز" in win:
            continue
        warn(f"{os.path.basename(f)}: پچ تست sur une zone interdite — «{win[:110]}»")

print(f"\n{len(FILES)} fichiers, {len(svg)} SVG, {len(ph)} photos, {bad} avertissement(s)")
sys.exit(0 if ok else 1)
