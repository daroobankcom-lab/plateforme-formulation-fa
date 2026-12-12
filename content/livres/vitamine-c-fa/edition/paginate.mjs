// Print the *same* DOM. Bind each heading to its measured leaf, then resolve TOC numbers.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import puppeteer from 'puppeteer';
import chrome from '@sparticuz/chromium';

const directory = path.dirname(fileURLToPath(import.meta.url));
const qa = process.argv[2];
const html = fs.readFileSync(path.join(qa, 'livre.html'), 'utf8');
const book = path.resolve(directory, '..');
const url = pathToFileURL(path.join(book, 'livre.html')).href;
const browser = await puppeteer.launch({executablePath: await chrome.executablePath(), args: chrome.args, headless: 'shell'});
try {
  const page = await browser.newPage();
  // Override only the in-memory HTML. No temporary file in the customer directory.
  await page.setRequestInterception(true);
  page.on('request', request => {
    if (request.url() === url) return request.respond({ contentType: 'text/html; charset=utf-8', body: html });
    if (request.url().startsWith('file:') || request.url().startsWith('data:')) return request.continue();
    request.abort();
  });
  await page.goto(url, {waitUntil:'load'});
  await page.evaluate(async () => {
    await document.fonts.ready;
    await Promise.all([...document.images].map(i => i.decode()));
  });
  const screens = [];
  for (const width of [390, 1280]) {
    await page.setViewport({width,height:925});
    const errors = await page.evaluate(() => [...document.querySelectorAll('main,section,nav,figure,p,td,th')]
      .filter(e => e.scrollWidth > e.clientWidth+2).map(e => e.outerHTML.slice(0,100)));
    screens.push({width,errors});
    await page.evaluate(() => document.querySelector('.part01').scrollIntoView());
    await page.screenshot({path:path.join(qa, `screen-${width}.png`)});
  }
  await page.emulateMediaType('print');
  // SVG files are trusted, local, author-drawn figures. Use the document font in print.
  const svg = Object.fromEntries(fs.readdirSync(path.join(book,'images/svg')).filter(f=>f.endsWith('.svg'))
    .map(f=>['images/svg/'+f,fs.readFileSync(path.join(book,'images/svg',f),'utf8')]));
  const layout = await page.evaluate(async svg => {
    const $ = sel => [...document.querySelectorAll(sel)];
    const fa = n => String(n).replace(/\d/g,d=>'۰۱۲۳۴۵۶۷۸۹'[d]);
    const text = () => $('section').map(e=>e.textContent).join('').replace(/\s+/g,'');
    const original = text();
    for (const a of $('a[href^="#"]')) if (!document.querySelector(a.hash)) throw Error('Missing target: '+a.hash);
    const stats = {words:$('section').map(x=>x.innerText).join('\n').split(/\s+/).filter(x=>/[\p{L}\p{N}]/u.test(x)).length,
      tables:$('table').length, figures:$('figure img[src$=".svg"]').length, photos:$('figure:not(.portrait) img[src$=".jpg"]').length,
      chapters:$('section h1').filter(x=>x.innerText.startsWith('فصل ')).length, sections:$('section h2').length,
      appendices:$('section h2').filter(x=>x.innerText.startsWith('پیوست ')).length, recipes:$('table.recipe').length};
    for (const i of $('img[src$=".svg"]')) i.outerHTML = svg[i.getAttribute('src')];
    await document.fonts.ready;
    const source = text();
    const main = document.querySelector('main');
    const contents = $('nav');
    const limit = 246*96/25.4;
    const snapshots = [];
    // Minimise ragged pages over the entire chapter, without scaling, extra pages or
    // artificial spacers. Do not split a paragraph, figure, table or bibliography entry.
    for (const part of $('.part')) {
      const nodes = [...part.children];
      const gap = parseFloat(getComputedStyle(part).rowGap);
      const sizes = nodes.map(x => x.getBoundingClientRect().height + parseFloat(getComputedStyle(x).marginBottom));
      const count = nodes.length;
      const cost = Array(count+1).fill(Infinity), end = [];
      cost[count]=0;
      for(let i=count-1;i>=0;--i){
        let height=0;
        for (let j=i;j<count;++j){
          height+=sizes[j]+(j===i?0:gap);
          if(height>limit)break;
          if(nodes[j].matches('h1,h2,h3') || (nodes[j].matches('.major') && nodes[j+1]?.matches('.sub')))continue;
          const tail = (limit-height)/limit;
          const score = 100+tail**2*(j===count-1?.55:1)+cost[j+1];
          if(score<cost[i]){cost[i]=score;end[i]=j+1;}
        }
      }
      if(!Number.isFinite(cost[0])) throw Error('Oversize block: '+nodes.filter((n,i)=>sizes[i]>limit || n.matches('h2') && sizes[i]+sizes[i+1]+gap>limit).map(e=>e.innerText.slice(0,65)));
      snapshots.push({part,nodes,end,title:nodes[0].innerText});
    }
    const pages=[{title:'جلد'}],outline=[],targets={cover:1},anchors=[];
    for (const {part,nodes,end,title} of snapshots){
      for(let i=0;i<nodes.length;i=end[i]){
        const leaf=document.createElement('div');leaf.className='leaf';
        const n=pages.length+1;
        const section=document.createElement(part===contents[0]?'nav':'section');
        section.className=part.className.replace('part ', '')+' flow';
        const groups=nodes.slice(i,end[i]);
        for(const item of groups){
          if(item.id)targets[item.id]=n;
          if(item.matches('h1,h2'))outline.push([+item.tagName[1],item.textContent,n]);
          section.append(item);
        }
        leaf.innerHTML=`<header><span></span><b>داروبانک</b></header><footer><a href="#contents">فهرست مطالب</a><span>ویتامین C و فرم‌های پایدار آن</span><b>${fa(n)}</b></footer>`;
        leaf.querySelector('header span').textContent=title;
        leaf.insertBefore(section,leaf.lastChild);
        main.append(leaf);
        pages.push({title});
      }
      part.remove();
    }
    if(text()!==source)throw Error('Print content differs from source');
    for(const a of $('.toc'))a.querySelector('b').textContent=fa(targets[a.hash.slice(1)]);
    for(const [i,leaf] of $('.leaf').entries()){
      const box = leaf.getBoundingClientRect();
      const body = leaf.querySelector('.flow');
      const r = body.getBoundingClientRect();
      const record = pages[i+1];
      record.ratio=+(r.height/limit).toFixed(3);
      record.words=body.innerText.split(/\s+/).length;
      const errors = [...body.querySelectorAll('p,td,th,table,div,figcaption,figure,h1,h2,h3')].filter(e => {
        const t=e.getBoundingClientRect();return t.left<r.left-1||t.right>r.right+1||e.scrollWidth>e.clientWidth+2;
      });
      if(r.height>limit+1 || errors.length) throw Error('Overflow on '+(i+2)+' ('+r.height+'): '+errors.map(x=>x.outerHTML.slice(0,80)));
      for(const a of leaf.querySelectorAll('a'))anchors.push([i+2,a.getAttribute('href')]);
      for(const node of body.querySelectorAll('svg text')){
        const b=node.getBoundingClientRect(),v=node.closest('svg').getBoundingClientRect();
        if(b.left<v.left-1||b.right>v.right+1||b.top<v.top-1||b.bottom>v.bottom+1)throw Error('Outside figure: '+node.textContent);
      }
    }
    return {pages,outline,targets,anchors,stats,textLength:original.length};
  },svg);
  fs.writeFileSync(path.join(qa,'layout.json'), JSON.stringify({...layout,screens}));
  if (screens.some(s=>s.errors.length)) throw Error('Screen overflow: '+JSON.stringify(screens).slice(0,400));
  await page.pdf({path:path.join(qa,'print.pdf'), preferCSSPageSize:true, printBackground:true, tagged:true, timeout:180000});
} finally { await browser.close(); }
