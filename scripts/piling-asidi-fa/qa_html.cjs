#!/usr/bin/env node
/* Offline browser release QA for the standalone Persian HTML edition. */
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { pathToFileURL } = require('url');
const puppeteer = require('puppeteer');
const { chromiumLaunchOptions } = require('./chromium.cjs');

const root = path.resolve(__dirname, '../..');
const prod = path.join(root, 'content/livres/piling-asidi-fa/production');
const htmlPath = path.join(prod, 'piling-asidi-fa.html');
const buildReport = JSON.parse(fs.readFileSync(path.join(prod, 'qa/html-build.json'), 'utf8'));
const contentAudit = JSON.parse(fs.readFileSync(path.join(prod, 'qa/content-audit.json'), 'utf8'));
const sourcePayload = JSON.parse(fs.readFileSync(path.join(prod, 'sources.json'), 'utf8'));
const figureManifest = JSON.parse(fs.readFileSync(path.join(prod, 'images/figure-manifest.json'), 'utf8'));
const shots = '/tmp/piling-asidi-html-qa';
fs.mkdirSync(shots, { recursive: true });
const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));
const assert = (condition, message) => { if (!condition) throw new Error(message); };

(async () => {
  const actualSha = crypto.createHash('sha256').update(fs.readFileSync(htmlPath)).digest('hex');
  assert(actualSha === buildReport.sha256, 'HTML is stale relative to html-build.json');
  const launchOptions = await chromiumLaunchOptions();
  const browser = await puppeteer.launch(launchOptions);
  const page = await browser.newPage();
  const externalRequests = [], pageErrors = [], consoleErrors = [], failedRequests = [];
  page.on('request', request => { if (/^https?:/i.test(request.url())) externalRequests.push(request.url()); });
  page.on('pageerror', error => pageErrors.push(String(error)));
  page.on('console', message => { if (message.type() === 'error') consoleErrors.push(message.text()); });
  page.on('requestfailed', request => failedRequests.push({ url: request.url().slice(0, 160), error: request.failure()?.errorText }));
  await page.setOfflineMode(true);
  await page.setViewport({ width: 1440, height: 1000, deviceScaleFactor: 1 });
  await page.goto(pathToFileURL(htmlPath).href, { waitUntil: 'load', timeout: 120000 });
  await page.evaluate(async () => {
    for (const img of document.images) img.loading = 'eager';
    await document.fonts.ready;
    await Promise.all([...document.images].map(img => img.complete ? Promise.resolve() : new Promise((resolve, reject) => {
      img.addEventListener('load', resolve, { once: true });
      img.addEventListener('error', () => reject(new Error('Image failed: ' + img.alt)), { once: true });
    })));
  });

  const dom = await page.evaluate(() => {
    const ids = [...document.querySelectorAll('[id]')].map(el => el.id);
    const counts = ids.reduce((map, id) => map.set(id, (map.get(id) || 0) + 1), new Map());
    const duplicates = [...counts].filter(([, n]) => n > 1);
    const internal = [...document.querySelectorAll('a[href^="#"]')].map(a => a.getAttribute('href'));
    const missing = internal.filter(href => href.length > 1 && !document.getElementById(decodeURIComponent(href.slice(1))));
    return {
      lang: document.documentElement.lang,
      dir: document.documentElement.dir,
      title: document.title,
      chapters: document.querySelectorAll('section.chapter').length,
      blocks: document.querySelectorAll('.book-block').length,
      tables: document.querySelectorAll('main table').length,
      figures: document.querySelectorAll('figure.scientific-figure').length,
      images: [...document.images].map(img => ({ alt: img.alt.slice(0, 70), complete: img.complete, width: img.naturalWidth, height: img.naturalHeight, data: img.src.startsWith('data:image/') })),
      duplicateIds: duplicates,
      internalLinks: internal.length,
      missingTargets: missing,
      citationLinks: document.querySelectorAll('a[href^="#ref-"]').length,
      referenceItems: document.querySelectorAll('li[id^="ref-"]').length,
      externalAssets: document.querySelectorAll('script[src],link[rel="stylesheet"],img:not([src^="data:"])').length,
      fontLoaded: document.fonts.check('18px AcidWeb') && document.fonts.check('700 18px AcidWeb'),
      heroStats: [...document.querySelectorAll('.stats strong')].map(el => el.textContent.trim()),
      figureIndexLinks: document.querySelectorAll('#figure-index a[href^="#fig-"]').length,
      frontAuthorPosition: (() => {
        const legal = document.getElementById('legal-note'), author = document.getElementById('ch99');
        const guide = document.getElementById('reading-guide'), first = document.getElementById('ch00');
        return Boolean(legal && author && guide && first
          && (legal.compareDocumentPosition(author) & Node.DOCUMENT_POSITION_FOLLOWING)
          && (author.compareDocumentPosition(guide) & Node.DOCUMENT_POSITION_FOLLOWING)
          && (guide.compareDocumentPosition(first) & Node.DOCUMENT_POSITION_FOLLOWING));
      })(),
    };
  });
  assert(dom.lang === 'fa' && dom.dir === 'rtl', 'Document language/direction');
  assert(dom.chapters === buildReport.chapters && dom.blocks === buildReport.blocks, 'Chapter/block count mismatch');
  assert(dom.tables === contentAudit.tables + 1 && dom.figures === buildReport.figures, 'Table/figure count mismatch');
  assert(dom.images.length === buildReport.embedded_images && dom.images.every(img => img.complete && img.width > 0 && img.height > 0 && img.data), 'Embedded images failed');
  assert(dom.images.filter(img => img.width === 1800 && img.height === 1040).length === figureManifest.count, 'Scientific image dimensions');
  assert(dom.duplicateIds.length === 0 && dom.missingTargets.length === 0, 'Duplicate IDs or missing link targets');
  assert(dom.citationLinks === contentAudit.printed_citation_links && dom.referenceItems === sourcePayload.count, 'Citation/reference count mismatch');
  assert(dom.figureIndexLinks === figureManifest.count && dom.frontAuthorPosition, 'Figure index or front-author placement failed');
  assert(dom.externalAssets === 0 && dom.fontLoaded, 'Non-standalone asset or font failure');
  const fa = value => String(value).replace(/\d/g, digit => '۰۱۲۳۴۵۶۷۸۹'[digit]);
  const expectedHero = [buildReport.main_chapters, buildReport.formulas, buildReport.sources, buildReport.figures].map(fa).join('|');
  assert(dom.heroStats.join('|') === expectedHero, 'Hero statistics are stale: ' + dom.heroStats.join('|'));
  const pdfHref = await page.$eval('.pdf-link', a => a.getAttribute('href'));
  assert(fs.statSync(path.resolve(prod, pdfHref)).size > 1000000, 'PDF download target missing');
  const referenceLayout = await page.evaluate(() => {
    const item = document.getElementById('ref-103');
    const citation = item.querySelector(':scope > .ltr-item');
    const marker = item.querySelector(':scope > .persian-marker');
    const textNode = document.createTreeWalker(citation, NodeFilter.SHOW_TEXT).nextNode();
    const range = document.createRange();
    range.setStart(textNode, 0); range.setEnd(textNode, Math.min(20, textNode.length));
    const start = range.getBoundingClientRect(), box = citation.getBoundingClientRect(), number = marker.getBoundingClientRect();
    const iso = [...item.querySelectorAll('.item-extra span[dir="ltr"]')].find(el => el.textContent === '2026-12-12');
    return { display: getComputedStyle(citation).display, inlineRuns: [...citation.children].every(el => getComputedStyle(el).display === 'inline'), startLeft: start.left, boxLeft: box.left, markerLeft: number.left, boxRight: box.right, clipped: citation.scrollWidth > citation.clientWidth + 2, isoDate: iso?.textContent || '' };
  });
  assert(referenceLayout.display === 'block' && referenceLayout.inlineRuns && Math.abs(referenceLayout.startLeft - referenceLayout.boxLeft) < 2 && referenceLayout.markerLeft > referenceLayout.boxRight && !referenceLayout.clipped && referenceLayout.isoDate === '2026-12-12', 'LTR reference block/ISO date layout: ' + JSON.stringify(referenceLayout));

  async function layoutAudit(name, width, height, target = 'cover') {
    await page.setViewport({ width, height, deviceScaleFactor: 1 });
    await page.evaluate(id => {
      document.documentElement.style.scrollBehavior = 'auto';
      document.getElementById(id).scrollIntoView({ block: 'start' });
    }, target);
    await sleep(120);
    const result = await page.evaluate(() => {
      const de = document.documentElement;
      const viewportWidth = de.clientWidth;
      const visible = el => {
        const style = getComputedStyle(el), rect = el.getBoundingClientRect();
        return style.display !== 'none' && style.visibility !== 'hidden' && rect.width > 0 && rect.height > 0;
      };
      const controls = [...document.querySelectorAll('.topbar button,.topbar a')].filter(visible).map(el => {
        const r = el.getBoundingClientRect();
        return { id: el.id || el.className, x: r.x, right: r.right, y: r.y, bottom: r.bottom, width: r.width, height: r.height };
      });
      const controlOverflow = controls.filter(r => r.x < -1 || r.right > viewportWidth + 1);
      const controlOverlaps = [];
      for (let i = 0; i < controls.length; i++) for (let j = i + 1; j < controls.length; j++) {
        const a = controls[i], b = controls[j];
        const ox = Math.min(a.right, b.right) - Math.max(a.x, b.x);
        const oy = Math.min(a.bottom, b.bottom) - Math.max(a.y, b.y);
        if (ox > 2 && oy > 2) controlOverlaps.push([a.id, b.id, ox, oy]);
      }
      const clipped = [];
      for (const el of document.querySelectorAll('main p,main h1,main h2,main h3,main h4,main li,main figcaption,main .equation')) {
        if (!visible(el) || el.closest('.table-wrap')) continue;
        const style = getComputedStyle(el);
        if (el.scrollWidth > el.clientWidth + 3 && !['auto', 'scroll'].includes(style.overflowX)) {
          clipped.push({ id: el.closest('.book-block')?.id || el.id, tag: el.tagName, delta: el.scrollWidth - el.clientWidth, text: el.textContent.trim().slice(0, 100) });
        }
      }
      const tableOverflow = [...document.querySelectorAll('.table-wrap')].filter(el => el.getBoundingClientRect().width > viewportWidth + 1).length;
      const sidebar = document.getElementById('sidebar').getBoundingClientRect();
      const main = document.querySelector('main').getBoundingClientRect();
      const wide = matchMedia('(min-width:1320px)').matches;
      return {
        viewportWidth,
        scrollWidth: de.scrollWidth,
        horizontalOverflow: de.scrollWidth - viewportWidth,
        controlOverflow,
        controlOverlaps,
        clipped: clipped.slice(0, 20),
        clippedCount: clipped.length,
        tableOverflow,
        wide,
        tocButtonVisible: visible(document.getElementById('toc-open')),
        sidebarAriaHidden: document.getElementById('sidebar').getAttribute('aria-hidden'),
        sidebarMainOverlap: wide ? Math.max(0, Math.min(sidebar.right, main.right) - Math.max(sidebar.left, main.left)) : 0,
      };
    });
    assert(result.horizontalOverflow <= 1, `${name}/${target}: document horizontal overflow ${result.horizontalOverflow}`);
    assert(result.controlOverflow.length === 0 && result.controlOverlaps.length === 0, `${name}/${target}: topbar overflow/overlap`);
    assert(result.clippedCount === 0, `${name}/${target}: clipped text ${JSON.stringify(result.clipped)}`);
    assert(result.tableOverflow === 0, `${name}/${target}: table wrapper exceeds viewport`);
    assert(result.tocButtonVisible === !result.wide, `${name}: TOC button visibility does not match mode`);
    assert(result.sidebarMainOverlap <= 1, `${name}: pinned sidebar overlaps main`);
    return { name, width, height, target, ...result };
  }

  const layouts = [];
  for (const [name, width, height] of [
    ['narrow', 320, 700], ['mobile', 390, 844], ['tablet', 768, 1024],
    ['desktop', 1024, 768], ['wide', 1440, 1000],
  ]) {
    for (const target of ['cover', 'ch99', 'figure-index', 'ch13', 'ch16']) {
      layouts.push(await layoutAudit(name, width, height, target));
    }
  }
  await page.evaluate(() => { document.documentElement.style.scrollBehavior = ''; });

  // Mobile drawer, keyboard dismissal and in-drawer deep navigation.
  await page.setViewport({ width: 390, height: 844, deviceScaleFactor: 1 });
  await sleep(220); // allow the min-width:1320px media-query listener to synchronize
  await page.evaluate(() => scrollTo(0, 0));
  await page.click('#toc-open');
  await sleep(80);
  let drawer = await page.evaluate(() => ({
    open: document.getElementById('sidebar').classList.contains('open'),
    hidden: document.getElementById('sidebar').getAttribute('aria-hidden'),
    expanded: document.getElementById('toc-open').getAttribute('aria-expanded'),
    scrim: !document.getElementById('scrim').hidden,
    overflow: document.body.style.overflow,
    focus: document.activeElement.id,
  }));
  assert(drawer.open && drawer.hidden === 'false' && drawer.expanded === 'true' && drawer.scrim && drawer.overflow === 'hidden' && drawer.focus === 'toc-close', 'Drawer open state/focus');
  await page.keyboard.press('Escape');
  await sleep(80);
  assert(await page.$eval('#toc-open', el => el.getAttribute('aria-expanded') === 'false' && document.activeElement === el), 'Drawer Escape/focus return');
  await page.click('#toc-open');
  await sleep(280);
  const chapterGroup = '#toc-tree details[data-chapter="01"]';
  if (!await page.$eval(chapterGroup, el => el.open)) await page.click(chapterGroup + ' summary');
  await sleep(60);
  const tocLink = '#toc-tree a[href="#sec-1-1"]';
  await page.$eval(tocLink, el => el.scrollIntoView({ block: 'center' }));
  await sleep(80);
  const clickTarget = await page.$eval(tocLink, el => {
    const r = el.getBoundingClientRect();
    const at = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2);
    return { href: at?.closest('a')?.getAttribute('href'), open: document.getElementById('sidebar').classList.contains('open'), rect: r.toJSON() };
  });
  assert(clickTarget.open && clickTarget.href === '#sec-1-1', 'TOC link is not the physical click target: ' + JSON.stringify(clickTarget));
  await page.click(tocLink);
  await page.waitForFunction(() => location.hash === '#sec-1-1');
  await page.waitForFunction(() => {
    const r = document.getElementById('sec-1-1').getBoundingClientRect();
    return r.top >= document.getElementById('topbar').getBoundingClientRect().bottom - 1 && r.top < 220;
  }, { timeout: 15000 });
  const sectionPosition = await page.evaluate(() => ({
    top: document.getElementById('sec-1-1').getBoundingClientRect().top,
    topbar: document.getElementById('topbar').getBoundingClientRect().bottom,
    drawerOpen: document.getElementById('sidebar').classList.contains('open'),
  }));
  assert(!sectionPosition.drawerOpen && sectionPosition.top >= sectionPosition.topbar - 1 && sectionPosition.top < 220, 'TOC deep-link positioning: ' + JSON.stringify(sectionPosition));

  // A citation must resolve to the exact visible bibliography item.
  await page.$eval('a[href="#ref-27"]', el => el.scrollIntoView({ block: 'center' }));
  await sleep(700);
  await page.click('a[href="#ref-27"]');
  await page.waitForFunction(() => location.hash === '#ref-27');
  await page.waitForFunction(() => {
    const top = document.getElementById('ref-27').getBoundingClientRect().top;
    return top >= 55 && top < 260;
  }, { timeout: 15000 });
  const citationPosition = await page.evaluate(() => ({
    top: document.getElementById('ref-27').getBoundingClientRect().top,
    marker: document.getElementById('ref-27').querySelector('.persian-marker').textContent,
    targeted: document.getElementById('ref-27').matches(':target'),
  }));
  assert(citationPosition.top >= 55 && citationPosition.top < 260 && citationPosition.targeted && citationPosition.marker.includes('۲۷'), 'Citation deep link/target highlight');

  // Search keyboard shortcut, Persian/Arabic normalization, ZWNJ and result navigation.
  await page.keyboard.press('/');
  await sleep(100);
  assert(await page.$eval('#search-dialog', dialog => dialog.open && document.activeElement.id === 'search-input'), 'Search shortcut/focus');
  const searches = {};
  for (const query of ['ظرفیت بافری', 'ساليسيليك', 'چلنج تست', 'واژه‌ناموجودxyz']) {
    await page.$eval('#search-input', input => { input.value = ''; input.dispatchEvent(new Event('input', { bubbles: true })); });
    await page.type('#search-input', query);
    await sleep(260);
    searches[query] = await page.evaluate(() => ({
      count: document.querySelectorAll('#search-results .search-result').length,
      status: document.getElementById('search-status').textContent,
    }));
  }
  assert(searches['ظرفیت بافری'].count > 0 && searches['ساليسيليك'].count > 0 && searches['چلنج تست'].count > 0, 'Normalized search failed');
  assert(searches['واژه‌ناموجودxyz'].count === 0, 'No-result search state failed');
  for (const query of ['ساليسيليك', 'چلنج تست']) {
    await page.$eval('#search-input', input => { input.value = ''; input.dispatchEvent(new Event('input', { bubbles: true })); });
    await page.type('#search-input', query);
    await sleep(260);
    await page.click('#search-results .search-result');
    await page.waitForFunction(() => !document.getElementById('search-dialog').open && location.hash.startsWith('#b-'));
    await page.waitForFunction(() => {
      const top = document.getElementById(location.hash.slice(1)).getBoundingClientRect().top;
      return top >= 55 && top < 260;
    }, { timeout: 15000 });
    const hit = await page.evaluate(() => {
      const target = document.getElementById(location.hash.slice(1));
      return { top: target.getBoundingClientRect().top, text: target.textContent };
    });
    assert(hit.top >= 55 && hit.top < 260, 'Search result deep-link position');
    assert(query === 'ساليسيليك' ? hit.text.includes('سالیسیلیک') : /چلنج[‌ ]تست/.test(hit.text), 'Search result content mismatch');
    await page.keyboard.press('/');
    await sleep(80);
  }
  await page.click('#search-close');
  assert(await page.$eval('#search-dialog', dialog => !dialog.open), 'Search close button');

  // Font sizing, dark theme, print-from-dark overrides, progress and back-to-top.
  await page.click('[data-font="up"]');
  await page.click('[data-font="up"]');
  assert(await page.evaluate(() => getComputedStyle(document.body).fontSize === '19px' && document.querySelector('[data-font="reset"]').textContent === '۱۱۲٪'), 'Font increase');
  await page.click('[data-font="down"]');
  await page.click('[data-font="down"]');
  assert(await page.evaluate(() => getComputedStyle(document.body).fontSize === '17px' && document.querySelector('[data-font="reset"]').textContent === '۱۰۰٪'), 'Font return to 100% on mobile');
  await page.click('#theme-toggle');
  const dark = await page.evaluate(() => ({
    theme: document.documentElement.dataset.theme,
    pressed: document.getElementById('theme-toggle').getAttribute('aria-pressed'),
    background: getComputedStyle(document.body).backgroundColor,
    color: getComputedStyle(document.body).color,
  }));
  assert(dark.theme === 'dark' && dark.pressed === 'true' && dark.background === 'rgb(17, 27, 24)', 'Dark theme state');
  await page.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; document.getElementById('ch05').scrollIntoView(); });
  await sleep(100);
  await page.screenshot({ path: path.join(shots, 'mobile-dark-ch05.png') });
  await page.emulateMediaType('print');
  const print = await page.evaluate(() => ({
    ink: getComputedStyle(document.documentElement).getPropertyValue('--ink').trim(),
    bodyColor: getComputedStyle(document.body).color,
    bodyBg: getComputedStyle(document.body).backgroundColor,
    chromeHidden: ['.topbar', '.sidebar', '.search-dialog', '.back-top'].every(selector => getComputedStyle(document.querySelector(selector)).display === 'none'),
    tableMinWidth: getComputedStyle(document.querySelector('table')).minWidth,
  }));
  assert(print.ink === '#182b25' && print.bodyColor === 'rgb(24, 43, 37)' && print.bodyBg === 'rgb(255, 255, 255)' && print.chromeHidden && print.tableMinWidth === '0px', 'Print-from-dark CSS failed: ' + JSON.stringify(print));
  await page.emulateMediaType('screen');
  await page.click('#theme-toggle');
  await page.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; document.getElementById('ch08').scrollIntoView(); });
  await page.waitForFunction(() => {
    const max = document.documentElement.scrollHeight - innerHeight;
    const expected = max > 0 ? Math.min(100, scrollY / max * 100) : 0;
    const actual = parseFloat(document.getElementById('progress-bar').style.width);
    return document.getElementById('back-top').classList.contains('visible') && Math.abs(actual - expected) < 0.001;
  });
  const scrollState = await page.evaluate(() => ({ y: Math.round(scrollY), backTop: document.getElementById('back-top').classList.contains('visible'), progress: parseFloat(document.getElementById('progress-bar').style.width) }));
  assert(scrollState.y > 1000 && scrollState.backTop && scrollState.progress > 5, 'Scroll progress/back-top visibility');
  await page.evaluate(() => { document.documentElement.style.scrollBehavior = ''; });
  await page.click('#back-top');
  await page.waitForFunction(() => scrollY < 5, { timeout: 15000 });
  await sleep(120);
  assert(await page.evaluate(() => scrollY < 5 && document.querySelectorAll('#toc-tree a.active').length === 0), 'Back-to-top action/scrollspy reset');
  await page.screenshot({ path: path.join(shots, 'mobile-light-cover.png') });

  // Representative desktop/mobile visual evidence, including mixed-script blocks.
  await page.setViewport({ width: 1440, height: 1000, deviceScaleFactor: 1 });
  await sleep(150);
  await page.click('[data-font="up"]');
  await page.click('[data-font="reset"]');
  assert(await page.evaluate(() => getComputedStyle(document.body).fontSize === '18px' && document.querySelector('[data-font="reset"]').textContent === '۱۰۰٪'), 'Desktop font reset button');
  await page.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; scrollTo(0, 0); });
  await page.screenshot({ path: path.join(shots, 'wide-light-cover.png') });
  const mixedSamples = ['Cutibacterium acnes', '90.08 g/mol', 'Cosmetic Dermatology: Products and Procedures. 3rd ed.', 'α₀ = [HA] / Cₜ = 1 / (1 + 10^(pH − pKₐ))'];
  const sampleFiles = [];
  for (let i = 0; i < mixedSamples.length; i++) {
    const text = mixedSamples[i];
    const id = await page.evaluate(value => {
      const block = [...document.querySelectorAll('.book-block')].find(el => el.textContent.includes(value));
      if (!block) return '';
      block.scrollIntoView({ block: 'center' });
      return block.id;
    }, text);
    assert(id, 'Mixed-script sample not found: ' + text);
    await sleep(100);
    const filename = `mixed-${String(i + 1).padStart(2, '0')}.png`;
    await (await page.$('#' + id)).screenshot({ path: path.join(shots, filename) });
    sampleFiles.push(filename);
  }
  await page.setViewport({ width: 390, height: 844, deviceScaleFactor: 1 });
  await page.evaluate(() => document.getElementById('ch13').scrollIntoView());
  await sleep(100);
  await page.screenshot({ path: path.join(shots, 'mobile-workshop.png') });

  assert(externalRequests.length === 0, 'External requests in standalone HTML: ' + externalRequests.join(', '));
  assert(pageErrors.length === 0 && consoleErrors.length === 0, 'Browser JS/console errors: ' + [...pageErrors, ...consoleErrors].join(' | '));
  assert(failedRequests.length === 0, 'Failed requests: ' + JSON.stringify(failedRequests));
  const report = {
    status: 'pass',
    mode: 'file:// with Chromium offline mode',
    chromium_version: await browser.version(),
    html_sha256: actualSha,
    html_bytes: fs.statSync(htmlPath).size,
    dom,
    referenceLayout,
    layouts,
    drawer,
    sectionPosition,
    citationPosition,
    searches,
    fontControls: 'pass',
    dark,
    printFromDark: print,
    scrollState,
    mixedScriptSamples: sampleFiles,
    externalRequests,
    failedRequests,
    pageErrors,
    consoleErrors,
  };
  fs.writeFileSync(path.join(prod, 'qa/html-browser.json'), JSON.stringify(report, null, 2) + '\n');
  await browser.close();
  console.log(JSON.stringify({ status: report.status, layoutChecks: layouts.length, citationLinks: dom.citationLinks, images: dom.images.length, searches, printFromDark: print, externalRequests: externalRequests.length }, null, 2));
})().catch(async error => { console.error(error.stack || error); process.exit(1); });
