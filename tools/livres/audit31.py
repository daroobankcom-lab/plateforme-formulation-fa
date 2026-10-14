# -*- coding: utf-8 -*-
"""Audit typographique et de coherence du livre #31 « رژلب بدون خشکی ».

Verifie : caracteres etrangers (CJK/cyrillique), latin colle au persan sans espace,
coquilles frequentes, images referencees presentes sur le disque, exigences fixes des cinq
formules (+ la variante) du chapitre 12, prudence sur les recettes maison et sur les
allegations de traitement, et presence des 16 SVG, 6 photos et de la couverture.
"""
import glob
import os
import re
import sys

D = "/home/user/plateforme-formulation-fa/content/livres/rojleb-bedoon-khoshki-fa"
FILES = sorted(glob.glob(D + "/chapitres/*.md"))

WHITELIST_GLUE = ["VP/VA", "PVP", "pH", "INCI", "TiO2", "CI", "NP", "ISO", "PAO", "Hم", "TEWL",
                  "SPF", "UVB", "UVA", "EC", "EU", "MoCRA", "NMPA"]

FOREIGN = re.compile(r"[\u3040-\u30FF\uAC00-\uD7AF\u4E00-\u9FFF\u0400-\u04FF]")

TYPO = {
    "رژلبها": "رژلب‌ها",
    "لبها": "لب‌ها",
    "مومها": "موم‌ها",
    "پیگمنتها": "پیگمنت‌ها",
    "جدا‌شدگی‌‌": "جدا‌شدگی",
    "بدونآب": "بدون آب",
    "بیرنگ": "بی‌رنگ",
    "نیمهجامد": "نیمه‌جامد",
    "چندهفته": "چند هفته",
    "رنگثابت": "رنگ‌ثابت",
    "خوشبینانه‌ی": "خوش‌بینانهٔ",
}

REQUIREMENTS = ["پچ تست", "مرجع رسمی بازار", "ادعای درمان", "توقف", "نگه‌دارنده", "بلع"]
N_FORMULES = 6  # 5 formules + la variante sans parfum (12-6)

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

# chapitre 12 : les six exigences fixes dans les cinq formules (+ la variante)
ch12 = open(D + "/chapitres/12-kargah-panj-formool-rojleb.md", encoding="utf-8").read()
ch12n = re.sub(r"\s+", " ", ch12.replace(">", " "))
for req in REQUIREMENTS:
    n = ch12n.count(req)
    if n < N_FORMULES:
        warn(f"12: exigence « {req} » presente {n} fois (< {N_FORMULES})")

# illustration : 16 SVG + 6 photos + couverture
svg = sorted(glob.glob(D + "/images/svg/*.svg"))
ph = sorted(glob.glob(D + "/images/photos/*.jpg"))
if len(svg) != 16:
    warn(f"images/svg : {len(svg)} fichiers (16 attendus)")
if len(ph) != 6:
    warn(f"images/photos : {len(ph)} fichiers (6 attendus)")
cov = os.path.join(D, "images/couverture/couverture-rojleb-bedoon-khoshki-fa.jpg")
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

# prudence : aucune recette maison de produit aqueux (ligne rouge du chapitre 10)
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"دستور خانگی", t):
        before = t[max(0, m.start() - 20):m.start()]
        after = t[m.end():m.end() + 60]
        if ("هیچ" in before or "بدون" in before
                or "نمی‌دهد" in after or "توصیه نمی‌شود" in after or "داده نمی‌شود" in after):
            continue
        warn(f"{os.path.basename(f)}: mention de recette maison sans mise en garde — "
             f"«{(before + m.group(0) + after)[:90]}»")

# prudence : allegeance de traitement (interdite hors negation)
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"(ترمیم|درمان)\s*(ترک|تبخال|زخم)", t):
        before = t[max(0, m.start() - 60):m.start()]
        after = t[m.end():m.end() + 60]
        guard_before = ["پرهیز", "بدون", "نیست", "ممنوع", "خارج", "ادعای", "ادعاهای", "قلمرو",
                        "خط سرخ", "برچسب", "روند تجاری", "درمانی", "نمی", "نباید", "تشخیص"]
        guard_after = ["نمی", "نکن", "نیست", "ممنوع", "خارج", "ادعا", "پزشک", "درمانی"]
        neg = (any(g in before for g in guard_before) or any(g in after for g in guard_after))
        if not neg:
            warn(f"{os.path.basename(f)}: allegeance de traitement non encadree — «{m.group(0)}»")

print(f"\n{len(FILES)} fichiers, {len(svg)} SVG, {len(ph)} photos, {bad} avertissement(s)")
sys.exit(0 if ok else 1)
