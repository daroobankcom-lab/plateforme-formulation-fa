#!/usr/bin/env node
/** Publication integration: static edition, isolated fallback, HTTP and product browser. */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFileSync, spawnSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { JSDOM } from 'jsdom';
import puppeteer from 'puppeteer-core';
import chromium, { inflate } from '@sparticuz/chromium';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const repo = path.resolve(root, '../../..');
const slug = 'saboon-sard-sonati-fa';
const alias = 'cold-process-and-traditional-soapmaking';
const filename = `${slug}.pdf`;
const base = process.env.SOAP_QA_BASE_URL || 'http://127.0.0.1:3000';
const secretFile = process.env.SOAP_QA_SECRET_FILE;
const secret = process.env.SOAP_QA_SECRET || (secretFile ? fs.readFileSync(secretFile, 'utf8').trim() : '');
const checks = [];
const read = (file) => fs.readFileSync(file);
const sha = (value) => crypto.createHash('sha256').update(value).digest('hex');
const meta = JSON.parse(read(path.join(root, 'meta.json')));
const books = JSON.parse(read(path.join(repo, 'data/books.json')));
const book = books.find((entry) => entry.slug === slug);
const pdf = read(path.join(root, filename));
const html = read(path.join(root, 'livre.html'));
const cover = read(path.join(root, meta.couverture));
const require = createRequire(import.meta.url);
const python = fs.existsSync(path.join(repo, '.venv/bin/python')) ? path.join(repo, '.venv/bin/python') : 'python3';

function check(name, condition, detail) {
  checks.push({ name, pass: Boolean(condition), ...(detail === undefined ? {} : { detail }) });
  if (!condition) console.error(`FAIL: ${name}`, detail ?? '');
}
function token(body, prefix = '') {
  if (!secret) throw new Error('Set SOAP_QA_SECRET or SOAP_QA_SECRET_FILE to test authorized downloads');
  const data = Buffer.from(JSON.stringify(body)).toString('base64url');
  const signature = crypto.createHmac('sha256', secret).update(prefix + data).digest('base64url');
  return `${data}.${signature}`;
}
function buyer(email) { return `auth_token=${token({ email, exp: Date.now() + 3600000, jti: crypto.randomUUID() })}`; }
function admin() { return `adm_session=${token({ u: 'qa-admin', e: Date.now() + 3600000, jti: crypto.randomUUID() }, 'adm:')}`; }
async function request(url, cookie) {
  return fetch(new URL(url, base), { redirect: 'manual', headers: { 'accept-encoding': 'identity', ...(cookie ? { cookie } : {}) } });
}
async function download(label, url, cookie) {
  const response = await request(url, cookie);
  const bytes = Buffer.from(await response.arrayBuffer());
  const headers = Object.fromEntries(['content-type', 'content-disposition', 'content-length', 'transfer-encoding', 'cache-control', 'x-content-type-options'].map((key) => [key, response.headers.get(key)]));
  check(`${label} status and exact official bytes`, response.status === 200 && sha(bytes) === meta.published.sha256 && bytes.length === pdf.length, { status: response.status, sha256: sha(bytes), bytes: bytes.length, headers });
  check(`${label} protected attachment headers`, headers['content-type'] === 'application/pdf' && headers['content-disposition'] === `attachment; filename="${filename}"` && (headers['content-length'] === String(pdf.length) || headers['transfer-encoding'] === 'chunked') && headers['cache-control'] === 'private, no-store' && headers['x-content-type-options'] === 'nosniff', headers);
  return bytes;
}

check('Exactly one target catalog record, published and 302 pages', books.filter((entry) => entry.slug === slug).length === 1 && book?.publie === true && book.pages === 302 && book.fichier === filename && book.urlSlug === alias && book.couverture === `/api/covers/${slug}`, { pages: book?.pages, file: book?.fichier, cover: book?.couverture });
check('Official metadata and catalog chapter manifest synchronized', meta.published.pages === 302 && meta.stats.pagesReelles === 302 && meta.stats.pagesReellesPdf === 302 && meta.stats.candidatePages === 302 && meta.published.mainChapters === 15 && meta.published.appendices === 3 && meta.published.formulaCount === 8 && meta.published.sourceCount === 41 && meta.protection.accesProtege === true && book.sommaire.length === 20 && book.sommaire.every((title, index) => title === fs.readFileSync(path.join(root, meta.chapitres[index]), 'utf8').match(/^#\s+(.+)$/m)?.[1].trim()), { pages: meta.published.pages, sections: book.sommaire.length, chapters: meta.published.mainChapters, appendices: meta.published.appendices, formulas: meta.published.formulaCount, sources: meta.published.sourceCount });
check('Official PDF/HTML hashes match metadata', sha(pdf) === meta.published.sha256 && sha(html) === meta.published.htmlSha256, { pdf: sha(pdf), html: sha(html) });
check('Historical candidate artifacts unchanged', sha(read(path.join(root, meta.candidate.pdf))) === meta.candidate.sha256 && sha(read(path.join(root, meta.candidate.html))) === meta.candidate.htmlSha256, { pdf: meta.candidate.sha256, html: meta.candidate.htmlSha256 });
check('No target upload shadow in checkout', !fs.existsSync(path.join(repo, 'content/books', slug, filename)), path.join('content/books', slug, filename));
const baselineBooks = JSON.parse(execFileSync('git', ['show', 'HEAD:data/books.json'], { cwd: repo, encoding: 'utf8', maxBuffer: 20 * 1024 * 1024 }));
const baselineHandmadePdf = execFileSync('git', ['show', 'HEAD:content/livres/handmade-soap-making/handmade-soap-making.pdf'], { cwd: repo, maxBuffer: 20 * 1024 * 1024 });
const baselineHandmadeHtml = execFileSync('git', ['show', 'HEAD:content/livres/handmade-soap-making/livre.html'], { cwd: repo, maxBuffer: 20 * 1024 * 1024 });
check('All unrelated catalog records and independent handmade-soap-making artifacts unchanged', books.filter((entry) => entry.slug !== slug).every((entry, index) => JSON.stringify(entry) === JSON.stringify(baselineBooks.filter((item) => item.slug !== slug)[index])) && sha(read(path.join(repo, 'content/livres/handmade-soap-making/handmade-soap-making.pdf'))) === sha(baselineHandmadePdf) && sha(read(path.join(repo, 'content/livres/handmade-soap-making/livre.html'))) === sha(baselineHandmadeHtml), { handmadePdf: sha(baselineHandmadePdf), handmadeHtml: sha(baselineHandmadeHtml) });

const document = new JSDOM(html.toString('utf8')).window.document;
const titles = [...document.querySelectorAll('.chapter > h1')].map((item) => item.textContent.trim());
const formulaTitles = [...document.querySelectorAll('.formula-heading')].map((item) => item.textContent.trim());
const sources = JSON.parse(read(path.join(root, 'donnees/sources.json')));
const external = new Set([...document.querySelectorAll('a[href^="http"]')].map((item) => item.getAttribute('href')));
const missing = [...document.querySelectorAll('a[href^="#"]')].map((item) => item.getAttribute('href')).filter((href) => href.length > 1 && !document.getElementById(href.slice(1)));
const labels = [document.querySelector('.edition-note')?.textContent, document.querySelector('.toc-note')?.textContent, document.querySelector('.book-end')?.textContent, document.querySelector('meta[name="description"]')?.content].join(' ');
check('Official HTML: RTL, 15 chapters, 3 appendices, 8 formulas and 41 sources', document.documentElement.lang === 'fa' && document.documentElement.dir === 'rtl' && titles.length === 20 && titles.filter((title) => /^[۰-۹]+\./.test(title)).length === 15 && titles.filter((title) => title.startsWith('پیوست ')).length === 3 && formulaTitles.length === 8 && Object.keys(sources).length === 41 && Object.values(sources).every((source) => external.has(source.url)), { sections: titles.length, formulas: formulaTitles.length, sources: Object.keys(sources).length });
check('Official HTML: tables, images, anchors and embedded assets', document.querySelectorAll('.chapter table').length === 61 && document.querySelectorAll('.chapter figure').length === 23 && document.images.length === 24 && [...document.images].every((image) => image.getAttribute('src')?.startsWith('data:')) && missing.length === 0 && document.querySelector('style').textContent.includes('data:font/woff2;base64,'), { tables: document.querySelectorAll('.chapter table').length, figures: document.querySelectorAll('.chapter figure').length, images: document.images.length, missing });
check('Official HTML labels and safety disclaimer', labels.includes('فایل رسمی') && !labels.includes('نامزد') && document.querySelector('.safety-notice').textContent.includes('مصرف یا فروش') && document.querySelector('.safety-notice').textContent.includes('قلیای آزاد'));

const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'soap-publication-fallback-'));
const originalCwd = process.cwd();
try {
  const compile = path.join(temp, 'compiled');
  execFileSync(process.execPath, [path.join(repo, 'node_modules/typescript/bin/tsc'), path.join(repo, 'lib/files.ts'), '--outDir', compile, '--module', 'commonjs', '--target', 'es2022', '--skipLibCheck', '--esModuleInterop'], { stdio: 'pipe' });
  const files = require(path.join(compile, 'files.js'));
  const scenario = path.join(temp, 'shadow');
  for (const [folder, content] of [[`content/livres/${slug}`, 'official'], [`content/books/${slug}`, 'stale upload'], ['content/books/handmade-soap-making', 'independent upload'], ['content/livres/handmade-soap-making', 'independent published']]) {
    const dir = path.join(scenario, folder);
    fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(path.join(dir, folder.endsWith(slug) ? filename : 'handmade-soap-making.pdf'), content);
  }
  process.chdir(scenario);
  check('Fallback: official target wins over shadow for canonical and public alias', files.cheminFichier(slug, filename) === path.join(scenario, 'content/livres', slug, filename) && files.cheminFichier(alias, filename) === path.join(scenario, 'content/livres', slug, filename) && files.cheminFichier(slug, 'stale.pdf') === null);
  check('Fallback: independent handmade-soap-making retains its own published priority', files.cheminFichier('handmade-soap-making', 'handmade-soap-making.pdf') === path.join(scenario, 'content/livres/handmade-soap-making/handmade-soap-making.pdf'));
  const missing = path.join(temp, 'missing');
  fs.mkdirSync(path.join(missing, 'content/books', slug), { recursive: true });
  fs.writeFileSync(path.join(missing, 'content/books', slug, filename), 'stale upload only');
  process.chdir(missing);
  check('Fallback: stale upload alone cannot serve the target', files.cheminFichier(slug, filename) === null && files.cheminFichier(alias, filename) === null);
  process.chdir(originalCwd);

  const liveData = path.join(temp, 'volume-data');
  const liveContent = path.join(temp, 'volume-content');
  fs.mkdirSync(liveData, { recursive: true });
  fs.mkdirSync(path.join(liveContent, 'livres', slug), { recursive: true });
  fs.mkdirSync(path.join(liveContent, 'livres/handmade-soap-making'), { recursive: true });
  fs.mkdirSync(path.join(liveContent, 'books', slug), { recursive: true });
  const staleCatalog = structuredClone(books);
  staleCatalog.find((entry) => entry.slug === slug).pages = 87;
  fs.writeFileSync(path.join(liveData, 'books.json'), JSON.stringify(staleCatalog, null, 2));
  fs.writeFileSync(path.join(liveContent, 'livres', slug, filename), 'stale official');
  fs.writeFileSync(path.join(liveContent, 'livres', slug, 'livre.html'), 'stale html');
  fs.writeFileSync(path.join(liveContent, 'livres/handmade-soap-making/handmade-soap-making.pdf'), 'independent sentinel');
  fs.writeFileSync(path.join(liveContent, 'books', slug, filename), 'inactive upload sentinel');
  const sync = spawnSync(process.execPath, [path.join(repo, 'scripts/synchroniser-saboon-sard-sonati-fa.mjs')], { encoding: 'utf8', env: { ...process.env, SOAP_SYNC_DATA_LIVE: liveData, SOAP_SYNC_DATA_SEED: path.join(repo, 'data'), SOAP_SYNC_CONTENT_LIVE: liveContent, SOAP_SYNC_CONTENT_SEED: path.join(repo, 'content') } });
  const synchronized = JSON.parse(read(path.join(liveData, 'books.json')));
  check('Persistent volume sync updates only the target catalog record', sync.status === 0 && synchronized.find((entry) => entry.slug === slug).pages === 302 && synchronized.filter((entry) => entry.slug !== slug).every((entry, index) => JSON.stringify(entry) === JSON.stringify(staleCatalog.filter((item) => item.slug !== slug)[index])), { status: sync.status, records: synchronized.length });
  check('Persistent volume sync refreshes official PDF/HTML without touching other book or upload', sha(read(path.join(liveContent, 'livres', slug, filename))) === meta.published.sha256 && sha(read(path.join(liveContent, 'livres', slug, 'livre.html'))) === meta.published.htmlSha256 && fs.readFileSync(path.join(liveContent, 'livres/handmade-soap-making/handmade-soap-making.pdf'), 'utf8') === 'independent sentinel' && fs.readFileSync(path.join(liveContent, 'books', slug, filename), 'utf8') === 'inactive upload sentinel');
  const syncAgain = spawnSync(process.execPath, [path.join(repo, 'scripts/synchroniser-saboon-sard-sonati-fa.mjs')], { encoding: 'utf8', env: { ...process.env, SOAP_SYNC_DATA_LIVE: liveData, SOAP_SYNC_DATA_SEED: path.join(repo, 'data'), SOAP_SYNC_CONTENT_LIVE: liveContent, SOAP_SYNC_CONTENT_SEED: path.join(repo, 'content') } });
  check('Persistent volume sync is idempotent', syncAgain.status === 0 && syncAgain.stdout.includes('catalog=current'));
} finally {
  process.chdir(originalCwd);
  fs.rmSync(temp, { recursive: true, force: true });
}

const redirect = await request(`/books/${slug}`);
check('Canonical product URL redirects to public alias', redirect.status === 308 && new URL(redirect.headers.get('location'), base).pathname === `/books/${alias}`, { status: redirect.status, location: redirect.headers.get('location') });
const product = await request(`/books/${alias}`);
const productHtml = await product.text();
const productDocument = new JSDOM(productHtml).window.document;
const graph = [...productDocument.querySelectorAll('script[type="application/ld+json"]')].flatMap((item) => { try { return JSON.parse(item.textContent)['@graph'] || []; } catch { return []; } });
const bookGraph = graph.find((item) => item['@type'] === 'Book');
check('Product page: 200, title, 302, 20 TOC entries and cover', product.status === 200 && productDocument.querySelector('h1')?.textContent.trim() === book.titre && productHtml.includes('۳۰۲') && productDocument.querySelectorAll('.book-toc li').length === 20 && productDocument.querySelector('.book-buy__cover img')?.getAttribute('src') === `/api/covers/${slug}`, { status: product.status, toc: productDocument.querySelectorAll('.book-toc li').length, cover: productDocument.querySelector('.book-buy__cover img')?.getAttribute('src') });
check('Product JSON-LD and Open Graph use 302 and the target cover', bookGraph?.numberOfPages === 302 && bookGraph?.image === `/api/covers/${slug}` && productDocument.querySelector('meta[property="og:image"]')?.content.includes(`/api/covers/${slug}`), { pages: bookGraph?.numberOfPages, image: bookGraph?.image });

for (const coverSlug of [slug, alias]) {
  const response = await request(`/api/covers/${coverSlug}`);
  const bytes = Buffer.from(await response.arrayBuffer());
  check(`Cover API ${coverSlug}: exact JPEG bytes`, response.status === 200 && response.headers.get('content-type') === 'image/jpeg' && sha(bytes) === sha(cover), { status: response.status, sha256: sha(bytes), bytes: bytes.length });
}
for (const [label, url, cookie] of [['anonymous', `/api/books/download/${slug}`, null], ['non-owner', `/api/books/download/${slug}`, buyer('qa-other@example.invalid')]]) {
  const response = await request(url, cookie);
  check(`Download ${label}: forbidden`, response.status === 403, { status: response.status });
}
const buyerBytes = await download('Buyer canonical', `/api/books/download/${slug}`, buyer('qa-buyer@example.invalid'));
await download('Buyer public alias', `/api/books/download/${alias}`, buyer('qa-buyer@example.invalid'));
await download('Admin canonical', `/api/books/download/${slug}`, admin());
await download('Admin public alias', `/api/books/download/${alias}`, admin());
const pdfInfo = spawnSync(python, ['-c', 'import sys,json,pymupdf as f; d=f.open(stream=sys.stdin.buffer.read(),filetype="pdf"); print(json.dumps({"pages":len(d),"sizes":sorted({(round(p.rect.width,2),round(p.rect.height,2)) for p in d}),"bookmarks":len(d.get_toc())}))'], { input: buyerBytes, encoding: 'utf8' });
const info = pdfInfo.status === 0 ? JSON.parse(pdfInfo.stdout) : {};
check('Downloaded API bytes are a real 302-page A4 PDF', pdfInfo.status === 0 && info.pages === 302 && info.sizes?.length === 1 && info.sizes[0][0] === 594.96 && info.sizes[0][1] === 841.92 && info.bookmarks === 29, info);

const libs = await inflate(path.join(repo, 'node_modules/@sparticuz/chromium/bin/al2023.tar.br'));
process.env.LD_LIBRARY_PATH = [path.join(libs, 'lib'), process.env.LD_LIBRARY_PATH].filter(Boolean).join(':');
const browser = await puppeteer.launch({ executablePath: await chromium.executablePath(), args: chromium.args, headless: true });
try {
  const page = await browser.newPage();
  await page.setViewport({ width: 1280, height: 900 });
  const response = await page.goto(`${base}/books/${alias}`, { waitUntil: 'networkidle2', timeout: 60000 });
  await page.waitForFunction(() => document.querySelector('.book-buy__cover img')?.complete, { timeout: 15000 });
  const browserResult = await page.evaluate(() => {
    const cover = document.querySelector('.book-buy__cover img');
    return { title: document.querySelector('h1')?.textContent.trim(), badge: document.querySelector('.book-hero__badges')?.textContent, toc: document.querySelectorAll('.book-toc li').length, cover: cover?.getAttribute('src'), width: cover?.naturalWidth, height: cover?.naturalHeight, disclaimer: document.querySelector('.book-prose')?.textContent.includes('برای مصرف یا فروش تأیید نشده‌اند'), stale: document.querySelector('.book-hero')?.textContent.includes('۸۷') };
  });
  check('Chromium product page renders title, 302, 20 entries and loaded cover', response?.status() === 200 && browserResult.title === book.titre && browserResult.badge?.includes('۳۰۲') && browserResult.toc === 20 && browserResult.cover === `/api/covers/${slug}` && browserResult.width === 1024 && browserResult.height === 1024 && browserResult.disclaimer && !browserResult.stale, browserResult);
} finally { await browser.close(); }

const report = { status: checks.every((item) => item.pass) ? 'pass' : 'fail', checks, passed: checks.filter((item) => item.pass).length, failed: checks.filter((item) => !item.pass).length, official: { pdf: meta.published.file, html: meta.published.html, pdfSha256: sha(pdf), htmlSha256: sha(html), cover: meta.couverture, coverSha256: sha(cover), pages: 302, bytes: pdf.length }, endpoints: { product: `/books/${alias}`, canonicalRedirect: `/books/${slug}`, cover: `/api/covers/${slug}`, download: `/api/books/download/${slug}` } };
fs.writeFileSync(path.join(root, 'qa/publication-integration.json'), JSON.stringify(report, null, 2) + '\n');
console.log(JSON.stringify({ status: report.status, passed: report.passed, failed: report.failed, official: report.official, endpoints: report.endpoints }, null, 2));
if (report.failed) process.exitCode = 1;
