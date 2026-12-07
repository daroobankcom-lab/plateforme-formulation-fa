#!/usr/bin/env python3
import json,time,urllib.parse,urllib.request,pathlib,sys,re
import mwparserfromhell
API='https://fa.wikipedia.org/w/api.php'
HEADERS={'User-Agent':'DermatoPlusEducationalBot/1.0 (scientific book source acquisition; contact: admin@example.invalid)'}
def get(params,retries=5):
    params={**params,'format':'json','formatversion':'2'}
    url=API+'?'+urllib.parse.urlencode(params)
    for a in range(retries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=HEADERS),timeout=90) as r:return json.load(r)
        except Exception:
            if a==retries-1:raise
            time.sleep(2*(a+1))
def batches(x,n):
    for i in range(0,len(x),n):yield x[i:i+n]
def clean(wikitext):
    # Strip non-prose sections before conversion.
    wikitext=re.split(r'(?m)^==\s*(منابع|پیوند به بیرون|جستارهای وابسته|نگارخانه|پانویس|یادداشت‌ها)\s*==',wikitext)[0]
    code=mwparserfromhell.parse(wikitext)
    for t in list(code.filter_templates()):
        try: code.remove(t)
        except ValueError: pass
    text=code.strip_code(normalize=True,collapse=True)
    text=text.replace('\xa0',' ')
    text=re.sub(r'\[\d+\]','',text)
    text=re.sub(r'\n{3,}','\n\n',text)
    return text.strip()
def main():
    cfg=json.load(open(sys.argv[1],encoding='utf-8')); outdir=pathlib.Path(sys.argv[2]);outdir.mkdir(parents=True,exist_ok=True)
    for slug,titles in cfg.items():
        records={}; missing=[]
        for batch in batches(titles,40):
            data=get({'action':'query','titles':'|'.join(batch),'redirects':'1','prop':'revisions|info','rvprop':'content','rvslots':'main','inprop':'url'})
            for p in data.get('query',{}).get('pages',[]):
                if p.get('missing'): missing.append(p.get('title'));continue
                try: wt=p['revisions'][0]['slots']['main']['content']
                except (KeyError,IndexError): continue
                text=clean(wt)
                if len(text)<150:continue
                records[str(p['pageid'])]={'pageid':p['pageid'],'title':p['title'],'url':p.get('fullurl'),'text':text,'license':'CC BY-SA 4.0','license_url':'https://creativecommons.org/licenses/by-sa/4.0/deed.fa'}
            time.sleep(1.1)
        json.dump({'slug':slug,'source':'ویکی‌پدیای فارسی','license':'CC BY-SA 4.0','records':list(records.values()),'missing':missing},open(outdir/(slug+'.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
        print('SAVED',slug,len(records),'missing',len(missing),flush=True)
if __name__=='__main__':main()
