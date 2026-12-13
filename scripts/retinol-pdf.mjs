#!/usr/bin/env node
// Isolated renderer for retinol-fa. The official PDF is never a default target.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import puppeteer from 'puppeteer';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const book = path.join(root, 'content/livres/retinol-fa');
const outputArg = process.argv.indexOf('--output');
const output = outputArg >= 0 ? path.resolve(process.argv[outputArg + 1]) : path.join(root, '.arena/retinol-work/retinol-raw.pdf');
const pagesArg = process.argv.indexOf('--toc-pages');
const tocPages = pagesArg >= 0 ? JSON.parse(fs.readFileSync(process.argv[pagesArg + 1], 'utf8')) : {};
const fonts = [400, 700].map(weight => {
  const data = fs.readFileSync(path.join(book, `fonts/vazirmatn-arabic-${weight}-normal.woff2`)).toString('base64');
  return `@font-face{font-family:Vazirmatn;src:url(data:font/woff2;base64,${data}) format('woff2');font-weight:${weight};font-style:normal;font-display:block}`;
}).join('\n');
const browser = await puppeteer.launch({
  executablePath: process.env.CHROME_EXECUTABLE_PATH || process.env.PUPPETEER_EXECUTABLE_PATH || undefined,
  headless: 'new', args: ['--no-sandbox', '--disable-setuid-sandbox', '--allow-file-access-from-files', '--enable-local-file-accesses'],
});
try {
  const page = await browser.newPage();
  await page.goto('file://' + path.join(book, 'livre.html'), { waitUntil: 'networkidle0', timeout: 120000 });
  await page.evaluate(async (numbers) => {
    await document.fonts.ready;
    await Promise.all([...document.images].map(img => img.complete ? Promise.resolve() : new Promise(resolve => { img.onload = img.onerror = resolve; })));
    for (const link of document.querySelectorAll('.toc a')) {
      const key = link.getAttribute('href').slice(1);
      const number = numbers[key];
      if (number) {
        let span = link.querySelector('.toc-p');
        if (!span) { span = document.createElement('span'); span.className = 'toc-p'; link.append(span); }
        span.textContent = String(number).replace(/[0-9]/g, c => '۰۱۲۳۴۵۶۷۸۹'[Number(c)]);
      }
    }
  }, tocPages);
  await page.addStyleTag({ content: fonts });
  await page.evaluate(() => document.fonts.ready);
  fs.mkdirSync(path.dirname(output), { recursive: true });
  await page.pdf({ path: output, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: false, outline: true, tagged: true, timeout: 180000 });
  console.log(output);
} finally { await browser.close(); }
