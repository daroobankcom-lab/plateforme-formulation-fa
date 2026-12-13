#!/usr/bin/env python3
"""Verify and write deterministic release manifests for the published edition.

Schema 3 audits both the canonical production tree and its deliberate promotion
to the platform. The pre-expansion 116-page baseline is retained as historical
evidence, not mistaken for the live catalog or download target.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from book_config import (
    AUTHOR, EDITION, EDITION_DATE_ISO, FORMULA_COUNT, MAIN_CHAPTER_COUNT,
    MAX_PDF_PAGES, MIN_PDF_PAGES, SOURCE_COUNT, SUBTITLE, TITLE,
)

ROOT = SCRIPT_DIR.parents[1]
BOOK = ROOT / "content/livres/piling-asidi-fa"
PROD = BOOK / "production"
QA = PROD / "qa"
AUDIT = PROD / "source-audit.json"
RELEASE = QA / "release.json"
LEGACY = QA / "legacy-baseline.json"
INTEGRATION = QA / "publication-integration.json"
DOI_AUDIT = QA / "doi-audit.json"
BOOKS_JSON = ROOT / "data/books.json"
BASE_COMMIT = "d3fced2e8f6096f455af750de3ba1f65ee9b1a9e"
BRANCH = "arena/1a84076b-plateforme-formulation-fa"
FORMULA_SHA256 = "25dea4a42c76a62f558328a603b45f15d52fc6cdb03dcd13fa3c563884d7ec0f"
COVER_SHA256 = "bafbaa3d4cec2f7d67dedc33513cc38c6074be9d700baaf942d1a6709831d55f"
EXCLUDED_CANDIDATE = {AUDIT.resolve(), RELEASE.resolve()}
PLATFORM_FILES = [
    BOOKS_JSON,
    ROOT / "lib/files.ts",
    ROOT / "lib/purchase.ts",
    ROOT / "app/api/books/download/[slug]/route.ts",
    ROOT / "app/api/covers/[slug]/route.ts",
    ROOT / "Dockerfile",
    ROOT / "docker/entrypoint.sh",
    ROOT / "scripts/synchroniser-piling-asidi-fa.mjs",
    ROOT / "package.json",
    ROOT / ".github/workflows/ci.yml",
]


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


def check_platform_surface(catalog: dict, pages: int) -> None:
    resolver = (ROOT / "lib/files.ts").read_text(encoding="utf-8")
    purchase = (ROOT / "lib/purchase.ts").read_text(encoding="utf-8")
    download = (ROOT / "app/api/books/download/[slug]/route.ts").read_text(encoding="utf-8")
    covers = (ROOT / "app/api/covers/[slug]/route.ts").read_text(encoding="utf-8")
    dockerfile = (ROOT / "Dockerfile").read_text(encoding="utf-8")
    entrypoint = (ROOT / "docker/entrypoint.sh").read_text(encoding="utf-8")
    package = load_json(ROOT / "package.json")
    workflow = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    assert 'if (slug === "aha-bha-acid-peels") return "piling-asidi-fa";' in resolver
    # Generalized fail-closed resolver: every versioned editorial directory is
    # authoritative, including piling-asidi-fa; stale persistent uploads cannot shadow it.
    assert 'if (fs.existsSync(dossierEditorial) && fs.statSync(dossierEditorial).isDirectory())' in resolver
    assert 'return fs.existsSync(officiel) && fs.statSync(officiel).isFile() ? officiel : null;' in resolver
    assert resolver.index('if (fs.existsSync(dossierEditorial)') < resolver.index('const uploadsRoot = path.resolve(racineFichiers())')
    assert "const slugAchat = livre.slug;" in download
    assert re.search(r"if \(type === \"book\"\)[\s\S]{0,300}?slug = livre\.slug;", purchase)
    assert "slugContenuLivre(requestedSlug)" in covers
    assert "scripts/synchroniser-piling-asidi-fa.mjs" in dockerfile
    assert "node /app/scripts/synchroniser-piling-asidi-fa.mjs" in entrypoint
    assert package["scripts"]["test:piling"] == "python3 scripts/piling-asidi-fa/release_audit.py --check"
    assert "npm run test:piling" in workflow
    assert catalog["pages"] == pages and catalog["slug"] == "piling-asidi-fa"
    assert catalog["urlSlug"] == "aha-bha-acid-peels" and catalog["publie"] is True
    assert catalog["fichier"] == "piling-asidi-fa.pdf"


def build_reports() -> tuple[dict, dict]:
    legacy = load_json(LEGACY)
    assert legacy["base_commit"] == BASE_COMMIT and legacy["catalog_record"]["pages"] == 116
    assert len(legacy["files"]) == 45

    content = load_json(QA / "content-audit.json")
    html_build = load_json(QA / "html-build.json")
    html_browser = load_json(QA / "html-browser.json")
    pdf_build = load_json(QA / "pdf-build.json")
    pdf_document = load_json(QA / "pdf-document.json")
    doi_audit = load_json(DOI_AUDIT)
    integration = load_json(INTEGRATION)
    formula_payload = load_json(PROD / "formules.json")
    source_payload = load_json(PROD / "sources.json")
    regulatory = load_json(PROD / "regulatory-snapshot.json")
    figures = load_json(PROD / "images/figure-manifest.json")
    public_meta = load_json(BOOK / "meta.json")

    html_path = PROD / "piling-asidi-fa.html"
    pdf_path = PROD / "piling-asidi-fa.pdf"
    formula_path = PROD / "formules.json"
    cover_path = PROD / "images/couverture/couverture.jpg"
    assert content["status"] == html_browser["status"] == pdf_document["status"] == doi_audit["status"] == "pass"
    assert integration["status"] == "pass"
    assert MIN_PDF_PAGES <= pdf_build["pages"] == pdf_document["pages"] <= MAX_PDF_PAGES
    assert digest(html_path) == html_build["sha256"] == html_browser["html_sha256"]
    assert html_path.stat().st_size == html_build["bytes"] == html_browser["html_bytes"]
    assert digest(pdf_path) == pdf_build["sha256"] == pdf_document["pdf_sha256"]
    assert pdf_path.stat().st_size == pdf_build["bytes"] == pdf_document["pdf_bytes"]
    assert digest(BOOK / "piling-asidi-fa.pdf") == digest(pdf_path)
    assert digest(BOOK / "livre.html") == digest(html_path)
    assert digest(formula_path) == FORMULA_SHA256 == content["formula_master_sha256"]
    assert digest(cover_path) == COVER_SHA256 == content["cover_sha256"]
    assert len(formula_payload["formulas"]) == FORMULA_COUNT
    assert all(not formula["laboratory_release"][flag]
               for formula in formula_payload["formulas"]
               for flag in ("tested", "human_use_allowed", "sale_allowed"))
    assert source_payload["count"] == len(source_payload["sources"]) == SOURCE_COUNT
    assert figures["count"] == len(figures["figures"]) == content["figures"] == 22
    assert regulatory["checked_utc"] == EDITION_DATE_ISO
    assert html_build["standalone"] and html_browser["externalRequests"] == []
    assert html_build["main_chapters"] == MAIN_CHAPTER_COUNT
    assert pdf_document["navigation"]["split_citation_tokens"] == 0
    assert pdf_document["navigation"]["bibliography_atomic_records"] == SOURCE_COUNT
    assert pdf_document["layout"]["orphan_headings"] == []
    assert pdf_document["text_extraction"]["raw_missing_tokens"] == 0
    assert pdf_document["text_extraction"]["geometric_missing_tokens"] == 0
    assert pdf_document["text_extraction"]["outside_page_words"] == 0
    assert doi_audit["summary"]["sources"] == SOURCE_COUNT
    assert doi_audit["summary"]["citation_tokens"] == content["citation_tokens"]
    assert doi_audit["summary"]["printed_citation_endpoints"] == content["printed_citation_links"]
    assert doi_audit["summary"]["uncited_source_ids"] == []

    books = load_json(BOOKS_JSON)
    catalogs = [item for item in books if item.get("slug") == "piling-asidi-fa"]
    assert len(catalogs) == 1
    catalog = catalogs[0]
    assert digest(BOOKS_JSON) == integration["books_json_sha256"]
    assert catalog == integration["catalog_record"]
    check_platform_surface(catalog, pdf_build["pages"])
    chapter_paths = sorted((PROD / "chapitres").glob("*.md"))
    chapter_titles = [re.search(r"^#\s+(.+)$", path.read_text(encoding="utf-8"), re.M).group(1).strip()
                      for path in chapter_paths]
    assert catalog["sommaire"] == chapter_titles
    assert public_meta["chapitres"] == [f"chapitres/{path.name}" for path in chapter_paths]
    assert public_meta["stats"]["pagesReellesPdf"] == pdf_build["pages"]
    assert public_meta["stats"]["formules"] == FORMULA_COUNT
    assert public_meta["stats"]["sources"] == SOURCE_COUNT
    for item in integration["files"] + integration["preserved_consolidation_archives"]:
        path = BOOK / item["path"]
        assert path.is_file() and path.stat().st_size == item["bytes"] and digest(path) == item["sha256"], path

    formula_gate = run_gate("verify_formulas.py")
    font_gate = run_gate("font_pipeline.py", "--check")
    public_gate = run_gate("sync_public.py", "--check")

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
    pinned = dict(line.split("==", 1) for line in
                  (SCRIPT_DIR / "requirements.txt").read_text(encoding="utf-8").splitlines() if line.strip())
    assert reproducibility["environment"]["packages"] == pinned

    deliverable_paths = [
        pdf_path, html_path, formula_path, PROD / "sources.json",
        PROD / "regulatory-snapshot.json", PROD / "images/figure-manifest.json",
        cover_path, PROD / "images/couverture/couverture-mini.jpg",
    ]
    qa_paths = [
        QA / "content-audit.json", DOI_AUDIT, QA / "html-build.json", QA / "html-browser.json",
        QA / "pdf-build.json", QA / "pdf-document.json",
        QA / "pdf-layout-blocks.json", QA / "pdf-layout-lines.json",
        QA / "pdf-reproducibility.json", LEGACY, INTEGRATION,
    ]
    appendices = sum(1 for line in (PROD / "chapitres/15-pivastha-abzar.md").read_text(encoding="utf-8").splitlines()
                     if line.startswith("## پیوست "))
    release_summary = {
        "status": "pass",
        "scope": "Editorial, scientific-computational and platform-integration QA; not laboratory or market release.",
        "edition": EDITION,
        "edition_date": EDITION_DATE_ISO,
        "base_commit": BASE_COMMIT,
        "branch": BRANCH,
        "deliverables": {path.name: digest(path) for path in (pdf_path, html_path, formula_path)},
        "public_pdf_sha256": digest(BOOK / "piling-asidi-fa.pdf"),
        "metrics": {
            "chapters": content["chapters"], "blocks": content["blocks"],
            "corpus_whitespace_tokens": content["corpus_whitespace_tokens"],
            "pdf_pages": pdf_build["pages"], "pdf_tables": pdf_build["tables"],
            "manuscript_tables": content["tables"], "figures": figures["count"],
            "formulas": len(formula_payload["formulas"]), "sources": source_payload["count"],
            "dois_resolved_and_concordant": doi_audit["summary"]["dois_resolved_and_concordant"],
            "citation_tokens": content["citation_tokens"],
            "printed_citation_links": content["printed_citation_links"],
            "pdf_citation_tokens_intact": pdf_document["navigation"]["citation_tokens_intact"],
            "pdf_orphan_headings": len(pdf_document["layout"]["orphan_headings"]),
            "html_responsive_layout_checks": len(html_browser["layouts"]),
            "canonical_public_files": len(integration["files"]),
        },
        "gates": {
            "historical_baseline_recorded": True,
            "expanded_edition_promoted": True,
            "public_tree_and_catalog_synchronized": public_gate,
            "canonical_download_and_alias_guards": True,
            "persistent_docker_volume_sync": True,
            "formula_verification": formula_gate,
            "font_and_asset_check": font_gate,
            "content_audit": content["status"],
            "source_registry_and_citation_audit": doi_audit["status"],
            "html_browser_offline": html_browser["status"],
            "pdf_document_independent_qa": pdf_document["status"],
            "pdf_two_independent_builds_byte_identical": True,
        },
        "laboratory_release": {"tested": False, "human_use_allowed": False, "sale_allowed": False},
        "commercial_release_prerequisites": [
            "Complete formula-specific stability, microbiological/challenge, packaging and safety validation.",
            "Repeat live market-specific regulatory checks on the actual commercial release date.",
            "The eight workshop formulas remain barred from human use, home-manufacture instruction and sale until every gate closes.",
        ],
        "production_tree_sha256": tree_digest(candidate_files),
        "pipeline_tree_sha256": pipeline_sha256,
    }
    audit = {
        "schema_version": 3,
        "created_utc": EDITION_DATE_ISO,
        "base_commit": BASE_COMMIT,
        "branch": BRANCH,
        "status": "pass",
        "superseded_baseline": legacy,
        "publication": {
            "root": BOOK.relative_to(ROOT).as_posix(),
            "canonical_pdf": (BOOK / "piling-asidi-fa.pdf").relative_to(ROOT).as_posix(),
            "public_alias": catalog["urlSlug"],
            "catalog_record": catalog,
            "books_json_sha256": digest(BOOKS_JSON),
            "canonical_public_tree_sha256": integration["canonical_public_tree_sha256"],
            "files": integration["files"],
            "preserved_consolidation_archives": integration["preserved_consolidation_archives"],
            "platform_files": [public_entry(path) for path in PLATFORM_FILES],
        },
        "candidate": {
            "root": PROD.relative_to(ROOT).as_posix(),
            "title": TITLE, "subtitle": SUBTITLE, "author": AUTHOR,
            "edition": EDITION, "edition_date": EDITION_DATE_ISO,
            "pages": pdf_build["pages"], "chapters": content["chapters"],
            "main_chapters": MAIN_CHAPTER_COUNT, "appendices": appendices,
            "formulas": len(formula_payload["formulas"]), "sources": source_payload["count"],
            "figures": figures["count"], "photo_cards": content["photo_cards"],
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
            "tree_sha256": pipeline_sha256,
            "reproducibility_environment": reproducibility["environment"],
            "files": pipeline_files,
        },
        "release": release_summary,
    }
    return audit, release_summary


def serialize(payload: dict) -> bytes:
    return (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if either release manifest is stale")
    args = parser.parse_args()
    audit, summary = build_reports()
    audit_bytes = serialize(audit)
    release_bytes = serialize({**summary, "source_audit_sha256": digest_bytes(audit_bytes)})
    if args.check:
        assert AUDIT.read_bytes() == audit_bytes, "source-audit.json is stale"
        assert RELEASE.read_bytes() == release_bytes, "qa/release.json is stale"
        print("PASS: release manifests current; production, public edition, catalog, downloads and QA evidence consistent")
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
        "public_files": len(audit["publication"]["files"]),
        "pipeline_files": len(audit["pipeline"]["files"]),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
