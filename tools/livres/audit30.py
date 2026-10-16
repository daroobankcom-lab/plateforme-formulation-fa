# -*- coding: utf-8 -*-
"""Audit typographique et de coherence du livre #30 « ریمل و مژه: ایمنی و فرمولاسیون ».

Verifie : caracteres etrangers (CJK/cyrillique), latin colle au persan sans espace,
coquilles frequentes, images referencees presentes sur le disque, exigences fixes des cinq
formules du chapitre 12, exigence speciale du produit anhydre, et presence de la couverture.
"""
import glob
import os
import re
import sys

D = "/home/user/plateforme-formulation-fa/content/livres/rimel-mozheh-imani-fa"
FILES = sorted(glob.glob(D + "/chapitres/*.md"))

WHITELIST_GLUE = ["VP/VA", "PVP", "pH", "INCI", "MQ", "TiO2", "CI", "B5", "Hم", "PAO"]

FA = re.compile(r"[\u0600-\u06FF]")
FOREIGN = re.compile(r"[\u3040-\u30FF\uAC00-\uD7AF\u4E00-\u9FFF\u0400-\u04FF]")

TYPO = {
    "مژهها": "مژه‌ها",
    "ریملها": "ریمل‌ها",
    "کپسولهسازی": "کپسوله‌سازی",
    "خودآرایی": "خودآرایی",
    "پلیمری‌": "پلیمری",
    "ژل‌مانند‌": "ژل‌مانند",
    "بدونآب": "بدون آب",
}

REQUIREMENTS = ["آزمون تحریک پوست", "مرجع رسمی بازار", "رشد مژه", "توقف", "نگه‌دارنده",
                "PAO سه ماه"]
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
    for wrong, right in TYPO.items():
        if wrong in t and right and wrong != right:
            warn(f"{base}: coquille « {wrong} » → « {right} »")
    # graphies collees : lettre persane suivie d'une lettre latine, et l'inverse
    for m in re.finditer(r"[\u0600-\u06FF][A-Za-z]", t):
        frag = m.group(0)
        if not any(w in frag for w in WHITELIST_GLUE):
            warn(f"{base}: graphie collee «{frag}»")
    for m in re.finditer(r"[A-Za-z][\u0600-\u06FF]", t):
        frag = m.group(0)
        if frag[1] in "\u060c\u061b\u061f\u066b\u066c\u0669\u0660-\u0669()\u2039\u203a":
            continue
        if not any(w in frag for w in WHITELIST_GLUE):
            warn(f"{base}: graphie collee «{frag}»")
    # images referencees
    for img in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", t):
        p = os.path.normpath(os.path.join(os.path.dirname(f), img))
        if not os.path.exists(p):
            warn(f"{base}: image absente {img}")

# chapitre 12 : les six exigences fixes dans les cinq formules
ch12 = open(D + "/chapitres/12-kargah-panj-formool-rimel.md", encoding="utf-8").read()
ch12n = re.sub(r"\s+", " ", ch12.replace(">", " "))
for req in REQUIREMENTS:
    n = ch12n.count(req)
    if n < 5:
        warn(f"12: exigence « {req} » presente {n} fois (< 5 formules)")

# illustration : 16 SVG + 6 photos + couverture
svg = sorted(glob.glob(D + "/images/svg/*.svg"))
ph = sorted(glob.glob(D + "/images/photos/*.jpg"))
if len(svg) != 16:
    warn(f"images/svg : {len(svg)} fichiers (16 attendus)")
if len(ph) != 6:
    warn(f"images/photos : {len(ph)} fichiers (6 attendus)")
cov = os.path.join(D, "images/couverture/couverture-rimel-mozheh-imani-fa.jpg")
if not os.path.exists(cov):
    warn("couverture absente")

# images reellement citees dans les chapitres
cited = set()
for f in FILES:
    for img in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", open(f, encoding="utf-8").read()):
        cited.add(os.path.basename(img))
print(f"illustrations citees : {len(cited)} (16 SVG + 6 photos attendus)")

# controle de prudence : aucune recette maison de lash lift / extension
# (une formulation negative — « هیچ دستور خانگی … نیست » — est conforme)
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"دستور خانگی.{0,40}(لیفت|اکستنشن|چسب)", t):
        before = t[max(0, m.start() - 12):m.start()]
        if "هیچ" in before or "بدون" in before:
            continue
        warn(f"{os.path.basename(f)}: mention d'une recette maison de lift/extension")

print(f"\n{len(FILES)} fichiers, {len(svg)} SVG, {len(ph)} photos, {bad} avertissement(s)")
sys.exit(0 if ok else 1)
