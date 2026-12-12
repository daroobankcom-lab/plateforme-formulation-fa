// Local HTML only. Supply a QA directory, never the path of the published PDF.
import { mkdir, writeFile } from 'node:fs/promises';
import { resolve } from 'node:path';
import chromium from '@sparticuz/chromium';
import puppeteer from 'puppeteer';
const qa = resolve(process.argv[2]);
await mkdir(qa, { recursive: true });
const browser = await puppeteer.launch({
  headless: 'shell', args: chromium.args,
  executablePath: process.env.CHROME || await chromium.executablePath(),
});
try {
  const page = await browser.newPage();
  await page.goto(new URL('../livre.html', import.meta.url).href);
  for (const [width, media] of [[390,'screen'], [1280,'screen'], [620,'print']]) {
    await page.setViewport({ width, height: 900 });
    await page.emulateMediaType(media);
    const info = await page.evaluate(async () => {
      await document.fonts.ready;
      const all = sel => Array.from(document.querySelectorAll(sel));
      const overflow = all('p,td,th,h1,h2,blockquote,main,figcaption,tr').filter(el=>el.clientWidth && el.scrollWidth>el.clientWidth+1);
      const labels = all('svg text').filter(el=>{
        const { x, y, width, height } = el.getBBox();
        const v = el.ownerSVGElement.viewBox.baseVal;
        return x < 0 || y < 0 || x+width > v.width || y+height > v.height;
      });
      return {
        width: document.documentElement.scrollWidth,
        overflow: [...overflow,...labels].map(el=>el.textContent.slice(0,80)),
        images: all('img').filter(el=>!el.naturalWidth).map(el=>el.src),
        fonts: [...document.fonts].map(f=>[f.family, f.status]),
      };
    });
    console.log(media, width, info);
    if (info.overflow.length || info.width > width+1 || info.images.length) throw Error('Layout or resource error');
  }
  const sections = await page.$$eval('article, nav', nodes => nodes.map(el=>({
    id: el.id, title: el.querySelector('h1').textContent,
    topics: [...el.querySelectorAll('h2')].map(h=>h.textContent),
  })));
  await writeFile(resolve(qa,'sections.json'),JSON.stringify(sections));
  await page.pdf({ path: resolve(qa, 'print.pdf'), preferCSSPageSize: true, printBackground: true,
    tagged:true, outline:true, timeout:180000 });
} finally {
  await browser.close();
}
