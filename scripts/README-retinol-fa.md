# retinol-fa PDF pipeline

This title has an isolated renderer and finalizer. The generic all-books renderer is deliberately skipped for `retinol-fa` because it cannot preserve this book's RTL outline and TOC destinations.

## Build

```bash
npm ci
python3 -m venv .venv
.venv/bin/pip install -r scripts/requirements-retinol.txt
npm run retinol:pdf
```

The default candidate is `build/retinol-fa/retinol-fa.pdf` (ignored). Chromium must be available through Puppeteer or `CHROME_EXECUTABLE_PATH`. The wrapper renders twice: first to measure chapter destinations, then to insert Persian TOC page numbers. It also finalizes explicit internal links, RTL bookmarks and physical page footers.

## Publish and verify

```bash
npm run test:retinol -- --candidate
npm run retinol:pdf -- --publish
npm run test:retinol
```

The candidate test checks formulas, citations, HTML destinations and the PDF without overwriting the official release or requiring publication metadata. `--publish` reruns that QA on the freshly rendered candidate before copying it to `content/livres/retinol-fa/retinol-fa.pdf`; if QA fails, the official PDF is not overwritten. Publication updates only the retinol book metadata/catalog entry. The download resolver always prefers this tracked canonical PDF over any stale `content/books/retinol-fa` copy. The CI workflow runs the official-PDF QA and catalog schema audit.
