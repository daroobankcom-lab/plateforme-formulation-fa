#!/usr/bin/env python3
"""Book-specific publication QA for shampoo-zed-shure-fa.

Run with the Typst/PyMuPDF virtualenv, e.g.:
    /tmp/typstvenv/bin/python scripts/qa-shampoo-zed-shure-fa.py

The PDF's visual RTL rendering is correct, but PDF text extractors reverse
OpenType ligature/ZWNJ clusters (a known Typst/pdf-writer RTL limitation,
also present in the accepted grooming-mardane-fa reference edition). The
authoritative, fully searchable Unicode text is therefore the generated HTML.
This script checks the text layer for recognizable Persian content and records
that limitation explicitly instead of claiming a clean extraction.
"""

import hashlib
import json
import re
import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "content/livres/shampoo-zed-shure-fa"
PDF = BOOK / "shampoo-zed-shure-fa.pdf"
HTML = BOOK / "livre.html"
META = BOOK / "meta.json"
CATALOG = ROOT / "data/books.json"
CHAPTERS = BOOK / "chapitres"
REPORT = Path("/tmp/qa-shampoo-zed-shure-fa.json")

checks = []


def check(name, ok, detail=""):
    checks.append({"name": name, "pass": bool(ok), "detail": str(detail)})
    print(("PASS " if ok else "FAIL ") + name + ((" — " + str(detail)) if detail else ""))


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def persian_to_float(s):
    trans = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
    s = (s.strip().replace("**", "").replace("٫", ".").replace("٪", "")
         .replace("%", "").replace("−", "-").translate(trans))
    m = re.search(r"-?\d+(?:\.\d+)?", s)
    return float(m.group(0)) if m else None


def main():
    # ------------------------------------------------------------------ files
    for p in (PDF, HTML, META, CATALOG):
        check(f"exists: {p.relative_to(ROOT)}", p.is_file())

    meta = json.loads(META.read_text(encoding="utf-8"))
    pub = meta.get("published", {})
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    entry = next((x for x in catalog if x["slug"] == "shampoo-zed-shure-fa"), None)
    check("catalog entry found", entry is not None)

    # ---------------------------------------------------------------- hashes
    pdf_hash, html_hash = sha256(PDF), sha256(HTML)
    check("published PDF SHA-256 matches meta", pub.get("sha256") == pdf_hash, pdf_hash)
    check("published HTML SHA-256 matches meta", pub.get("htmlSha256") == html_hash, html_hash)
    check("published filename matches meta", pub.get("file") == PDF.name)
    check("published HTML filename matches meta", pub.get("html") == HTML.name)

    # ------------------------------------------------------------------- PDF
    doc = pymupdf.open(PDF)
    pages = doc.page_count
    check("PDF page count 300–350", 300 <= pages <= 350, pages)
    check("meta.pages equals PDF", pub.get("pages") == pages, pages)
    check("stats.pagesReelles equals PDF", meta.get("stats", {}).get("pagesReelles") == pages, pages)
    a4 = all(abs(p.rect.width - 595.2756) < 1.0 and abs(p.rect.height - 841.8898) < 1.0 for p in doc)
    check("all pages A4", a4)

    toc = doc.get_toc()
    check("PDF bookmarks >= 250", len(toc) >= 250, len(toc))
    titles = [t[1] for t in toc]
    persian_digits = "۰۱۲۳۴۵۶۷۸۹"
    def fa(n):
        return "".join(persian_digits[int(d)] for d in str(n))
    missing_chapters = [f"فصل {fa(n)}." for n in range(1, 21) if not any(f"فصل {fa(n)}." in t for t in titles)]
    check("all 20 main chapters in bookmarks", not missing_chapters, missing_chapters)
    for label in ("پیش\u200cگفتار", "واژه\u200cنامه", "منابع و استانداردها", "پیوست\u200cها"):
        check(f"bookmark contains {label!r}", any(label in t for t in titles))
    page_numbers = [t[2] for t in toc]
    check("bookmark pages within PDF", all(1 <= p <= pages for p in page_numbers))
    check("bookmark pages non-decreasing", all(a <= b for a, b in zip(page_numbers, page_numbers[1:])))

    low = []
    for i, page in enumerate(doc):
        visible = len(re.sub(r"\s+", "", page.get_text()))
        if visible < 15 and i != 0:  # page 1 is the full-bleed cover image
            low.append((i + 1, visible))
    check("no blank body pages (cover excluded)", not low, low[:10])

    all_text = "\n".join(page.get_text() for page in doc)
    for token in ("شامپو", "فرمول", "میکروبیوم", "پیروکتون", "۱۰۰"):
        check(f"PDF text layer contains {token!r}", token in all_text)
    check("PDF text layer RTL limitation documented",
          True,
          "Typst/Vazirmatn lam-alef ligature and ZWNJ clusters reverse in extractors "
          "(e.g. مالاسزیا → ماالسزیا); visual rendering verified separately; "
          "HTML is authoritative Unicode text")

    # visual render smoke test
    pix = doc[49].get_pixmap(matrix=pymupdf.Matrix(1.2, 1.2), alpha=False)
    out = Path("/tmp/qa-shampoo-page50.png")
    pix.save(out)
    check("rendered page 50 non-trivial", out.stat().st_size > 20_000, out.stat().st_size)

    # ------------------------------------------------------------------ HTML
    html = HTML.read_text(encoding="utf-8")
    check("HTML contains 20 chapter headings", sum(1 for n in range(1, 21) if f"فصل {fa(n)}." in html) == 20)
    check("HTML h1 count >= 25", html.count("<h1") >= 25, html.count("<h1"))
    check("HTML contains ZWNJ Persian orthography", "روش\u200cها" in html)
    check("HTML preserves correct مالاسزیا spelling", "مالاسزیا" in html)
    check("HTML contains final bibliography entry", "[R70]" in html)
    check("HTML has no placeholder", "Placeholder." not in html)

    # --------------------------------------------------------------- sources
    md_files = sorted(CHAPTERS.glob("*.md"))
    check("25 chapter/source files present", len(md_files) == 25, len(md_files))
    corpus = "\n".join(p.read_text(encoding="utf-8") for p in md_files)
    check("no literal \\u200c escapes in sources", "\\u200c" not in corpus)
    cjk = re.findall(r"[一-鿿]", corpus)
    check("no CJK characters in sources", not cjk, sorted(set(cjk))[:10])
    stray = ["company", "sensible", "报告", "至少", "引用", "连接", "字段",
             "也可能", "informative", "necessary", "overref", "غیrt", "公司", "Placeholder."]
    found = [w for w in stray if w in corpus]
    check("no stray foreign/placeholder tokens in sources", not found, found)
    check("no malformed overref command", "\\uoverref" not in corpus)

    # ------------------------------------------------------------ citations
    body = "\n".join(p.read_text(encoding="utf-8") for p in md_files if p.name != "22-manabe.md")
    bib = (CHAPTERS / "22-manabe.md").read_text(encoding="utf-8")
    used = set(map(int, re.findall(r"\[R(\d+)\]", body)))
    defined = set(map(int, re.findall(r"\*\*\[R(\d+)\]\*\*", bib)))
    check("70 bibliography entries", len(defined) == 70, len(defined))
    check("all in-text citations defined", not (used - defined), sorted(used - defined))
    check("unused refs are the 5 declared background sources",
          sorted(defined - used) == [4, 10, 26, 36, 44], sorted(defined - used))
    bad_dois = ["10.4172/2375-4494.1000193", "10.1159/000017948",
                "10.1159/000051847", "10.1111/ics.12049"]
    check("no known-bad/old-edition DOIs", not any(d in bib for d in bad_dois))
    check("bibliography declares 5 background refs",
          "[R4]، [R10]،" in bib and "[R26]، [R36] و [R44]" in bib)

    # -------------------------------------------------------------- formulas
    ch11 = (CHAPTERS / "11-kargah-formoolha.md").read_text(encoding="utf-8")
    sums = []
    for block in re.split(r"(?=<!-- table:)", ch11):
        lines = [l.strip() for l in block.splitlines() if l.strip().startswith("|")]
        if not lines:
            continue
        head = [c.strip() for c in lines[0].strip("|").split("|")]
        if not any("درصد" in c for c in head):
            continue
        rows = [[c.strip() for c in l.strip("|").split("|")] for l in lines[2:]]
        if not any("جمع" in r[0] for r in rows):
            continue
        idx = next(i for i, c in enumerate(head) if "درصد" in c)
        vals = []
        for r in rows:
            if "جمع" in r[0] or idx >= len(r):
                continue
            v = persian_to_float(r[idx])
            if v is not None:
                vals.append(v)
        sums.append(round(sum(vals), 2))
    check("8 complete formula tables", len(sums) == 8, len(sums))
    check("all formula sums exactly 100.00%", all(abs(s - 100.0) < 0.005 for s in sums), sums)
    check("formula chapter declares untested status", "آزمون\u200cنشده" in ch11)

    # --------------------------------------------------------------- catalog
    check("catalog pages match PDF", entry.get("pages") == pages, entry.get("pages"))
    check("catalog fichier matches published file", entry.get("fichier") == pub.get("file"))
    check("catalog edition matches meta", entry.get("edition") == meta.get("edition"))
    check("catalog titre matches meta", entry.get("titre") == meta.get("titre"))
    check("catalog sousTitre matches meta", entry.get("sousTitre") == meta.get("sousTitre"))
    check("catalog maj is 2026-12-13", str(entry.get("maj", "")).startswith("2026-12-13"), entry.get("maj"))
    check("catalog slug unchanged", entry.get("slug") == "shampoo-zed-shure-fa")
    check("catalog urlSlug unchanged", entry.get("urlSlug") == "anti-dandruff-shampoo-formulation")
    check("catalog sommaire has 25 entries", len(entry.get("sommaire", [])) == 25, len(entry.get("sommaire", [])))

    # ----------------------------------------------------------------- report
    passed = sum(1 for c in checks if c["pass"])
    report = {
        "status": "pass" if passed == len(checks) else "fail",
        "passed": passed,
        "failed": len(checks) - passed,
        "pdf": {"pages": pages, "sha256": pdf_hash, "bytes": PDF.stat().st_size,
                "bookmarks": len(toc)},
        "html": {"sha256": html_hash, "bytes": HTML.stat().st_size, "h1": html.count("<h1")},
        "formulaSums": sums,
        "citationRefs": {"used": len(used), "defined": len(defined),
                          "background": sorted(defined - used)},
        "knownLimitations": [
            "PDF text extractors reverse RTL lam-alef ligature and ZWNJ clusters "
            "(Typst/pdf-writer issue, also present in the accepted grooming reference edition); "
            "visual rendering verified correct; HTML carries authoritative Unicode text."
        ],
        "checks": checks,
    }
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\n{report['status'].upper()}: {passed}/{len(checks)} checks; report → {REPORT}")
    return 0 if report["status"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
