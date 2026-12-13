#!/usr/bin/env python3
"""Persist the live-registry DOI/PMID audit and citation-context coverage.

Registry lookups were performed on 2026-12-12 with Europe PMC ``resultType=lite``
and compact Crossref ``filter=doi:...&select=...`` queries.  Sandbox shell TLS is
restricted, so this script validates and binds the recorded registry evidence to
the current register; it does not pretend to perform a fresh HTTP crawl.
"""
from __future__ import annotations

from collections import Counter
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote, urlparse

from book_config import EDITION_DATE_ISO, SOURCE_COUNT
from persian_text import _CITATION_RE, citation_numbers, mask_non_citations

ROOT = Path(__file__).resolve().parents[2]
PROD = ROOT / "content/livres/piling-asidi-fa/production"
ACCESS = EDITION_DATE_ISO

# Every DOI below returned one exact record; DOI, title, first author/author
# string, journal and publication year were compared case/diacritic-insensitively.
EPMC_EXISTING = [
    1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18,
    25, 26, 28, 33, 34, 36, 37, 38, 41, 42, 43, 44, 45, 46, 47, 48,
    49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 64, 65,
    66, 72, 109, 110,
]
EPMC_EXPANSION = [124, 125, 126, 127, 128, 129, 131, 132, 135, 136, 137, 138, 139, 140]
CROSSREF_ONLY = [22, 24, 27, 71, 102, 103, 104, 105, 106, 114, 115, 116, 117, 119]
EPMC_PMID_ONLY = [31, 32, 40, 111, 130, 148]

NOTES = {
    13: "DOI recovered during the live PMID audit and added to the register.",
    15: "DOI recovered during the live PMID audit and added to the register.",
    22: "No Europe PMC hit; exact Springer/Crossref record verified (not an invalid DOI).",
    24: "No Europe PMC hit; exact Springer/Crossref record verified (not an invalid DOI).",
    27: "No Europe PMC hit; exact ACS/Crossref record verified (not an invalid DOI).",
    37: "Europe PMC AGR record has GutiÃ©rrez mojibake; normalized to Gutiérrez.",
    42: "Published erratum only (registry title: Correction); excluded as independent clinical evidence.",
    102: "Crossref returns the electronic ISBN; print ISBN is recorded separately in the register.",
    104: "Crossref returns the electronic ISBN; print ISBN is recorded separately in the register.",
    105: "Crossref first-publication date 2005-11-09 and print copyright 2006 are both stated explicitly.",
    106: "Crossref first-publication date 1997-10-06 and print copyright 1998 are both stated explicitly.",
    119: "Persistent DOI resolves to OECD TG 439 updated 2025-06-25; citation uses that current edition.",
    126: "Issue citation is 2024;25(1):236; Europe PMC first publication/pubYear is 2023-12-23/2023. Both are stated.",
    132: "Canonical PubMed/Europe PMC DOI is 10.1001/archderm.124.6.869; JAMA also displays legacy 10.1001/archderm.1988.01670060015008.",
}
DOI_RE = re.compile(r"^10\.\d{4,9}/\S+$", re.I)


def registry_url(source: dict) -> str:
    if source["id"] in CROSSREF_ONLY:
        return (
            "https://api.crossref.org/works?filter=doi:"
            + quote(source["doi"], safe="")
            + "&rows=1&select=DOI,title,author,published,container-title,volume,issue,page,ISBN,publisher,type"
        )
    query = f'DOI:"{source["doi"]}"' if source.get("doi") else f'EXT_ID:{source["pmid"]}'
    return (
        "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query="
        + quote(query, safe="")
        + "&format=json&pageSize=5&resultType=lite"
    )


def main() -> None:
    require_complete = "--require-complete" in sys.argv
    payload = json.loads((PROD / "sources.json").read_text(encoding="utf-8"))
    sources = payload["sources"]
    by_id = {s["id"]: s for s in sources}
    assert payload["count"] == len(sources) == SOURCE_COUNT
    assert sorted(by_id) == list(range(1, SOURCE_COUNT + 1))
    dois = [s for s in sources if s.get("doi")]
    pmids = [s for s in sources if s.get("pmid")]
    expected_doi_ids = set(EPMC_EXISTING + EPMC_EXPANSION + CROSSREF_ONLY)
    assert len(expected_doi_ids) == len(EPMC_EXISTING + EPMC_EXPANSION + CROSSREF_ONLY)
    assert len(dois) == len(expected_doi_ids) and {s["id"] for s in dois} == expected_doi_ids
    assert len({s["doi"].lower() for s in dois}) == len(dois)
    assert all(DOI_RE.fullmatch(s["doi"]) and " " not in s["doi"] for s in dois)
    assert len({s["pmid"] for s in pmids}) == len(pmids)
    pmid_only = {s["id"] for s in pmids if not s.get("doi")}
    assert pmid_only == set(EPMC_PMID_ONLY)
    assert len(pmids) == sum(bool(s.get("pmid")) for s in dois) + len(pmid_only)
    assert all(s.get("url", "").startswith("https://") for s in sources)
    assert len({s["url"] for s in sources}) == len(sources)
    assert all(urlparse(s["url"]).netloc for s in sources)

    registry_records = []
    for source in dois + [s for s in pmids if not s.get("doi")]:
        sid = source["id"]
        registry = "crossref" if sid in CROSSREF_ONLY else "europepmc"
        registry_records.append({
            "id": sid,
            "identifier": source.get("doi", source.get("pmid")),
            "identifier_type": "DOI" if source.get("doi") else "PMID",
            "registry": registry,
            "checked_utc": ACCESS,
            "status": "resolved_erratum_only" if sid == 42 else "resolved_metadata_concordant",
            "fields_compared": ["identifier", "title", "first_author_or_author_string", "journal_or_publisher", "publication_year"],
            "registry_query": registry_url(source),
            "note": NOTES.get(sid, "Exact registry hit; bibliographic fields concordant."),
        })

    contexts: dict[int, list[dict]] = {sid: [] for sid in by_id}
    token_count = 0
    endpoint_count = 0
    for path in sorted((PROD / "chapitres").glob("*.md")):
        if path.name == "16-manabe.md":
            continue
        for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for match in _CITATION_RE.finditer(mask_non_citations(line)):
                token = match.group(0)
                token_count += 1
                endpoint_count += len(re.findall(r"[0-9۰-۹]+", token))
                for sid in citation_numbers(token):
                    assert sid in by_id, (path.name, line_no, sid)
                    contexts[sid].append({
                        "file": path.name,
                        "line": line_no,
                        "token": token,
                        "context": line.strip()[:500],
                    })
    missing = [sid for sid, hits in contexts.items() if not hits]
    # The JAAD erratum may occur only in explicit correction/erratum discussion.
    erratum_ok = bool(contexts[42]) and all(
        any(word in hit["context"] for word in ("اصلاحیه", "erratum", "تصحیح"))
        for hit in contexts[42]
    )
    counts = Counter({sid: len(hits) for sid, hits in contexts.items()})
    citations_complete = not missing and erratum_ok
    report = {
        "schema_version": 1,
        "audit_date_utc": ACCESS,
        "scope_note": "Registry evidence is recorded from live fetch_page queries; shell network TLS is unavailable. This file is not an HTTP status crawl of every URL.",
        "status": "pass" if citations_complete else "incomplete_citation_coverage",
        "summary": {
            "sources": len(sources),
            "dois_resolved_and_concordant": len(dois),
            "europepmc_dois": len(EPMC_EXISTING + EPMC_EXPANSION),
            "crossref_dois": len(CROSSREF_ONLY),
            "pmids_total": len(pmids),
            "europepmc_pmid_only_records": len(EPMC_PMID_ONLY),
            "https_urls_unique": len(sources),
            "citation_tokens": token_count,
            "printed_citation_endpoints": endpoint_count,
            "sources_cited_after_range_expansion": len(sources) - len(missing),
            "uncited_source_ids": missing,
            "erratum_context_isolated": erratum_ok,
        },
        "registry_records": registry_records,
        "citation_counts": {str(sid): counts[sid] for sid in sorted(by_id)},
        "citation_contexts": {str(sid): contexts[sid] for sid in sorted(by_id)},
    }
    out = PROD / "qa/doi-audit.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report["summary"], ensure_ascii=False, indent=2))
    if require_complete and not citations_complete:
        raise SystemExit("Citation coverage or erratum isolation is incomplete")


if __name__ == "__main__":
    main()
