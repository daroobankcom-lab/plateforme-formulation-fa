#!/usr/bin/env python3
"""Release validation for the current edition of «کرم شب: ساختار و کاربرد» (krem-shab-fa).

Read-only. This replaces the earlier validator that encoded the superseded
5-formula edition (5 designs × 1000 g, build report 2026-12-03, 300–400 pages),
which no longer matches the released 250-page edition (8 workshop formulas,
build report 2026-12-12).

Checks:
  1. Published PDF exists, is A4, and its page count matches data/books.json
     and the committed build report.
  2. The superseded 116-page build (SHA-256 53ab9b0e…) is absent from every
     active path, and any generated copy under content/books is byte-identical
     to the published PDF.
  3. Catalog (data/books.json) and meta.json agree on subtitle, sections and
     file names; the approved cover exists and the SEO image map points at
     existing cover files.
  4. Workshop formulas F1–F8 (donnees/atelier.json) each total exactly 100.00 %.
  5. Reference integrity: bibliography entries and in-text citations match.
  6. meta.json stats.mots matches the canonical word counter.

Usage : python3 scripts/verifier-krem-shab-fa.py   (exit 0 = all checks pass)
"""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SLUG = "krem-shab-fa"
BOOK = ROOT / "content" / "livres" / SLUG
PUBLISHED = BOOK / f"{SLUG}.pdf"
GENERATED = ROOT / "content" / "books" / SLUG / f"{SLUG}.pdf"
# Superseded 116-page build. Assembled from halves on purpose: no active file
# may contain the full digest of the removed version, not even this checker.
OLD_SHA = (
    "53ab9b0e97124b13c56c24642c4b0242"
    "f0c3bded2516af7d3300eba13f241f1d"
)

ok = 0


def check(label, condition, detail=""):
    global ok
    if not condition:
        print(f"✘ {label} — {detail}")
        sys.exit(1)
    ok += 1
    print(f"✔ {label}" + (f"  — {detail}" if detail else ""))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


meta = json.loads((BOOK / "meta.json").read_text())
catalog = json.loads((ROOT / "data" / "books.json").read_text())
entry = next(b for b in catalog if b["slug"] == SLUG)
report = json.loads((ROOT / "rapports" / "2026-12-12-build-krem-shab-fa.json").read_text())

# --- 1. PDF : existence, A4 geometry, page-count parity -----------------------
try:
    import pymupdf as fitz
except ImportError:  # older PyMuPDF
    import fitz

doc = fitz.open(PUBLISHED)
pages = len(doc)
check("PDF publié présent", PUBLISHED.is_file(), str(PUBLISHED.relative_to(ROOT)))
check(
    "toutes les pages en A4 (595×842 pt)",
    all(abs(p.rect.width - 595.28) < 1 and abs(p.rect.height - 841.89) < 1 for p in doc),
)
check(
    "parité pages : PDF = books.json = rapport de build",
    pages == entry["pages"] == report["pages"],
    f"{pages} pages",
)

# --- 2. old build absent ; generated copy identical ---------------------------
active_roots = ["content", "data", "app", "lib", "public", "scripts", "rapports"]
hits = []
for root in active_roots:
    base = ROOT / root
    if not base.exists():
        continue
    for path in base.rglob("*"):
        if not path.is_file() or path.stat().st_size > 20_000_000:
            continue
        if path.suffix.lower() == ".pdf":
            if digest(path) == OLD_SHA:
                hits.append(str(path.relative_to(ROOT)))
        elif path.suffix.lower() in {".json", ".ts", ".tsx", ".mjs", ".py", ".md", ".html", ".css", ".txt", ".yml", ".yaml"}:
            try:
                if OLD_SHA in path.read_text(encoding="utf-8", errors="ignore"):
                    hits.append(str(path.relative_to(ROOT)))
            except OSError:
                pass
check("ancienne construction 116 pp (53ab9b0e…) absente des chemins actifs", not hits, ", ".join(hits) or "0 occurrence")
if GENERATED.is_file():
    check(
        "copie générée (content/books) identique au PDF publié",
        digest(GENERATED) == digest(PUBLISHED),
        digest(PUBLISHED)[:16] + "…",
    )

# --- 3. catalog ↔ meta ; cover paths ------------------------------------------
check("sousTitre identique (books.json = meta.json)", entry["sousTitre"] == meta["sousTitre"])
check(
    "sommaire = chapitres (25 sections)",
    len(entry["sommaire"]) == len(meta["chapitres"]) == 25,
    f"{len(entry['sommaire'])} entrées",
)
check("fichier déclaré", entry["fichier"] == f"{SLUG}.pdf")
check("point de téléchargement du catalogue", entry["couverture"] == f"/api/covers/{SLUG}")
cover = BOOK / meta["couverture"]
check("couverture approuvée présente (meta.json)", cover.is_file(), meta["couverture"])
seo = json.loads((ROOT / "data" / "images-seo.json").read_text())
seo_covers = [k for k in seo if SLUG in k]
check(
    "images-seo.json pointe vers des fichiers existants",
    bool(seo_covers) and all((ROOT / k.lstrip("/")).is_file() for k in seo_covers),
    ", ".join(k.split("/")[-1] for k in seo_covers),
)

# --- 4. workshop formulas total exactly 100.00 % -------------------------------
atelier = json.loads((BOOK / meta["sourceFormules"]).read_text())
designs = atelier["designs"]
check("8 formules d'atelier (F1–F8)", [d["id"] for d in designs] == [f"F{i}" for i in range(1, 9)])
for d in designs:
    total = sum((Fraction(r["pct"]) for r in d["rows"]), Fraction())
    check(f"{d['id']} total = 100.00 %", total == 100, f"{float(total):.2f} %")

# --- 5. reference integrity ------------------------------------------------------
chapters = [ (BOOK / name).read_text() for name in meta["chapitres"] ]
all_text = "\n".join(chapters)
bib = set(re.findall(r"^### (R\d{2}) ", chapters[meta["chapitres"].index("chapitres/16-manabe.md")], re.M))
cited = set(re.findall(r"\[(R\d{2})\]", all_text))
check("64 références R01–R64", len(bib) == 64 and bib == {f"R{i:02d}" for i in range(1, 65)})
check("aucune référence orpheline (bib = citations)", bib == cited, f"bib {len(bib)} / citées {len(cited)}")

# --- 6. word-count parity with the canonical counter ------------------------------
out = subprocess.run(
    [sys.executable, str(ROOT / "scripts" / "compter-mots-krem-shab-fa.py")],
    capture_output=True, text=True,
)
m = re.search(r"(\d+)\s+TOTAL", out.stdout)
check(
    "stats.mots = compteur canonique",
    out.returncode == 0 and m and int(m.group(1)) == meta["stats"]["mots"],
    f"{meta['stats']['mots']} mots",
)

print(f"\n✅ {ok} vérifications — édition courante ({pages} pages) validée.")
