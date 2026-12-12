// Browser typesetting: paginated HTML is also the document printed to PDF.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import chromium from '@sparticuz/chromium';
import puppeteer from 'puppeteer';

const dir = path.resolve(process.argv[2]);
const file = name => path.join(dir,name);
const executablePath = process.env.CHROME_PATH || await chromium.executablePath();
const browser = await puppeteer.launch({executablePath, args:chromium.args, headless:true});
try {
  const page = await browser.newPage();
  const ready = () => page.evaluate(async () => {
    await document.fonts.ready;
    await Promise.all([...document.images].filter(i => i.hasAttribute("src")).map(i => i.decode()));
  });
  const open = async name => {
    await page.goto(pathToFileURL(file(name)).href, {waitUntil:'load',timeout:120000});
    await ready();
  };
  await page.setViewport({width:1248,height:1765,deviceScaleFactor:1.5});
  await open('cover.html');
  await page.screenshot({path:file('cover.jpg'),quality:96,type:'jpeg'});
  await page.setViewport({width:1300,height:1250});
  await page.emulateMediaType('print');
  await open('body.html');
  const cover = fs.readFileSync(file('cover.jpg')).toString('base64');
  const result = await page.evaluate(async image => {
    const $$ = s => [...document.querySelectorAll(s)];
    const persian = n => String(n).replace(/\d/g, d=>'۰۱۲۳۴۵۶۷۸۹'[d]);
    const content = document.querySelector('main');
    const cover = document.querySelector('.cover img');
    cover.src='data:image/jpeg;base64,'+image;
    await cover.decode();
    const container = document.querySelector('#measure');
    const probe = document.createElement('div');
    probe.className='content';
    content.append(probe);
    const max = probe.getBoundingClientRect().height - 1;
    probe.remove();
    // Cache every height in a single layout pass; exclude collapsing margins via flow-root.
    const groups = $$('#measure>section').map(section=>({
      id: section.id, title: section.querySelector('h1').textContent,
      blocks: [...section.children].map(node=>({node, h: node.getBoundingClientRect().height,
        keep: !!node.firstElementChild?.matches('h1,h2,h3'),
        start: !!node.firstElementChild?.matches('.formula') }))
    }));
    let number=1;
    for(const {id,title,blocks} of groups){
      // Shortest number of pages subject to intact paragraphs, figures, entries and tables;
      // among close fits balance gaps and avoid short tails.
      const N=blocks.length, cost=Array(N+1).fill(Infinity), next=[];
      cost[N]=0;
      for(let i=N-1;i>=0;i--){
        let h=0;
        for(let j=i;j<N;j++){
          h+=blocks[j].h;
          if(h>max)break;
          if(blocks[j].keep)continue;
          const free=(max-h)/max;
          const score=2+free*free+(free>.5?1:0)+cost[j+1]-(blocks[j+1]?.start ? .05 : 0);
          if(score<cost[i]){cost[i]=score;next[i]=j+1;}
        }
      }
      if(!Number.isFinite(cost[0])){
        const largest=blocks.reduce((a,b)=>a.h>b.h?a:b);
        throw new Error(`Block too tall ${id} ${largest.h.toFixed(1)} / ${max}: ${largest.node.innerText.slice(0,100)}`);
      }
      for(let i=0;i<N;i=next[i]){
        number++;
        const section=document.createElement('section');section.className='sheet';
        section.dataset.section=id;section.dataset.page=number;
        if(!i)section.id=id;
        section.innerHTML=`<header><b>عطر و ادکلن</b><span></span></header><div class="content"></div><footer><a href="#contents">فهرست</a><span>دکتر آریا مرادخانی</span><b>${persian(number)}</b></footer>`;
        section.querySelector('header span').textContent=title;
        section.querySelector('.content').append(...blocks.slice(i,next[i]).map(b=>b.node));
        content.append(section);
      }
    }
    container.remove();
    for(const item of $$('a[data-target]')){
      item.lastElementChild.textContent=persian(document.getElementById(item.dataset.target).closest('.sheet').dataset.page);
    }
    return '<!doctype html>\n'+document.documentElement.outerHTML;
  },cover);
  fs.writeFileSync(file('livre.html'),result);
  await open('livre.html');
  const browserQA = await page.evaluate(()=>{
    const sheets=[...document.querySelectorAll('section.sheet')];
    const errors=[], bookmarks=[[1,document.title,1]], links=[], heights=[];
    const ids=[...document.querySelectorAll('[id]')].map(el=>el.id);
    if (ids.length!==new Set(ids).size)errors.push('duplicate id');
    for(const [i,sheet] of sheets.entries()){
      if(!i)continue;
      const c=sheet.querySelector('.content');
      const bounds=c.getBoundingClientRect();
      const end=c.lastElementChild.getBoundingClientRect().bottom;
      heights.push(+((end-bounds.y)/bounds.height).toFixed(3));
      for(const el of c.querySelectorAll('div,p,td,th,tr,table,figure,svg,img,h1,h2,h3,bdi')){
        const r=el.getBoundingClientRect();
        if(r.bottom>bounds.bottom+.5 || r.x<bounds.x-1 || r.right>bounds.right+1 || el.scrollWidth>el.clientWidth+2 && el.clientWidth){
          errors.push([i+1,el.tagName,el.className,el.textContent.slice(0,45),r.x,r.right,r.bottom-bounds.bottom]);
        }
      }
      for(const el of c.querySelectorAll('h1,h2'))bookmarks.push([el.tagName==='H1'?1:2,el.textContent.trim(),i+1]);
      for(const link of sheet.querySelectorAll('a')){
        const href=link.getAttribute('href');
        const target=href.startsWith('#')?Number(document.getElementById(href.slice(1))?.closest('.sheet')?.dataset.page):href;
        if(!target||typeof target==='string'&&!target.startsWith('https://'))errors.push([i,href]);
        links.push([i+1,target]);
      }
    }
    return {pages:sheets.length,heights,errors,bookmarks,links};
  });
  await page.pdf({path:file('press.pdf'),preferCSSPageSize:true,printBackground:true,timeout:180000,tagged:false});
  await page.emulateMediaType('screen');
  await page.setViewport({width:375,height:800});
  browserQA.mobileWidth = await page.evaluate(()=>document.documentElement.scrollWidth);
  browserQA.browser = await browser.version();
  fs.writeFileSync(file('layout.json'),JSON.stringify(browserQA));
  console.log('Pages:',browserQA.pages, 'issues:',browserQA.errors.length, browserQA.errors.slice(0,3), 'mobile:',browserQA.mobileWidth);
} finally { await browser.close(); }
