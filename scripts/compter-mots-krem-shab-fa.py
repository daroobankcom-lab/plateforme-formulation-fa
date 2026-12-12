#!/usr/bin/env python3
"""compter-mots-krem-shab-fa.py — شمارش بازتولیدپذیر واژه‌های کتاب «کرم شب».

قاعدهٔ کانونی (همان‌طور که در پیوست ۱۱ کتاب مستند شده است):
  1. همهٔ فایل‌های chapitres/*.md به ترتیب فهرست meta.json خوانده می‌شوند.
  2. نشانه‌گذاری مارک‌داون ( # * _ ` | > ( ) [ ] ) به فاصله تبدیل می‌شود.
  3. توکن‌های جداشده با فاصلهٔ سفید شمرده می‌شوند؛ واژهٔ فارسی با نیم‌فاصله (U+200C)
     یک توکن است؛ اعداد و واژه‌های لاتین نیز هر یک یک توکن‌اند.

خروجی: تعداد هر فایل، جمع کل، و عدد آمادهٔ درج در meta.json (stats.mots).
اعداد دستی ممنوع؛ stats.mots باید دقیقاً خروجی همین اسکریپت باشد.

Usage: python3 scripts/compter-mots-krem-shab-fa.py [--json]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
BOOK = REPO / "content" / "livres" / "krem-shab-fa"
MARKUP = re.compile(r"[#*_`|>\[\]()]")


def count_words(text: str) -> int:
    return len(MARKUP.sub(" ", text).split())


def main() -> int:
    meta = json.loads((BOOK / "meta.json").read_text(encoding="utf-8"))
    per_file: dict[str, int] = {}
    total = 0
    for relative in meta["chapitres"]:
        words = count_words((BOOK / relative).read_text(encoding="utf-8"))
        per_file[relative] = words
        total += words
    result = {"methode": "markdown-markup-strip+whitespace-split+zWNJ-single-token",
              "par_fichier": per_file, "total": total, "stats.mots": total}
    if "--json" in sys.argv:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for name, words in per_file.items():
            print(f"{words:6d}  {name}")
        print(f"{total:6d}  TOTAL (stats.mots = {total})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
