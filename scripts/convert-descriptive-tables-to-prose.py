#!/usr/bin/env python3
"""Convert descriptive Markdown tables in the book collection into prose.

Formulae, checklists, fillable tables, quantitative datasets, citations, schedules,
and wide comparison matrices are kept as tables.  The default is a read-only dry run;
pass --apply to update chapter Markdown (the source files).  Rebuild the HTML separately
with scripts/build-livre.py after reviewing the conversion.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

TABLE_START = re.compile(r"^\s*\|")
SEPARATOR = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)+\|?\s*$")
PIPE_SPLIT = re.compile(r"(?<!\\)\|")

CHECKBOX = re.compile(r"[☐☑□▢✓✔☒]|\[\s*[xX ]\s*\]")
NUMBER = re.compile(r"[0-9۰-۹٠-٩]")

FORMULA_AMOUNT = re.compile(
    r"(?:%|٪|درصد|وزنی|\bw\s*/\s*w\b|گرم|\bmg\b|\bml\b|\bppm\b|\brpm\b|"
    r"غلظت|مقدار|دوز|حجم بچ|وزن بچ|pH\s*هدف)",
    re.I,
)
FORMULA_INGREDIENT = re.compile(r"(?:ماده|جزء|inci|ingredient|فرمول|formula|فاز)", re.I)
QUANTITATIVE = re.compile(
    r"(?:%|٪|درصد|pH|°\s?c|°\s?f|نانومتر|\bnm\b|\bm\s?pa\b|spf|ppm|rpm|"
    r"\bmg\b|\bml\b|گرم|روز|هفته|ماه|ساعت|دما|وزن|حجم|تعداد|شمارش|امتیاز|"
    r"نمره|قیمت|هزینه|غلظت|دوز|کالیبراسیون|tewl|کشسانی|تخلخل)",
    re.I,
)
REFERENCE = re.compile(
    r"(?:مرجع|منبع|استاندارد|مقرره|isbn|doi|reference|کتاب مجموعه|سند)", re.I
)
SCHEDULE = re.compile(r"(?:هفته|روز|ماه|زمان|مرحله|نوبت|بازه)")
COMPARE = re.compile(r"(?:مزیت|فایده|محدودیت|عیب|comparison|مقایسه)", re.I)
CHOICE_HEADER = re.compile(r"(?:^|\s)(?:[۱-۹0-9][.)]|گزینه\s*[۱-۹0-9])")


def split_row(line: str) -> list[str]:
    value = line.strip()
    if value.startswith("|"):
        value = value[1:]
    if value.endswith("|"):
        value = value[:-1]
    return [cell.replace(r"\|", "|").strip() for cell in PIPE_SPLIT.split(value)]


def plain(value: str) -> str:
    value = re.sub(r"<[^>]*>", " ", value)
    value = re.sub(r"[*_`]+", "", value)
    value = re.sub(r"\s+", " ", value)
    return value.strip().replace("ك", "ک").replace("ي", "ی")


def normalized(value: str) -> str:
    return plain(value).casefold()


def parse_tables(lines: list[str]):
    """Yield (start, end, headers, rows) for GitHub-style pipe tables."""
    i = 0
    while i + 1 < len(lines):
        if TABLE_START.match(lines[i]) and SEPARATOR.match(lines[i + 1]):
            start = i
            headers = split_row(lines[i])
            rows: list[list[str]] = []
            i += 2
            while i < len(lines) and TABLE_START.match(lines[i]):
                rows.append(split_row(lines[i]))
                i += 1
            yield start, i, headers, rows
        else:
            i += 1


def normalize_row(row: list[str], width: int) -> list[str]:
    """Preserve all cell text when a source row has a mismatched cell count."""
    if len(row) > width:
        row = row[: width - 1] + [" ؛ ".join(row[width - 1 :])]
    if len(row) < width:
        row = row + [""] * (width - len(row))
    return row


def retention_reasons(path: Path, headers: list[str], rows: list[list[str]]) -> list[str]:
    """Return the structural reasons to keep a table; otherwise it is descriptive."""
    h = " ".join(normalized(cell) for cell in headers)
    body_cells = [cell for row in rows for cell in row]
    body = " ".join(normalized(cell) for cell in body_cells)
    all_text = f"{h} {body}"
    width = len(headers)
    reasons: list[str] = []

    # Empty cells are intentionally useful in forms and tracking sheets.
    if any(cell.strip() == "" for row in rows for cell in normalize_row(row, width)):
        reasons.append("fillable form / empty fields")

    # Preserve literal checklist controls and completion marks.
    if CHECKBOX.search(all_text):
        reasons.append("checklist")

    # Preserve ingredient/phase recipes, precise percentages, and formula matrices.
    has_amount = bool(FORMULA_AMOUNT.search(h))
    has_ingredient = bool(FORMULA_INGREDIENT.search(h))
    is_formula_chapter = bool(re.search(r"formool|formul|formula", str(path).casefold()))
    if "فرمول" in h or "formula" in h or (has_ingredient and has_amount):
        reasons.append("formula / formulation data")
    elif is_formula_chapter and has_ingredient and FORMULA_AMOUNT.search(body):
        reasons.append("formula / formulation data")

    # Wide matrices are hard to read as narrative and often encode comparisons.
    if width >= 5:
        reasons.append("wide comparison/reference matrix")

    # Retain explicit multi-option comparisons, including side-by-side profiles.
    if width >= 3 and COMPARE.search(h):
        reasons.append("explicit comparison")
    elif width >= 3 and re.search(r"(?:مزیت|فایده)", h) and re.search(r"(?:محدودیت|ریسک|عیب)", h):
        reasons.append("benefit/risk comparison")
    elif width >= 4 and sum(bool(CHOICE_HEADER.search(normalized(cell))) for cell in headers) >= 2:
        reasons.append("numbered-option comparison")

    # Keep citations, standards and regulatory reference lists intact.
    if width >= 3 and REFERENCE.search(h):
        reasons.append("references / standards")

    # Precise data series (with units, scores or repeated measurements) stay tabular.
    if width >= 3 and QUANTITATIVE.search(h) and len(rows) >= 2:
        reasons.append("quantitative data")

    # Timelines and multi-column schedules rely on their sequence for comparison.
    if width >= 3 and SCHEDULE.search(h) and len(rows) >= 3:
        reasons.append("schedule / timeline")

    return list(dict.fromkeys(reasons))


def ends_sentence(value: str) -> str:
    value = value.strip()
    if value and value[-1] not in ".!?؟؛…":
        value += "."
    return value


def is_header(header: str, *terms: str) -> bool:
    value = normalized(header)
    return any(term.casefold() in value for term in terms)


def field_phrases(headers: list[str], values: list[str], start: int = 1) -> str:
    phrases = []
    for label, value in zip(headers[start:], values[start:]):
        label_text = plain(label)
        value_text = value.strip()
        if value_text:
            phrases.append(f"**{label_text}:** {value_text}")
    return "؛ ".join(phrases)


def extra_field_phrases(headers: list[str], values: list[str], excluded: set[int]) -> str:
    phrases = []
    for index, (label, value) in enumerate(zip(headers, values)):
        value_text = value.strip()
        if index not in excluded and value_text:
            phrases.append(f"**{plain(label)}:** {value_text}")
    return "؛ ".join(phrases)


def add_extra_fields(text: str, headers: list[str], values: list[str], excluded: set[int]) -> str:
    extra = extra_field_phrases(headers, values, excluded)
    return f"{text}؛ {extra}" if extra else text


def persian_row(headers: list[str], values: list[str]) -> str:
    if not values or not any(value.strip() for value in values):
        return ""
    h0 = normalized(headers[0]) if headers else ""
    h1 = normalized(headers[1]) if len(headers) > 1 else ""
    h2 = normalized(headers[2]) if len(headers) > 2 else ""
    values = [value.strip() for value in values]

    # Bilingual glossary entries read naturally as term + Latin equivalent + definition.
    latin_index = next(
        (i for i, label in enumerate(headers) if is_header(label, "لاتین", "انگلیسی", "inci", "latin", "english")),
        None,
    )
    definition_index = next(
        (i for i, label in enumerate(headers) if is_header(label, "تعریف", "معنا", "توضیح")),
        None,
    )
    if latin_index is not None and definition_index is not None and len(values) >= 3:
        term = values[0]
        latin = values[latin_index]
        definition = values[definition_index]
        if term and latin and definition:
            text = f"**{term} ({latin})**: {definition}"
            text = add_extra_fields(text, headers, values, {0, latin_index, definition_index})
            return ends_sentence(text)

    if len(values) == 2:
        first, second = values
        if is_header(headers[0], "باور") and is_header(headers[1], "واقعیت"):
            return ends_sentence(f"**باور:** {first}؛ **واقعیت:** {second}")
        if is_header(headers[0], "گام") and is_header(headers[1], "کار"):
            return ends_sentence(f"در گام {first}، {second}")
        if is_header(headers[0], "هفته", "روز", "زمان", "مرحله", "بازه"):
            label = plain(headers[0])
            if normalized(label) not in normalized(first):
                first = f"{label} {first}"
            return ends_sentence(f"در {first}، {second}")
        if is_header(headers[0], "اصطلاح", "واژه") and is_header(headers[1], "تعریف", "معنا"):
            return ends_sentence(f"اصطلاح «{first}» به معنای {second} است")
        if is_header(headers[0], "نشانه") and is_header(headers[1], "اقدام"):
            return ends_sentence(f"با مشاهدهٔ «{first}»، {second}")
        if is_header(headers[0], "آزمون") and is_header(headers[1], "معیار"):
            return ends_sentence(f"در آزمون «{first}»، معیار آن {second} است")
        if is_header(headers[0], "سطح") and is_header(headers[1], "نمونه"):
            return ends_sentence(f"برای سطح «{first}»، نمونهٔ شاخص {second} است")
        if is_header(headers[0], "ماده", "جزء", "عامل") and is_header(headers[1], "نقش", "اثر"):
            return ends_sentence(f"**{first}**: {second}")
        if is_header(headers[0], "پرسش"):
            return ends_sentence(f"**پرسش:** {first} **پاسخ:** {second}")
        return ends_sentence(f"**{first}:** {second}")

    if len(values) >= 3:
        if is_header(headers[0], "خطا", "اشتباه") and is_header(headers[1], "پیامد") and is_header(headers[2], "اصلاح", "راهکار", "راه‌حل", "پیشگیری"):
            text = f"خطای «{values[0]}» می‌تواند به {values[1]} بینجامد؛ راه اصلاح یا پیشگیری: {values[2]}"
            text = add_extra_fields(text, headers, values, {0, 1, 2})
            return ends_sentence(text)
        if is_header(headers[0], "نشانه") and is_header(headers[1], "علت") and is_header(headers[2], "اقدام"):
            text = f"علت محتمل برای نشانهٔ «{values[0]}» {values[1]} است؛ اقدام پیشنهادی: {values[2]}"
            text = add_extra_fields(text, headers, values, {0, 1, 2})
            return ends_sentence(text)
        if is_header(headers[0], "گام") and is_header(headers[1], "کار"):
            text = f"در گام {values[0]}، {values[1]}"
            text = add_extra_fields(text, headers, values, {0, 1})
            return ends_sentence(text)
        if is_header(headers[0], "عامل") and is_header(headers[1], "اثر") and is_header(headers[2], "اصلاح", "کنترل", "راهکار"):
            text = f"عامل «{values[0]}» بر {values[1]} اثر می‌گذارد؛ راهکار: {values[2]}"
            text = add_extra_fields(text, headers, values, {0, 1, 2})
            return ends_sentence(text)

    lead = values[0]
    if len(headers) and is_header(headers[0], "#", "شماره", "ردیف", "کد") and NUMBER.search(lead):
        lead = f"مورد {lead}"
    else:
        lead = f"{plain(headers[0])} «{lead}»"
    fields = field_phrases(headers, values)
    if fields:
        return ends_sentence(f"دربارهٔ {lead}، {fields}")
    return ends_sentence(lead)


def french_row(headers: list[str], values: list[str]) -> str:
    if not values or not any(value.strip() for value in values):
        return ""
    values = [value.strip() for value in values]
    latin_index = next(
        (i for i, label in enumerate(headers) if is_header(label, "latin", "anglais", "anglais / inci", "inci")),
        None,
    )
    definition_index = next(
        (i for i, label in enumerate(headers) if is_header(label, "définition", "description", "définition courte")),
        None,
    )
    if latin_index is not None and definition_index is not None and len(values) >= 3:
        text = f"**{values[0]} ({values[latin_index]})** : {values[definition_index]}"
        text = add_extra_fields(text, headers, values, {0, latin_index, definition_index})
        return ends_sentence(text)
    if len(values) == 2:
        return ends_sentence(f"**{values[0]} —** {values[1]}")
    fields = []
    for label, value in zip(headers[1:], values[1:]):
        if value:
            fields.append(f"**{plain(label)} :** {value}")
    return ends_sentence(f"Pour **{values[0]}**, " + "; ".join(fields)) if fields else ends_sentence(values[0])


def row_as_prose(headers: list[str], row: list[str], language: str) -> str:
    values = normalize_row(row, len(headers))
    if language.startswith("fr"):
        return french_row(headers, values)
    return persian_row(headers, values)


def convert_content(text: str, language: str, path: Path):
    lines = text.splitlines()
    tables = list(parse_tables(lines))
    if not tables:
        return text, Counter(), Counter(), 0, 0
    output: list[str] = []
    cursor = 0
    converted = Counter()
    kept = Counter()
    converted_count = 0
    kept_count = 0
    for start, end, headers, rows in tables:
        output.extend(lines[cursor:start])
        reasons = retention_reasons(path, headers, rows)
        if reasons:
            output.extend(lines[start:end])
            kept_count += 1
            for reason in reasons:
                kept[reason] += 1
        else:
            prose = [row_as_prose(headers, row, language) for row in rows]
            prose = [paragraph for paragraph in prose if paragraph]
            output.append("\n\n".join(prose))
            converted_count += 1
            converted["descriptive table"] += 1
        cursor = end
    output.extend(lines[cursor:])
    result = "\n".join(output)
    if text.endswith("\n") and not result.endswith("\n"):
        result += "\n"
    return result, converted, kept, converted_count, kept_count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--books", type=Path, default=Path("content/livres"), help="collection root")
    parser.add_argument("--apply", action="store_true", help="write converted Markdown files; default is dry-run")
    parser.add_argument("--sample", type=int, default=0, help="show up to N sample prose rows in dry-run mode")
    args = parser.parse_args()

    totals = Counter()
    reasons = Counter()
    samples: list[tuple[Path, str]] = []
    for chapter in sorted(args.books.glob("*/chapitres/*.md")):
        meta_path = chapter.parent.parent / "meta.json"
        try:
            language = json.loads(meta_path.read_text(encoding="utf-8")).get("langue", "fa")
        except (OSError, json.JSONDecodeError):
            language = "fa"
        original = chapter.read_text(encoding="utf-8")
        converted_text, converted, kept, n_converted, n_kept = convert_content(original, language, chapter)
        totals["chapters"] += 1
        totals["tables converted"] += n_converted
        totals["tables retained"] += n_kept
        reasons.update(kept)
        if n_converted and len(samples) < args.sample:
            for _, _, headers, rows in parse_tables(original.splitlines()):
                if not retention_reasons(chapter, headers, rows):
                    for row in rows[:2]:
                        sample = row_as_prose(headers, row, language)
                        if sample:
                            samples.append((chapter, sample))
                        if len(samples) >= args.sample:
                            break
                if len(samples) >= args.sample:
                    break
        if args.apply and converted_text != original:
            chapter.write_text(converted_text, encoding="utf-8")
            totals["chapters updated"] += 1
        totals["source tables"] += n_converted + n_kept

    mode = "APPLIED" if args.apply else "DRY RUN"
    print(f"{mode}: {totals['chapters']} chapter files, {totals['source tables']} source tables")
    print(f"  converted to prose: {totals['tables converted']}")
    print(f"  retained as tables: {totals['tables retained']}")
    if args.apply:
        print(f"  chapter files updated: {totals['chapters updated']}")
    if reasons:
        print("Retained reasons (overlapping categories):")
        for reason, count in reasons.most_common():
            print(f"  {reason}: {count}")
    for chapter, sample in samples:
        print(f"\n[{chapter}]")
        print(sample)


if __name__ == "__main__":
    main()
