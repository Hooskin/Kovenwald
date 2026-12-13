from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json
import hashlib
from html import escape
import re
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
    html = p.read_text(encoding="utf-8")
    assert 'name="kovenwald-layout" content="wiki-3"' in html, p
    assert 'class="brand" href="/Kovenwald/?v=3"' in html, p
    assert 'class="tree-link" href="/Kovenwald/?v=3"' in html, p
    assert 'class="tree-link" href="/Kovenwald/monde/?v=3"' in html, p
    index = re.search(r'<script type="application/json" id="search-index">\s*(.*?)\s*</script>', html, re.S)
    assert index, p
    entries = json.loads(index.group(1))
    assert any(e['title'] == 'Luminelle' and e['url'] == '/Kovenwald/personnages/luminelle/' for e in entries), p
    assert all(e['url'].startswith('/Kovenwald/') for e in entries), p
    assert not any('evensong' in e['url'].lower() for e in entries), p
    assert 'Encyclopédie' in html and 'Carnet de campagne' in html, p
    assert 'evensong-' not in html, p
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
logo = (root/'assets/images/kovenwald-logo.svg').read_bytes()
assert b'<filter' not in logo
assert hashlib.sha1(b'blob '+str(len(logo)).encode()+b'\0'+logo).hexdigest() == 'a74e1c4401281a9e5c275bccf08af5b1de0f5f0f'
home = (root/'index.html').read_text(encoding='utf-8')
assert 'id="welcome">Bienvenue à Kovenwald' in home
assert 'kovenwald-logo.svg?v=2' in home
assert not list(root.rglob('evensong-*'))
assert not (root/'docs').exists()
directory = (root/'personnages/index.html').read_text(encoding='utf-8')
assert directory.count('<details class="entry-disclosure">') == 7
assert directory.count('class="relation-card"') == sum(len(row['levels']) for row in json.loads(Path('_data/relations.json').read_text())['entries'])
assert 'Présentation issue du Campaign Frame' not in (root/'monde/index.html').read_text(encoding='utf-8')
assert not (root/'relations/index.html').exists()
assert 'Rumeurs</span>' not in directory
assert 'Palais de Jade' in directory
assert 'Troupe de l’Oiseau Moqueur' in directory
assert '<h1>Objets</h1>' in (root/'objets/index.html').read_text(encoding='utf-8')
assert 'C’est une bien curieuse créature que Luminelle' in directory
assert 'Abichéla' in directory
assert directory.count('<details class="npc-relations npc-disclosure">') == 7
assert directory.count('<details class="npc-trivia npc-disclosure">') == 7
assert directory.count('Apparitions dans les sessions') == 7
for slug in ['luminelle','rhin','mavren','silas','tareisa','ancienne-sorciere-du-ble','711226']:
    npc = (root/'personnages'/slug/'index.html').read_text(encoding='utf-8')
    assert '<details class="npc-relations npc-disclosure">' in npc
    assert '<details class="npc-trivia npc-disclosure">' in npc
    assert 'Apparitions dans les sessions' in npc
    assert 'class="session-list"' in npc or 'Aucune apparition renseignée.' in npc
assert '<div class="entry-expanded">' in directory
assert 'id="welcome">Bienvenue à Kovenwald' in home
assert '<h1>Le monde</h1>' in (root/'monde/index.html').read_text(encoding='utf-8')
relations = json.loads(Path('_data/relations.json').read_text())
allowed = {'Inconnu','Connaissance','Familiarité','Confiance','Confidence','Attachement','Lien profond'}
for row in relations['entries']:
    assert isinstance(row['levels'], dict), row['name']
    assert set(row['levels']) <= set(relations['players']), row['name']
    assert set(row['levels'].values()) <= allowed, row['name']
    assert (root/row['url'].strip('/')/'index.html').is_file()
    rendered = (root/row['url'].strip('/')/'index.html').read_text(encoding='utf-8')
    assert rendered.count('class="relation-card"') == len(row['levels'])
    for player, level in row['levels'].items():
        assert f'<span class="relation-name">{escape(player)}</span><span class="relation-level">{escape(level)}</span>' in rendered, (row['name'], player, level)
print("Codex : pages, liens, glyphes, relations et exclusions vérifiés.")
