#!/usr/bin/env python3
"""Build, paginate and optionally publish only the retinol-fa PDF."""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
try:
    import pymupdf  # noqa: F401
except ModuleNotFoundError:
    venv = ROOT / ".venv/bin/python"
    if venv.exists():
        os.execv(str(venv), [str(venv), *sys.argv])
    raise RuntimeError("Install scripts/requirements-retinol.txt before building retinol-fa")
BOOK = ROOT / "content/livres/retinol-fa"
WORK = ROOT / "build/retinol-fa"


def run(command, **kwargs):
    print("+", " ".join(map(str, command)), flush=True)
    subprocess.run(command, cwd=ROOT, check=True, **kwargs)


def update_catalog(meta, pages):
    path = ROOT / "data/books.json"
    catalog = json.loads(path.read_text(encoding="utf-8"))
    item = next(book for book in catalog if book["slug"] == meta["slug"])
    item["pages"] = pages
    item["sommaire"] = [re.search(r"^#\s+(.+)$", (BOOK / relative).read_text(encoding="utf-8"), re.M).group(1).strip() for relative in meta["chapitres"]]
    item["maj"] = "2026-12-12T00:00:00+00:00"
    item["description"] = "این کتاب، رتینوئیدها را از شیمی و مسیر تبدیل تا شواهد بالینی، تحمل، ایمنی، پایداری و فرمولاسیون بررسی می‌کند و ادعاهای عمومی قدرت، معادل‌سازی و «بدون تحریک» را از دادهٔ همان محصول جدا می‌کند.\n\nسیزده فصل، هشت فرمول پیشنهادی و آزمون‌نشده با جمع دقیق ۱۰۰٫۰۰٪، واژه‌نامه، منابع قابل پیگیری و پیوست‌های کنترل کیفیت ارائه شده‌اند. برای مصرف، دستور همان محصول یا پزشک مقدم است؛ برای عرضه، دادهٔ پایداری، میکروبی، تحمل و مقررات بازار هدف لازم است."
    item["resume"] = "شیمی، شواهد و ایمنی رتینوئیدها؛ هشت فرمول پیشنهادی و آزمون‌نشده، کنترل کیفیت و راهنمای تصمیم مسئولانه."
    item["objectif"] = "فرمولاسیون و ارزیابی رتینوئیدها با دادهٔ همان محصول، پایداری در بستهٔ نهایی و تصمیم ایمن بر پایهٔ شواهد."
    item["competences"] = ["تفکیک مسیر و شواهد مشتق‌ها بدون رتبه‌بندی عددی", "محاسبهٔ درصد خالص و معادل رتینول", "طراحی پایداری و کنترل کیفیت در بستهٔ نهایی", "ثبت تحمل و تصمیم مصرف بر پایهٔ دستور محصول یا پزشک", "بررسی محدودیت‌های بازار و گروه‌های خاص"]
    path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true", help="replace the tracked official PDF after successful QA")
    parser.add_argument("--output", type=Path, help="candidate output (default: build/retinol-fa/retinol-fa.pdf)")
    args = parser.parse_args()
    WORK.mkdir(parents=True, exist_ok=True)
    candidate = args.output.resolve() if args.output else WORK / "retinol-fa.pdf"
    raw = WORK / "retinol-raw.pdf"
    pages_json = WORK / "toc-pages.json"
    report = WORK / "report.json"
    python = sys.executable
    node = shutil.which("node")
    if not node:
        raise RuntimeError("Node.js is required for Chromium rendering")

    run([python, "scripts/construire-livre-html.py", "content/livres/retinol-fa"])
    run([node, "scripts/retinol-pdf.mjs", "--output", raw])
    run([python, "scripts/finaliser-pdf-retinol-fa.py", "--input", raw, "--pages-json", pages_json, "--update-meta"])
    run([python, "scripts/construire-livre-html.py", "content/livres/retinol-fa"])
    run([node, "scripts/retinol-pdf.mjs", "--output", raw, "--toc-pages", pages_json])
    run([python, "scripts/finaliser-pdf-retinol-fa.py", "--input", raw, "--output", candidate, "--report", report])

    data = json.loads(report.read_text(encoding="utf-8"))
    if data["pages"] < 250:
        raise RuntimeError(f"Minimum 250 pages not met: {data['pages']}")
    if args.publish:
        run([python, "scripts/verifier-retinol-fa.py", "--pdf", candidate])
        official = BOOK / "retinol-fa.pdf"
        shutil.copy2(candidate, official)
        meta = json.loads((BOOK / "meta.json").read_text(encoding="utf-8"))
        chapters = [(BOOK / relative).read_text(encoding="utf-8") for relative in meta["chapitres"]]
        meta["stats"] = {
            "mots": sum(len(text.split()) for text in chapters),
            "tableaux": sum(len(re.findall(r"^\|[-:| ]+\|$", text, re.M)) for text in chapters),
            "svg": len(list((BOOK / "images/svg").glob("*.svg"))),
            "photos": len(list((BOOK / "images/photos").glob("*.jpg"))),
            "pagesReelles": data["pages"], "pagesReellesPdf": data["pages"],
            "sections": sum(len(re.findall(r"^## ", text, re.M)) for text in chapters),
            "chapitres": 13,
        }
        def persian(value):
            return str(value).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))

        glossary = len(re.findall(r"^## بخش ", chapters[15], re.M))
        bibliography = len(re.findall(r"^## بخش ", chapters[16], re.M))
        appendices = len(re.findall(r"^## پیوست ", chapters[17], re.M))
        meta["statut"] = f"نسخهٔ کامل — ۱۳ فصل، نتیجه‌گیری، واژه‌نامهٔ {persian(glossary)} بخش، {persian(bibliography)} بخش منابع، {persian(appendices)} پیوست؛ PDF اندازه‌گیری‌شده: {persian(data['pages'])} صفحه"
        meta["objectifPages"] = "حداقل ۲۵۰ صفحه؛ هدف ۳۰۰ تا ۳۵۰ صفحه"
        meta["avancement"]["a_completer"] = ["بازبینی مستقل ویراستاری در صورت انتشار نسخهٔ بعدی"]
        meta["avancement"]["plan"] = "00-plan.md"
        meta["avancement"]["cible"] = "حداقل ۲۵۰ صفحه؛ هدف ۳۰۰ تا ۳۵۰ صفحه"
        meta["avancement"]["redige"] = ["پیش‌گفتار + راهنمای مسیر خواندن", "فصل ۱ تا ۱۳", "نتیجه‌گیری", f"واژه‌نامه ({persian(glossary)} بخش)", f"منابع ({persian(bibliography)} بخش)", f"{persian(appendices)} پیوست", "دربارهٔ نویسنده", "طرح جلد"]
        (BOOK / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        update_catalog(meta, data["pages"])
        print(f"Published {official} ({data['pages']} pages)")
    else:
        print(f"Candidate ready: {candidate} ({data['pages']} pages)")


if __name__ == "__main__":
    main()
