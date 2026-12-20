#!/usr/bin/env python3
"""Dependency-free structural review. Not a substitute for W3C HTML/CSS validation."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree as ET
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PAGES = ['', 'research', 'portfolio', 'publications', 'experience', 'education', 'cv', 'contact']
P = [ROOT / (p + '/index.html' if p else 'index.html') for p in PAGES]
errors, warnings, checks = [], [], 0
def check(ok, label):
    global checks
    checks += 1
    if not ok: errors.append(label)

class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.images = set(), [], []
        self.duplicate_ids, self.h1, self.mains, self.navs = [], 0, 0, 0
        self.meta, self.linkrel, self.json_text, self._script = {}, {}, [], False
        self.titles, self._title = [], False
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if 'id' in d:
            if d['id'] in self.ids:self.duplicate_ids.append(d['id'])
            self.ids.add(d['id'])
        if tag == 'main':self.mains += 1
        if tag == 'nav':self.navs += 1
        if tag == 'h1':self.h1 += 1
        if tag == 'a' and 'href' in d:self.links.append(('href',d['href']))
        if tag in ('script','img','link') and ('src' in d or 'href' in d):
            self.links.append((tag,d.get('src') or d.get('href')))
        if tag == 'img':self.images.append(d)
        if tag == 'meta':self.meta[d.get('name') or d.get('property')]=d.get('content')
        if tag == 'link':self.linkrel[d.get('rel')]=d.get('href')
        if tag == 'script' and d.get('type') == 'application/ld+json':self._script=True
        if tag == 'title':self._title=True
    def handle_endtag(self,tag):
        if tag == 'script':self._script=False
        if tag == 'title':self._title=False
    def handle_data(self,data):
        if self._script:self.json_text.append(data)
        if self._title:self.titles.append(data)

docs={}
for folder, filename in zip(PAGES,P):
    if not filename.exists():check(False,'Missing page '+str(filename));continue
    s=filename.read_text(encoding='utf-8')
    d=Document();d.feed(s);docs[folder]=d
    check(s.lower().startswith('<!doctype html>'),str(filename)+' HTML doctype')
    check(d.mains==1 and d.navs==1 and d.h1==1,str(filename)+' semantic landmarks / h1')
    check(not d.duplicate_ids,str(filename)+' duplicate IDs '+str(d.duplicate_ids))
    check(bool(d.titles and d.meta.get('description')),str(filename)+' title and description')
    expected='https://rayanajeeb.github.io/'+(folder+'/' if folder else '')
    check(d.linkrel.get('canonical')==expected,str(filename)+' canonical URL')
    check(all(d.meta.get(k) for k in ('og:title','og:description','og:image')),str(filename)+' Open Graph')
    check(len(d.json_text)==1,str(filename)+' JSON-LD script')
    try:
        g=json.loads(''.join(d.json_text))
        check(g.get('@context')=='https://schema.org' and bool(g.get('@graph')),str(filename)+' structured data')
    except Exception as e:check(False,str(filename)+' invalid structured data '+str(e))
    check(all(img.get('alt') is not None for img in d.images),str(filename)+' image alt attributes')
    check('href="#"' not in s,str(filename)+' empty link placeholders')
    for kind,ref in d.links:
        if not ref or ref.startswith(('mailto:','tel:','data:','javascript:')):continue
        parsed=urlsplit(ref)
        if parsed.scheme or parsed.netloc:continue
        destination=(ROOT / unquote(parsed.path.lstrip('/')) if parsed.path.startswith('/') else filename.parent / unquote(parsed.path))
        if not parsed.path:destination=filename
        if parsed.path.endswith('/') or (destination.is_dir()):destination=destination / 'index.html'
        check(destination.is_file(),str(filename)+' broken '+kind+' '+ref)
        if parsed.fragment and destination.is_file() and destination.suffix=='.html':
            relative=destination.relative_to(ROOT).as_posix()
            targetslug='' if relative=='index.html' else relative.removesuffix('/index.html')
            other=docs.get(targetslug)
            # Deferred until after parsing all documents.
            if other and unquote(parsed.fragment) not in other.ids:errors.append(str(filename)+' missing fragment '+ref)
for folder, filename in zip(PAGES,P):
    if not filename.exists():continue
    d=docs.get(folder)
    for kind,ref in d.links:
        if not ref or not urlsplit(ref).fragment:continue
        parsed=urlsplit(ref)
        if parsed.scheme or parsed.netloc:continue
        dst=ROOT / (parsed.path.lstrip('/') if parsed.path.startswith('/') else str(filename.parent.relative_to(ROOT) / parsed.path))
        if not parsed.path:dst=filename
        if parsed.path.endswith('/') or dst.is_dir():dst=dst/'index.html'
        if dst.is_file() and dst.suffix=='.html':
            relative=dst.relative_to(ROOT).as_posix()
            slug='' if relative=='index.html' else relative.removesuffix('/index.html')
            check(unquote(parsed.fragment) in docs[slug].ids,'Broken anchor '+str(filename)+' '+ref)
try:
    xml=ET.parse(ROOT/'sitemap.xml')
    urls={node.text for node in xml.findall('.//{*}loc')}
    expected={'https://rayanajeeb.github.io/'+(s+'/' if s else '') for s in PAGES}
    check(urls==expected,'Sitemap URLs mismatch')
except Exception as e:check(False,'Sitemap XML parse: '+str(e))
check(not (ROOT/'software').exists(),'Excluded product route must not be present')
check(all('EHL' + ' Studio' not in f.read_text(encoding='utf-8') and '/soft' + 'ware/' not in f.read_text(encoding='utf-8') for f in P),'Excluded product name or route referenced in page content')
check('Sitemap:' in (ROOT/'robots.txt').read_text(),'robots.txt sitemap')
check((ROOT/'profile.jpg').read_bytes()[:3]==bytes.fromhex('ffd8ff'),'Portrait JPEG signature')
check((ROOT/'CV_Rayan_Ajeeb.pdf').read_bytes()[:4]==b'%PDF','CV PDF signature')
try:ET.parse(ROOT/'assets/contact-schematic.svg');ET.parse(ROOT/'favicon.svg')
except Exception as e:errors.append('SVG XML invalid '+str(e))
css=(ROOT/'style.css').read_text()
# Basic structural brace balance, NOT a full CSS standard validator.
css=re.sub(r'/\\*.*?\\*/','',css,flags=re.S)
check(css.count('{')==css.count('}'),'CSS structural brace balance')
result={'checks':checks,'failures':len(errors),'errors':errors,'warnings':warnings,'scope':'Structural source verification; browser testing is separate.'}
(ROOT/'reports').mkdir(exist_ok=True)
(ROOT/'reports'/'static-review.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
sys.exit(bool(errors))
