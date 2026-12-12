import chromium from '@sparticuz/chromium';
import puppeteer from 'puppeteer';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { mkdir } from 'node:fs/promises';

// This creates a vector/embedded-font A4 PDF for publication plus a crisp
// 2x-preview image. Both outputs are isolated in QA_DIR, not the live cover.
const root = resolve(process.cwd());
const qa = resolve(process.env.QA_DIR ?? '/tmp/postqa');
await mkdir(qa, { recursive: true });
const browser = await puppeteer.launch({
  headless: 'shell', args: chromium.args,
  executablePath: process.env.CHROME || await chromium.executablePath(),
});
try {
  const source = pathToFileURL(resolve(root, 'content/livres/posht-az-darman-fa/edition/cover.html')).href;
  const imagePage = await browser.newPage();
  await imagePage.setViewport({ width:1240, height:1754, deviceScaleFactor:2 });
  await imagePage.goto(source);
  await imagePage.evaluate(() => document.fonts.ready);
  await imagePage.screenshot({ path:resolve(qa,'cover.png') });
  const page = await browser.newPage();
  await page.goto(source);
  await page.evaluate(() => document.fonts.ready);
  await page.addStyleTag({content:'@page{size:210mm 297mm;margin:0}@media print{body{zoom:.64}}'});
  await page.pdf({path:resolve(qa,'cover.pdf'),width:'210mm',height:'297mm',margin:{top:0,right:0,bottom:0,left:0},printBackground:true,preferCSSPageSize:true});
  await page.close(); await imagePage.close();
} finally {
  await browser.close();
}
