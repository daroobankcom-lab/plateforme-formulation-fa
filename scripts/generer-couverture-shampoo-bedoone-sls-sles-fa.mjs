#!/usr/bin/env node
/** Compose the A4 Persian cover for «شامپوی بدون SLS و SLES» with original vector artwork (micelle motif), no shared book generators. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import puppeteer from 'puppeteer-core';
import chromium from '@sparticuz/chromium';

const repo = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const dir = path.join(repo, 'content/livres/shampoo-bedoone-sls-sles-fa');
const outputPath = path.join(dir, 'images/couverture/couverture-shampoo-bedoone-sls-sles-fa.jpg');
const font = (weight) => fs.readFileSync(path.join(repo, `public/fonts/vazirmatn-${weight}.woff2`)).toString('base64');

/* میسل: ۳۶ مولکول سورفکتانت شعاعی دور هستهٔ روغنی */
const micelle = (() => {
  const cx = 620, cy = 1148, R = 258, n = 36;
  const parts = [];
  parts.push(`<circle cx="${cx}" cy="${cy}" r="${R - 66}" fill="rgba(143,212,200,.14)"/>`);
  parts.push(`<circle cx="${cx}" cy="${cy}" r="${R - 66}" fill="none" stroke="rgba(143,212,200,.35)" stroke-width="2"/>`);
  for (let i = 0; i < 5; i++) {
    const a = (i / 5) * Math.PI * 2 + 0.4;
    parts.push(`<circle cx="${cx + Math.cos(a) * 74}" cy="${cy + Math.sin(a) * 74}" r="13" fill="rgba(232,246,242,.55)"/>`);
  }
  for (let i = 0; i < n; i++) {
    const a = (i / n) * Math.PI * 2;
    const hx = cx + Math.cos(a) * R, hy = cy + Math.sin(a) * R;
    const tx = cx + Math.cos(a) * (R - 58), ty = cy + Math.sin(a) * (R - 58);
    const bend = 0.62;
    const mx = cx + Math.cos(a) * (R - 30) + Math.cos(a + Math.PI / 2) * 7 * bend;
    const my = cy + Math.sin(a) * (R - 30) + Math.sin(a + Math.PI / 2) * 7 * bend;
    parts.push(`<path d="M${hx.toFixed(1)} ${hy.toFixed(1)} Q${mx.toFixed(1)} ${my.toFixed(1)} ${tx.toFixed(1)} ${ty.toFixed(1)}" fill="none" stroke="#8fd4c8" stroke-width="3.2" stroke-linecap="round"/>`);
    parts.push(`<circle cx="${hx.toFixed(1)}" cy="${hy.toFixed(1)}" r="9.5" fill="#eef8f5"/>`);
  }
  parts.push(`<circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="rgba(232,246,242,.28)" stroke-width="1.5" stroke-dasharray="3 9"/>`);
  return parts.join('');
})();

/* موج‌های شوینده */
const waves = `
<path d="M60 1516 Q320 1444 580 1508 T1180 1494" fill="none" stroke="rgba(200,167,101,.55)" stroke-width="3"/>
<path d="M60 1556 Q320 1484 580 1548 T1180 1534" fill="none" stroke="rgba(143,212,200,.45)" stroke-width="2.5"/>
<path d="M60 1596 Q320 1524 580 1588 T1180 1574" fill="none" stroke="rgba(143,212,200,.25)" stroke-width="2"/>`;

/* مولکول هگزاغلی (نماد شیمی) */
const hex = (() => {
  const cx = 158, cy = 452, r = 58;
  const pts = [];
  for (let i = 0; i < 6; i++) {
    const a = (i / 6) * Math.PI * 2 - Math.PI / 2;
    pts.push(`${(cx + Math.cos(a) * r).toFixed(1)},${(cy + Math.sin(a) * r).toFixed(1)}`);
  }
  return `<polygon points="${pts.join(' ')}" fill="none" stroke="rgba(200,167,101,.7)" stroke-width="4"/>
  <circle cx="${cx}" cy="${cy - r}" r="7" fill="#c8a765"/>
  <line x1="${cx + r * 0.87}" y1="${cy + r * 0.5}" x2="${cx + r * 1.55}" y2="${cy + r * 0.9}" stroke="rgba(200,167,101,.7)" stroke-width="4"/>
  <circle cx="${cx + r * 1.65}" cy="${cy + r * 0.96}" r="7" fill="#c8a765"/>`;
})();

const html = `<!doctype html><html lang="fa" dir="rtl"><meta charset="utf-8"><style>
@font-face{font-family:Vazirmatn;src:url(data:font/woff2;base64,${font(400)}) format('woff2');font-weight:400}
@font-face{font-family:Vazirmatn;src:url(data:font/woff2;base64,${font(800)}) format('woff2');font-weight:700 900}
*{box-sizing:border-box}html,body{margin:0;width:1240px;height:1754px;overflow:hidden}body{font-family:Vazirmatn,Tahoma,sans-serif;background:#0e2f38;color:#fff}
.cover{position:relative;width:100%;height:100%;overflow:hidden;background:linear-gradient(165deg,#0b2831 0%,#123b46 46%,#0e2f38 100%)}
.rule{position:absolute;right:82px;top:90px;width:112px;height:7px;background:#c8a765;border-radius:5px}
.series{position:absolute;right:82px;top:128px;font-size:29px;color:#dcebe7;white-space:nowrap}
.mark{position:absolute;left:72px;top:92px;border:1px solid rgba(255,255,255,.50);padding:12px 20px;border-radius:50px;color:#f4eee4;font-size:21px}
.title{position:absolute;right:78px;top:230px;width:1084px;font-size:82px;line-height:1.4;font-weight:800;letter-spacing:-.035em;text-shadow:0 3px 22px rgba(0,0,0,.28)}
.title em{font-style:normal;color:#c8a765}
.subtitle{position:absolute;right:84px;top:500px;width:1030px;font-size:30px;line-height:1.95;color:#e9f2ef}
.author{position:absolute;right:82px;top:668px;padding:18px 28px;border-right:4px solid #c8a765;background:rgba(9,40,49,.72);backdrop-filter:blur(5px);font-size:33px;line-height:1.65}
.author small{display:block;font-size:22px;color:#cfe3de}
.stat{position:absolute;left:82px;top:668px;padding:16px 26px;border:1px solid rgba(200,167,101,.55);border-radius:12px;background:rgba(9,40,49,.55);font-size:23px;color:#f0e7d3;line-height:1.8;text-align:center}
.stat b{display:block;font-size:30px;color:#c8a765}
.note{position:absolute;right:64px;left:64px;bottom:55px;padding:14px 22px;background:rgba(240,246,244,.95);color:#0e2f38;border-radius:7px;font-size:21px;text-align:center;border:1px solid rgba(200,167,101,.85);font-weight:700}
</style><body><div class="cover"><svg style="position:absolute;inset:0" viewBox="0 0 1240 1754" aria-hidden="true">
<defs><radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop stop-color="rgba(143,212,200,.22)"/><stop offset="1" stop-color="rgba(143,212,200,0)"/></radialGradient></defs>
<circle cx="620" cy="1148" r="430" fill="url(#glow)"/>
${micelle}
${waves}
${hex}
</svg><div class="rule"></div><div class="series">مجموعهٔ فرمولاسیون و بهداشت · مراقبت از مو</div><div class="mark">ویرایش جامع تخصصی · ۲۰۲۶</div>
<div class="title">شامپوی بدون<br><em>SLS و SLES</em></div>
<div class="subtitle">شیمی سورفکتانت‌ها، طراحی سامانه‌های شوینده ملایم، فرمولاسیون و کنترل کیفیت</div>
<div class="author">دکتر آریا مرادخانی</div>
<div class="stat"><b>۲۰ فرمول</b>جمع ۱۰۰٪ · پروتکل QC · مقررات برچسب</div>
<div class="note">طراحی علمی · بدون ادعای درمانی · داده‌ها با منبع و تاریخ بازبینی</div></div></body></html>`;

const browser = await puppeteer.launch({ executablePath: await chromium.executablePath(), args: chromium.args, headless: true });
try {
  const page = await browser.newPage();
  await page.setViewport({ width: 1240, height: 1754, deviceScaleFactor: 1 });
  await page.setContent(html, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const overflow = await page.evaluate(() => [...document.querySelectorAll('.title,.subtitle,.author,.note,.series,.mark,.stat')].filter((el) => {
    const r = el.getBoundingClientRect();
    return r.left < 0 || r.top < 0 || r.right > innerWidth || r.bottom > innerHeight;
  }).map((el) => el.className));
  if (overflow.length) throw new Error(`Cover overflow: ${overflow.join(', ')}`);
  fs.mkdirSync(path.dirname(outputPath), { recursive: true });
  await page.screenshot({ path: outputPath, type: 'jpeg', quality: 95 });
  console.log(`A4 cover written: ${path.relative(repo, outputPath)}`);
} finally {
  await browser.close();
}
