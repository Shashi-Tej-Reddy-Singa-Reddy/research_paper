"""Resolve supplied DOI metadata; preserve raw responses for auditability."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import re
import requests
import time
from urllib.parse import quote

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'sources'/'bibliography'
OUT.mkdir(exist_ok=True)
text='\n'.join(p.read_text() for p in (ROOT/'sources'/'extracted').glob('*/text_and_links.txt'))
dois={s.rstrip('.,);') for s in re.findall(r'10\.\d{4,9}/[^\s<>"?]+',text)}
dois={s.split('(PLATFORM')[0] for s in dois if not s.lower().startswith('10.48550/')}
dois.update(['10.1016/j.modpat.2025.100850','10.1002/cncr.34828',
             '10.3390/cancers11091235','10.1109/38.946629',
             '10.15407/exp-oncology.2024.04.289','10.1016/j.humpath.2025.105819',
             '10.1186/s13058-024-01784-y','10.3390/life14111451',
             '10.3390/diseases12060111','10.1016/j.clbc.2023.06.004'])

def fetch(doi):
    path=OUT/(doi.replace('/','_')+'.json')
    if path.exists():
        saved=json.loads(path.read_text())
        if not saved.get('error'):
            return doi,saved
    try:
        time.sleep(0.6)
        r=requests.get('https://api.crossref.org/works/'+quote(doi,safe=''),timeout=25,
                       headers={'User-Agent':'ResearchManuscriptReferenceVerification/1.0'})
        data=r.json() if r.ok else {'error':r.status_code,'doi':doi}
    except Exception as e:
        data={'error':str(e),'doi':doi}
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2))
    return doi,data

entries=[]
with ThreadPoolExecutor(max_workers=1) as pool:
    for job in as_completed([pool.submit(fetch,d) for d in sorted(dois)]):
        doi,data=job.result()
        m=data.get('message',{})
        if not isinstance(m,dict): m={}
        record={'doi':doi,'title':m.get('title',[]),'authors':m.get('author',[]),
                'journal':m.get('container-title',[]),'published':m.get('published',{}),
                'volume':m.get('volume'),'issue':m.get('issue'),'page':m.get('page'),
                'article_number':m.get('article-number'),'abstract':m.get('abstract'),
                'url':m.get('resource',{}).get('primary',{}).get('URL'),
                'error':data.get('error')}
        entries.append(record)
        print(doi,'|','; '.join(record['title']) or record['error'],flush=True)
(OUT/'resolved_references.json').write_text(json.dumps(sorted(entries,key=lambda x:x['doi']),ensure_ascii=False,indent=2))
