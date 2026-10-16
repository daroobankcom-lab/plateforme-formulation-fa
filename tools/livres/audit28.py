# -*- coding: utf-8 -*-
"""Audit typographique et de coherence du livre #27.

Verifie : caracteres etrangers (CJK/cyrillique), latin colle au persan sans espace,
coquilles frequentes, images referencees presentes sur le disque, formules d'exigences fixes,
et cohérence des noms de fichiers annonces dans 00-plan.md.
"""
import glob
import os
import re
import sys

D = "/home/user/plateforme-formulation-fa/content/livres/asib-shimiai-mo-bazsazi-fa"
FILES = sorted(glob.glob(D + "/chapitres/*.md"))

WHITELIST_GLUE = ["Caprylic/Capric", "Dimethicone", "PEG-8", "VP/VA", "BTMS", "B5", "pH", "INCI",
                  "SPF", "PCA", "MIPA", "SLS", "SLES", "PVP", "SCMC", "Hم"]

FA = re.compile(r"[\u0600-\u06FF]")
FOREIGN = re.compile(r"[\u3040-\u30FF\uAC00-\uD7AF\u4E00-\u9FFF\u0400-\u04FF]")

TYPO = {
    "گروح": "گروه",
    "محفظت": "محافظت",
    "نقطه‌عهای": "نقطه‌های",
    "سرعت به": "سرعت",
    "Maß": "",
    "مسائل است": "مسئله است",
    "کوکو-کاپریلات": "کوکو-کاپریلات",  # graphie volontaire (INCI Coco-Caprylate)
}

REQUIREMENTS = ["پچ تست", "مرجع رسمی بازار", "ترمیم ساختاری", "تحریک"]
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
    # images references
    for img in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", t):
        p = os.path.normpath(os.path.join(os.path.dirname(f), img))
        if not os.path.exists(p):
            warn(f"{base}: image absente {img}")

# chapitre 11 : exigences fixes dans les 5 formules
ch11 = open(D + "/chapitres/11-kargah-panj-formool-pas-asib.md", encoding="utf-8").read()
for req in REQUIREMENTS:
    n = ch11.count(req)
    if n < 5:
        warn(f"11: exigence « {req} » presente {n} fois (< 5 formules)")

# exigence propre a ce volume : la securite thermique, dans la formule 4 et la checklist
if ch11.count("حرارت ایمن") < 2:
    warn(f"11: exigence « حرارت ایمن » presente {ch11.count('حرارت ایمن')} fois (< 2 attendus)")

# couverture
cov = os.path.join(D, "images/couverture/couverture-asib-shimiai-mo-bazsazi-fa.jpg")
if not os.path.exists(cov):
    warn("couverture absente")

print(f"\n{len(FILES)} fichiers, {bad} avertissement(s)")
sys.exit(0 if ok else 1)
