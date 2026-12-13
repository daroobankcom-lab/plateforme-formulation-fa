#!/usr/bin/env python3
"""verifier-rizesh-mo-fa.py — کنترل کیفیت PDF منتشرشدهٔ «ریزش مو».

خروجی: qa.json کنار همین اسکریپت + کد خروج 0 (سبز) / 1 (قرمز).

کنترل‌ها:
  1. صفحهٔ رسمی == نامزدِ پذیرفته‌شده (SHA-256)
  2. A4 واقعی، تعداد صفحه = ۱۰۴
  3. نشانک‌ها: ۲۱ (عنوان، فهرست مطالب، پیش‌گفتار، ۱۷ فصل، درباره)
  4. فهرست مطالب (صفحهٔ ۵): شمارهٔ هر ورودی == صفحهٔ نشانکِ متناظر
  5. پیوندهای داخلی: ≥۱۹، همه به بازهٔ صفحات معتبر
  6. صفحات کم‌متن (<۳۰۰ نویسه): فقط جلد/پایان‌منابع با توجیه
  7. هیچ U+FFFD در متن
  8. نشانگرهای علمی: DOI جدید، مرور ۲۰۲۶، مطالعهٔ ۳۲نفره، مقررات ۲۰۲۳/۱۵۴۵
     حاضر؛ DOI خطای قدیمی غایب
  9. meta.stats.pagesReellesPdf و books.json[23].pages هر دو ۱۰۴
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

import pymupdf

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent
REPO = BOOK.parents[2]
PDF = BOOK / "rizesh-mo-fa.pdf"
CAND = HERE / "candidate.pdf"
QA = HERE / "qa.json"

FA = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s).translate(FA)
    return re.sub(r"\s+", " ", s.replace("\u200c", "")).strip()


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> int:
    problems: list[str] = []
    doc = pymupdf.open(str(PDF))

    # 1. identity with accepted candidate
    sha_official = sha256(PDF)
    sha_candidate = sha256(CAND) if CAND.exists() else None
    if sha_candidate and sha_official != sha_candidate:
        problems.append("PDF رسمی با candidate.pdf یکسان نیست")

    # 2. A4 + page count
    sizes = {(round(p.rect.width, 1), round(p.rect.height, 1)) for p in doc}
    a4 = sizes == {(595.0, 842.0)}
    if not a4:
        problems.append(f"اندازهٔ صفحات A4 نیست: {sizes}")
    pages = doc.page_count
    if pages != 104:
        problems.append(f"تعداد صفحه {pages} است، انتظار ۱۰۴")

    # 3. bookmarks
    toc = doc.get_toc()
    if len(toc) != 21:
        problems.append(f"تعداد نشانک {len(toc)} است، انتظار ۲۱")

    # 4. printed TOC (page 5) vs bookmarks — digits only (extraction des
    #    lettres persanes est corrompue par les cmap de sous-ensembles, mais
    #    les chiffres sont fiables). Exclut les numéros de chapitre « N. ».
    toc_txt = norm(doc[4].get_text())
    toc_nums: set[int] = set()
    for m in re.finditer(r"\d+", toc_txt):
        s, e = m.span()
        if (e < len(toc_txt) and toc_txt[e] == ".") or (s > 0 and toc_txt[s - 1] == "."):
            continue
        toc_nums.add(int(m.group()))
    bm_pages = {p for _, t, p in toc if p not in (1, 5)}
    missing = bm_pages - toc_nums
    if missing:
        problems.append(f"شماره‌های فهرست چاپی با نشانک‌ها نمی‌خواند؛ غایب: {sorted(missing)}")

    # every bookmark target page begins with its structural heading:
    # chapters → first line starts with the chapter number; structural
    # pages (title/TOC/preface/about) → short first line.
    for _, title, p in toc:
        if not (1 <= p <= pages):
            problems.append(f"نشانک خارج از بازه: {title} → {p}")
            continue
        first = norm(doc[p - 1].get_text().split("\n")[0]).strip()
        m_ch = re.match(r"^(\d+)", norm(title))
        if m_ch:
            got = re.match(r"^(\d+)", first)
            if not (got and got.group(1) == m_ch.group(1)):
                problems.append(
                    f"شمارهٔ فصل در صفحهٔ هدف نیست: {title} @ {p} (خط نخست: {first[:40]!r})"
                )
        elif not (0 < len(first) <= 100):
            problems.append(f"خط نخستِ صفحهٔ ساختاری نامعتبر: {title} @ {p}")

    # 5. links
    links = []
    for i in range(pages):
        for l in doc[i].get_links():
            if l.get("page") is not None:
                links.append((i + 1, l["page"]))
    bad_links = [x for x in links if not (0 <= x[1] < pages)]
    if bad_links:
        problems.append(f"پیوند نامعتبر: {bad_links}")
    if len(links) < 19:
        problems.append(f"تعداد پیوند {len(links)} است، انتظار ≥۱۹")

    # 6. low-text pages
    counts = [len(doc[i].get_text().strip()) for i in range(pages)]
    low = [(i + 1, c) for i, c in enumerate(counts) if c < 300]
    justified = {1}  # title page
    # chapter-end reference spill pages are acceptable if they contain "منابع" content
    for pg, c in low:
        txt = doc[pg - 1].get_text()
        if pg in justified:
            continue
        if "منابع" in unicodedata.normalize("NFKC", txt) or re.search(
            r"Regulation|ISO \d+", txt
        ):
            continue  # end-of-references page
        problems.append(f"صفحهٔ کم‌متن بدون توجیه: صفحهٔ {pg} ({c} نویسه)")
    very_low = [(i + 1, c) for i, c in enumerate(counts) if c < 100 and i + 1 != 1]

    # 7. replacement chars
    fffd = [i + 1 for i in range(pages) if "\ufffd" in doc[i].get_text()]
    if fffd:
        problems.append(f"نویسهٔ جایگزین در صفحات: {fffd}")

    # 8. scientific markers
    full = "".join(doc[i].get_text() for i in range(pages))
    full_ascii = norm(full)
    required = [
        "10.1159/000481141",  # DOI صحیح مطالعهٔ کافئین
        "JDD.9736",  # مرور نظام‌مند ۲۰۲۶
        "33584955",  # مطالعهٔ ۳۲نفره
        "2023/1545",  # مقررات آلرژن‌های عطری
        "10.1111/j.1365-2133.1988.tb03474.x",  # مطالعهٔ زینک/۵-آلفا
        "ISO 11930",
        "ISO 22716",
        "655/2013",
    ]
    for marker in required:
        if marker not in full and marker not in full_ascii:
            problems.append(f"نشانگر غایب: {marker}")
    if "000480526" in full:
        problems.append("DOI خطای قدیمی هنوز در PDF هست")

    # 9. meta / catalogue sync
    meta = json.loads((BOOK / "meta.json").read_text(encoding="utf-8"))
    books = json.loads((REPO / "data" / "books.json").read_text(encoding="utf-8"))
    entry = next(b for b in books if b["slug"] == "rizesh-mo-fa")
    if meta["stats"]["pagesReellesPdf"] != pages:
        problems.append("meta.stats.pagesReellesPdf با PDF نمی‌خواند")
    if entry["pages"] != pages:
        problems.append("data/books.json pages با PDF نمی‌خواند")

    qa = {
        "status": "RELEASED" if not problems else "BLOCKED",
        "official_pdf_sha256": sha_official,
        "candidate_pdf_sha256": sha_candidate,
        "official_equals_candidate": sha_official == sha_candidate,
        "previous_official_sha256": "936547fd1eceaeea8861b84a52df537176e041535e2e838797106ab082a93f7",
        "pages": pages,
        "a4": a4,
        "bookmarks": len(toc),
        "links": len(links),
        "bad_links": bad_links,
        "low_text_pages": low,
        "very_low_text_pages": very_low,
        "ufffd_pages": fffd,
        "printed_toc_numbers": sorted(toc_nums),
        "bookmark_pages": [p for _, _, p in toc],
        "markers_ok": all(
            (m in full or m in full_ascii) for m in required
        ) and "000480526" not in full,
        "meta_pages": meta["stats"]["pagesReellesPdf"],
        "catalogue_pages": entry["pages"],
        "problems": problems,
    }
    QA.write_text(json.dumps(qa, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if problems:
        print("❌ ریزش مو — QA قرمز:")
        for p in problems:
            print("  -", p)
        return 1
    print(
        f"✅ ریزش مو — QA سبز: {pages} صفحه A4، {len(toc)} نشانک، "
        f"{len(links)} پیوند، sha256={sha_official}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
