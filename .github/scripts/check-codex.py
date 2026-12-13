from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json
root = Path("_site")
nav = json.loads(Path("_data/codex_nav.json").read_text())
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.icons = []
        self.h1 = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'h1': self.h1 += 1
        if 'id' in a:
            assert a['id'] not in self.ids, a['id']
            self.ids.add(a['id'])
        for key in ('href','src'):
            if key in a: self.links.append(a[key])
        self.icons.extend(c for c in a.get('class','').split() if c.startswith('ra-'))
def parse(p):
    x = Page()
    x.feed(p.read_text(encoding="utf-8"))
    return x
css = Path("assets/rpg-awesome/css/rpg-awesome.min.css").read_text()
routes = [x['url'] for x in nav] + ['/mentions-legales/']
for url in routes:
    assert (root / url.strip('/') / 'index.html').is_file(), url
for p in root.rglob('*.html'):
    if p.name != 'index.html': continue
    page = parse(p)
    assert page.h1 == 1, (p, page.h1)
    for icon in page.icons: assert '.' + icon + ':before' in css, icon
    for link in page.links:
        u = urlsplit(link)
        if u.scheme or u.netloc: continue
        if not u.path:
            if u.fragment: assert unquote(u.fragment) in page.ids, (p,link)
            continue
        assert u.path.startswith('/Kovenwald/'), (p,link)
        dest = root / unquote(u.path[len('/Kovenwald/'):])
        if dest.is_dir(): dest = dest / 'index.html'
        assert dest.is_file(), (p,link)
for slug in ['luminelle','rhin','mavren','silas','tareisa','ancienne-sorciere-du-ble','711226']:
    assert (root / 'personnages' / slug / 'index.html').is_file(), slug
for slug in ['troupe','trois-nuages','chasseurs-de-sorcieres']:
    assert (root / 'factions' / slug / 'index.html').is_file(), slug
for path in ['AGENTS.md','DESIGN.md','simulateur/index.html','de-monde-en-monde/index.html','docs/combat/index.html']:
    assert not (root/path).exists(), path
assert '<filter' not in (root/'assets/images/kovenwald-logo.svg').read_text()
relations = json.loads(Path('_data/relations.json').read_text())
allowed = {'Inconnu','Connaissance','Familiarité','Confiance','Confidence','Attachement','Lien profond'}
for row in relations['entries']:
    assert len(row['levels']) == len(relations['players'])
    assert set(row['levels']) <= allowed
    assert (root/row['url'].strip('/')/'index.html').is_file()
print("Codex : pages, liens, glyphes, relations et exclusions vérifiés.")
