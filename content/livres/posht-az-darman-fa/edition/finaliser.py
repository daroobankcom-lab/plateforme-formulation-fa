"""Assemble and strictly verify the isolated, proposed posht-az-darman-fa PDF.

Usage: python edition/finaliser.py BODY COVER CANDIDATE QA_DIR
BODY is the local Chromium proof, COVER is a single-page, vector A4 cover proof.
The production PDF is deliberately never an input to this script.
"""
from __future__ import annotations
import json, re, sys
from collections import Counter
from pathlib import Path
import fitz
from lxml.html import fromstring

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent
PERSIAN_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
FA_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")

def fail(message: str) -> None:
    raise SystemExit(f"publication gate failed: {message}")

if len(sys.argv) != 5:
    fail("expected BODY COVER CANDIDATE QA_DIR")
body_path, cover_path, output_path, qa_path = map(Path, sys.argv[1:])
if output_path.resolve() in {(BOOK / "posht-az-darman-fa.pdf").resolve(), (BOOK / "posht-az-darman-fa.pdf.tmp").resolve()}:
    fail("candidate must be isolated; never use the publication PDF path")
qa_path.mkdir(parents=True, exist_ok=True)
body, cover = fitz.open(body_path), fitz.open(cover_path)
if len(body) < 250 or len(body) > 350:
    fail(f"unexpected A4 body length ({len(body)} pages)")
if len(cover) != 1:
    fail("cover proof must be one page")
if any(abs(p.rect.width-595.276)>1 or abs(p.rect.height-841.89)>1 for p in body):
    fail("body contains a non-A4 page")
if abs(cover[0].rect.width-595.276)>1 or abs(cover[0].rect.height-841.89)>1:
    fail("cover is not A4")

# Chromium exposes the true semantic headings but reverses some Persian runs in
# the outline strings. Restore exact, independently extracted HTML wording in
# sequence while keeping every verified, precise native PDF destination.
sections = json.loads((qa_path / "sections.json").read_text())
html = fromstring((BOOK / "livre.html").read_text(encoding="utf-8"))
heading_nodes = html.xpath("//h1|//h2|//h3")
old_toc = body.get_toc(simple=False)
if not old_toc or len(old_toc) != len(heading_nodes):
    fail(f"HTML/PDF outline count mismatch ({len(heading_nodes)} != {len(old_toc)})")
new_toc = []
for i, (node, row) in enumerate(zip(heading_nodes, old_toc), 1):
    level, _, destination, link = row
    if level != int(node.tag[1]):
        fail(f"outline level mismatch at heading {i}")
    target_page = link.get("page", -1)
    if destination < 1 or destination > len(body) or target_page < 0 or target_page >= len(body):
        fail(f"invalid outline target at heading {i}")
    title = re.sub(r"\s+", " ", node.text_content()).strip()
    if not title:
        fail(f"empty outline title at heading {i}")
    new_toc.append([level, title, destination, {
        "kind": fitz.LINK_GOTO,
        "page": target_page,
        "to": link.get("to", fitz.Point(0, 0)),
        "zoom": link.get("zoom", 0),
    }])

# Title/anchor consistency check: every HTML top-level item has one H1 and its
# destination agrees with the verified PDF outline. The separately numbered
# TOC itself is the one non-article H1.
h1_nodes = html.xpath("//h1")
h1_toc_rows = [row for row in new_toc if row[0] == 1]
if len(h1_nodes) != len(h1_toc_rows):
    fail("H1 outline mismatch")
h1_by_title = {}
for index, node in enumerate(h1_nodes):
    title = re.sub(r"\s+", " ", node.text_content()).strip()
    h1_by_title.setdefault(title, []).append(h1_toc_rows[index])
for section in sections:
    title = re.sub(r"\s+", " ", section["title"]).strip()
    if title not in h1_by_title or not h1_by_title[title]:
        fail(f"article not represented in semantic outline: {section['id']} / {title}")
    row = h1_by_title[title].pop(0)
    section["pdfPage"] = row[2]

# Compose a new file, never mutating either proof. Source body page zero is the
# old design placeholder; the new vector cover occupies that exact page slot.
out = fitz.open()
out.insert_pdf(cover, links=True, annots=True)
out.insert_pdf(body, from_page=1, to_page=len(body)-1, links=True, annots=True)
if len(out) != len(body):
    fail(f"cover replacement altered total page count ({len(body)} -> {len(out)})")

# The body is shifted by exactly one page after its title placeholder is
# removed and replaced. URI links survive insertion. Rebuild all cross-reference
# annotations from the source pages to replace Chromium's fragile named links.
internal_total = uri_total = 0
for source_index in range(1, len(body)):
    source_page = body[source_index]
    target_page = out[source_index]
    for link in list(target_page.get_links()):
        if link.get("kind") in (fitz.LINK_GOTO, fitz.LINK_NAMED):
            target_page.delete_link(link)
    for link in source_page.get_links():
        if link.get("kind") not in (fitz.LINK_GOTO, fitz.LINK_NAMED):
            if link.get("kind") == fitz.LINK_URI:
                uri_total += 1
            continue
        target = link.get("page", -1)
        if target < 1 or target >= len(body):
            fail(f"unresolvable internal link from body page {source_index+1}: {link}")
        target_page.insert_link({
            "kind": fitz.LINK_GOTO,
            "from": link["from"],
            "page": target,
            "to": link.get("to", fitz.Point(0, 0)),
            "zoom": link.get("zoom", 0),
        })
        internal_total += 1

out.set_toc(new_toc, collapse=0)
out.set_metadata({
    "title": "مراقبت پوستی پس از درمان‌های زیبایی",
    "author": "دکتر آریا مرادخانی، PharmD دانشگاه تهران، متخصص فرمولاسیون محصولات آرایشی و مراقبت شخصی.",
    "subject": "مرجع علمیِ مراقبت و ارجاع پزشکی؛ هشت فرمول پیشنهادی و آزمون‌نشده؛ بدون ادعای SPF یا تأیید بالینی.",
    "keywords": "مراقبت پوست؛ لیزر؛ پیل؛ میکرونیدلینگ؛ فیلر؛ مراقبت نوری؛ کنترل کیفیت",
    "creator": "Isolated Chromium/PyMuPDF publication pipeline — posht-az-darman-fa",
    "producer": "Chromium + PyMuPDF; native Persian outlines and A4 layout",
    "creationDate": "D:20261212120000+00'00'",
    "modDate": "D:20261212120000+00'00'",
})
out.set_language("fa")
out.set_pagemode("UseOutlines")
out.set_pagemode("UseOutlines")
output_path.parent.mkdir(parents=True, exist_ok=True)
temp = output_path.with_suffix(".tmp.pdf")
out.save(temp, garbage=4, deflate=True, clean=True)
out.close(); cover.close(); body.close()
temp.replace(output_path)

# Reopen the serialized candidate and enforce publication gates against the
# actual bytes, before they can be considered for the protected production path.
pdf = fitz.open(output_path)
if len(pdf) < 250 or len(pdf) > 350:
    fail("candidate does not meet the real-page requirement")
if any(abs(p.rect.width-595.276)>1 or abs(p.rect.height-841.89)>1 for p in pdf):
    fail("serialized candidate contains a non-A4 page")
outline = pdf.get_toc(simple=False)
if len(outline) != len(heading_nodes):
    fail("serialized outline count changed")
for actual, expected, node in zip(outline, new_toc, heading_nodes):
    if actual[0] != expected[0] or actual[1] != expected[1] or actual[2] != expected[2]:
        fail(f"serialized outline text/target mismatch: {actual[:3]} != {expected[:3]}")

links = [link for p in pdf for link in p.get_links()]
counts = Counter(link.get("kind") for link in links)
if counts.get(fitz.LINK_GOTO, 0) != internal_total or counts.get(fitz.LINK_URI, 0) != uri_total:
    fail(f"PDF links lost or duplicated: {counts}; expected {internal_total} internal + {uri_total} web")
for pno, page in enumerate(pdf):
    for link in page.get_links():
        if link.get("kind") == fitz.LINK_GOTO and not 0 <= link.get("page", -1) < len(pdf):
            fail(f"invalid internal target on page {pno+1}")
        if link.get("kind") == fitz.LINK_URI and not str(link.get("uri", "")).startswith("https://"):
            fail(f"unexpected non-HTTPS external link on page {pno+1}")
# No unintended empty pages after cover. The cover is an image-only first page;
# actual body pages below 80 characters are considered accidental blanks.
blanks = [i+1 for i, page in enumerate(pdf) if i and len(page.get_text().strip()) < 80]
if blanks:
    fail(f"blank or nearly empty body pages: {blanks}")
if len(pdf[0].get_images()) < 1 or not pdf[0].get_text().strip():
    fail("designed cover artwork or selectable title absent from candidate first page")
if pdf.metadata.get("title") != "مراقبت پوستی پس از درمان‌های زیبایی":
    fail("PDF metadata title mismatch")
if pdf.xref_get_key(pdf.pdf_catalog(), "Lang") != ("string", "fa"):
    fail("PDF tagged language is not fa")
for dest, section in zip((s for s in sections if s["id"] != "cover"), (s for s in sections if s["id"] != "cover")):
    if section["pdfPage"] < 1 or section["pdfPage"] > len(pdf):
        fail(f"invalid chapter page {dest['id']}")

report = {
    "pages": len(pdf), "pageSize": "A4", "htmlHeadings": len(heading_nodes),
    "nativeOutlines": len(outline), "internalLinks": counts.get(fitz.LINK_GOTO, 0),
    "httpsLinks": counts.get(fitz.LINK_URI, 0), "blankBodyPages": blanks,
    "coverImageCount": len(pdf[0].get_images()), "sections": sections,
    "candidateBytes": output_path.stat().st_size,
}
(qa_path / "final-validation.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n")
print(json.dumps({k:v for k,v in report.items() if k != "sections"}, ensure_ascii=False, indent=2))
pdf.close()
