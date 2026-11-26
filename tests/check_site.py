"""Check every published HTML page and local URL using only stdlib."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json, re
ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT/'dist'
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path=path; self.ids=[]; self.links=[]; self.errors=[]; self.h1=0; self.main=0; self.lang=None; self.title=False
        self.feed(path.read_text())
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='html': self.lang=a.get('lang')
        if tag=='title': self.title=True
        if tag=='h1': self.h1+=1
        if tag=='main': self.main+=1
        if 'id' in a: self.ids.append(a['id'])
        for key in ('href','src'):
            if a.get(key): self.links.append(a[key])
        if tag=='img' and 'alt' not in a: self.errors.append('image without alt')
        if tag=='audio' and 'autoplay' in a: self.errors.append('autoplay audio')
        if tag=='form' and a.get('action'): self.errors.append('form unexpectedly has destination')
pages={p.name:Page(p) for p in DIST.glob('*.html')}
errors=[]; link_count=0
for name,page in pages.items():
    for message in page.errors: errors.append(f'{name}: {message}')
    if page.h1!=1 or page.main!=1 or not page.title or page.lang!='de-AT': errors.append(f'{name}: document structure')
    if len(page.ids)!=len(set(page.ids)): errors.append(f'{name}: duplicate ids')
    for link in page.links:
        url=urlsplit(link)
        if url.scheme or url.netloc: continue
        target=(page.path.parent/unquote(url.path)).resolve() if url.path else page.path
        if not target.is_relative_to(DIST.resolve()): errors.append(f'{name}: URL escapes dist: {link}'); continue
        if not target.is_file(): errors.append(f'{name}: missing {link}'); continue
        if url.fragment and target.suffix=='.html':
            other=pages.get(target.name)
            if not other or unquote(url.fragment) not in other.ids: errors.append(f'{name}: missing fragment {link}')
        link_count+=1
for url in re.findall(r'url\([\'"]?([^\)\'" ]+)',(DIST/'style.css').read_text()):
    if not (DIST/url).is_file(): errors.append('CSS missing '+url)
required=['index','ueber-uns','lizenz','datenschutz','kontakt','impressum','warenkorb','medien','barrierefreiheit','projektdokumentation','404']
for key in required:
    if key+'.html' not in pages: errors.append('Missing required page '+key)
if any('node_modules' in str(p) for p in DIST.rglob('*')): errors.append('Development dependencies leaked into dist')
if errors:
    print('\n'.join(errors)); raise SystemExit(1)
print(f'PASS: {len(pages)} pages, {link_count} local links/assets/anchors, structure, media alternatives and form destinations.')
