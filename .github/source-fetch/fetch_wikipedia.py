#!/usr/bin/env python3
"""Fetch openly licensed Persian reference extracts for the Dermato Plus books.
Source: fa.wikipedia.org, CC BY-SA; attribution is preserved in each output record.
This script runs only in the temporary source-acquisition workflow.
"""
import json, time, urllib.parse, urllib.request, pathlib, sys

API='https://fa.wikipedia.org/w/api.php'
HEADERS={'User-Agent':'DermatoPlusEducationalBot/1.0 (scientific book source acquisition; contact: admin@example.invalid)'}

def get(params, retries=5):
    params={**params,'format':'json','formatversion':'2'}
    url=API+'?'+urllib.parse.urlencode(params)
    for attempt in range(retries):
        try:
            req=urllib.request.Request(url,headers=HEADERS)
            with urllib.request.urlopen(req,timeout=90) as r:
                return json.load(r)
        except Exception as e:
            if attempt==retries-1: raise
            time.sleep(2*(attempt+1))

def main():
    cfg=json.load(open(sys.argv[1],encoding='utf-8'))
    outdir=pathlib.Path(sys.argv[2]); outdir.mkdir(parents=True,exist_ok=True)
    for slug, queries in cfg.items():
        records={}
        for qi,q in enumerate(queries):
            data=get({'action':'query','generator':'search','gsrsearch':q,'gsrlimit':'8',
                      'prop':'extracts|info','explaintext':'1','exlimit':'max','inprop':'url'})
            for p in data.get('query',{}).get('pages',[]):
                title=p.get('title'); text=(p.get('extract') or '').strip()
                if not title or len(text)<400: continue
                key=str(p.get('pageid'))
                if key not in records:
                    records[key]={'pageid':p.get('pageid'),'title':title,
                        'url':p.get('fullurl') or 'https://fa.wikipedia.org/wiki/'+urllib.parse.quote(title.replace(' ','_')),
                        'query':q,'text':text,'license':'CC BY-SA 4.0',
                        'license_url':'https://creativecommons.org/licenses/by-sa/4.0/deed.fa'}
            print(slug,qi+1,len(queries),q,'=>',len(records),flush=True)
            time.sleep(1.1)
        out=outdir/(slug+'.json')
        json.dump({'slug':slug,'source':'ویکی‌پدیای فارسی','license':'CC BY-SA 4.0','records':list(records.values())},open(out,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
        print('SAVED',out,len(records),flush=True)
if __name__=='__main__': main()
