from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(); self.ids=set(); self.links=[]; self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        for key in ('href','src'):
            if key in a: self.links.append(a[key])

pages={p: Page(p) for p in ROOT.rglob('*.html')}
errors=[]
for path, page in pages.items():
    for link in page.links:
        parts=urlsplit(link)
        if parts.scheme or parts.netloc: continue
        target=(path.parent/unquote(parts.path)).resolve() if parts.path else path
        if target.is_dir(): target=target/'index.html'
        if not target.is_file(): errors.append(f'{path.name}: missing {link}'); continue
        if parts.fragment and target in pages and unquote(parts.fragment) not in pages[target].ids: errors.append(f'{path.name}: missing anchor {link}')
if errors: raise SystemExit('\n'.join(errors))
print(f'OK: {len(pages)} HTML pages; local references and anchors valid.')
