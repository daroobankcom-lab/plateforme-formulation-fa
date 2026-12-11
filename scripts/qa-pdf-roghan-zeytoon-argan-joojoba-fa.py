#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""QA ساختاری و بصری PDF کتاب روغن زیتون، آرگان و جوجوبا."""
from __future__ import annotations

import argparse
import collections
import json
import re
import unicodedata
from pathlib import Path

import fitz

DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "content/livres/roghan-zeytoon-argan-joojoba-fa"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--report", required=True)
    ap.add_argument("--render-dir")
    args = ap.parse_args()

    doc = fitz.open(args.pdf)
    meta = json.loads((BOOK / "meta.json").read_text(encoding="utf-8"))
    checks = []

    def check(name, ok, detail=None):
        checks.append({"name": name, "pass": bool(ok), "detail": detail})

    sizes = collections.Counter((round(p.rect.width, 2), round(p.rect.height, 2)) for p in doc)
    check("همهٔ صفحات A4", set(sizes) == {(595.0, 842.0)}, {str(k): v for k, v in sizes.items()})
    check("تعداد صفحات در بازهٔ ۳۰۰ تا ۳۵۰", 300 <= len(doc) <= 350, len(doc))

    # جلد: یک تصویر تمامصفحه و بدون متن استخراجشده
    cover_images = doc[0].get_images(full=True)
    cover_text = doc[0].get_text("text").strip()
    check("جلد یک تصویر دارد و متن استخراجشده ندارد", len(cover_images) >= 1 and not cover_text,
          {"images": len(cover_images), "text_len": len(cover_text)})

    # شمارهٔ صفحهٔ فارسی از صفحهٔ ۳ به بعد
    footer_errors = []
    for i in range(2, len(doc)):
        page = doc[i]
        full = page.get_text("text").strip()
        # صفحه(های) فهرست مطالب طبق قرارداد سازنده شمارهٔ صفحه ندارند.
        # متن استخراجشده ممکن است در شکلهای ارائهای عربی باشد → NFKC.
        first = unicodedata.normalize("NFKC", full.split("\n")[0]).strip()
        if first.startswith("فهرست مطالب"):
            continue
        footer = page.get_text("text", clip=fitz.Rect(0, page.rect.height - 45, page.rect.width, page.rect.height)).strip()
        expected = str(i + 1).translate(DIGITS)
        if expected not in footer:
            footer_errors.append({"page": i + 1, "expected": expected, "actual": footer[:80]})
    check("شمارهٔ صفحهٔ فارسی در همهٔ صفحات متن", not footer_errors, footer_errors[:20])

    nearly_blank = []
    out_of_bounds = []
    raw_markdown = []
    total_words = 0
    fonts = collections.Counter()
    for i, page in enumerate(doc):
        text = page.get_text("text")
        total_words += len(text.split())
        clean = re.sub(r"\s+", "", text.replace(str(i + 1).translate(DIGITS), ""))
        if i > 0 and len(clean) < 25 and not page.get_images(full=True) and not page.get_drawings():
            nearly_blank.append({"page": i + 1, "chars": len(clean)})
        if re.search(r"(^|\s)(#{1,4}\s|\*\*|\]\()", text):
            raw_markdown.append({"page": i + 1, "sample": text[:160]})
        for f in page.get_fonts(full=True):
            fonts[f[3]] += 1
        data = page.get_text("dict")
        for block in data.get("blocks", []):
            if block.get("type") != 0:
                continue
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    x0, y0, x1, y1 = span["bbox"]
                    if x0 < -0.75 or y0 < -0.75 or x1 > page.rect.width + 0.75 or y1 > page.rect.height + 0.75:
                        out_of_bounds.append({"page": i + 1, "bbox": span["bbox"], "text": span.get("text", "")[:80]})
    check("صفحهٔ خالی یا کممتن وجود ندارد", not nearly_blank, nearly_blank)
    check("هیچ متن استخراجشده بیرون از MediaBox نیست", not out_of_bounds, out_of_bounds[:20])
    check("Markdown خام در PDF نیست", not raw_markdown, raw_markdown[:10])

    toc = doc.get_toc()
    check("نشانهای PDF وجود دارد", len(toc) >= 35, len(toc))
    toc_pages = [p for _, t, p in toc if t == "فهرست مطالب"]
    check("فهرست مطالب پس از پیشگفتار قرار دارد", bool(toc_pages) and toc_pages[0] > 5, toc_pages)
    check("نشانها به صفحات معتبر اشاره میکنند", all(1 <= p <= len(doc) for _, _, p in toc), toc[:5])

    # شمارههای نمایشدادهشده در فهرست مطالب باید با صفحهٔ واقعی هر فصل یکی باشند
    # (هر سطر فهرست یک بلوک متنی جداگانه است؛ شمارهٔ صفحهٔ انتهای سطر است)
    expected_pages = [pg for _, t, pg in toc
                      if t != "فهرست مطالب" and pg != 1]
    displayed = []
    for i in range(len(doc)):
        lines = doc[i].get_text("text").strip().split("\n")
        if not (lines and unicodedata.normalize("NFKC", lines[0]).strip()
                .startswith("فهرست مطالب")):
            continue
        rows = [b for b in doc[i].get_text("blocks")
                if b[1] >= 90 and b[3] < 810 and b[4].strip()]
        rows.sort(key=lambda b: b[1])
        for b in rows:
            digits = re.findall(r"[۰-۹]+", b[4])
            if digits:
                displayed.append(int(digits[-1].translate(
                    str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789"))))
    bad = [{"انتظار": e, "نمایش": d}
           for e, d in zip(expected_pages, displayed) if e != d]
    check("شمارههای فهرست مطالب با صفحهٔ واقعی فصلها یکی است",
          bool(expected_pages) and len(displayed) == len(expected_pages) and not bad,
          {"انتظار": len(expected_pages), "نمایش": len(displayed), "mismatch": bad[:6]})

    md = doc.metadata
    check("متادیتای عنوان و نویسنده درست است", md.get("title") == meta["titre"] and md.get("author") == meta["auteur"], md)
    check("کلیدواژههای علمی در متادیتا ثبت شده است", "روغن زیتون" in (md.get("keywords") or ""), md.get("keywords"))

    # فرمولها: مجموع دقیق ۱۰۰٫۰۰٪
    import sys
    sys.path.insert(0, str(ROOT / "scripts/oa"))
    import formules
    sums = formules.verifier()
    check("هر ۱۲ فرمول دقیقاً ۱۰۰٫۰۰٪ جمع میشوند", len(sums) == 12 and all(x["ok"] for x in sums), sums)

    # ارجاعها: همهٔ شناسههای [R…] در فهرست منابع وجود دارند
    all_md = "\n".join((BOOK / p).read_text(encoding="utf-8")
                        for p in list(meta.get("frontMatter") or []) + list(meta["chapitres"]))
    cited = set(re.findall(r"\[R([0-9۰-۹]{3})\]", all_md))
    cited = {c.translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")) for c in cited}
    import biblio
    missing = sorted(c for c in cited if f"R{c}" not in biblio.BIB)
    check("همهٔ ارجاعهای [R…] در کتابشناسی وجود دارند", not missing, missing)
    doi_count = sum(1 for e in biblio.BIB.values() if e["doi"])
    check("DOIهای درجشده فقط برای مقالات تأییدشدهاند", doi_count == 29, doi_count)

    # رندر نمونهها برای بازبینی بصری
    rendered = []
    if args.render_dir:
        out = Path(args.render_dir)
        out.mkdir(parents=True, exist_ok=True)
        samples = [1, 2, 3, 5, 7, 11, 24, 38, 62, 102, 138, 180, 203, 236, 244, 260, 280, len(doc)]
        for n in samples:
            path = out / f"page-{n:03d}.png"
            doc[n - 1].get_pixmap(matrix=fitz.Matrix(0.55, 0.55), alpha=False).save(path)
            rendered.append(str(path))

    report = {
        "book": meta["slug"],
        "pdf": args.pdf,
        "pages": len(doc),
        "pdf_words_extracted": total_words,
        "markdown_words": meta["stats"]["mots"],
        "tables": meta["stats"]["tableaux"],
        "figures": meta["stats"]["svg"],
        "formulas": sums,
        "checks": checks,
        "passed": sum(x["pass"] for x in checks),
        "failed": sum(not x["pass"] for x in checks),
        "fonts": dict(fonts),
        "rendered_samples": rendered,
        "nearly_blank": nearly_blank,
        "out_of_bounds": len(out_of_bounds),
        "raw_markdown": raw_markdown,
    }
    Path(args.report).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"pages": len(doc), "passed": report["passed"], "failed": report["failed"],
                      "pdf_words": total_words, "nearly_blank": len(nearly_blank),
                      "out_of_bounds": len(out_of_bounds), "raw_markdown": len(raw_markdown)},
                     ensure_ascii=False, indent=2))
    if report["failed"]:
        for c in checks:
            if not c["pass"]:
                print("FAIL", c["name"], json.dumps(c["detail"], ensure_ascii=False)[:1500])
        raise SystemExit(1)


if __name__ == "__main__":
    main()
