#!/usr/bin/env python3
"""Promote the audited production edition to the platform's public book tree.

The operation is deterministic and idempotent. ``--check`` is read-only and
fails on any stale manuscript, asset, metadata, catalog, or canonical PDF.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from book_config import (
    AUTHOR, AUTHOR_CREDENTIAL, EDITION, EDITION_DATE_ISO, FORMULA_COUNT,
    MAIN_CHAPTER_COUNT, SOURCE_COUNT, SUBTITLE, TITLE,
)
from book_markdown import parse_chapter
from build_pdf import chapter_paths
from persian_text import fa_num

ROOT = SCRIPT_DIR.parents[1]
BOOK = ROOT / "content/livres/piling-asidi-fa"
PROD = BOOK / "production"
QA = PROD / "qa"
BOOKS_JSON = ROOT / "data/books.json"
INTEGRATION = QA / "publication-integration.json"
SLUG = "piling-asidi-fa"
PUBLIC_ALIAS = "aha-bha-acid-peels"


def serialize(payload: object) -> bytes:
    return (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def file_entry(path: Path) -> dict:
    data = path.read_bytes()
    return {"path": path.relative_to(BOOK).as_posix(), "bytes": len(data), "sha256": sha(data)}


def expected_public_files() -> dict[str, bytes]:
    files: dict[str, bytes] = {}
    for directory in ("chapitres", "images"):
        for path in sorted((PROD / directory).rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts:
                files[path.relative_to(PROD).as_posix()] = path.read_bytes()
    for name in ("piling-asidi-fa.pdf",):
        files[name] = (PROD / name).read_bytes()
    files["livre.html"] = (PROD / "piling-asidi-fa.html").read_bytes()
    return files


def build_metadata_and_catalog() -> tuple[bytes, bytes, dict, dict]:
    content = json.loads((QA / "content-audit.json").read_text(encoding="utf-8"))
    pdf_build = json.loads((QA / "pdf-build.json").read_text(encoding="utf-8"))
    sources = json.loads((PROD / "sources.json").read_text(encoding="utf-8"))
    formulas = json.loads((PROD / "formules.json").read_text(encoding="utf-8"))
    figures = json.loads((PROD / "images/figure-manifest.json").read_text(encoding="utf-8"))
    paths = chapter_paths()
    chapters = [parse_chapter(path) for path in paths]
    pages = pdf_build["pages"]
    sections = sum(block.kind == "heading" and block.level > 1
                   for chapter in chapters for block in chapter.blocks)
    appendices = sum(block.kind == "heading" and block.level == 2 and block.text.startswith("پیوست ")
                     for block in chapters[15].blocks)
    chapter_list = [f"chapitres/{path.name}" for path in paths]
    toc_pages = {path.stem: pdf_build["page_map"][f"ch{path.name[:2]}"] for path in paths}
    meta = {
        "slug": SLUG,
        "titre": TITLE,
        "sousTitre": SUBTITLE,
        "auteur": AUTHOR,
        "auteurTitre": AUTHOR_CREDENTIAL,
        "langue": "fa",
        "edition": EDITION,
        "dateEdition": EDITION_DATE_ISO,
        "statut": (
            f"نسخهٔ کامل توسعه‌یافته — {fa_num(MAIN_CHAPTER_COUNT)} فصل اصلی، "
            f"{fa_num(FORMULA_COUNT)} فرمول آموزشی پیشنهادی و آزمایش‌نشده، "
            f"{fa_num(figures['count'])} شکل و کارت آموزشی، {fa_num(SOURCE_COUNT)} منبع؛ "
            f"PDF اندازه‌گیری‌شده: {fa_num(pages)} صفحهٔ A4"
        ),
        "cible": "فرمولاتورها، کنترل کیفیت و امور مقررات، داروسازان، مشاوران پوست و مصرف‌کنندگان آگاه",
        "objectifPages": f"۳۰۰ تا ۳۵۰ صفحهٔ مفید A4 (نسخهٔ منتشرشده: {fa_num(pages)} صفحه)",
        "protection": {"filigrane": False, "accesProtege": False},
        "chapitres": chapter_list,
        "tocPages": toc_pages,
        "avancement": {
            "redige": [
                "پیش‌گفتار، راهنمای خواندن و یادداشت حقوقی/ایمنی",
                f"{fa_num(MAIN_CHAPTER_COUNT)} فصل اصلی توسعه‌یافته",
                f"کارگاه {fa_num(FORMULA_COUNT)} فرمول پیشنهادی و آزمایش‌نشده با زوج کنترل‌شدهٔ F2/F8",
                f"واژه‌نامه و {fa_num(appendices)} پیوست کاربردی",
                f"کتاب‌نامهٔ {fa_num(SOURCE_COUNT)}‌مدخلی با DOI/PMID/URL و دامنهٔ استناد",
                f"{fa_num(figures['count'])} شکل علمی و کارت ممیزی آموزشی با قلم تعبیه‌شده",
            ],
            "a_completer": [
                "اعتبارسنجی آزمایشگاهی مستقل هر فرمول پیش از هر استفادهٔ انسانی یا عرضهٔ تجاری؛ این مورد نقص متن کتاب نیست."
            ],
        },
        "notesImages": "شکل‌ها و کارت‌های عکسیِ شبیه‌سازی‌شدهٔ آموزشی، بدون CDN؛ شرح و مرز تفسیر کنار هر تصویر ثبت شده است.",
        "stats": {
            "mots": content["corpus_whitespace_tokens"],
            "tableaux": content["tables"],
            "svg": figures["count"],
            "photos": content["photo_cards"],
            "pagesReelles": pages,
            "pagesReellesPdf": pages,
            "sections": sections,
            "chapitres": MAIN_CHAPTER_COUNT,
            "formules": len(formulas["formulas"]),
            "sources": sources["count"],
            "annexes": appendices,
        },
        "couverture": "images/couverture/couverture.jpg",
        "laboratoryRelease": {"tested": False, "humanUseAllowed": False, "saleAllowed": False},
    }

    books = json.loads(BOOKS_JSON.read_text(encoding="utf-8"))
    matches = [index for index, item in enumerate(books) if item.get("slug") == SLUG]
    assert len(matches) == 1, "Expected exactly one acid-peel catalog record"
    index = matches[0]
    record = dict(books[index])
    record.update({
        "urlSlug": PUBLIC_ALIAS,
        "titre": TITLE,
        "sousTitre": SUBTITLE,
        "auteur": AUTHOR,
        "resume": (
            "راهنمای علمیِ ۳۰۲‌صفحه‌ایِ پیلینگ و فرمولاسیون اسیدی: از pH، pKa و گونهٔ HA تا "
            "مواجههٔ پوستی، IVRT/IVPT، GMP/QbD و کارگاه هشت فرمول آموزشیِ آزمایش‌نشده."
        ),
        "description": (
            "این نسخهٔ توسعه‌یافته، پیلینگ اسیدی را از تعادل شیمیایی تا طراحی محصول دنبال می‌کند: "
            "pH و pKa، فعالیت و قدرت یونی، گونهٔ خنثی HA، ظرفیت بافری، حلالیت و هندسهٔ ذره، سپس "
            "خانواده‌های AHA، BHA، PHA، آزلائیک، پیروویک و TCA با شواهد و محدودیت هر یک.\n\n"
            "فصل‌های کاربردی به دوز سطحی و مواجههٔ تجمیعی، پایه و بسته‌بندی، IVRT/IVPT، تحمل تطبیقی، "
            "اقلیم گرم، آکنه و هایپرپیگمانتاسیون، مدیریت عارضه و نورمحافظت می‌پردازند. بخش کیفیت، "
            "مقرراتِ تفکیک‌شده بر اساس جایگاه سند، CPSR/مواجهه، GMP، QbD، FMEA، DoE، روش تحلیلی، "
            "پایداری و مقیاس‌پذیری را به دروازه‌های آزادسازی پیوند می‌دهد.\n\n"
            "کارگاه شامل هشت فرمول F1 تا F8 و زوج کنترل‌شدهٔ F2/F8 است. تمام فرمول‌ها پیشنهادی و "
            "آزمایش‌نشده‌اند و دستور ساخت خانگی، استفاده روی انسان یا فروش نیستند. ۱۴۸ منبع با "
            "شناسه و دامنهٔ استناد تا ۱۲ دسامبر ۲۰۲۶ تثبیت شده‌اند."
        ),
        "sommaire": [chapter.title for chapter in chapters],
        "pages": pages,
        "format": "PDF",
        "fichier": f"{SLUG}.pdf",
        "couverture": f"/api/covers/{SLUG}",
        "publie": True,
        "maj": f"{EDITION_DATE_ISO}T12:00:00+00:00",
        "edition": EDITION,
        "objectif": "تبدیل شیمی گونه‌های اسیدی و مواجههٔ پوستی به تصمیم‌های قابل‌دفاع فرمولاسیون، کنترل کیفیت، ایمنی و اثبات ادعا.",
        "publicCible": "فرمولاتورها و تیم‌های R&D/QC/مقررات، داروسازان و مشاوران پوست و خوانندگان آگاهی که می‌خواهند عدد درصد را با شواهد و دوز واقعی بخوانند.",
        "competences": [
            "محاسبهٔ گونه‌های اسیدی، ظرفیت بافری، انحلال و مواجههٔ سطحی/سیستمیک",
            "طراحی پایه، بسته‌بندی و برنامهٔ تحمل بر پایهٔ دوز و سد پوست",
            "تفسیر حدود IVRT/IVPT، شواهد بالینی و ریسک PIH و عارضه",
            "ساخت استراتژی کنترل با QbD، FMEA، DoE، QC و پایداری",
            "ارزیابی بیلان ۱۰۰٪ و پروندهٔ آزمون فرمول‌های پیشنهادیِ آزمایش‌نشده",
        ],
        "applications": [
            "توسعه و بازبینی سرم، تونر، لوسیون و ماسک AHA/BHA/PHA",
            "طراحی پروتکل QC، پایداری، حفاظت میکروبی و سازگاری بسته",
            "بازبینی ادعا، برچسب، ارزیابی مواجهه و اسناد فنی پیش از عرضه",
        ],
    })
    # Preserve catalog key order while replacing the one intended record.
    books[index] = record
    return serialize(meta), serialize(books), meta, record


def is_preserved_archive(path: Path) -> bool:
    """Keep consolidation archives explicitly retained outside the canonical build."""
    return any(part.startswith("variant-") for part in path.parts)


def archive_entries() -> list[dict]:
    root = BOOK / "chapitres"
    return [file_entry(path) for path in sorted(root.glob("variant-*/*")) if path.is_file()]


def actual_public_files() -> dict[str, bytes]:
    expected = expected_public_files()
    files: dict[str, bytes] = {}
    for relative in expected:
        path = BOOK / relative
        if path.is_file():
            files[relative] = path.read_bytes()
    for directory in ("chapitres", "images"):
        root = BOOK / directory
        if root.exists():
            for path in sorted(root.rglob("*")):
                if path.is_file() and not is_preserved_archive(path.relative_to(root)):
                    relative = path.relative_to(BOOK).as_posix()
                    if relative not in files:
                        files[relative] = path.read_bytes()
    return files


def mirror_tree(source: Path, target: Path) -> None:
    target.mkdir(parents=True, exist_ok=True)
    wanted = {path.relative_to(source) for path in source.rglob("*")
              if path.is_file() and "__pycache__" not in path.parts}
    for path in sorted(target.rglob("*"), reverse=True):
        relative = path.relative_to(target)
        if is_preserved_archive(relative):
            continue
        if path.is_file() and relative not in wanted:
            path.unlink()
        elif path.is_dir() and not any(path.iterdir()):
            path.rmdir()
    for path in sorted(source.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts:
            continue
        destination = target / path.relative_to(source)
        destination.parent.mkdir(parents=True, exist_ok=True)
        if not destination.exists() or destination.read_bytes() != path.read_bytes():
            shutil.copyfile(path, destination)


def integration_report(files: dict[str, bytes], meta_bytes: bytes, catalog_bytes: bytes,
                       meta: dict, record: dict) -> dict:
    entries = []
    for relative, data in sorted(files.items()):
        entries.append({"path": relative, "bytes": len(data), "sha256": sha(data)})
    entries.append({"path": "meta.json", "bytes": len(meta_bytes), "sha256": sha(meta_bytes)})
    canonical_tree = "".join(f"{item['path']}\0{item['sha256']}\n" for item in entries).encode("utf-8")
    return {
        "schema_version": 1,
        "status": "pass",
        "edition_date": EDITION_DATE_ISO,
        "slug": SLUG,
        "public_alias": PUBLIC_ALIAS,
        "pages": meta["stats"]["pagesReellesPdf"],
        "formulas": meta["stats"]["formules"],
        "sources": meta["stats"]["sources"],
        "books_json_sha256": sha(catalog_bytes),
        "catalog_record": record,
        "canonical_public_tree_sha256": sha(canonical_tree),
        "files": entries,
        "preserved_consolidation_archives": archive_entries(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    expected = expected_public_files()
    meta_bytes, catalog_bytes, meta, record = build_metadata_and_catalog()
    report = integration_report(expected, meta_bytes, catalog_bytes, meta, record)
    report_bytes = serialize(report)
    if args.check:
        actual = actual_public_files()
        assert actual == expected, f"Public book tree differs: {sorted(set(actual) ^ set(expected))}"
        assert (BOOK / "meta.json").read_bytes() == meta_bytes, "meta.json is stale"
        assert BOOKS_JSON.read_bytes() == catalog_bytes, "data/books.json is stale"
        assert INTEGRATION.read_bytes() == report_bytes, "publication-integration.json is stale"
        print(f"PASS: {SLUG} public tree, {len(report['files'])} files, catalog and integration report current")
        return
    mirror_tree(PROD / "chapitres", BOOK / "chapitres")
    mirror_tree(PROD / "images", BOOK / "images")
    shutil.copyfile(PROD / "piling-asidi-fa.pdf", BOOK / "piling-asidi-fa.pdf")
    shutil.copyfile(PROD / "piling-asidi-fa.html", BOOK / "livre.html")
    (BOOK / "meta.json").write_bytes(meta_bytes)
    BOOKS_JSON.write_bytes(catalog_bytes)
    INTEGRATION.write_bytes(report_bytes)
    print(json.dumps({"status": "pass", "pages": meta["stats"]["pagesReellesPdf"],
                      "public_files": len(report["files"]),
                      "public_pdf_sha256": sha(expected["piling-asidi-fa.pdf"]),
                      "books_json_sha256": sha(catalog_bytes)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
