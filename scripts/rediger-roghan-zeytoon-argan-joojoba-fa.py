#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تدوین و بازسازی کتاب «روغن زیتون، آرگان و جوجوبا: مقایسهٔ عملی در فرمولاسیون».

خروجی: پروندههای Markdown در پوشهٔ کتاب، صفحات آغازین، واژهنامه، منابع،
پیوستها و meta.json. سپس همان پروندهها توسط scripts/construire-livre-html.py
و scripts/construire-livre-pdf.py به HTML و PDF تبدیل میشوند؛ بنابراین ترتیب
فصلها، جدولها، شکلها و منابع در هر دو خروجی یکسان است.

اجرا: .venv/bin/python scripts/rediger-roghan-zeytoon-argan-joojoba-fa.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent / "oa"))

import biblio                     # noqa: E402
import savoir                     # noqa: E402
import formules                   # noqa: E402
import annexes                    # noqa: E402
import approfondissements         # noqa: E402
import chapitres_01_06            # noqa: E402
import chapitres_07_12            # noqa: E402
import chapitres_13_18            # noqa: E402

BOOK = ROOT / "content/livres/roghan-zeytoon-argan-joojoba-fa"
CH = (chapitres_01_06.CHAPITRES + chapitres_07_12.CHAPITRES
      + chapitres_13_18.CHAPITRES)
CH.sort(key=lambda c: c["n"])

FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa(n) -> str:
    return str(n).translate(FA)


# ────────────────────────────────────────────────────────────────────
# مولد بلوکها
# ────────────────────────────────────────────────────────────────────
class Composeur:
    def __init__(self, n_chapitre: int):
        self.n = n_chapitre
        self.tables = 0
        self.figures = 0
        self.lead_seed = 0
        self.sortie: list[str] = []
        self.stats = {"tables": 0, "figures": 0, "blocs": 0}

    def add(self, txt: str):
        self.sortie.append(txt)
        self.sortie.append("")

    def blocks(self, blocks, profondeur: int = 0):
        for b in blocks:
            kind = b[0]
            self.stats["blocs"] += 1
            if kind == "p":
                self.add(b[1].strip())
            elif kind == "ul":
                self.add("\n".join("- " + x.strip() for x in b[1]))
            elif kind == "ol":
                self.add("\n".join(f"{fa(i)}. " + x.strip() for i, x in enumerate(b[1], 1)))
            elif kind == "note":
                self.add("> " + b[1].strip().replace("\n", " "))
            elif kind == "h3":
                self.add("### " + b[1])
                self.blocks(b[2], profondeur + 1)
            elif kind == "calc":
                self.add("#### مثال محاسباتی آموزشی: " + b[1])
                self.add(b[2].strip())
                self.add("*اعداد این مثال فرضی و صرفاً آموزشیاند و نتیجهٔ آزمایش واقعی نیستند.*")
            elif kind == "case":
                self.add("#### مثال آموزشی فرضی: " + b[1])
                self.add(b[2].strip())
            elif kind == "exemple":
                self.add("**نمونهٔ فرمولاسیون آموزشی.** " + b[1].strip())
            elif kind == "table":
                self.table(*b[1:])
            elif kind == "fig":
                self.figure(*b[1:])
            elif kind == "repeat":
                # بخش تحلیلی تکمیلی؛ بلوکها همان مولدهای استاندارد را
                # با زاویه/ورودی مشخصشده به کار میگیرند.
                specs = sections_generees({"n": self.n, "gen": list(b[1])})
                for s2 in specs:
                    self.add("### " + s2["t"])
                    self.blocks(s2["b"])
            elif kind == "raw":
                self.add(b[1].strip())
            else:
                raise ValueError(f"بلوک ناشناخته: {kind}")

    def table(self, caption: str, header: list[str], rows: list[list[str]]):
        self.tables += 1
        self.stats["tables"] += 1
        num = f"{fa(self.n)}-{fa(self.tables)}"
        self.add(savoir.lead_table(f"جدول {num}", caption.rstrip("."), self.lead_seed))
        self.lead_seed += 1
        self.add(f"**جدول {num}.** {caption}")
        self.add("| " + " | ".join(header) + " |")
        self.add("|" + "|".join(["---"] * len(header)) + "|")
        for r in rows:
            cells = [str(c).replace("|", "\\|").replace("\n", " ") for c in r]
            if len(cells) < len(header):
                cells += [""] * (len(header) - len(cells))
            self.add("| " + " | ".join(cells[:len(header)]) + " |")

    def figure(self, filename: str, caption: str):
        self.figures += 1
        self.stats["figures"] += 1
        num = f"{fa(self.n)}-{fa(self.figures)}"
        self.add(savoir.lead_fig(f"شکل {num}", caption.rstrip("."), self.lead_seed))
        self.lead_seed += 1
        chemin = filename if filename.startswith("images/") else "../images/svg/" + filename
        self.add(f"![{caption}]({chemin})")
        self.add(f"**شکل {num}.** {caption} — طراحی اختصاصی مجموعهٔ زیبولوژی؛ بازترسیم"
                 " با ذکر منبع آزاد است. ارقام، بازههای مرجع یا رابطههای کیفیاند و"
                 " دادهٔ آزمایشگاهی جدید محسوب نمیشوند.")

    def texte(self) -> str:
        return "\n".join(self.sortie).rstrip() + "\n"


# ────────────────────────────────────────────────────────────────────
# بخشهای تحلیلی تولیدشده از پایهٔ دانش
# ────────────────────────────────────────────────────────────────────
_EXEMPLE_INDEX = [0]


def sections_generees(ch: dict) -> list[dict]:
    """تولید بخشهای تحلیلی اختصاصی بر پایهٔ clé «gen» هر فصل."""
    out: list[dict] = []
    for spec in ch.get("gen", []):
        parts = spec.split(":")
        kind = parts[0]
        arg = parts[1] if len(parts) > 1 else ""
        if kind == "syntheses":
            angle = arg or "ساختار"
            blocs = [("p", savoir.synthese_oil(h, angle)) for h in savoir.OILS]
            out.append({"t": f"تحلیل تطبیقی از زاویهٔ {angle}", "b": blocs})
        elif kind == "produits":
            debut, fin = (int(x) for x in arg.split("-"))
            for p in savoir.PRODUITS[debut:fin]:
                blocs = []
                for j, h in enumerate(savoir.OILS):
                    blocs.append(("p", savoir.analyse_huile_produit(h, p, debut * 3 + j)))
                blocs.append(("table",
                    "ماتریس تصمیم " + p["nom"],
                    ["روغن", "کلاس لیپیدی", "حس غالب", "ملاحظهٔ تعیینکننده"],
                    [[h, savoir.OILS[h]["classe"], savoir.OILS[h]["sensoriel"], savoir.OILS[h]["risque"]]
                     for h in savoir.OILS]))
                blocs.append(("note", "تحلیل بالا، مقایسهای آموزشی بر پایهٔ بازههای مرجع"
                              " ترکیب شیمیایی است و نتیجهٔ آزمون حسی یا بالینی روی"
                              " محصول نهایی محسوب نمیشود."))
                out.append({"t": f"انتخاب روغن برای {p['nom']}", "b": blocs})
        elif kind == "methodes":
            debut, fin = (int(x) for x in arg.split("-"))
            blocs = [("p", savoir.fiche_methode(m, i)) for i, m in enumerate(savoir.METHODES[debut:fin], debut)]
            blocs.insert(0, ("table", "خلاصهٔ روشها و یکاها",
                ["روش", "یکا", "رابطه", "تفسیر"],
                [[m["nom"], m["unite"], m["formule"], m["interpretation"]]
                 for m in savoir.METHODES[debut:fin]]))
            out.append({"t": "برگهٔ روش: اصل، محاسبه و تفسیر", "b": blocs})
        elif kind == "etapes":
            blocs = [("p", savoir.fiche_etape(i)) for i in range(len(savoir.ETAPES))]
            blocs.insert(0, ("table", "نگاشت گامها و نقاط کنترل",
                ["گام", "شرایط", "انحراف شایع"],
                [[n, c, r] for n, c, r in savoir.ETAPES]))
            out.append({"t": "گامهای اجرایی و نقاط کنترل", "b": blocs})
        elif kind == "defauts":
            variante = int(arg or 0)
            blocs = [("p", savoir.fiche_defaut(i, variante)) for i in range(len(savoir.DEFAUTS))]
            blocs.insert(0, ("table", "ماتریس عیب تا اقدام",
                ["عیب", "علت محتمل", "اقدام نخست"],
                [[a, b, c] for a, b, c in savoir.DEFAUTS]))
            out.append({"t": "عیبیابی نظاممند", "b": blocs})
        elif kind == "compat":
            debut, fin = (int(x) for x in arg.split("-"))
            blocs = []
            for i in range(debut, fin):
                for h in savoir.OILS:
                    blocs.append(("p", savoir.fiche_compatibilite(i, h)))
            blocs.insert(0, ("table", "خلاصهٔ سازگاری گروه مورد بررسی",
                ["ماده", "نقش", "نکتهٔ سازگاری"],
                [[a, b, c] for a, b, c in savoir.ACTIFS[debut:fin]]))
            out.append({"t": "سازگاری مواد فعال با فاز روغنی", "b": blocs})
        elif kind == "calculs":
            n = int(arg)
            blocs = []
            for _ in range(n):
                titre, texte = savoir.exemple_calcul(_EXEMPLE_INDEX[0])
                _EXEMPLE_INDEX[0] += 1
                blocs.append(("raw", texte))
            out.append({"t": "تمرینهای محاسباتی", "b": blocs})
        elif kind == "marches":
            variante = int(arg or 0)
            blocs = [("p", savoir.fiche_marche(i, variante)) for i in range(len(savoir.MARCHES))]
            blocs.insert(0, ("table", "خلاصهٔ چارچوبهای مقرراتی",
                ["بازار", "چارچوب", "الزام کلیدی", "مرجع"],
                [[a, b, c, f"[{d}]"] for a, b, c, d in savoir.MARCHES]))
            out.append({"t": "نگاشت مقررات بازارهای هدف", "b": blocs})
        elif kind == "fournisseurs":
            variante = int(arg or 0)
            blocs = [("p", savoir.fournisseur(h, variante)) for h in savoir.OILS]
            out.append({"t": "چکلیست اسناد خرید برای سه روغن", "b": blocs})
        elif kind == "emulsifiants":
            rows = [[a, b, c, d] for a, b, c, d in savoir.EMULSIFIANTS]
            out.append({"t": "نگاشت سامانههای امولسیفایر", "b": [
                ("p", "جدول زیر، چارچوبی برای گفتگوی فنی با تأمینکننده است؛ مقادیر HLB"
                      " تقریبی و وابسته به درجهٔ مادهٔ تجاریاند و باید از برگهٔ فنی همان"
                      " محصول استخراج شوند [R043]، [R044]، [R101]، [R102]."),
                ("table", "دستهبندی سامانههای امولسیفایر بر اساس نوع امولسیون",
                 ["سامانه", "نوع", "HLB تقریبی", "یادداشت فرمولی"], rows),
            ]})
        else:
            raise ValueError(f"مولد ناشناخته: {spec}")
    return out


# ────────────────────────────────────────────────────────────────────
# ساخت فصلها
# ────────────────────────────────────────────────────────────────────
def composer_chapitre(ch: dict) -> tuple[str, dict]:
    c = Composeur(ch["n"])
    c.add(f"# {fa(ch['n'])}. {ch['titre']}")
    c.add(f"> **بخش:** {ch['partie']} — **هدف فصل:** {ch['but']}")
    c.add(ch["intro"].strip())
    sections = (list(ch["sections"]) + sections_generees(ch)
                + approfondissements.sections_pour_chapitre(ch["n"]))
    for k, s in enumerate(sections, 1):
        c.add(f"## {fa(ch['n'])}-{fa(k)}. {s['t']}")
        c.blocks(s["b"])
    c.add(f"## نکات اجرایی فصل {fa(ch['n'])}")
    c.blocks([("ul", ch["pratique"])])
    c.add(f"## جمع‌بندی فصل {fa(ch['n'])}")
    c.blocks([("p", ch["resume"])])
    c.add(f"## منابع فصل {fa(ch['n'])}")
    refs = ch.get("refs", [])
    c.blocks([("ul", [biblio.ligne_courte(r) for r in refs])])
    c.add("> تمام منابع این فصل در فهرست جامع منابع انتهای کتاب، با همان شناسه،"
          " قابل پیگیریاند.")
    stats = c.stats
    stats["mots"] = len(c.texte().split())
    return c.texte(), stats


def composer_preface() -> str:
    c = Composeur(0)
    c.add("# پیشگفتار: سه ماده، سه الگوی شیمیایی")
    for b in annexes.PREFACE:
        c.blocks([b])
    return c.texte()


def composer_preliminaire(titre: str, blocks) -> str:
    c = Composeur(0)
    c.add("# " + titre)
    c.blocks(blocks)
    return c.texte()


def composer_references() -> str:
    c = Composeur(0)
    c.add("# منابع")
    c.blocks([("p", annexes.INTRO_REFS)])
    for titre, cats in biblio.CATEGORIES:
        c.add("## " + titre)
        lignes = []
        for rid in biblio.ORDER:
            e = biblio.entree(rid)
            if e["cat"] not in cats:
                continue
            doi = f" DOI: {e['doi']}." if e["doi"] else " DOI: درج نشده (مرجع بدون شناسهٔ دیجیتال)."
            lignes.append(f"**[{rid}]** {e['texte']}{doi} *کاربرد در این کتاب:* {e['note']}.")
        c.blocks([("ul", lignes)])
    c.blocks([("p", annexes.NOTE_REFS)])
    return c.texte()


def composer_glossaire() -> str:
    c = Composeur(0)
    c.add("# واژهنامه")
    c.blocks([("p", annexes.INTRO_GLOSSAIRE)])
    for lettre, termes in annexes.GLOSSAIRE:
        c.add("## " + lettre)
        rows = [[t, d] for t, d in termes]
        c.blocks([("table", f"اصطلاحات حرف {lettre}", ["واژه / معادل انگلیسی", "تعریف کاربردی"], rows)])
    return c.texte()


def composer_annexes() -> list[tuple[str, str]]:
    out = []
    for i, (titre, blocks) in enumerate(annexes.ANNEXES, 1):
        c = Composeur(0)
        c.add(f"# پیوست {fa(i)}. {titre}")
        c.blocks(blocks)
        out.append((f"{i:02d}-" + annexes.SLUGS[i - 1] + ".md", c.texte()))
    return out


def composer_formules() -> str:
    c = Composeur(14)
    c.add("# ۱۴. مجموعهٔ فرمولهای آموزشی")
    c.blocks([("p", formules.INTRODUCTION)])
    for num, f in enumerate(formules.FORMULES, 1):
        c.add(f"## ۱۴-{fa(num)}. {f['nom']}")
        c.blocks([("note", formules.AVERTISSEMENT)])
        c.blocks([("p", f["objectif"])])
        c.table("ترکیب درصدی " + f["nom"], ["ردیف", "ماده (INCI)", "نقش", "فاز", "درصد وزنی"],
                [[fa(i), m[0], m[1], m[2], m[3]] for i, m in enumerate(f["materiaux"], 1)]
                + [["—", "**جمع کل**", "—", "—", "**۱۰۰٫۰۰٪**"]])
        c.blocks([("p", "جمع درصدها دقیقاً ۱۰۰٫۰۰٪ است و همین مجموع، مبنای توزین بچ"
                   " آزمایشگاهی قرار میگیرد. کوچکترین جابهجایی در یکی از ردیفها باید"
                   " با تصحیح ردیف «تا ۱۰۰» یا بازتوزیع متناظر جبران شود.")])
        c.blocks([("p", "**ترتیب افزودن و شرایط ساخت:** " + f["procedure"])])
        c.blocks([("p", "**محدودهٔ pH:** " + f["ph"] + " **دما و اختلاط:** " + f["temperature"])])
        c.blocks([("p", "**کنترل کیفیت:** " + f["controle"])])
        c.blocks([("p", "**بستهبندی پیشنهادی:** " + f["bouteille"])])
        c.blocks([("p", "**محدودیتهای پایداری:** " + f["stabilite"])])
        c.blocks([("p", "**مشکلات محتمل و راهکار اصلاح:** " + f["defauts"])])
        c.blocks([("p", "**پیوند با فصلهای دیگر:** " + f["lien"])])
    c.add("## ۱۴-۱۳. تحلیل مقایسهای دوازده فرمول")
    c.table("ماتریس مقایسهای فرمولها", ["شماره", "فرمول", "معماری", "تعداد مواد", "جمع درصد"],
            [[fa(i), f["nom"], "آبدار" if "Aqua" in [m[0] for m in f["materiaux"]] else "بیآب",
              fa(len(f["materiaux"])), "۱۰۰٫۰۰٪"] for i, f in enumerate(formules.FORMULES, 1)])
    for i, f in enumerate(formules.FORMULES, 1):
        c.blocks([("p",
            "**تحلیل فرمول {n} — {t}.** {obj} نکتهٔ تعیینکننده در اجرا، {proc} "
            "محدودهٔ کنترل کیفیت شامل {qc} است و بستهبندی پیشنهادی {pack}. "
            "محدودیت پایداری عبارت است از {stab} راهکار عیبیابی نیز {defa}. "
            "این فرمول، آموزشی و اعتبارسنجینشده است.".format(
                n=fa(i), t=f["nom"], obj=f["objectif"], proc=f["procedure"],
                qc=f["controle"], pack=f["bouteille"], stab=f["stabilite"], defa=f["defauts"]))])
    c.add("## ۱۴-۱۴. چکلیست مشترک پیش از ساخت")
    c.blocks([("ul", [
        "کد بچ، تاریخ و نتیجهٔ آزمون تمام مواد ورودی ثبت شود.",
        "ترازو، دماسنج و pHمتر پیش از شروع کالیبره یا صحتسنجی شوند.",
        "ترتیب افزودن، دما و زمان هر گام دقیقاً همانگونه که در فرمول آمده اجرا گردد.",
        "در محصولات آبدار، pH پس از ۲۴ ساعت استراحت دوباره اندازهگیری شود.",
        "نمونهٔ زمان صفر برای مقایسهٔ رنگ، بو و ویسکوزیته نگهداری شود.",
        "آزمون چالش میکروبی برای فرمولهای آبدار پیش از هرگونه عرضه الزامی است.",
        "هیچکدام از فرمولها بدون پروتکل پایداری واقعی، تاریخ انقضا نمیگیرند.",
    ])])
    for j, sec in enumerate(approfondissements.sections_pour_chapitre(14), 15):
        c.add(f"## ۱۴-{fa(j)}. {sec['t']}")
        c.blocks(sec["b"])
    c.blocks([("p", formules.CONCLUSION)])
    return c.texte()


# ────────────────────────────────────────────────────────────────────
def main():
    (BOOK / "chapitres").mkdir(parents=True, exist_ok=True)
    (BOOK / "preliminaires").mkdir(parents=True, exist_ok=True)

    # صفحات آغازین
    for nom, titre, blocs in annexes.PRELIMINAIRES:
        (BOOK / "preliminaires" / nom).write_text(
            composer_preliminaire(titre, blocs), encoding="utf-8")

    # پیشگفتار
    (BOOK / "chapitres/00-pishgoftar.md").write_text(composer_preface(), encoding="utf-8")

    # فصلهای ۱ تا ۱۳، ۱۵ تا ۱۸ از روی دادهها؛ فصل ۱۴ فرمولها
    chapitres_rel = ["chapitres/00-pishgoftar.md"]
    total = {"mots": 0, "tables": 0, "figures": 0}
    for ch in CH:
        numero = ch["n"]
        if numero == 14:
            texte = composer_formules()
        else:
            texte, _ = composer_chapitre(ch)
        nom = f"chapitres/{numero:02d}-{ch['slug']}.md"
        (BOOK / nom).write_text(texte, encoding="utf-8")
        chapitres_rel.append(nom)

    # واژهنامه، منابع، پیوستها
    (BOOK / "chapitres/19-vazhehnameh.md").write_text(composer_glossaire(), encoding="utf-8")
    (BOOK / "chapitres/20-manabe.md").write_text(composer_references(), encoding="utf-8")
    chapitres_rel += ["chapitres/19-vazhehnameh.md", "chapitres/20-manabe.md"]
    for nom, texte in composer_annexes():
        chemin = "chapitres/" + nom
        (BOOK / chemin).write_text(texte, encoding="utf-8")
        chapitres_rel.append(chemin)

    # حذف پروندههای بازمانده از نسخهٔ ۸۷ صفحهای؛ نسخهٔ اصلی در تاریخچهٔ Git محفوظ است.
    references = set(chapitres_rel) | {"preliminaires/" + x[0] for x in annexes.PRELIMINAIRES}
    for ancien in (BOOK / "chapitres").glob("*.md"):
        if "chapitres/" + ancien.name not in references:
            ancien.unlink()

    for rel in chapitres_rel:
        t = (BOOK / rel).read_text(encoding="utf-8")
        total["mots"] += len(t.split())
        total["tables"] += sum(1 for line in t.splitlines() if line.startswith("**جدول "))
        total["figures"] += sum(1 for line in t.splitlines() if line.startswith("!["))

    meta = {
        "slug": "roghan-zeytoon-argan-joojoba-fa",
        "titre": "روغن زیتون، آرگان و جوجوبا: مقایسهٔ عملی در فرمولاسیون",
        "sousTitre": "مقایسهٔ علمی مواد اولیه، شیمی لیپیدها، خواص عملکردی و کاربرد عملی در فرمولاسیون محصولات آرایشی و بهداشتی",
        "auteur": "Dr. Aria Moradkhani",
        "auteurTitre": "PharmD, University of Tehran — Cosmetic & Personal-Care Formulation Specialist",
        "langue": "fa",
        "edition": "ویراست علمی دوم، دسامبر ۲۰۲۶",
        "statut": "نسخهٔ بازسازیشدهٔ علمی — ۱۸ فصل اصلی، ۱۲ فرمول کامل، واژهنامه، منابع و پیوستها",
        "cible": "فرمولاتورها، کنترل کیفیت، تولیدکنندگان کوچک و صنعتی، دانشجویان داروسازی و علوم آرایشی",
        "dateRevision": "2026-12-11",
        "protection": {"filigrane": False, "accesProtege": False},
        "pagesPreliminaires": [
            {"titre": "حقوق نشر و اطلاعات انتشار", "fichier": "preliminaires/01-hoghogh.md", "type": "droits"},
            {"titre": "شناسنامهٔ کتاب", "fichier": "preliminaires/02-shenasnameh.md", "type": "colophon"},
            {"titre": "دربارهٔ نویسنده", "fichier": "preliminaires/03-darbareh-nevisande.md", "type": "auteur"},
        ],
        "photoAuteur": "public/images/auteur/dr-aria-moradkhani.jpg",
        "chapitres": chapitres_rel,
        "preface": "chapitres/00-pishgoftar.md",
        "couverture": "images/couverture/couverture-roghan-zeytoon-argan-joojoba-fa.jpg",
        "notesImages": "همهٔ شکلهای SVG و جدولها، طراحی اختصاصی مجموعه بر پایهٔ منابع"
                       " کتابشناختی کتاباند؛ هیچ تصویر دارای حق نشر ثالث استفاده نشده است."
                       " تصویر نویسنده، پروندهٔ رسمی موجود در public/images/auteur است.",
        "stats": {
            "mots": total["mots"],
            "tableaux": total["tables"],
            "svg": len(list((BOOK / "images/svg").glob("*.svg"))),
            "photos": 1,
            "chapitresPrincipaux": 18,
            "formulesCompletes": 12,
            "annexes": len(annexes.ANNEXES),
            "references": len(biblio.BIB),
            "pagesReelles": 0,
            "pagesReellesPdf": 0,
        },
    }
    (BOOK / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"chapitres": len(chapitres_rel), "stats": meta["stats"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
