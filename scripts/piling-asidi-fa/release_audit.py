#!/usr/bin/env python3
"""Verify and write the deterministic baseline/candidate release manifest.

The tracked legacy edition and data/books.json are audited as an unchanged
baseline. The new production tree is listed separately so legacy catalog values
(five formulas, 116 pages) can never be mistaken for this candidate edition.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from book_config import AUTHOR, EDITION_DATE_ISO, SUBTITLE, TITLE

ROOT = SCRIPT_DIR.parents[1]
BOOK = ROOT / "content/livres/piling-asidi-fa"
PROD = BOOK / "production"
QA = PROD / "qa"
AUDIT = PROD / "source-audit.json"
RELEASE = QA / "release.json"
BOOKS_JSON = ROOT / "data/books.json"
BASE_COMMIT = "d3fced2e8f6096f455af750de3ba1f65ee9b1a9e"
BRANCH = "arena/1a84076b-plateforme-formulation-fa"
FORMULA_SHA256 = "eb0a8f14bf62e5b86175db80eae623ca831654711ea0c6874b1fc2590eac73bb"
COVER_SHA256 = "bafbaa3d4cec2f7d67dedc33513cc38c6074be9d700baaf942d1a6709831d55f"
EXCLUDED_CANDIDATE = {AUDIT.resolve(), RELEASE.resolve()}


def digest_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def digest(path: Path) -> str:
    return digest_bytes(path.read_bytes())


def entry(path: Path, relative_to: Path) -> dict:
    return {"path": path.relative_to(relative_to).as_posix(),
            "sha256": digest(path), "bytes": path.stat().st_size}


def public_entry(path: Path) -> dict:
    return entry(path, ROOT)


def tree_digest(entries: list[dict]) -> str:
    canonical = "".join(f"{item['path']}\0{item['sha256']}\n" for item in entries).encode("utf-8")
    return digest_bytes(canonical)


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def run_gate(script: str, *args: str) -> str:
    completed = subprocess.run(
        [sys.executable, str(SCRIPT_DIR / script), *args], cwd=ROOT,
        check=True, capture_output=True, text=True,
    )
    return completed.stdout.strip().splitlines()[0]


def build_reports() -> tuple[dict, dict]:
    previous = load_json(AUDIT)
    if previous.get("schema_version") == 2:
        old_baseline = previous["baseline"]
        expected_files = old_baseline["files"]
        expected_books_sha = old_baseline["books_json_sha256"]
        expected_catalog = old_baseline["catalog_record"]
    else:
        expected_files = previous["source_files"]
        expected_books_sha = previous["books_json_sha256"]
        expected_catalog = previous["catalog_record"]

    # Verify, never silently refresh, the historical baseline expectations.
    for expected in expected_files:
        path = BOOK / expected["path"]
        assert path.is_file(), f"Missing baseline file: {path}"
        assert path.stat().st_size == expected["bytes"] and digest(path) == expected["sha256"], (
            f"Tracked baseline changed: {path}"
        )
    assert digest(BOOKS_JSON) == expected_books_sha, "data/books.json changed"
    books = json.loads(BOOKS_JSON.read_text(encoding="utf-8"))
    catalog = [item for item in books if item.get("slug") == "piling-asidi-fa"]
    assert len(catalog) == 1 and catalog[0] == expected_catalog, "Baseline catalog record changed"
    baseline_files = [entry(BOOK / item["path"], BOOK) for item in expected_files]

    content = load_json(QA / "content-audit.json")
    html_build = load_json(QA / "html-build.json")
    html_browser = load_json(QA / "html-browser.json")
    pdf_build = load_json(QA / "pdf-build.json")
    pdf_document = load_json(QA / "pdf-document.json")
    formula_payload = load_json(PROD / "formules.json")
    source_payload = load_json(PROD / "sources.json")
    regulatory = load_json(PROD / "regulatory-snapshot.json")
    figures = load_json(PROD / "images/figure-manifest.json")

    html_path = PROD / "piling-asidi-fa.html"
    pdf_path = PROD / "piling-asidi-fa.pdf"
    formula_path = PROD / "formules.json"
    cover_path = PROD / "images/couverture/couverture.jpg"
    assert content["status"] == html_browser["status"] == pdf_document["status"] == "pass"
    assert digest(html_path) == html_build["sha256"] == html_browser["html_sha256"]
    assert html_path.stat().st_size == html_build["bytes"] == html_browser["html_bytes"]
    assert digest(pdf_path) == pdf_build["sha256"] == pdf_document["pdf_sha256"]
    assert pdf_path.stat().st_size == pdf_build["bytes"] == pdf_document["pdf_bytes"]
    assert digest(formula_path) == FORMULA_SHA256 == content["formula_master_sha256"]
    assert digest(cover_path) == COVER_SHA256 == content["cover_sha256"]
    assert len(formula_payload["formulas"]) == 8
    assert all(not formula["laboratory_release"][flag]
               for formula in formula_payload["formulas"]
               for flag in ("tested", "human_use_allowed", "sale_allowed"))
    assert source_payload["count"] == len(source_payload["sources"]) == 123
    assert figures["count"] == len(figures["figures"]) == 22
    assert regulatory["checked_utc"] == EDITION_DATE_ISO
    assert html_build["standalone"] and html_browser["externalRequests"] == []
    assert pdf_document["navigation"]["split_citation_tokens"] == 0
    assert pdf_document["text_extraction"]["raw_missing_tokens"] == 0
    assert pdf_document["text_extraction"]["geometric_missing_tokens"] == 0

    formula_gate = run_gate("verify_formulas.py")
    font_gate = run_gate("font_pipeline.py", "--check")

    candidate_files = [
        entry(path, PROD) for path in sorted(PROD.rglob("*"))
        if path.is_file() and path.resolve() not in EXCLUDED_CANDIDATE and "__pycache__" not in path.parts
    ]
    pipeline_files = [
        entry(path, SCRIPT_DIR) for path in sorted(SCRIPT_DIR.iterdir())
        if path.is_file() and path.suffix in {".py", ".cjs", ".txt"}
    ]
    pipeline_sha256 = tree_digest(pipeline_files)
    reproducibility = load_json(QA / "pdf-reproducibility.json")
    assert reproducibility["status"] == "pass" and all(reproducibility["byte_identical"].values())
    assert reproducibility["pdf_sha256"] == digest(pdf_path)
    assert reproducibility["compared_sha256"]["pdf_build"] == digest(QA / "pdf-build.json")
    assert reproducibility["compared_sha256"]["pdf_layout_blocks"] == digest(QA / "pdf-layout-blocks.json")
    assert reproducibility["compared_sha256"]["pdf_layout_lines"] == digest(QA / "pdf-layout-lines.json")
    assert reproducibility["pipeline_tree_sha256"] == pipeline_sha256, (
        "PDF reproducibility evidence predates a pipeline change"
    )
    deliverable_paths = [
        pdf_path, html_path, formula_path, PROD / "sources.json",
        PROD / "regulatory-snapshot.json", PROD / "images/figure-manifest.json",
        cover_path, PROD / "images/couverture/couverture-mini.jpg",
    ]
    qa_paths = [
        QA / "content-audit.json", QA / "html-build.json", QA / "html-browser.json",
        QA / "pdf-build.json", QA / "pdf-document.json",
        QA / "pdf-layout-blocks.json", QA / "pdf-layout-lines.json",
        QA / "pdf-reproducibility.json",
    ]
    release_summary = {
        "status": "pass",
        "scope": "Editorial and technical QA for candidate integration; not laboratory or market release.",
        "edition_date": EDITION_DATE_ISO,
        "base_commit": BASE_COMMIT,
        "branch": BRANCH,
        "deliverables": {path.name: digest(path) for path in (pdf_path, html_path, formula_path)},
        "metrics": {
            "chapters": content["chapters"], "blocks": content["blocks"],
            "pdf_pages": pdf_build["pages"], "pdf_tables": pdf_build["tables"],
            "manuscript_tables": content["tables"], "figures": figures["count"],
            "formulas": len(formula_payload["formulas"]), "sources": source_payload["count"],
            "citation_tokens": content["citation_tokens"],
            "printed_citation_links": content["printed_citation_links"],
            "pdf_citation_tokens_intact": pdf_document["navigation"]["citation_tokens_intact"],
            "html_responsive_layout_checks": len(html_browser["layouts"]),
        },
        "gates": {
            "baseline_unchanged": True,
            "catalog_untouched": True,
            "formula_verification": formula_gate,
            "font_and_asset_check": font_gate,
            "content_audit": content["status"],
            "html_browser_offline": html_browser["status"],
            "pdf_document_independent_qa": pdf_document["status"],
            "pdf_two_independent_builds_byte_identical": True,
        },
        "laboratory_release": {"tested": False, "human_use_allowed": False, "sale_allowed": False},
        "commercial_release_prerequisites": [
            "Complete formula-specific stability, microbiological/challenge, packaging and safety validation.",
            "Repeat live market-specific regulatory checks on the actual commercial release date.",
            "Update the platform catalog deliberately if this candidate is later promoted to the public edition.",
        ],
        "production_tree_sha256": tree_digest(candidate_files),
        "pipeline_tree_sha256": pipeline_sha256,
    }
    audit = {
        "schema_version": 2,
        "created_utc": EDITION_DATE_ISO,
        "base_commit": BASE_COMMIT,
        "branch": BRANCH,
        "status": "pass",
        "baseline": {
            "root": BOOK.relative_to(ROOT).as_posix(),
            "unchanged": True,
            "files": baseline_files,
            "books_json_path": BOOKS_JSON.relative_to(ROOT).as_posix(),
            "books_json_sha256": expected_books_sha,
            "catalog_record_untouched": True,
            "catalog_record": expected_catalog,
        },
        "candidate": {
            "root": PROD.relative_to(ROOT).as_posix(),
            "title": TITLE,
            "subtitle": SUBTITLE,
            "author": AUTHOR,
            "edition_date": EDITION_DATE_ISO,
            "pages": pdf_build["pages"],
            "chapters": content["chapters"],
            "main_chapters": 13,
            "appendices": 12,
            "formulas": len(formula_payload["formulas"]),
            "sources": source_payload["count"],
            "figures": figures["count"],
            "photo_cards": content["photo_cards"],
            "deliverables": [public_entry(path) for path in deliverable_paths],
            "qa_evidence": [public_entry(path) for path in qa_paths],
            "production_tree_sha256": release_summary["production_tree_sha256"],
            "excluded_self_referential_files": [
                AUDIT.relative_to(PROD).as_posix(), RELEASE.relative_to(PROD).as_posix()
            ],
            "files": candidate_files,
        },
        "pipeline": {
            "root": SCRIPT_DIR.relative_to(ROOT).as_posix(),
            "tree_sha256": release_summary["pipeline_tree_sha256"],
            "files": pipeline_files,
        },
        "release": release_summary,
    }
    return audit, release_summary


def serialize(payload: dict) -> bytes:
    return (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Fail if either release manifest is stale")
    args = parser.parse_args()
    audit, summary = build_reports()
    audit_bytes = serialize(audit)
    release_bytes = serialize({**summary, "source_audit_sha256": digest_bytes(audit_bytes)})
    if args.check:
        assert AUDIT.read_bytes() == audit_bytes, "source-audit.json is stale"
        assert RELEASE.read_bytes() == release_bytes, "qa/release.json is stale"
        print("PASS: release manifests current; baseline untouched; all release evidence consistent")
        return
    AUDIT.write_bytes(audit_bytes)
    RELEASE.write_bytes(release_bytes)
    print(json.dumps({
        "status": summary["status"],
        "pdf_sha256": summary["deliverables"]["piling-asidi-fa.pdf"],
        "html_sha256": summary["deliverables"]["piling-asidi-fa.html"],
        "formula_sha256": summary["deliverables"]["formules.json"],
        "source_audit_sha256": digest_bytes(audit_bytes),
        "production_files": len(audit["candidate"]["files"]),
        "pipeline_files": len(audit["pipeline"]["files"]),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
