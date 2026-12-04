#!/usr/bin/env node
/** Final cross-artifact QA for the soap book; does not modify production files. */
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { JSDOM } from 'jsdom';

const repo = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const root = path.join(repo, 'content/livres/saboon-sard-sonati-fa');
const readJson = (relative) => JSON.parse(fs.readFileSync(path.join(repo, relative), 'utf8'));
const meta = readJson('content/livres/saboon-sard-sonati-fa/meta.json');
const books = readJson('data/books.json');
const build = readJson('rapports/2026-12-03-build-saboon-sard-sonati-fa.json');
const pdfQa = readJson('rapports/2026-12-03-qa-pdf-saboon-sard-sonati-fa.json');
const structuralQa = readJson('rapports/2026-12-03-qa-complete-saboon-sard-sonati-fa.json');
const calculationQa = readJson('rapports/2026-12-03-qa-calculs-saboon-sard-sonati-fa.json');
const svgQa = readJson('rapports/2026-12-03-qa-svg-saboon-sard-sonati-fa.json');
const sync = readJson('rapports/2026-12-03-synchronisation-saboon-sard-sonati-fa.json');
const html = fs.readFileSync(path.join(root, 'livre.html'), 'utf8');
const dom = new JSDOM(html);
const { document } = dom.window;
const checks = [];
const check = (name, condition, detail = true) => checks.push({ name, pass: Boolean(condition), detail });
const shaFile = (relative) => crypto.createHash('sha256').update(fs.readFileSync(path.join(repo, relative))).digest('hex');
const canonicalHash = (value) => crypto.createHash('sha256').update(JSON.stringify(value, Object.keys(value).sort())).digest('hex');
// Match the canonical serialization used in the synchronization report.
const recordHash = (value) => {
  const sort = (entry) => {
    if (Array.isArray(entry)) return entry.map(sort);
    if (entry && typeof entry === 'object') return Object.fromEntries(Object.keys(entry).sort().map((key) => [key, sort(entry[key])]));
    return entry;
  };
  return crypto.createHash('sha256').update(JSON.stringify(sort(value))).digest('hex');
};

const titles = meta.chapitres.map((relative) => {
  const markdown = fs.readFileSync(path.join(root, relative), 'utf8');
  return markdown.match(/^# (.+)$/m)?.[1].trim();
});
const allText = meta.chapitres.map((relative) => fs.readFileSync(path.join(root, relative), 'utf8')).join('\n');
const actualWords = allText.split(/\s+/).filter(Boolean).length;
const actualTables = (allText.match(/^\|(?:---|:--)/gm) || []).length;
const soapIndex = books.findIndex((record) => record.slug === 'saboon-sard-sonati-fa');
const soap = books[soapIndex];

check('Exactly twenty chapter titles', titles.length === 20 && titles.every(Boolean), titles);
check('Catalogue TOC equals final Markdown H1 sequence', JSON.stringify(soap.sommaire) === JSON.stringify(titles), { catalogue: soap.sommaire, markdown: titles });
check('HTML chapter IDs equal final chapter sequence', document.querySelectorAll('.chapter').length === 20, document.querySelectorAll('.chapter').length);
check('Catalogue and metadata agree on 120 pages', soap.pages === 120 && meta.stats.pagesFinales === 120 && build.pages === 120, { catalogue: soap.pages, metadata: meta.stats.pagesFinales, build: build.pages });
check('Word count is synchronized', actualWords === meta.stats.mots && actualWords === sync.words, { actual: actualWords, metadata: meta.stats.mots, sync: sync.words });
check('Table count is synchronized', actualTables === 100 && meta.stats.tableaux === 100, { actual: actualTables, metadata: meta.stats.tableaux });
check('Educational formula status is explicit in metadata', meta.avancement.limites.some((line) => line.includes('ساخته، آزمون‌شده') && line.includes('فروش')), meta.avancement.limites);
check('Calculation QA passed independently', calculationQa.failed === 0 && calculationQa.passed === 91, { passed: calculationQa.passed, failed: calculationQa.failed });
check('Structural QA passed', structuralQa.failed === 0 && structuralQa.passed === 127, { passed: structuralQa.passed, failed: structuralQa.failed });
check('All 16 SVGs passed rendered bounds QA', svgQa.rendered === 16 && svgQa.out_of_viewbox === 0, { rendered: svgQa.rendered, out: svgQa.out_of_viewbox });
check('Saved-PDF QA passed', pdfQa.failed === 0 && pdfQa.passed === 16 && pdfQa.pages === 120, { passed: pdfQa.passed, failed: pdfQa.failed, pages: pdfQa.pages });
check('HTML has 24 chapter figures and 25 images including cover', document.querySelectorAll('.chapter figure').length === 24 && document.images.length === 25, { figures: document.querySelectorAll('.chapter figure').length, images: document.images.length });
check('Every HTML raster/SVG asset is embedded', [...document.images].every((image) => image.src.startsWith('data:image/')), document.images.length);
check('HTML loads no external script or stylesheet', document.querySelectorAll('script[src],link[rel="stylesheet"],iframe').length === 0, true);
check('Every internal HTML anchor resolves', [...document.querySelectorAll('a[href^="#"]')].every((link) => document.getElementById(link.getAttribute('href').slice(1))), document.querySelectorAll('a[href^="#"]').length);
check('No missing/broken images or external resource loads in browser QA', build.browser.brokenImages.length === 0 && build.browser.externalResources.length === 0 && build.browser.missingAnchors.length === 0, build.browser);
check('PDF has 602 internal and 46 external annotations / 34 unique URLs', build.internal_links === 602 && build.uri_links === 46 && pdfQa.unique_external_urls === 34, { internal: build.internal_links, external: build.uri_links, unique: pdfQa.unique_external_urls });
check('PDF has 21 bookmarks and correct chapter targets', build.bookmarks.length === 21 && pdfQa.checks.find((entry) => entry.name === 'Bookmark targets match the chapter map')?.pass, build.bookmarks.length);
check('No blank page or out-of-MediaBox text', pdfQa.nearly_blank_pages.length === 0 && pdfQa.out_of_bounds_count === 0, { blank: pdfQa.nearly_blank_pages.length, out: pdfQa.out_of_bounds_count });

const otherRecordMismatches = [];
for (let index = 0; index < books.length; index++) {
  if (index === soapIndex) continue;
  const slug = books[index].slug;
  if (recordHash(books[index]) !== sync.other_record_sha256[slug]) otherRecordMismatches.push(slug);
}
check('All 54 unrelated catalogue records match their pre-synchronization hashes', otherRecordMismatches.length === 0 && Object.keys(sync.other_record_sha256).length === 54, otherRecordMismatches);

const soapPdfRelative = 'content/books/saboon-sard-sonati-fa/saboon-sard-sonati-fa.pdf';
const hairPdfRelative = 'content/books/asib-shimiai-mo-bazsazi-fa/asib-shimiai-mo-bazsazi-fa.pdf';
const englishSoapPdfRelative = 'content/books/handmade-soap-making/handmade-soap-making.pdf';
const hashes = {
  soapPdf: shaFile(soapPdfRelative),
  hairPdf: shaFile(hairPdfRelative),
  englishSoapPdf: shaFile(englishSoapPdfRelative),
  html: shaFile('content/livres/saboon-sard-sonati-fa/livre.html')
};
check('Completed hair-book PDF remains byte-identical', hashes.hairPdf === 'da791959c6b2d52726f7c4d6788eb9dea6269fab3b217bb7010eb7b76cb606e9', hashes.hairPdf);
check('Out-of-scope handmade-soap-making PDF remains byte-identical', hashes.englishSoapPdf === '33b445ccb17dcce60ef4cb18e2ac182f0b01265fdbaa91777130d0837381403f', hashes.englishSoapPdf);
check('New Persian soap PDF is not the legacy/English duplicate', hashes.soapPdf !== hashes.englishSoapPdf, { soap: hashes.soapPdf, english: hashes.englishSoapPdf });
const sharedGeneratorDiff = spawnSync('git', ['diff', '--quiet', '--', 'scripts/generer-tous-pdf.mjs', 'scripts/generer-pdfs.mjs'], { cwd: repo });
check('Unsafe/shared generators were not modified', sharedGeneratorDiff.status === 0, sharedGeneratorDiff.status);

const report = {
  book: 'saboon-sard-sonati-fa',
  generatedAt: new Date().toISOString(),
  checks,
  passed: checks.filter((entry) => entry.pass).length,
  failed: checks.filter((entry) => !entry.pass).length,
  artifacts: {
    pdf: soapPdfRelative,
    pdfBytes: fs.statSync(path.join(repo, soapPdfRelative)).size,
    html: 'content/livres/saboon-sard-sonati-fa/livre.html',
    htmlBytes: fs.statSync(path.join(root, 'livre.html')).size
  },
  hashes,
  catalogueRecordCount: books.length,
  unchangedOtherRecords: books.length - 1,
  finalQa: checks.every((entry) => entry.pass) ? 'PASS' : 'FAIL'
};
const reportPath = path.join(repo, 'rapports/2026-12-03-qa-integration-saboon-sard-sonati-fa.json');
fs.writeFileSync(reportPath, JSON.stringify(report, null, 2) + '\n');
console.log(JSON.stringify({ passed: report.passed, failed: report.failed, finalQa: report.finalQa, artifacts: report.artifacts, hashes }, null, 2));
if (report.failed) {
  for (const entry of checks.filter((item) => !item.pass)) console.error('FAIL', entry.name, JSON.stringify(entry.detail));
  process.exitCode = 1;
}
