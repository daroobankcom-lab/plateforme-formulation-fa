#!/usr/bin/env node
/**
 * Isolated, offline HTML/PDF production for krem-shab-fa.
 * Does not read or write data/books.json and never invokes shared generators.
 */
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { marked } from 'marked';
import { JSDOM } from 'jsdom';
import puppeteer from 'puppeteer-core';
import chromium from '@sparticuz/chromium';

const repo = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const root = path.join(repo, 'content/livres/krem-shab-fa');
const outputPdf = path.join(repo, 'content/books/krem-shab-fa/krem-shab-fa.pdf');
const htmlOnly = process.argv.includes('--html-only');
const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'night-build-'));
const meta = JSON.parse(fs.readFileSync(path.join(root, 'meta.json'), 'utf8'));
const font400 = fs.readFileSync(path.join(repo, 'public/fonts/vazirmatn-400.woff2')).toString('base64');
const font800 = fs.readFileSync(path.join(repo, 'public/fonts/vazirmatn-800.woff2')).toString('base64');
const coverBase64 = fs.readFileSync(path.join(root, meta.couverture)).toString('base64');
const escapeHtml = (value) => String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
const persian = (value) => String(value).replace(/\d/g, (digit) => '۰۱۲۳۴۵۶۷۸۹'[Number(digit)]);

const css = `
@font-face{font-family:Vazirmatn;src:url(data:font/woff2;base64,${font400}) format('woff2');font-weight:400;font-style:normal;font-display:swap}
@font-face{font-family:Vazirmatn;src:url(data:font/woff2;base64,${font800}) format('woff2');font-weight:700 900;font-style:normal;font-display:swap}
:root{--ink:#273352;--teal:#235248;--gold:#b58e49;--paper:#fffefa;--cream:#f5f2e9;--pale:#e8eaf1;--line:#cbd7d0;--red:#9c3f35;--redpale:#faeeea;--gray:#5f6f68}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#e4ebe6;color:#1f302b;font-family:Vazirmatn,Tahoma,Arial,sans-serif;font-size:16px;line-height:1.95;text-rendering:optimizeLegibility}
a{color:#205f52;text-decoration-thickness:1px;text-underline-offset:3px}a:hover{color:#9b7335}.screen-tools{position:sticky;top:0;z-index:20;display:flex;gap:12px;align-items:center;justify-content:space-between;padding:10px 22px;background:rgba(23,60,52,.96);color:#fff;font-size:13px}.screen-tools a{color:#fff;text-decoration:none}.screen-tools button{font:inherit;color:#273352;background:#f7f3e9;border:0;border-radius:6px;padding:6px 16px;cursor:pointer}
.cover{width:min(840px,100%);margin:30px auto;background:#273352;box-shadow:0 12px 42px #27335230}.cover img{display:block;width:100%;height:auto}.paper{width:min(960px,100%);margin:30px auto;padding:58px 66px 70px;background:var(--paper);box-shadow:0 8px 32px #27335218}
.title-page{min-height:760px;display:flex;flex-direction:column;justify-content:center;border-top:8px solid var(--gold);border-bottom:1px solid var(--line);padding:36px 6px}.eyebrow{font-size:14px;color:var(--teal);font-weight:800;letter-spacing:.02em}.title-page h1{font-size:38px;line-height:1.55;color:var(--ink);margin:28px 0 18px}.title-page .subtitle{font-size:19px;line-height:2;color:#42564e;margin:0 0 34px}.byline{font-size:20px;font-weight:800;color:var(--ink);border-right:4px solid var(--gold);padding-right:18px}.byline small{display:block;font-size:14px;font-weight:400;color:var(--gray)}
.safety-notice{margin-top:40px;padding:20px 24px;border:1px solid #d8a89f;border-right:6px solid var(--red);border-radius:8px;background:var(--redpale);color:#6f302a;font-size:15px}.safety-notice strong{display:block;font-size:18px;margin-bottom:6px}.edition-note{margin-top:22px;font-size:13px;color:var(--gray)}
.toc{padding-top:12px}.toc h1{font-size:30px;color:var(--ink);border-bottom:3px solid var(--gold);padding-bottom:14px;margin:0 0 24px}.toc ol{list-style:none;padding:0;margin:0;counter-reset:item}.toc li{margin:0;border-bottom:1px dotted #bdc9c2}.toc a{display:flex;align-items:baseline;gap:10px;padding:9px 2px;color:var(--ink);text-decoration:none;line-height:1.55;font-size:14px}.toc .toc-title{flex:1}.toc .toc-page{direction:rtl;min-width:42px;text-align:left;font-variant-numeric:tabular-nums;color:var(--teal);font-weight:800}.toc-note{font-size:12px;color:var(--gray);margin-top:18px}
.chapter{position:relative;margin-top:52px}.chapter>h1{font-size:29px;line-height:1.6;color:var(--ink);margin:0 0 28px;padding:17px 20px 18px;border-right:7px solid var(--gold);background:var(--pale);border-radius:6px}.chapter h2{font-size:20px;line-height:1.75;color:var(--ink);margin:34px 0 13px;padding-bottom:6px;border-bottom:1px solid var(--line)}.chapter h3{font-size:17px;color:var(--teal);margin:26px 0 10px}.chapter p{margin:0 0 14px;text-align:justify}.chapter ul,.chapter ol{padding-right:26px;padding-left:8px;margin:8px 0 18px}.chapter li{margin:4px 0}.chapter strong{color:#152f29}.chapter a.citation{font-size:.77em;font-weight:800;text-decoration:none;white-space:nowrap;color:var(--teal)}
.table-wrap{margin:18px 0 24px;overflow-x:auto;border-radius:7px}table{width:100%;border-collapse:collapse;font-size:13px;line-height:1.65;background:#fff}thead{display:table-header-group}th{background:var(--ink);color:#fff;font-weight:800;text-align:right;padding:9px 10px;border:1px solid #45635b}td{padding:8px 10px;border:1px solid var(--line);vertical-align:top;overflow-wrap:anywhere}tbody tr:nth-child(even){background:#f5f7f3}tr{break-inside:avoid}td code{white-space:normal}
figure{margin:26px 0 30px;padding:12px;background:#fff;border:1px solid var(--line);border-radius:9px;break-inside:avoid}figure img{display:block;width:100%;height:auto;margin:0 auto;border-radius:4px}figure img.photo{aspect-ratio:16/9;object-fit:cover}figcaption{font-size:12px;line-height:1.8;color:var(--gray);margin-top:10px;padding:0 5px;text-align:right}
pre{direction:ltr;text-align:left;unicode-bidi:embed;white-space:pre-wrap;overflow-wrap:anywhere;background:#152f29;color:#f4f3e9;padding:18px 20px;border-radius:7px;font:13px/1.75 ui-monospace,SFMono-Regular,Consolas,monospace;margin:18px 0 22px}code{direction:ltr;unicode-bidi:embed;font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:.9em}p code,li code,td code{background:#edf1ec;color:#273352;padding:1px 4px;border-radius:3px}pre code{background:none;color:inherit;padding:0}
blockquote{margin:20px 0;padding:14px 20px;border-right:5px solid var(--gold);background:var(--cream);color:#344b42}blockquote p:last-child{margin-bottom:0}hr{border:0;border-top:1px solid var(--line);margin:32px 0}.book-end{margin-top:50px;padding-top:22px;border-top:2px solid var(--gold);font-size:13px;color:var(--gray)}
@page{size:A4;margin:16mm 16mm 19mm 16mm}
@media print{
 html,body{background:#fff!important}body{font-size:10.5pt;line-height:1.85;color:#1f302b;-webkit-print-color-adjust:exact;print-color-adjust:exact}.screen-tools,.cover,.book-end{display:none!important}.paper{width:auto;max-width:none;margin:0;padding:0;background:#fff;box-shadow:none}.title-page{height:244mm;min-height:0;break-after:page;padding:12mm 3mm 8mm}.title-page h1{font-size:27pt;margin:12mm 0 6mm}.title-page .subtitle{font-size:13.5pt;line-height:1.9}.byline{font-size:15pt}.byline small{font-size:10pt}.safety-notice{font-size:10pt;margin-top:10mm;padding:5mm}.safety-notice strong{font-size:12pt}.edition-note{font-size:8.5pt}.toc{padding-top:0}.toc h1{font-size:22pt;margin-bottom:7mm}.toc a{font-size:9.7pt;padding:1.65mm 1px;line-height:1.55}.toc-note{font-size:8pt}.chapter{break-before:page;margin:0}.chapter>h1{font-size:20pt;margin:0 0 8mm;padding:4mm 5mm}.chapter h2{font-size:14.2pt;margin:7mm 0 3mm;break-after:avoid}.chapter h3{font-size:12pt;break-after:avoid}.chapter p{font-size:10.5pt;margin:0 0 3.2mm;orphans:3;widows:3}.chapter ul,.chapter ol{margin:2mm 0 4mm}.chapter li{orphans:2;widows:2}.table-wrap{overflow:visible;margin:4mm 0 5mm}table{font-size:8.25pt;line-height:1.55}th,td{padding:1.7mm 2mm}figure{margin:5mm 0 6mm;padding:2.5mm;break-inside:avoid}figcaption{font-size:8pt;line-height:1.7;margin-top:2mm}pre{font-size:8.5pt;line-height:1.7;padding:4mm;margin:4mm 0;break-inside:avoid}blockquote{break-inside:avoid}a{color:inherit;text-decoration:none}.chapter a.citation{color:var(--teal)}
}
a,td,code,p,li{overflow-wrap:anywhere} .chapter a:not(.citation){unicode-bidi:isolate}.chapter code{font-family:Vazirmatn,sans-serif}.chapter table td:nth-child(2){text-align:start} .citation{direction:ltr;unicode-bidi:isolate}@media print{figure img.diagram{max-height:95mm;object-fit:contain}figure img.photo{max-height:85mm;object-fit:contain;aspect-ratio:auto}.title-page{border-color:#bd913a}.chapter>h1,th{color:#51452f}.chapter th{color:white;background:#714539}.chapter p{text-align:start;font-size:11.5pt}.chapter{font-size:11.5pt}.chapter a{overflow-wrap:anywhere}.chapter table{font-size:8.75pt}.chapter table th{min-width:7mm}.chapter table td,.chapter table th{overflow-wrap:anywhere}.chapter pre{font-family:Vazirmatn,sans-serif;white-space:pre-wrap}}
@media print{.data-download{display:none}#chapitre-09-formoolasion-krem-shab,#chapitre-09-formoolasion-krem-shab p,#chapitre-15-vazhenameh,#chapitre-15-vazhenameh p{font-size:11pt;line-height:1.75} #chapitre-16-manabe h2{break-after:avoid-page}}
@media print{
 #chapitre-05-abresani-shabaneh p,#chapitre-09-formoolasion-krem-shab p,#chapitre-15-vazhenameh p{margin-bottom:2.3mm;line-height:1.7}
 #chapitre-05-abresani-shabaneh h2,#chapitre-09-formoolasion-krem-shab h2,#chapitre-15-vazhenameh h2{margin-top:4mm}
 #chapitre-13-kargah-panj-formool h2.formula-start{break-before:page;margin-top:0}
 #chapitre-13-kargah-panj-formool .table-wrap{break-inside:avoid-page}
 #chapitre-16-manabe .source-entry{break-inside:avoid-page}
}
@media print{
 :is(#chapitre-07-peptide-niasinamid,#chapitre-08-mavad-namonaseb,#chapitre-09-formoolasion-krem-shab,#chapitre-10-paydari-azmoon,#chapitre-14-natije-giri) p{font-size:11pt;line-height:1.68;margin-bottom:2.2mm}
 :is(#chapitre-07-peptide-niasinamid,#chapitre-08-mavad-namonaseb,#chapitre-09-formoolasion-krem-shab,#chapitre-10-paydari-azmoon,#chapitre-14-natije-giri) h2{margin-top:4mm;margin-bottom:2mm}
 #chapitre-08-mavad-namonaseb figure,#chapitre-09-formoolasion-krem-shab figure,#chapitre-14-natije-giri figure{margin:3mm 0}
 #chapitre-09-formoolasion-krem-shab table{font-size:8.4pt}
 .chapter h2,.chapter h3{break-after:avoid-page}
}
@media print{
 #chapitre-15-vazhenameh p{font-size:10.6pt;line-height:1.58;margin-bottom:1.8mm} #chapitre-15-vazhenameh h2{margin-top:3mm}
 #chapitre-13-kargah-panj-formool>figure:first-of-type{margin:2mm 0} #chapitre-13-kargah-panj-formool>figure:first-of-type img{max-height:48mm}
 #chapitre-13-kargah-panj-formool>p,#chapitre-13-kargah-panj-formool li{font-size:10.8pt;line-height:1.68} #chapitre-13-kargah-panj-formool h2:not(.formula-start){margin-top:4mm}
 #chapitre-13-kargah-panj-formool>figure:last-of-type img{max-height:58mm}
}
@media print{#chapitre-13-kargah-panj-formool>h2:nth-last-of-type(2),#chapitre-17-pivashtha>h2:nth-of-type(3){break-before:page} th{background:#3b4669!important}}
@media print{#chapitre-98-nemaye ul{columns:2;column-gap:9mm;padding-inline-start:5mm}#chapitre-98-nemaye li{break-inside:avoid;line-height:1.55;margin-bottom:1mm}#chapitre-98-nemaye h2{break-after:avoid}}
figure img.portrait{width:auto;height:auto;max-height:78mm}.toc li{break-inside:avoid}.chapter h3{break-after:avoid}@media print{.chapter p{line-height:1.82} .chapter h2{margin:5mm 0 2mm} .toc a{padding:1.15mm 1px}}
`;

marked.setOptions({ gfm: true, breaks: false });
const chapterData = meta.chapitres.map((relative, index) => {
  const markdown = fs.readFileSync(path.join(root, relative), 'utf8');
  const html = marked.parse(markdown);
  const dom = new JSDOM(`<main>${html}</main>`);
  const document = dom.window.document;
  const title = document.querySelector('h1')?.textContent.trim();
  if (!title) throw new Error(`Missing H1 in ${relative}`);
  return { relative, index, title, html: document.querySelector('main').innerHTML };
});

function buildHtml(pageMap = {}) {
  const tocItems = chapterData.map((chapter) => {
    const id = `chapitre-${path.basename(chapter.relative,'.md')}`;
    const number = pageMap[String(chapter.index).padStart(2, '0')] || '···';
    return `<li><a href="#${id}"><span class="toc-title">${escapeHtml(chapter.title)}</span><span class="toc-page" data-page-for="${String(chapter.index).padStart(2, '0')}">${typeof number === 'number' ? persian(number) : number}</span></a></li>`;
  }).join('\n');
  const chapters = chapterData.map((chapter) => `<section class="chapter" id="chapitre-${path.basename(chapter.relative,'.md')}" data-source="${escapeHtml(chapter.relative)}">${chapter.html}</section>`).join('\n');
  const source = `<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${escapeHtml(meta.seo.title)}</title><meta name="author" content="${escapeHtml(meta.auteur)}"><meta name="description" content="${escapeHtml(meta.seo.description)}"><meta name="keywords" content="${escapeHtml(meta.seo.keywords.join('، '))}"><meta property="og:title" content="${escapeHtml(meta.seo.title)}"><script type="application/ld+json">${JSON.stringify({"@context":"https://schema.org","@type":"Book",name:meta.titre,description:meta.seo.description,inLanguage:"fa",author:{"@type":"Person",name:meta.auteur},bookEdition:meta.edition,keywords:meta.seo.keywords})}</script><meta property="og:locale" content="fa_IR"><style>${css}</style></head><body>
<div class="screen-tools"><a href="#sommaire">فهرست مطالب</a><span>نسخهٔ خودکفا · تصاویر و فونت داخلی</span><button type="button" onclick="window.print()">چاپ / PDF</button></div>
<section class="cover" aria-label="جلد کتاب"><img src="data:image/jpeg;base64,${coverBase64}" alt="جلد کتاب کرم شب: ساختار و کاربرد"></section>
<main class="paper"><section class="title-page" id="titre"><div class="eyebrow">مجموعهٔ فرمولاسیون و بهداشت · مراقبت شبانه از پوست · بازبینی علمی ۲۰۲۶</div><h1>${escapeHtml(meta.titre)}</h1><p class="subtitle">${escapeHtml(meta.sousTitre)}</p><div class="byline">${escapeHtml(meta.auteur)}<small>${escapeHtml(meta.auteurTitre)}</small></div><div class="safety-notice"><strong>مرز آموزشی و ایمنی</strong>هشت فرمول کارگاه صرفاً برای آموزش محاسبه و طراحی‌اند. هیچ‌یک ساخته یا آزموده نشده و مدرک ایمنی، پایداری یا مجوز مصرف و فروش ندارد.</div><div class="edition-note">۱۲ دسامبر ۲۰۲۶ · ${persian(meta.chapitres.length)} بخش · ${persian(meta.stats.svg)} نمودار · ${persian(meta.stats.photos)} تصویر آموزشی<br>برای مصرف حرفه‌ای، متن جاری استاندارد و مقررات بازار هدف باید جداگانه بررسی شود.</div></section>
<nav class="toc" id="sommaire" aria-label="فهرست مطالب"><h1>فهرست مطالب</h1><ol>${tocItems}</ol><p class="toc-note">شماره‌ها مطابق صفحات PDF نهایی‌اند. در نسخهٔ HTML روی عنوان هر بخش بزنید؛ شناسه‌های منابع نیز به فهرست منابع متصل‌اند.</p></nav>
${chapters}<footer class="book-end">پایان نسخهٔ خودکفا · krem-shab-fa · ۲۰۲۶-۱۲-۰۳</footer></main></body></html>`;
  const dom = new JSDOM(source);
  const { document } = dom.window;

  // Convert Markdown image paragraphs to captioned figures and embed all local assets.
  for (const image of [...document.querySelectorAll('.chapter img')]) {
    const sourcePath = image.getAttribute('src');
    if (!sourcePath?.startsWith('../images/')) throw new Error(`Unexpected image path: ${sourcePath}`);
    const absolute = path.resolve(root, 'chapitres', sourcePath);
    if (!fs.existsSync(absolute)) throw new Error(`Missing image: ${absolute}`);
    const extension = path.extname(absolute).toLowerCase();
    const mime = extension === '.svg' ? 'image/svg+xml' : extension === '.webp' ? 'image/webp' : extension === '.png' ? 'image/png' : 'image/jpeg';
    image.setAttribute('src', `data:${mime};base64,${fs.readFileSync(absolute).toString('base64')}`);
    image.setAttribute('loading', 'eager');
    if (sourcePath.includes('/auteur/')) image.classList.add('portrait');
    else if (sourcePath.includes('/photos/')) image.classList.add('photo');
    else image.classList.add('diagram');
    const figure = document.createElement('figure');
    const caption = document.createElement('figcaption');
    const para = image.parentElement;
    if (para.textContent.trim()) throw new Error('Image must occupy its own paragraph: '+sourcePath);
    const next = para.nextElementSibling;
    if (!next?.matches('p') || !next.querySelector('em')) throw new Error('Missing caption: '+sourcePath);
    caption.textContent = next.textContent.trim();
    next.remove();
    para.replaceWith(figure);
    figure.append(image, caption);
  }

  const dataset = fs.readFileSync(path.join(root, meta.sourceFormules)).toString('base64');
  const datasetLink = document.createElement('a');
  datasetLink.href = `data:application/json;base64,${dataset}`;
  datasetLink.download = 'atelier.json'; datasetLink.textContent = 'دریافت دادهٔ محاسباتی هشت فرمول کارگاه (JSON)';
  datasetLink.className = 'data-download'; document.querySelector('#chapitre-13-kargah-panj-formool').append(datasetLink);
  // Keep tables printable and give long tables repeatable headers.
  for (const table of [...document.querySelectorAll('.chapter table')]) {
    const wrapper = document.createElement('div');
    wrapper.className = 'table-wrap';
    table.replaceWith(wrapper);
    wrapper.append(table);
  }

  // One authoritative bibliography target per source ID.
  for (const h of document.querySelectorAll("#chapitre-16-manabe h3")) {
    const ref=h.textContent.match(/^R(\d{2}) /);
    if(ref){const id=`r${ref[1]}`; document.getElementById(id)?.remove(); h.id=id;}
  }
  for (const el of document.querySelectorAll('#chapitre-16-manabe p')) if (!el.textContent.trim()) el.remove();
  for (const heading of document.querySelectorAll('#chapitre-13-kargah-panj-formool h2')) if (/^(F[1-8] |۱۴-\d+ فرمول [۱-۸] )/.test(heading.textContent)) heading.classList.add('formula-start');
  for (const h of document.querySelectorAll('#chapitre-16-manabe h3')) {
    const entry=document.createElement('div');entry.className='source-entry';h.before(entry);entry.append(h);
    while(entry.nextElementSibling?.matches('p')) entry.append(entry.nextElementSibling);
  }
  const walker = document.createTreeWalker(document.querySelector('main'), dom.window.NodeFilter.SHOW_TEXT);
  const replacements = [];
  while (walker.nextNode()) {
    const node = walker.currentNode;
    if (!/\[R\d{2}b?\]/.test(node.nodeValue)) continue;
    if (node.parentElement.closest('a,code,pre')) continue;
    replacements.push(node);
  }
  for (const node of replacements) {
    const fragment = document.createDocumentFragment();
    let rest = node.nodeValue;
    while (rest) {
      const match = rest.match(/\[(R\d{2}b?)\]/);
      if (!match) { fragment.append(document.createTextNode(rest)); break; }
      fragment.append(document.createTextNode(rest.slice(0, match.index)));
      const link = document.createElement('a');
      link.className = 'citation';
      link.href = `#${match[1].toLowerCase()}`;
      link.textContent = match[0];
      fragment.append(link);
      rest = rest.slice(match.index + match[0].length);
    }
    node.replaceWith(fragment);
  }
  for (const link of document.querySelectorAll('a[href^="http"]')) {
    link.setAttribute('target', '_blank');
    link.setAttribute('rel', 'noopener noreferrer');
  }
  return '<!doctype html>' + document.documentElement.outerHTML;
}

const htmlPath = path.join(root, 'livre.html');
fs.writeFileSync(htmlPath, buildHtml());
console.log(`Self-contained HTML written: ${path.relative(repo, htmlPath)}`);
if (htmlOnly) process.exit(0);

const pythonDestinationReader = `
import fitz,json,sys
from pathlib import Path
names=fitz.open(sys.argv[1]).resolve_names()
print(json.dumps({f'{i:02d}':names['chapitre-'+Path(src).stem]['page']+2 for i,src in enumerate(json.loads(sys.argv[2]))}))
`;
function readPageMap(pdfPath) {
  const result = spawnSync('python', ['-c', pythonDestinationReader, pdfPath, JSON.stringify(meta.chapitres)], { encoding: 'utf8', env: process.env });
  if (result.status !== 0) throw new Error(`PyMuPDF marker read failed: ${result.stderr || result.stdout}`);
  return JSON.parse(result.stdout);
}

const browser = await puppeteer.launch({ executablePath: await chromium.executablePath(), args: chromium.args, headless: true });
let finalPageMap = {};
let passes = 0;
try {
  const coverPage = await browser.newPage();
  await coverPage.setViewport({ width: 1240, height: 1754, deviceScaleFactor: 1 });
  await coverPage.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>@page{size:A4;margin:0}html,body{margin:0;width:210mm;height:297mm;overflow:hidden}img{display:block;width:210mm;height:297mm;object-fit:cover}</style></head><body><img src="data:image/jpeg;base64,${coverBase64}"></body></html>`, { waitUntil: 'load' });
  await coverPage.pdf({ path: path.join(temp, 'cover.pdf'), printBackground: true, preferCSSPageSize: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await coverPage.close();

  const page = await browser.newPage();
  await page.setViewport({ width: 1200, height: 1000, deviceScaleFactor: 1 });
  let previousSignature = '';
  let bodyPath = '';
  for (let pass = 1; pass <= 5; pass++) {
    passes = pass;
    await page.goto(`file://${htmlPath}`, { waitUntil: 'load', timeout: 120000 });
    await page.evaluate(() => document.fonts.ready);
    await page.emulateMediaType('print');
    bodyPath = path.join(temp, `body-pass-${pass}.pdf`);
    await page.pdf({ path: bodyPath, printBackground: true, preferCSSPageSize: true, displayHeaderFooter: false, margin: { top: 0, right: 0, bottom: 0, left: 0 }, timeout: 120000 });
    finalPageMap = readPageMap(bodyPath);
    const signature = JSON.stringify(finalPageMap);
    console.log(`Pagination pass ${pass}: ${Object.keys(finalPageMap).length} chapters; ${JSON.stringify(finalPageMap)}`);
    fs.writeFileSync(htmlPath, buildHtml(finalPageMap));
    if (signature === previousSignature) break;
    previousSignature = signature;
    if (pass === 5) throw new Error('TOC pagination did not stabilize after five passes');
  }
  // Render once from the exact final HTML so HTML, TOC and body PDF are serialized together.
  await page.goto(`file://${htmlPath}`, { waitUntil: 'load', timeout: 120000 });
  await page.evaluate(() => document.fonts.ready);
  await page.emulateMediaType('print');
  bodyPath = path.join(temp, 'body-final.pdf');
  await page.pdf({ path: bodyPath, printBackground: true, preferCSSPageSize: true, displayHeaderFooter: false, margin: { top: 0, right: 0, bottom: 0, left: 0 }, timeout: 120000 });
  const verifiedMap = readPageMap(bodyPath);
  if (JSON.stringify(verifiedMap) !== JSON.stringify(finalPageMap)) throw new Error('Final body pagination differs from serialized TOC');
  const browserQa = await page.evaluate(() => ({
    chapters: document.querySelectorAll('.chapter').length,
    figures: document.querySelectorAll('.chapter figure').length,
    images: document.images.length,
    brokenImages: [...document.images].filter((image) => !image.complete || image.naturalWidth === 0).map((image) => image.alt),
    missingAnchors: [...document.querySelectorAll('a[href^="#"]')].map((link) => link.getAttribute('href')).filter((href) => href.length > 1 && !document.getElementById(href.slice(1))),
    font400: document.fonts.check('400 16px Vazirmatn'),
    font800: document.fonts.check('800 16px Vazirmatn'),
    externalResources: performance.getEntriesByType('resource').map((entry) => entry.name).filter((url) => /^https?:/.test(url)),
    tocPages: [...document.querySelectorAll('[data-page-for]')].map((el) => [el.dataset.pageFor, el.textContent])
  }));
  fs.writeFileSync(path.join(temp, 'browser-qa.json'), JSON.stringify(browserQa, null, 2));
  if (browserQa.chapters !== meta.chapitres.length || browserQa.figures !== meta.stats.svg + meta.stats.photos + meta.stats.portrait || browserQa.brokenImages.length || browserQa.missingAnchors.length || browserQa.externalResources.length || !browserQa.font400 || !browserQa.font800) {
    throw new Error(`Browser QA failed: ${JSON.stringify(browserQa)}`);
  }
  await page.close();

  const buildReport = path.join(repo, 'rapports/2026-12-12-build-krem-shab-fa.json');
  const finalizer = spawnSync('python', [path.join(repo, 'scripts/finaliser-pdf-krem-shab-fa.py'), '--cover', path.join(temp, 'cover.pdf'), '--body', bodyPath, '--output', outputPdf, '--book-root', root, '--font', path.join(repo, 'public/fonts/vazirmatn-400.ttf'), '--report', buildReport], { encoding: 'utf8', env: process.env });
  if (finalizer.status !== 0) throw new Error(`PDF finalizer failed: ${finalizer.stderr || finalizer.stdout}`);
  console.log(finalizer.stdout.trim());
  const report = JSON.parse(fs.readFileSync(buildReport, 'utf8'));
  report.browser = browserQa;
  report.pagination_passes = passes;
  report.html = path.relative(repo, htmlPath);

  fs.writeFileSync(buildReport, JSON.stringify(report, null, 2) + '\n');
  console.log(`Production PDF written: ${path.relative(repo, outputPdf)}`);
} finally {
  await browser.close();
}
