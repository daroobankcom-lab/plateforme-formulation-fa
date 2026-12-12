#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';
import puppeteer from 'puppeteer-core';
import chromium, { inflate } from '@sparticuz/chromium';

const [htmlPath, bodyPath, coverPath] = process.argv.slice(2);
if (!htmlPath || !bodyPath || !coverPath) throw new Error('Usage: node render.mjs candidate.html body.pdf cover.pdf');
const libs = await inflate(path.resolve('node_modules/@sparticuz/chromium/bin/al2023.tar.br'));
process.env.LD_LIBRARY_PATH = [path.join(libs, 'lib'), process.env.LD_LIBRARY_PATH].filter(Boolean).join(':');
const browser = await puppeteer.launch({ executablePath: await chromium.executablePath(), args: chromium.args, headless: true });
try {
  const page = await browser.newPage();
  await page.setViewport({ width: 1240, height: 1754, deviceScaleFactor: 1 });
  await page.goto(`file://${path.resolve(htmlPath)}`, { waitUntil: 'load', timeout: 120000 });
  await page.evaluate(() => document.fonts.ready);
  const cover = await page.evaluate(() => ({ head: document.head.innerHTML, body: document.querySelector('.cover').outerHTML }));
  const coverPage = await browser.newPage();
  await coverPage.setViewport({ width: 1240, height: 1754, deviceScaleFactor: 1 });
  await coverPage.setContent(`<!doctype html><html lang="fa" dir="rtl"><head>${cover.head}</head><body>${cover.body}</body></html>`, { waitUntil: 'load', timeout: 120000 });
  await coverPage.evaluate(() => document.fonts.ready);
  await coverPage.emulateMediaType('print');
  await coverPage.pdf({ path: coverPath, printBackground: true, preferCSSPageSize: true, margin: { top: 0, right: 0, bottom: 0, left: 0 }, timeout: 180000 });
  await coverPage.close();
  await page.evaluate(() => document.body.classList.add('pdf-body'));
  await page.emulateMediaType('print');
  await page.pdf({ path: bodyPath, printBackground: true, preferCSSPageSize: true, displayHeaderFooter: false, margin: { top: 0, right: 0, bottom: 0, left: 0 }, timeout: 180000 });
  const qa = await page.evaluate(() => ({
    chapters: document.querySelectorAll('.chapter').length,
    formulas: document.querySelectorAll('.formula-heading').length,
    figures: document.querySelectorAll('.chapter figure').length,
    images: [...document.images].length,
    brokenImages: [...document.images].filter(image => !image.complete || image.naturalWidth === 0).map(image => image.alt),
    missingAnchors: [...document.querySelectorAll('a[href^="#"]')].map(link => link.getAttribute('href')).filter(href => href.length > 1 && !document.getElementById(href.slice(1))),
    font400: document.fonts.check('400 16px Vazirmatn'),
    font800: document.fonts.check('800 16px Vazirmatn'),
    externalResources: performance.getEntriesByType('resource').map(entry => entry.name).filter(url => /^https?:/.test(url)),
  }));
  fs.writeFileSync(path.join(path.dirname(htmlPath), 'browser-report.json'), JSON.stringify(qa, null, 2) + '\n');
  if (qa.chapters !== 20 || qa.formulas !== 8 || qa.figures !== 23 || qa.brokenImages.length || qa.missingAnchors.length || qa.externalResources.length || !qa.font400 || !qa.font800) throw new Error(`Browser QA failed: ${JSON.stringify(qa)}`);
  console.log(`Browser QA: ${qa.chapters} sections, ${qa.formulas} formulas, ${qa.figures} figures, ${qa.images} images`);
} finally { await browser.close(); }
