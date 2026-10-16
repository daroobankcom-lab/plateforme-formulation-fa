# -*- coding: utf-8 -*-
"""Audit typographique et de coherence du livre #35 « آرایش در هوای گرم و مرطوب ».

Verifie : caracteres etrangers (CJK/cyrillique), latin colle au persan sans espace,
coquilles frequentes, images referencees presentes sur le disque, les six exigences fixes des
6 entrees de formule du chapitre 12, mention obligatoire sur les photos IA, prudence sur les
allegations therapeutiques, securite (patch test, pH, ISO 11930, hygiene en climat chaud).
Termine par : 16 SVG, 6 photos et couverture.
"""
import glob
import os
import re
import sys

D = "/home/user/plateforme-formulation-fa/content/livres/arayesh-havaye-garm-rotubat-fa"
FILES = sorted(glob.glob(D + "/chapitres/*.md"))

WHITELIST_GLUE = ["VP/VA", "PVP", "pH", "INCI", "CI", "ISO", "PAO", "SPF", "UVB", "UVA",
                  "EC", "EU", "MoCRA", "NMPA", "MQ", "GC", "MS", "SDS", "CoA", "Hم",
                  "RH", "T", "GMP", "UV", "P.A.O", "3-month"]

FOREIGN = re.compile(r"[\u3040-\u30FF\uAC00-\uD7AF\u4E00-\u9FFF\u0400-\u04FF]")

TYPO = {
    "پوششها": "پوشش‌ها",
    "پوستها": "پوست‌ها",
    "ذرهها": "ذره‌ها",
    "بدونآب": "بدون آب",
    "بیرنگ": "بی‌رنگ",
    "ابگریز": "آب‌گریز",
    "سبک‌ت‌رین": "سبک‌ترین",
    "خوش‌بینانه‌ی": "خوش‌بینانهٔ",
    "کم‌بو": "کم‌بو",
    "ضد آب": None,  # graphie volontaire : ne pas corriger
}

REQUIREMENTS = ["پچ تست", "مرجع رسمی بازار", "ادعای درمان", "توقف", "نگه‌دارنده", "بهداشت"]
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
ch12 = open(D + "/chapitres/12-kargah-panj-formool.md", encoding="utf-8").read()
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
cov = os.path.join(D, "images/couverture/couverture-arayesh-havaye-garm-rotubat-fa.jpg")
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

# prudence : aucune recette maison presentee comme sure
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"دستور خانگی|در خانه بسازید|ساخت در خانه", t):
        before = t[max(0, m.start() - 30):m.start()]
        after = t[m.end():m.end() + 90]
        if ("هیچ" in before or "بدون" in before or "نه " in before
                or "انجام نمی‌شود" in after or "نمی‌شود" in after or "توصیه نمی‌شود" in after
                or "خطر" in after):
            continue
        warn(f"{os.path.basename(f)}: mention de fabrication maison sans mise en garde — "
             f"«{(before + m.group(0) + after)[:100]}»")

# prudence : allegation therapeutique interdite (acne, taches, brulure, reparation)
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"(درمان|رفع|مداوای)\s*(آکنه|جوش|لک|ملاسما|سوختگی|آفتاب‌سوختگی|"
                         r"قرمزی|خارش|بثورات|ترمیم|چین‌وچروک)", t):
        before = t[max(0, m.start() - 140):m.start()]
        after = t[m.end():m.end() + 140]
        guard_before = ["پرهیز", "بدون", "نیست", "نه ", "ممنوع", "خارج", "ادعای", "ادعاهای",
                        "قلمرو", "خط سرخ", "برچسب", "روند تجاری", "نمی", "نباید",
                        "بازنویسی", "حذف", "مشکل", "غیرمجاز"]
        guard_after = ["نمی", "نکن", "نیست", "ممنوع", "خارج", "ادعا", "پزشک", "درمانی", "غیرمجاز"]
        if any(g in before for g in guard_before) or any(g in after for g in guard_after):
            continue
        warn(f"{os.path.basename(f)}: allegation therapeutique non encadree — «{m.group(0)}»")

# securite : hygiene en climat chaud (ajout d'eau/saline, partage d'outils, chaleur voiture)
ch14 = open(D + "/chapitres/14-rahnam-masrafkonandeh.md", encoding="utf-8").read()
for k in ("سالین", "ابزار", "خودرو", "سه‌ماهه"):
    if k not in ch14:
        warn(f"14: mot-cle de securite absent — « {k} »")

# securite : pH et ISO 11930 dans les formules aqueuses du chapitre 12
for k in ("ISO 11930", "۵ تا ۶", "۵٫۵ تا ۶٫۵"):
    if k not in ch12n:
        warn(f"12: valeur de securite absente — « {k} »")

# securite : patch test toujours sur l'avant-bras, jamais sur le visage
# (chaque mention n'a pas a detailler le protocole ; les chapitres qui decrivent la
#  regle — 12, 14, 15, 18 — doivent au moins nommer « بازوی داخلی »)
for chname in ("12-kargah-panj-formool.md", "14-rahnam-masrafkonandeh.md",
               "15-natijegiri.md", "18-payvastha.md"):
    t = open(os.path.join(D, "chapitres", chname), encoding="utf-8").read()
    if "پچ تست" in t and "بازوی داخلی" not in t:
        warn(f"{chname}: pچ تست sans mention de l'avant-bras (بازوی داخلی)")
for f in FILES:
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"پچ تست[^.\n]{0,40}(صورت|پلک|لب)", t):
        win = t[m.start():m.end() + 40]
        if "نه" in win or "بدون" in win or "پرهیز" in win:
            continue
        warn(f"{os.path.basename(f)}: pچ تست sur une zone interdite — «{win[:110]}»")

print(f"\n{len(FILES)} fichiers, {len(svg)} SVG, {len(ph)} photos, {bad} avertissement(s)")
sys.exit(0 if ok else 1)
