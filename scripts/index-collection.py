#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genere content/livres/INDEX-COLLECTION.md : index des 50 volumes de la collection persane
(numero du plan, slug, titre, statut, chapitres, mots, tableaux, illustrations, pages estimees).
Usage : python3 scripts/index-collection.py
"""
import glob, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLAN = os.path.join(ROOT, "content/manuscrits/PLAN-50-LIVRES.md")
LIVRES = os.path.join(ROOT, "content/livres")
OUT = os.path.join(LIVRES, "INDEX-COLLECTION.md")

# correspondance numero du plan -> slug (fixee a la main : les titres ont pu etre retouches)
SLUGS = {
    1: "niacinamide-fa", 2: "vitamine-c-fa", 3: "zad-aftab-spf-fa", 4: "retinol-fa",
    5: "pust-charb-akne-fa", 6: "pust-hassas-fa", 7: "hyaluronic-fa", 8: "pust-mokhtalet-fa",
    9: "antioxidant-fa", 10: "garmaye-jonoob-fa", 11: "piling-asidi-fa", 12: "lak-va-pigmentasion-fa",
    13: "zed-cherook-peptide-fa", 14: "krem-dor-cheshm-fa", 15: "mask-soorat-fa", 16: "piling-molayem-fa",
    17: "krem-shab-fa", 18: "posht-az-darman-fa", 19: "dast-pa-nakhon-fa", 20: "grooming-mardane-fa",
    21: "rizesh-mo-fa", 22: "shampoo-zed-shure-fa", 23: "mask-mo-rang-shode-fa", 24: "roghanhaye-giahi-mo-fa",
    25: "serm-mo-aminoasid-fa", 26: "shampoo-bedoone-sls-sles-fa", 27: "mo-farfari-mojad-fa",
    28: "asib-shimiai-mo-bazsazi-fa", 29: "kerm-powder-pooshesh-fa", 30: "rimel-mozheh-imani-fa",
    31: "rojleb-bedoon-khoshki-fa", 32: "poodr-kansiler-mandegari-fa", 33: "arayesh-zedab-mandegar-fa",
    34: "atr-odkolon-fa", 35: "arayesh-havaye-garm-rotubat-fa", 36: "giyahan-darouei-mahsoolat-arayeshi-fa",
    37: "golab-gol-mohammadi-fa", 38: "roghan-zeytoon-argan-joojoba-fa", 39: "saboon-sard-sonati-fa",
    40: "aloe-vera-fa", 41: "krem-giahi-khaneghi-fa", 42: "emulsionha-paedari-fa", 43: "negahdarandeha-fa",
    44: "ph-mahsoolat-moraghebati-fa", 45: "arzyabi-hessi-paedari-fa", 46: "khandan-fehrest-inci-fa",
    47: "tolid-koochak-meghyas-fa", 48: "sabt-mahsool-arayeshi-fa", 49: "brandsazi-foroosh-online-fa",
    50: "imeni-mahsoolat-koodakan-fa",
}
SECTIONS = [(1, 20, "مراقبت پوست"), (21, 28, "مو"), (29, 35, "آرایش"), (36, 41, "گیاهی و طبیعی"),
            (42, 47, "علم فرمولاسیون"), (48, 50, "کسب‌وکار و ایمنی")]
FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa(n):
    return f"{n:,}".replace(",", "٬").translate(FA) if isinstance(n, int) else str(n)


def mesure(d):
    """Utilise scripts/compte-pages-mots.py (barème commun) ; retourne (mots, tableaux, illus, pages)."""
    try:
        r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts/compte-pages-mots.py"), d],
                           capture_output=True, text=True, timeout=60).stdout
        m = re.search(r"mots : (\d+) \| tableaux : (\d+) \| illustrations : (\d+)", r)
        p = re.search(r"≈ (\d+) pages", r)
        return int(m.group(1)), int(m.group(2)), int(m.group(3)), int(p.group(1))
    except Exception:
        return None


plan_titles = {int(m.group(1)): m.group(2).strip()
               for m in re.finditer(r"^(\d+)\. (.+)$", open(PLAN, encoding="utf-8").read(), re.M)}

rows, tot = [], {"mots": 0, "tableaux": 0, "illus": 0, "pages": 0, "complets": 0}
for n in range(1, 51):
    slug = SLUGS[n]
    d = os.path.join(LIVRES, slug)
    meta = json.load(open(os.path.join(d, "meta.json"), encoding="utf-8"))
    nch = len(glob.glob(os.path.join(d, "chapitres/*.md")))
    cov = bool(glob.glob(os.path.join(d, "images/couverture/*")))
    html = os.path.exists(os.path.join(d, "livre.html"))
    ms = mesure(d) or (0, 0, 0, 0)
    complet = "کامل" in meta.get("statut", "") or "نگارش کامل" in meta.get("statut", "")
    tot["mots"] += ms[0]; tot["tableaux"] += ms[1]; tot["illus"] += ms[2]; tot["pages"] += ms[3]
    tot["complets"] += complet
    rows.append((n, slug, meta.get("titre", plan_titles.get(n, "")), complet, nch, ms, cov, html))

slugs_principaux = set(SLUGS.values())
references = []
for d in sorted(glob.glob(os.path.join(LIVRES, "*"))):
    slug = os.path.basename(d)
    meta_path = os.path.join(d, "meta.json")
    if slug in slugs_principaux or not os.path.isdir(d) or not os.path.exists(meta_path):
        continue
    meta = json.load(open(meta_path, encoding="utf-8"))
    references.append((slug, meta, len(glob.glob(os.path.join(d, "chapitres/*.md"))), mesure(d) or (0, 0, 0, 0)))

L = ["# فهرست مجموعهٔ پنجاه‌جلدی «فرمولاسیون و بهداشت»", "",
     "_تولید خودکار با `scripts/index-collection.py`؛ ویرایش دستی نکنید._", "",
     f"- جلدهای کامل: **{fa(tot['complets'])} از ۵۰**",
     f"- مجموع ۵۰ جلد اصلی: {fa(tot['mots'])} واژه · {fa(tot['tableaux'])} جدول · {fa(tot['illus'])} تصویر · ≈ {fa(tot['pages'])} صفحه",
     f"- دامنهٔ بالا فقط ۵۰ جلد برنامهٔ اصلی را در بر می‌گیرد؛ {fa(len(references))} مرجع تکمیلی در بخش پایانی جداگانه فهرست شده‌اند.",
     "- بارم صفحه: ۳۱۰ واژه در صفحه، +۰٫۲۵ هر جدول، +۰٫۳۵ هر تصویر (`scripts/compte-pages-mots.py`)",
     "- هر جلد: `content/livres/<slug>/` → `meta.json`، `00-plan.md` (ساختار، تقسیم صفحات، جدول ضدتکرار)، `chapitres/`، `images/`، `livre.html`",
     "- پیش‌نمایش: `python3 tools/livres/make-preview.py` سپس `http://<host>:8000/<slug>/`", ""]
for a, b, name in SECTIONS:
    L += [f"## {name} ({fa(a)} تا {fa(b)})", "",
          "| # | عنوان | slug | وضعیت | فصل‌ها | واژه | جدول | تصویر | ≈ صفحه | جلد | HTML |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for n, slug, titre, complet, nch, ms, cov, html in rows[a - 1:b]:
        L.append(f"| {fa(n)} | {titre} | `{slug}` | {'✅ کامل' if complet else '⏳'} | {fa(nch)} | {fa(ms[0])} | {fa(ms[1])} | {fa(ms[2])} | {fa(ms[3])} | {'✅' if cov else '—'} | {'✅' if html else '—'} |")
    L.append("")
if references:
    extra_totals = [sum(ref[3][i] for ref in references) for i in range(4)]
    L += ["## مراجع تکمیلی (خارج از ۵۰ جلد اصلی)", "",
          "این مجلدها در برنامهٔ پنجاه‌جلدی نیستند و در جمع‌های بالای صفحه محاسبه نشده‌اند.", "",
          "| عنوان | slug | زبان | فصل‌ها | واژه | جدول | تصویر | ≈ صفحه |",
          "|---|---|---|---|---|---|---|---|"]
    for slug, meta, nch, ms in references:
        language = {"fa": "فارسی", "fr": "فرانسوی", "en": "انگلیسی"}.get(meta.get("langue"), meta.get("langue", "نامشخص"))
        L.append(f"| {meta.get('titre', '')} | `{slug}` | {language} | {fa(nch)} | {fa(ms[0])} | {fa(ms[1])} | {fa(ms[2])} | {fa(ms[3])} |")
    L += ["", f"جمع مراجع تکمیلی: {fa(extra_totals[0])} واژه · {fa(extra_totals[1])} جدول · {fa(extra_totals[2])} تصویر · ≈ {fa(extra_totals[3])} صفحه", ""]
L += ["## یادداشت ارجاع‌های میان‌جلدی", "",
      "ارجاع «جلد N» در متن‌ها به شماره‌گذاری همین فهرست است. بازبینی سراسری (۲۰۲۶-۱۰-۱۶) ارجاع‌های",
      "اشتباه به ضدآفتاب (۳۵ → ۳)، مرطوب‌کننده (۳۱ → ۷)، کرم شب (۲ → ۱۷) و ضدآب (۳۱ → ۳۳) را اصلاح کرد.", ""]
open(OUT, "w", encoding="utf-8").write("\n".join(L))
print(f"OK : {OUT} — {tot['complets']}/50 complets, ≈ {tot['pages']} pages")
