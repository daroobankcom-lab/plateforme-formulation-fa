#!/usr/bin/env python3
"""Generate a qualitative page-to-query map for public sitemap URLs.

This does not estimate search volume or rank keywords. Dynamic page targets are
semantic candidates based on the existing Persian title; only a small set of
queries were checked directly in Google SERPs.
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "seo-page-map-fa-2026-10-21.csv"

STATIC = [
    ("/", "page d’accueil", "indexable", "آموزش فرمولاسیون آرایشی و بهداشتی", "دوره آنلاین؛ کارگاه حضوری؛ کتاب‌های تخصصی؛ مقاله‌های فرمولاسیون", "commerciale mixte", "SERP Google qualitatif pour les requêtes de formation; volume non mesuré"),
    ("/about", "à propos", "indexable", "آکادمی فرمولاسیون آرایشی", "دوره‌ها؛ کتاب‌های دیجیتال؛ مقالات آموزشی", "navigationnelle / marque", "mapping sémantique; aucune demande quantifiée"),
    ("/courses", "catalogue cours", "indexable", "دوره فرمولاسیون آرایشی و بهداشتی", "آموزش فرمولاسیون آرایشی؛ دوره ویدیویی؛ دوره آنلاین", "commerciale / comparaison", "SERP Google qualitatif sur « دوره فرمولاسیون آرایشی »"),
    ("/books", "catalogue livres", "indexable", "کتاب فرمولاسیون آرایشی و بهداشتی", "کتاب PDF فرمولاسیون؛ مواد اولیه؛ پوست و مو؛ آزمون پایداری", "commerciale / comparaison", "mapping sémantique; aucun volume mesuré"),
    ("/blog", "index articles", "indexable", "مقالات فرمولاسیون آرایشی و بهداشتی", "فرمولاسیون کرم؛ فرمولاسیون شامپو؛ امولسیون؛ نگهدارنده؛ کنترل کیفیت", "informationnelle", "SERP Google qualitatif pour les sujets crème et shampooing"),
    ("/contact", "contact", "indexable", "تماس و مشاوره فرمولاسیون آرایشی", "پرسش sur cours et livres; demande d’information", "assistance / navigation", "mapping sémantique; page de contact"),
    ("/faq", "FAQ", "indexable", "پرسش‌های دوره فرمولاسیون آرایشی", "پیش‌نیاز؛ دسترسی؛ خرید؛ پشتیبانی", "assistance", "mapping sémantique; questions existantes du site"),
    ("/online-cosmetic-formulation-courses", "formation en ligne", "indexable", "دوره آنلاین فرمولاسیون آرایشی", "کلاس آنلاین؛ آموزش ویدیویی؛ دوره فرمولاسیون", "commerciale / comparaison", "mapping sémantique; offre et dates à vérifier"),
    ("/in-person-cosmetic-formulation-workshops", "ateliers présentiels de formulation cosmétique", "indexable", "کارگاه حضوری فرمولاسیون آرایشی و بهداشتی", "کارگاه فرمولاسیون؛ امولسیون؛ شامپو؛ ضدآفتاب؛ رنگ مو؛ کنترل کیفیت", "commerciale / lead", "thèmes arrêtés à l’avance; durée, calendrier et organisation après validation du programme; lieu Téhéran Koy-e Nasr (Gisha); tarifs accessibles"),
    ("/privacy", "mentions légales", "indexable", "—", "—", "sans cible commerciale", "page légale; conserver l’accès, ne pas forcer de mot-clé"),
    ("/terms", "conditions d’utilisation", "indexable", "—", "—", "sans cible commerciale", "page légale; conserver l’accès, ne pas forcer de mot-clé"),
    ("/login", "connexion", "noindex", "—", "—", "transactionnelle / compte", "page noindex; ne pas cibler de requête d’acquisition"),
    ("/register", "création de compte", "noindex", "—", "—", "transactionnelle / compte", "page noindex; ne pas cibler de requête d’acquisition"),
]

ARTICLE_OVERRIDES = {
    "why-cream-separates": ("جدایش فاز کرم", "علت جدا شدن کرم؛ پایداری امولسیون", "SERP Google qualitatif pour « فرمولاسیون کرم مرطوب کننده »; même intention informationnelle, formulation exacte différente"),
    "choosing-preservatives": ("انتخاب نگهدارنده آرایشی", "سیستم نگهدارنده؛ آزمون چالش؛ pH", "mapping sémantique; volume non mesuré"),
    "hlb-simply": ("عدد HLB امولسیفایر", "محاسبه HLB؛ انتخاب امولسیفایر", "mapping sémantique; volume non mesuré"),
    "pre-formulation-galenic-design-brief": ("بریف فرمولاسیون آرایشی", "پیش‌فرمولاسیون؛ بریف فنی محصول", "mapping sémantique; volume non mesuré"),
    "humectants-nmf-tewl-iran-dry-climate": ("فرمولاسیون آبرسان پوست", "هومکتانت؛ NMF؛ TEWL", "mapping sémantique; volume non mesuré"),
    "hyaluronic-acid-multi-molecular-weight-formulation": ("فرمولاسیون هیالورونیک اسید", "سرم هیالورونیک؛ وزن مولکولی", "mapping sémantique; volume non mesuré"),
    "lipid-cascade-emollients-esters-spreading": ("آبشار چربی در فرمولاسیون کرم", "انتخاب امولینت؛ حس پوستی", "mapping sémantique; volume non mesuré"),
    "vegetable-oils-oxidation-iodine-value-rancidity": ("پایداری روغن‌های گیاهی در محصولات آرایشی", "عدد پراکسید؛ اکسیداسیون روغن", "mapping sémantique; volume non mesuré"),
    "ceramides-cholesterol-fatty-acids-barrier-ratio": ("فرمولاسیون سرامید برای سد پوستی", "سرامید؛ کلسترول؛ اسیدهای چرب", "mapping sémantique; volume non mesuré"),
    "vegan-waxes-occlusives-balms-lipsticks": ("موم گیاهی در فرمولاسیون بالم لب", "موم گیاهی؛ بافت بالم", "mapping sémantique; volume non mesuré"),
    "sulfate-free-shampoo-formulation-viscosity-salt-curve-foam": ("فرمولاسیون شامپو بدون سولفات", "سورفکتانت؛ ویسکوزیته؛ منحنی نمک و کف", "SERP Google qualitatif pour « فرمولاسیون شامپو »; résultats mixtes informationnels et commerciaux"),
}


def article_candidate(title: str) -> str:
    head = re.split(r"[:؛—–]", title, maxsplit=1)[0].strip()
    if head.startswith("چرا "):
        return title.split("؟", 1)[-1].strip() or head
    if head.startswith("اگر "):
        head = head[4:].strip()
    if len(head) > 90:
        head = " ".join(head.split()[:8])
    return head


def read(name: str):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def main() -> None:
    rows = []
    for path, kind, indexing, primary, secondary, intent, basis in STATIC:
        rows.append({
            "route": path,
            "type_page": kind,
            "indexation": indexing,
            "requete_cible_candidate": primary,
            "sujets_secondaires": secondary,
            "intention": intent,
            "base_du_mapping": basis,
        })

    for item in read("courses.json"):
        title = item["titre"].strip()
        primary = title if title.startswith("دوره ") else f"دوره {title}"
        rows.append({
            "route": f"/courses/{item.get('urlSlug') or item['slug']}",
            "type_page": "fiche cours",
            "indexation": "indexable",
            "requete_cible_candidate": primary,
            "sujets_secondaires": item.get("resume", "").replace("…", "").strip(),
            "intention": "commerciale / comparaison",
            "base_du_mapping": "sémantique depuis le titre de la fiche; aucune donnée de volume",
        })

    for item in read("books.json"):
        if item.get("publie") is False:
            continue
        title = item["titre"].strip()
        primary = title if title.startswith("کتاب ") else f"کتاب {title}"
        rows.append({
            "route": f"/books/{item.get('urlSlug') or item['slug']}",
            "type_page": "fiche livre",
            "indexation": "indexable",
            "requete_cible_candidate": primary,
            "sujets_secondaires": item.get("description", item.get("resume", "")).strip(),
            "intention": "commerciale / comparaison",
            "base_du_mapping": "sémantique depuis le titre de la fiche; aucune donnée de volume",
        })

    for item in read("articles.json"):
        override = ARTICLE_OVERRIDES.get(item["slug"])
        if override:
            primary, secondary, basis = override
        else:
            primary = article_candidate(item["titre"])
            secondary = item.get("extrait", "").strip()
            basis = "sémantique depuis le titre et l’extrait; requête candidate, volume non vérifié"
        rows.append({
            "route": f"/blog/{item['slug']}",
            "type_page": "article de blog",
            "indexation": "noindex temporaire — corps dupliqué" if item.get("noindex") else "indexable",
            "requete_cible_candidate": primary,
            "sujets_secondaires": secondary,
            "intention": "informationnelle",
            "base_du_mapping": (
                "contenu du corps identique à /blog/why-cream-separates; réécrire et faire valider avant réindexation"
                if item.get("noindex")
                else basis
            ),
        })

    rows.sort(key=lambda row: (row["route"].count("/"), row["route"]))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8-sig", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=list(rows[0].keys()), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    indexables = sum(row["indexation"] == "indexable" for row in rows)
    print(f"Écrit : {OUT.relative_to(ROOT)} ({len(rows)} routes auditées, {indexables} indexables)")
    counts = {kind: sum(row["type_page"] == kind for row in rows) for kind in sorted({row["type_page"] for row in rows})}
    print("Répartition : " + ", ".join(f"{key}={value}" for key, value in counts.items()))


if __name__ == "__main__":
    main()
