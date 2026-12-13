const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer');
const { chromiumLaunchOptions } = require('./chromium.cjs');

(async () => {
  const root = path.resolve(__dirname, '../..');
  const srcDir = path.join(root, 'content/livres/piling-asidi-fa/production/images/svg');
  const outDir = path.join(root, 'content/livres/piling-asidi-fa/production/images/figures');
  const fontRegular = path.join(root, 'content/livres/piling-asidi-fa/production/fonts/source/Vazirmatn-Regular.ttf');
  const fontBold = path.join(root, 'content/livres/piling-asidi-fa/production/fonts/source/Vazirmatn-Bold.ttf');
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await puppeteer.launch(await chromiumLaunchOptions());
  const page = await browser.newPage();
  await page.setViewport({ width: 900, height: 520, deviceScaleFactor: 2 });
  const fontCss = `<style>
    @font-face{font-family:AcidFigure;src:url('file://${fontRegular}') format('truetype');font-weight:400}
    @font-face{font-family:AcidFigure;src:url('file://${fontBold}') format('truetype');font-weight:700}
    html,body{margin:0;width:900px;height:520px;overflow:hidden;background:#faf7f2}
    svg{display:block;width:900px;height:520px;font-family:AcidFigure,sans-serif}
  </style>`;
  const errors = [];
  const files = fs.readdirSync(srcDir).filter(f => f.endsWith('.svg')).sort();
  for (const file of files) {
    const svg = fs.readFileSync(path.join(srcDir, file), 'utf8');
    await page.setContent('<!doctype html><html dir="rtl"><head><meta charset="utf-8">' + fontCss + '</head><body>' + svg + '</body></html>', { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    const overflow = await page.evaluate(() => {
      const svg = document.querySelector('svg');
      const box = svg.getBoundingClientRect();
      const texts = [...svg.querySelectorAll('text')];
      const problems = [];
      const boxes = texts.map(el => ({el, b: el.getBBox()}));
      for (const {el, b} of boxes) {
        if (b.x < -0.5 || b.y < -0.5 || b.x + b.width > 900.5 || b.y + b.height > 520.5 || !Number.isFinite(b.width)) {
          problems.push('page: ' + el.textContent);
        }
        if (el.dataset.fit) {
          const [x, y, w, h] = el.dataset.fit.split(',').map(Number);
          if (b.x < x - 1 || b.y < y - 1 || b.x + b.width > x + w + 1 || b.y + b.height > y + h + 1) {
            problems.push(`fit(${Math.round(b.x)},${Math.round(b.y)},${Math.round(b.width)},${Math.round(b.height)} vs ${x},${y},${w},${h}): ` + el.textContent);
          }
        }
      }
      for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
        const a = boxes[i].b, b = boxes[j].b;
        const ox = Math.min(a.x + a.width, b.x + b.width) - Math.max(a.x, b.x);
        const oy = Math.min(a.y + a.height, b.y + b.height) - Math.max(a.y, b.y);
        if (ox > 3 && oy > 3) problems.push(`collision(${Math.round(ox)}×${Math.round(oy)}): ` + boxes[i].el.textContent + ' <> ' + boxes[j].el.textContent);
      }
      return problems;
    });
    if (overflow.length) errors.push(file + ': ' + JSON.stringify(overflow));
    await page.screenshot({ path: path.join(outDir, file.replace(/\.svg$/, '.png')), type: 'png' });
  }
  await browser.close();
  if (errors.length) throw new Error('SVG text overflow:\n' + errors.join('\n'));
  console.log(`Rendered ${files.length} figures at 1800×1040.`);
})().catch(err => { console.error(err); process.exit(1); });
