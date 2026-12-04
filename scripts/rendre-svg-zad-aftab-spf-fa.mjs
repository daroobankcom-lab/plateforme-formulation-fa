#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import puppeteer from 'puppeteer-core';
import chromium from '@sparticuz/chromium';
const repo=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const root=path.join(repo,'content/livres/zad-aftab-spf-fa/images/svg');
const out=process.argv[2]||'/tmp/zad-aftab-svg-review';
fs.mkdirSync(out,{recursive:true});
const files=fs.readdirSync(root).filter(x=>x.endsWith('.svg')).sort();
const cards=files.map(file=>{const data=fs.readFileSync(path.join(root,file)).toString('base64');return `<section><h2>${file}</h2><a href="${file}.png"><img src="data:image/svg+xml;base64,${data}"></a></section>`}).join('');
const html=`<!doctype html><meta charset="utf-8"><style>body{font-family:Arial;background:#dfe5e8;margin:20px}main{display:grid;grid-template-columns:repeat(2,1fr);gap:20px}section{background:white;padding:10px;break-inside:avoid}h2{font-size:15px}img{width:100%;display:block}@media print{body{margin:0}main{gap:8px}section{padding:5px}}</style><main>${cards}</main>`;
const browser=await puppeteer.launch({executablePath:await chromium.executablePath(),args:chromium.args,headless:true});
try{const page=await browser.newPage();await page.setViewport({width:1400,height:1000,deviceScaleFactor:1});await page.setContent(html,{waitUntil:'load'});await page.evaluate(()=>document.fonts.ready);await page.screenshot({path:path.join(out,'contact-sheet.png'),fullPage:true});await page.pdf({path:path.join(out,'contact-sheet.pdf'),printBackground:true,format:'A4'});for(const file of files){await page.goto(`file://${path.join(root,file)}`,{waitUntil:'load'});await page.setViewport({width:1200,height:675,deviceScaleFactor:1});await page.screenshot({path:path.join(out,file.replace('.svg','.png'))});}console.log(JSON.stringify({count:files.length,out}));}finally{await browser.close()}
