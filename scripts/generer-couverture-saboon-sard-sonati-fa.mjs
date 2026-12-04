#!/usr/bin/env node
/** Compose the A4 Persian cover from the text-free base, without invoking shared book generators. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import puppeteer from 'puppeteer-core';
import chromium from '@sparticuz/chromium';

const repo = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const dir = path.join(repo, 'content/livres/saboon-sard-sonati-fa');
const basePath = path.join(dir, 'images/couverture/couverture-base-saboon-sard-sonati-fa.jpg');
const outputPath = path.join(dir, 'images/couverture/couverture-saboon-sard-sonati-fa.jpg');
const image = fs.readFileSync(basePath).toString('base64');
const font = (weight) => fs.readFileSync(path.join(repo, `node_modules/@fontsource/vazirmatn/files/vazirmatn-arabic-${weight}-normal.woff2`)).toString('base64');
const html = `<!doctype html><html lang="fa" dir="rtl"><meta charset="utf-8"><style>
@font-face{font-family:Vazirmatn;src:url(data:font/woff2;base64,${font(400)}) format('woff2');font-weight:400}
@font-face{font-family:Vazirmatn;src:url(data:font/woff2;base64,${font(800)}) format('woff2');font-weight:700 900}
*{box-sizing:border-box}html,body{margin:0;width:1240px;height:1754px;overflow:hidden}body{font-family:Vazirmatn,Tahoma,sans-serif;background:#203b33;color:#fff}
.cover{position:relative;width:100%;height:100%;overflow:hidden;background:#203b33}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 65%;filter:saturate(.78) contrast(1.035)}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,45,37,.98) 0%,rgba(22,49,41,.96) 29%,rgba(22,49,41,.81) 47%,rgba(22,49,41,.16) 68%,rgba(17,40,34,.10) 85%,rgba(17,40,34,.36) 100%)}
.rule{position:absolute;right:82px;top:90px;width:112px;height:7px;background:#c8a765;border-radius:5px}
.series{position:absolute;right:82px;top:128px;font-size:29px;color:#eee5d4}
.mark{position:absolute;left:72px;top:92px;border:1px solid rgba(255,255,255,.50);padding:12px 20px;border-radius:50px;color:#f4eee4;font-size:21px}
.title{position:absolute;right:78px;top:236px;width:1084px;font-size:82px;line-height:1.45;font-weight:800;letter-spacing:-.035em;text-shadow:0 3px 20px rgba(0,0,0,.20)}
.subtitle{position:absolute;right:84px;top:508px;width:1020px;font-size:29px;line-height:1.95;color:#f5efe5}
.author{position:absolute;right:82px;top:708px;padding:18px 28px;border-right:4px solid #c8a765;background:rgba(22,48,40,.69);backdrop-filter:blur(5px);font-size:33px;line-height:1.65}
.author small{display:block;font-size:22px;color:#eee4d2}
.note{position:absolute;right:64px;left:64px;bottom:55px;padding:14px 22px;background:rgba(247,243,234,.94);color:#203b33;border-radius:7px;font-size:20px;text-align:center;border:1px solid rgba(200,167,101,.8)}
</style><body><div class="cover"><img class="bg" src="data:image/jpeg;base64,${image}" alt=""><div class="shade"></div><div class="rule"></div><div class="series">مجموعهٔ فرمولاسیون و بهداشت · جلد ۲۹</div><div class="mark">نسخهٔ بازبینی علمی · ۲۰۲۶</div><div class="title">صابون سرد<br>و صابون سنتی</div><div class="subtitle">آموزش ایمن: از محاسبهٔ SAP و قلیا تا کنترل کیفیت، برچسب و مسیر مسئولانهٔ عرضه</div><div class="author">دکتر آریا مرادخانی<small>داروساز، متخصص لوازم آرایشی و بهداشتی</small></div><div class="note">پنج فرمول آموزشی · ساخته و آزمون نشده · برای مصرف یا فروش تأیید نشده</div></div></body></html>`;

const browser = await puppeteer.launch({ executablePath: await chromium.executablePath(), args: chromium.args, headless: true });
try {
  const page = await browser.newPage();
  await page.setViewport({ width: 1240, height: 1754, deviceScaleFactor: 1 });
  await page.setContent(html, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const overflow = await page.evaluate(() => [...document.querySelectorAll('.title,.subtitle,.author,.note,.series,.mark')].filter((el) => {
    const r = el.getBoundingClientRect();
    return r.left < 0 || r.top < 0 || r.right > innerWidth || r.bottom > innerHeight;
  }).map((el) => el.className));
  if (overflow.length) throw new Error(`Cover overflow: ${overflow.join(', ')}`);
  await page.screenshot({ path: outputPath, type: 'jpeg', quality: 95 });
  console.log(`A4 cover written: ${path.relative(repo, outputPath)}`);
} finally {
  await browser.close();
}
