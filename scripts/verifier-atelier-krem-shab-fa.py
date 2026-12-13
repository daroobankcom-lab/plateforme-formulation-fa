#!/usr/bin/env python3
"""verifier-atelier-krem-shab-fa.py — ممیزی بازتولیدپذیر فرمول‌های کارگاه (فصل ۱۴).

سه کنترل:
  1. جمع درصد وزنی هر فرمول در donnees/atelier.json دقیقاً 100.00 باشد (Decimal).
  2. جدول‌های «درصد وزنی» فصل ۱۴ (13-kargah-panj-formool.md) با atelier.json
     یک‌به‌یک هم‌ارز باشند (نام ماده و درصد).
  3. قاعدهٔ جبران مواد اختیاری در متن فصل اعلام شده باشد.

خروجی: گزارش کوتاه؛ کد خروج 0 = همه‌چیز تأیید شد.

Usage: python3 scripts/verifier-atelier-krem-shab-fa.py
"""
from __future__ import annotations

import json
import re
import sys
from decimal import Decimal
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
BOOK = REPO / "content" / "livres" / "krem-shab-fa"
FA = "۰۱۲۳۴۵۶۷۸۹"
NUM = re.compile(r"\d+(?:\.\d+)?")
SEP = re.compile(r"^\s*\|?[\s:|-]+\|?\s*$")


def norm(s: str) -> str:
    return "".join(str(FA.index(c)) if c in FA else c for c in s).replace("٫", ".").replace("٬", "")


def chapter_percent_tables(text: str) -> list[tuple[str, dict[str, Decimal]]]:
    """هر جدول دارای ستون «درصد وزنی» را به نقشهٔ ماده→درصد تبدیل می‌کند."""
    lines = text.split("\n")
    out = []
    i, section = 0, ""
    while i < len(lines):
        if lines[i].startswith("## "):
            section = lines[i][3:].strip()
        if lines[i].lstrip().startswith("|") and i + 1 < len(lines) and SEP.match(lines[i + 1]):
            head = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            col = next((k for k, h in enumerate(head) if "درصد وزنی" in h), None)
            rows, j = [], i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1
            if col is not None:
                mapping: dict[str, Decimal] = {}
                for r in rows:
                    if len(r) <= col or re.search(r"جمع|مجموع|Total", " ".join(r), re.I):
                        continue
                    cell = norm(r[col])
                    if "تا" in cell or "-" in cell or "–" in cell:
                        continue
                    m = NUM.search(cell)
                    if m and r[0].strip():
                        mapping[r[0].strip()] = Decimal(m.group(0))
                out.append((section, mapping))
            i = j
            continue
        i += 1
    return out


def main() -> int:
    problems: list[str] = []
    data = json.loads((BOOK / "donnees" / "atelier.json").read_text(encoding="utf-8"))
    # 1) مجموع هر فرمول در JSON
    for design in data["designs"]:
        total = sum((Decimal(r["pct"]) for r in design["rows"]), Decimal("0"))
        if total != Decimal("100") and total != Decimal("100.00"):
            # Decimal('100') == Decimal('100.00') → True؛ فقط برای خوانایی
            problems.append(f"{design['id']}: مجموع JSON = {total}")
    # 2) هم‌ارزی JSON و فصل
    chapter = (BOOK / "chapitres" / "13-kargah-panj-formool.md").read_text(encoding="utf-8")
    tables = chapter_percent_tables(chapter)
    if len(tables) != len(data["designs"]):
        problems.append(f"تعداد جدول‌های درصدی فصل ({len(tables)}) ≠ تعداد فرمول‌های JSON ({len(data['designs'])})")
    by_section = dict(tables)
    for design in data["designs"]:
        expected = {r["material"]: Decimal(r["pct"]) for r in design["rows"]}
        found = by_section.get(design["section"])
        if found is None:
            problems.append(f"{design['id']}: بخش «{design['section']}» در فصل پیدا نشد")
            continue
        for name, pct in expected.items():
            if name not in found:
                problems.append(f"{design['id']}: «{name}» در جدول فصل نیست")
            elif found[name] != pct:
                problems.append(f"{design['id']}: «{name}» فصل {found[name]} ≠ JSON {pct}")
        for name in found:
            if name not in expected:
                problems.append(f"{design['id']}: «{name}» در جدول فصل، اضافه است")
    # 3) قاعدهٔ جبران
    if "قاعدهٔ جبران" not in chapter:
        problems.append("قاعدهٔ جبران مواد اختیاری در متن فصل اعلام نشده است")

    if problems:
        for p in problems:
            print("❌", p)
        print(f"\n{len(problems)} مشکل")
        return 1
    print(f"✅ {len(data['designs'])} فرمول: مجموع‌ها دقیقاً 100.00؛ جدول‌های فصل با atelier.json هم‌ارز؛ قاعدهٔ جبران ثبت شده است.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
