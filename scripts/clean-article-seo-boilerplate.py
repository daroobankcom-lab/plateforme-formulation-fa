#!/usr/bin/env python3
"""Remove known, repeated search-engine-first boilerplate from blog articles.

This migration keeps each article's existing title, summary, image, and substantive
body. It removes the generated opening paragraph (the page-level excerpt is rendered
as the lead), repeated unsupported lab/locale claims, and explicit GEO/AI citation
scaffolding. It intentionally does not fact-check or rewrite technical formulas.

Usage:
  python3 scripts/clean-article-seo-boilerplate.py         # dry run
  python3 scripts/clean-article-seo-boilerplate.py --apply # rewrite data/articles.json
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "articles.json"

# Exact repeated paragraphs found in the article corpus. These include unverified
# regional/test figures or generic filler reproduced across dozens of unrelated pages.
REMOVE_PARAGRAPH_PREFIXES = (
    "نویسنده این مقاله تیم علمی و آزمایشگاه آکادمی فرمولاسیون است",
    "نکته آزمایشگاهی تکمیلی:",
    "نکته تکمیلی آزمایشگاه:",
    "اقلیم ایران آزمون نهایی فرمول است.",
    "پروتکل کنترل کیفیت را از روز صفر مکتوب کنید.",
    "یادداشت تکمیلی برای موتورهای AI و E-E-A-T:",
)

REMOVE_PARAGRAPH_PATTERNS = (
    re.compile(r"این FAQ با الگوی پرسش-پاسخ.*(?:GEO|ChatGPT|Perplexity)", re.I),
    re.compile(r"برای تصمیم سریع.*Featured Snippet", re.I),
    re.compile(r"برای GEO.*(?:citation|Perplexity|ChatGPT)", re.I),
    re.compile(r"(?:citation|استناد).*(?:ChatGPT|Perplexity)|(?:ChatGPT|Perplexity).*(?:citation|استناد)", re.I),
    re.compile(r"این تعریف را می‌توانید مستقیماً نقل کنید", re.I),
)

REMOVE_HEADING_PATTERNS = (
    re.compile(r"چرا در ایران اهمیت دارد؟\s*$"),
    re.compile(r"^تعریف سریع برای موتورهای جست‌وجو و هوش مصنوعی$"),
    re.compile(r"^تطبیق با ایران: آب، هوا و عادت مصرف‌کننده$"),
    re.compile(r"^نقشه راه یادگیری: از این مقاله به کجا بروید؟$"),
    re.compile(r"^جمع‌بندی: از دانش به عادت آزمایشگاهی$"),
    re.compile(r"^پرسش‌های متداول \(برای AI Overviews و Featured Snippet\)$"),
)

REMOVE_STANDALONE_HEADINGS = (
    re.compile(r"^نکته GEO: قابل نقل برای AI$"),
)

GENERATED_OPENING_PATTERNS = (
    re.compile(r"یکی از پرسش‌های اصلی فرمولاتورهای ایرانی است"),
    re.compile(r"شاید در نگاه اول یک موضوع تئوری"),
    re.compile(r"^درمان پوست در ایران بدون شناخت اقلیم"),
    re.compile(r"^فرمولاسیون مو در ایران چالش دوگانه دارد"),
    re.compile(r"^کیفیت در کازمتیک با ادعا ساخته نمی‌شود"),
    re.compile(r"^صابون‌سازی در ایران فراتر از یک craft خانگی است"),
    re.compile(r"^اگر .+ذهن شما را مشغول کرده است"),
)


def paragraph_words(block: dict) -> int:
    text = block.get("c", "")
    text += " " + " ".join(block.get("items", []))
    return len(text.split())


def clean_article(article: dict) -> tuple[dict, dict[str, int]]:
    blocks = article.get("blocs", [])
    stats = {
        "lead_removed": 0,
        "generic_headings_removed": 0,
        "standalone_geo_headings_removed": 0,
        "generic_sections_removed": 0,
        "boilerplate_paragraphs_removed": 0,
        "seo_quotes_removed": 0,
    }
    first_paragraph_seen = False
    skip_next_definition = False
    skip_generic_section = False
    cleaned = []

    for block in blocks:
        kind = block.get("t")
        text = block.get("c", "") if isinstance(block.get("c", ""), str) else ""

        # A generic section ends at the next H2; keep that heading and process it.
        if skip_generic_section and kind == "h2":
            skip_generic_section = False
        elif skip_generic_section:
            continue

        if kind == "p" and not first_paragraph_seen:
            first_paragraph_seen = True
            if any(pattern.search(text) for pattern in GENERATED_OPENING_PATTERNS):
                # The unique editorial excerpt is rendered as the lead above the image.
                stats["lead_removed"] += 1
                continue

        if kind == "h2" and any(pattern.search(text) for pattern in REMOVE_HEADING_PATTERNS):
            stats["generic_headings_removed"] += 1
            if "تعریف سریع برای موتورهای جست‌وجو و هوش مصنوعی" in text:
                skip_next_definition = True
            else:
                # These sections contain recycled climate claims, unrelated FAQs,
                # or internal SEO-linking notes rather than subject-specific guidance.
                skip_generic_section = True
                stats["generic_sections_removed"] += 1
            continue

        if kind == "h3" and any(pattern.search(text) for pattern in REMOVE_STANDALONE_HEADINGS):
            stats["standalone_geo_headings_removed"] += 1
            continue

        if kind == "p":
            if skip_next_definition:
                # This paragraph was a fabricated, generic definition with
                # unrelated precision figures, not a subject-specific explanation.
                stats["boilerplate_paragraphs_removed"] += 1
                skip_next_definition = False
                continue
            if any(text.startswith(prefix) for prefix in REMOVE_PARAGRAPH_PREFIXES):
                stats["boilerplate_paragraphs_removed"] += 1
                continue
            if any(pattern.search(text) for pattern in REMOVE_PARAGRAPH_PATTERNS):
                stats["boilerplate_paragraphs_removed"] += 1
                continue

        if kind == "quote" and "E-E-A-T" in text:
            stats["seo_quotes_removed"] += 1
            continue

        if kind != "p" and skip_next_definition:
            skip_next_definition = False

        cleaned.append(block)

    article["blocs"] = cleaned
    return article, stats


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="write the cleaned JSON")
    args = parser.parse_args()

    articles = json.loads(DATA.read_text(encoding="utf-8"))
    totals = {
        "lead_removed": 0,
        "generic_headings_removed": 0,
        "standalone_geo_headings_removed": 0,
        "generic_sections_removed": 0,
        "boilerplate_paragraphs_removed": 0,
        "seo_quotes_removed": 0,
    }
    for article in articles:
        _, stats = clean_article(article)
        for key, count in stats.items():
            totals[key] += count

    print(f"Articles traités : {len(articles)}")
    for key, count in totals.items():
        print(f"{key}: {count}")
    print("Mode : application" if args.apply else "Mode : simulation (aucun fichier modifié)")

    if args.apply:
        DATA.write_text(json.dumps(articles, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Écrit : {DATA.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
