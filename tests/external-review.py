#!/usr/bin/env python3
"""Best-effort external URL reachability review; HTTP 403/429 does not imply a broken site."""
import concurrent.futures
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError,URLError
from urllib.request import Request,urlopen
ROOT=Path(__file__).resolve().parents[1]
PAGES=['index.html']+[p+'/index.html' for p in ['research','portfolio','software','publications','experience','education','cv','contact']]
class Links(HTMLParser):
    def __init__(self):super().__init__();self.urls=set()
    def handle_starttag(self,tag,attrs):
        if tag != 'a':return
        d=dict(attrs);url=d.get('href','')
        if url.startswith(('https://','http://')):self.urls.add(url.replace('&amp;','&'))
links=Links()
for p in PAGES:links.feed((ROOT/p).read_text(encoding='utf-8'))
def probe(url):
    try:
        req=Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; portfolio-link-check/1.0)'},method='HEAD')
        with urlopen(req,timeout=8) as r:return {'url':url,'status':r.status,'result':'reachable'}
    except HTTPError as e:
        if e.code in (403,405,429):return {'url':url,'status':e.code,'result':'restricted_or_method_blocked'}
        if e.code in (404,410):return {'url':url,'status':e.code,'result':'potentially_broken'}
        return {'url':url,'status':e.code,'result':'not_confirmed'}
    except (URLError,TimeoutError,Exception) as e:
        return {'url':url,'result':'not_confirmed','detail':str(e)[:160]}
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:results=list(ex.map(probe,sorted(links.urls)))
summary={'checked':len(results),'reachable':sum(x['result']=='reachable' for x in results),'potentially_broken':[x for x in results if x['result']=='potentially_broken'],'unconfirmed':[x for x in results if x['result'] not in ('reachable','potentially_broken')],'results':results}
(ROOT/'reports').mkdir(exist_ok=True)
(ROOT/'reports'/'external-links.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps({'checked':summary['checked'],'reachable':summary['reachable'],'broken':summary['potentially_broken'],'unconfirmed_count':len(summary['unconfirmed'])},indent=2))
# Informational check: do not fail a website because third-party websites block robots.
