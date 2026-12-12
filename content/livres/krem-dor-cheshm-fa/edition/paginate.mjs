// Chromium 158 (package-lock.json). Input/output live only in the supplied QA directory.
import chromium from '@sparticuz/chromium';
import puppeteer from 'puppeteer';
import fs from 'node:fs';
import path from 'node:path';
import {promisify} from 'node:util';
import {brotliDecompress} from 'node:zlib';
import {unpackTar} from 'modern-tar/fs';
import {Readable} from 'node:stream';
import {fileURLToPath, pathToFileURL} from 'node:url';
const qa = fs.realpathSync(process.argv[2]);
const book = fileURLToPath(new URL('../', import.meta.url));
if ((qa + path.sep).startsWith(book)) throw Error('Do not render inside the published book');
const file = n => path.join(qa, n);
if (process.platform === 'linux' && process.arch === 'x64' && !process.env.CHROME_BIN) {
  // The minimal Linux image doesn't ship NSS. Use the Chromium package's own libs.
  const lib = file('al2023');
  if (!fs.existsSync(path.join(lib, 'lib/libnss3.so'))) {
    fs.mkdirSync(lib, {recursive:true});
    const src = fileURLToPath(import.meta.resolve('@sparticuz/chromium'));
    const tar = fs.readFileSync(path.resolve(src, '../../bin/al2023.tar.br'));
    const requireTar=await promisify(brotliDecompress)(tar);
    await import('node:stream/promises').then(({pipeline}) =>
      pipeline(Readable.from([requireTar]), unpackTar(lib, {strict:true})));
  }
  process.env.LD_LIBRARY_PATH = [path.join(lib,'lib'), process.env.LD_LIBRARY_PATH].filter(Boolean).join(':');
}
const browser = await puppeteer.launch({executablePath:process.env.CHROME_BIN || await chromium.executablePath(), args:chromium.args, headless:'shell'});
try {
  const page = await browser.newPage();
  await page.setViewport({width:1100, height:1200});
  await page.emulateMediaType('print');
  await page.goto(pathToFileURL(file('unpaged.html')).href, {waitUntil:'load'});
  const plan = await page.evaluate(async () => {
    const all = (q,p=document) => [...p.querySelectorAll(q)];
    const fa = x => String(x).replace(/\d/g, j=>'۰۱۲۳۴۵۶۷۸۹'[j]);
    const make = (tag,cls,text='') => {
      const el=document.createElement(tag); if(cls) el.className=cls; el.textContent=text; return el;
    };
    const main=document.querySelector('main');
    const parts = all('section');
    const title=document.title;
    const num=el => el.getBoundingClientRect().height;
    await Promise.all([...document.images].map(im=>im.decode()));
    await document.fonts.ready;
    const height = 249*96/25.4;
    const sheets = all('.sheet:not(section)');
    const bookmarks=[{id:'cover',title,level:1}];
    function sheet(name, contents) {
      const n=sheets.length+1;
      const a=make('article','sheet'+(contents?' contents':''));
      const head=make('header');
      head.append(make('b','',name),make('span','',title));
      const body=make('div','flow');
      const foot=make('footer');
      const link=make('a','','فهرست مطالب'); link.href='#toc';
      foot.append(make('b','',fa(n)),link);
      a.append(head,body,foot); sheets.push(a); return body;
    }
    // Minimize the squared unused area across the whole chapter. No scaling, blank
    // fillers, clipped content, detached captions, broken tables or orphan headings.
    function paginate(part) {
      const toc=part.id==='directory';
      const rows=[...part.children];
      const len=rows.length;
      for(const r of rows) {
        if(num(r)>height && r.querySelector('table')) r.classList.add('dense');
        if(num(r)>height) throw Error(`Oversize block ${num(r)} ${r.textContent.slice(0,130)}`);
      }
      const h=rows.map(num);
      const cost=Array(len+1).fill(Infinity), stop=[];cost[len]=0;
      for(let i=len-1;i>=0;--i) {
        let used=0;
        for(let j=i;j<len;++j) {
          used+=h[j]; if(used>height) break;
          if(rows[j].matches('.heading,.open,.keep,.major:not(:last-child)')) continue;
          const penalty=(height-used)**2+cost[j+1];
          if(penalty<cost[i]) {cost[i]=penalty;stop[i]=j+1;}
        }
      }
      if(!stop[0]) throw Error(`Unable to paginate ${part.id}`);
      for(let i=0;i<len;i=stop[i]) {
        const flow=sheet(part.dataset.title,toc);
        for(const r of rows.slice(i,stop[i])) flow.append(r);
      }
    }
    const toc=parts.find(p=>p.id==='directory');
    // Reading order is cover, title, author, contents, preface, body and end matter.
    for(const part of parts) {
      if(part===toc) bookmarks.push({id:'toc',title:'فهرست مطالب',level:1});
      else for(const h of all('h1,h2',part)) bookmarks.push({id:h.id,title:h.textContent,level:h.tagName==='H1'?1:2});
      paginate(part);
    }
    main.replaceChildren(...sheets);
    const destinations={};
    for (const [i,p] of sheets.entries()) {
      for(const el of [p,...all('[id]',p)]) if(el.id) {
        if(destinations[el.id]) throw Error(`Duplicate id: ${el.id}`);
        destinations[el.id]={page:i,y:el.getBoundingClientRect().top-p.getBoundingClientRect().top};
      }
    }
    for(const a of all('.entry a')) a.lastElementChild.textContent=fa(destinations[a.hash.substring(1)].page+1);
    await document.fonts.ready;
    const svgs=[];
    for(const svg of all('svg')) {
      const texts=all('text',svg).map(t=>{
        const b=t.getBBox(), m=t.getCTM(), base=svg.getCTM().inverse().multiply(m);
        const {x,y}=new DOMPoint(b.x,b.y).matrixTransform(base);
        return {x,y,r:x+b.width*base.a,b:y+b.height*base.d,label:t.textContent};
      });
      for(const [j,b] of texts.entries()) {
        if(b.x<0 || b.r>svg.viewBox.baseVal.width || b.y<0 || b.b>svg.viewBox.baseVal.height) svgs.push(['outside',svg.id,b.label]);
        texts.slice(0,j).forEach(t=>{
          if(Math.min(t.r,b.r)-Math.max(t.x,b.x)>1 && Math.min(t.b,b.b)-Math.max(t.y,b.y)>7) svgs.push(['collision',svg.id,b.label,t.label]);
        });
      }
    }
    const pages=sheets.map((p,i)=>{
      const box=p.getBoundingClientRect();
      const bad=[];
      const flow=p.querySelector('.flow');
      if(flow && num(flow)>height+1) bad.push(`body ${num(flow)}`);
      for(const el of all('header,footer,table,th,td,figure,p,h1,h2,h3,.block,.portrait',p)) {
        if(el.scrollWidth>el.clientWidth+1 || el.scrollHeight>el.clientHeight+1) bad.push(`${el.tagName} ${el.textContent.slice(0,30)}`);
      }
      if(p.scrollHeight>p.clientHeight+1 || p.scrollWidth>p.clientWidth+1) bad.push('page');
      const bounds=r=>[r.left-box.left,r.top-box.top,r.right-box.left,r.bottom-box.top];
      if (flow) {
        const frame=flow.getBoundingClientRect();
        for(const child of all('.block,figure,table,img,svg',flow)) {
          const r=child.getBoundingClientRect();
          if (r.left<frame.left-1 || r.right>frame.right+1 || r.bottom>frame.top+height+1 || r.top<frame.top-1) {
            bad.push(`Outside text frame: ${child.tagName}`);
          }
        }
      }
      const links=all('a',p).flatMap(a=>[...a.getClientRects()].map(r=>({
        href:a.getAttribute('href'),rect:bounds(r)
      })));
      // Only positions, not expected values: check.py rereads the actual PDF cells.
      const formulas=all('.recipe tbody',p).map(t=>all('tr',t).map(row=>
        all('td',row).map(c=>bounds(c.getBoundingClientRect()))));
      const folios=all('.folio',p).map(el=>bounds(el.getBoundingClientRect()));
      return {usage:flow?num(flow)/height:1,links,bad,formulas,folios,tables:all('table',p).length};
    });
    return {bookmarks,destinations,pages,svgs};
  });
  fs.writeFileSync(file('layout.json'),JSON.stringify(plan));
  console.log('Pages',plan.pages.length,'headings',plan.bookmarks.length,'SVG warnings',plan.svgs.length);
  const bad=plan.pages.flatMap((p,i)=>p.bad.length||p.usage<.55?[[i+1,p.bad,p.usage]]:[]);
  if (bad.length || plan.svgs.length) throw Error(JSON.stringify({bad,svgs:plan.svgs}));
  fs.writeFileSync(file('livre.html'),await page.content());
  if(!process.env.MEASURE_ONLY) await page.pdf({path:file('print.pdf'),format:'A4',preferCSSPageSize:true, printBackground:true,tagged:false,waitForFonts:true,timeout:180000});
} finally { await browser.close(); }
