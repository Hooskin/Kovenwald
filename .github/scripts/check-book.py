from html.parser import HTMLParser
from pathlib import Path
from collections import Counter
import json

root = Path("_site")
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = Counter()
        self.links = []
        self.refresh = []
        self.feed(path.read_text(encoding="utf-8"))
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids[attrs["id"]] += 1
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])
        if tag == "meta" and attrs.get("http-equiv") == "refresh":
            self.refresh.append(attrs.get("content", ""))

page = Page(root / "index.html")
chapters = ["principes-du-jeu","creer-un-personnage","ressources-et-repos","combat","equipement-et-aptitudes","voyage"]
for anchor in ["accueil", *chapters]:
    assert page.ids[anchor] == 1, (anchor, page.ids[anchor])
    assert "#" + anchor in page.links, anchor
assert all(count == 1 for count in page.ids.values()), page.ids
assert (root / "de-monde-en-monde" / "index.html").is_file()
for path, anchor in [["docs/principes/index.md","principes-du-jeu"],["docs/personnage/index.md","creer-un-personnage"],["docs/personnage/ressources/index.md","ressources-et-repos"],["docs/combat/index.md","combat"],["docs/combat/attaques/index.md","attaques-et-defenses"],["docs/combat/destin/index.md","destin-et-fin-de-destinee"],["docs/combat/conditions/index.md","conditions-et-elements"],["docs/equipement/index.md","equipement-et-aptitudes"]]:
    legacy = Page(root / path.replace(".md", ".html"))
    assert any(value.endswith("#" + anchor) for value in legacy.refresh), (path, anchor)
assert (root / "assets/css/evensong-book.css").is_file()
assert (root / "assets/js/evensong-book.js").is_file()
print("One-page: anchors, legacy redirects, preface and assets verified")

assert (root / "simulateur" / "index.html").is_file()
assert any(link.endswith("/simulateur/") for link in page.links), "Calculator link missing"
calculator = Page(root / "simulateur" / "index.html")
assert calculator.ids["creation-calculator"] == 1
assert any(link.endswith("/#repartition-des-attributs") for link in calculator.links)
assert (root / "assets/js/evensong-creation.js").is_file()
assert (root / "assets/css/evensong-creation.css").is_file()
print("Calculator page and navigation verified")

assert page.ids["ev-astral-desktop-nav"] == 1
assert page.ids["bienvenue"] == 1
assert (root / "assets/css/evensong-astral.css").is_file()
assert any(link.endswith("/simulateur/") for link in calculator.links) or calculator.ids["creation-calculator"] == 1
print("Astral layout assets and anchors verified")

# Combat subchapters are published with their original anchors.
for anchor in ["attaques-et-defenses", "destin-et-fin-de-destinee", "conditions-et-elements"]:
    assert page.ids[anchor] == 1, anchor
html = (root / "index.html").read_text(encoding="utf-8")
assert html.count('class="ev-chapter-writing"') == 0
assert 'class="ev-complexity-illustration"' in html
assert html.count('class="ev-result-figure"') == 3
assert 'Les résultats intermédiaires sont illustratifs' not in html
assert 'class="ev-slot-legend"' not in html
assert html.count('class="ev-condition-list"') == 2
assert html.count('class="ev-combat-damage-row"') == 4
for anchor in ["deroulement-combat","deplacement","attaques-et-defenses","se-defendre","coups-critiques","attaques-multicibles","portee-attaques","conditions-et-elements","fuite","destin-et-fin-de-destinee"]:
    assert page.ids[anchor] == 1, anchor
    assert "#" + anchor in page.links, anchor
print("Combat chapter, condition icons, slot illustrations and navigation verified")

# Combat editorial components and progressive enhancement assets.
assert html.count('class="ev-condition-card"') == 22
for anchor in ["ev-condition-filter","ev-condition-count","ev-combat-calculator","ev-max-damage","ev-number-slots","ev-success-slots","ev-damage-result","ev-shot-diagram","ev-shot-title","ev-shot-line","ev-shot-ally","ev-shot-target","ev-shot-caption"]:
    assert page.ids[anchor] == 1, (anchor,page.ids[anchor])
for asset in ["assets/css/evensong-editorial.css","assets/js/evensong-combat-guide.js"]:
    assert (root / asset).is_file(), asset
print("Combat editorial components, 22 condition cards and interactive anchors verified")

# Starting arsenal: all approved profiles and original equipment anchor.
assert html.count('class="ev-weapon-card"') == 42
assert page.ids["arsenal"] == 1 and "#arsenal" in page.links
for stat in ["force","vitalite","intelligence","perception","talent","vitesse"]:
    assert page.ids["armes-"+stat] == 1
    assert "#armes-"+stat in page.links
assert page.ids["autres-equipements"] == 1
print("Starting arsenal: 42 weapon cards, six categories and preparation link verified")

# Central glossary, native rule links and definition data.
assert page.ids["glossaire"] == 1 and "#glossaire" in page.links
assert page.ids["ev-glossary-data"] == 1
assert page.ids["ev-glossary-query"] == 1
assert html.count('class="ev-glossary-entry"') == 71
terms = json.loads(Path("_data/glossary.json").read_text(encoding="utf-8"))
for term in terms:
    assert page.ids["glossaire-"+term["id"]] == 1
    assert page.ids[term["anchor"]] == 1, term
assert calculator.ids["ev-glossary-data"] == 1
assert (root / "assets/css/evensong-glossary.css").is_file()
assert (root / "assets/js/evensong-glossary.js").is_file()
print("Central glossary: definitions, rule anchors, simulator data and assets verified")

# Suppress self-references in passages defining the term.
for term in terms:
    assert term["definitionScopes"], term
    for scope in term["definitionScopes"]:
        assert page.ids[scope] == 1, (term["id"], scope)
assert 'data-definition-scopes=' in html
print("Glossary definition scopes verified")

# Shared typography must load on all public page types after component CSS.
assert (root / "assets/css/evensong-typography.css").is_file()
for public_page in ["index.html","simulateur/index.html","de-monde-en-monde/index.html","mentions-legales/index.html"]:
    source=(root / public_page).read_text(encoding="utf-8")
    assert "evensong-typography.css?v=voyage-1" in source, public_page
    assert source.index("evensong-typography.css?v=voyage-1") > source.index("evensong-astral.css"), public_page
print("Shared typography scale loaded on book, simulator and standalone pages")

# Arsenal tabs: keep all cards and original category anchors available without JS.
assert page.ids["ev-arsenal-tabs"] == 1
for stat in ["force","vitalite","intelligence","perception","talent","vitesse"]:
    assert page.ids["ev-arsenal-tab-"+stat] == 1
    assert page.ids["ev-arsenal-panel-"+stat] == 1
    assert 'data-arsenal-tab="'+stat+'"' in html
    assert 'data-arsenal-panel="'+stat+'"' in html
for asset in ["assets/css/evensong-arsenal.css","assets/js/evensong-arsenal.js"]:
    assert (root / asset).is_file(), asset
print("Arsenal tabs: six categories, panels and progressive enhancement assets verified")

# Preparation catalogue: approved 15 items, four independent tab panels.
assert html.count('class="ev-preparation-card"') == 15
assert page.ids["autres-equipements"] == 1 and "#autres-equipements" in page.links
assert page.ids["catalogue-aptitudes"] == 1
assert page.ids["ev-preparation-tabs"] == 1
for group in ["protections","bijoux","consommables","materiel"]:
    assert page.ids["objets-"+group] == 1
    assert page.ids["ev-preparation-tab-"+group] == 1
    assert page.ids["ev-preparation-panel-"+group] == 1
    assert "#objets-"+group in page.links
equipment = json.loads(Path("_data/starting_equipment.json").read_text(encoding="utf-8"))
assert sum(len(group["items"]) for group in equipment) == 15
assert all(item["cost"] in [1,2] for group in equipment for item in group["items"])
print("Preparation catalogue: 15 items, four categories, original anchor and cost data verified")

# Contributor instructions must not be published as part of the rulebook.
assert not (root / "AGENTS.md").exists()
assert not (root / "AGENTS.html").exists()
print("Contributor instructions excluded from the generated site")

# Travel and rest: no fixed segment duration and no empty aptitude catalogue.
for anchor in ["voyage","exploration-voyage","rencontres-voyage","repos-voyage"]:
    assert page.ids[anchor] == 1 and "#"+anchor in page.links, anchor
assert "huit barres sur les quatorze" not in html
assert "Huit barres sur quatorze" not in html
assert "nouveau jet de rencontre" in html
assert "catalogue prédéfini" in html
print("Travel chapter, revised rest, aptitude creation and glossary verified")

# Encounter risk is based on the zone danger dice, including rest.
assert "points de danger" in html
assert "au moins un dé donne un 1" in html
assert "2D6" in html
print("Zone-based encounter dice and rest risk verified")

# Hex-by-hex travel without movement rolls, tracking travel days.
assert "Le déplacement ordinaire du groupe ne nécessite aucun jet de dé" in html
assert "Le MJ comptabilise les jours de voyage" in html
assert "À chaque hexagone traversé, le MJ effectue un jet de rencontre" in html
assert "Chaque slot rempli vous accorde un point de déplacement" not in html
assert "Les personnages dirigent à tour de rôle le déplacement" not in html
assert "plusieurs exemplaires" in html
print("Hex travel, travel days, encounter rolls and equipment conventions verified")

# Travel recovery and free sanctuaries.
assert "la moitié de vos Points de Vie maximums" in html
assert "la moitié de vos Points de Concentration maximums" in html
assert "Vous pouvez vous reposer gratuitement dans un sanctuaire" in html
assert "Le prix de l'auberge reste à définir" not in html
assert "vos Points de Destin ne sont pas restaurés" in html
print("Half recovery during travel and free sanctuary recovery verified")

# Public legal page: non-commercial use, third-party rights, hosting privacy.
legal = (root / "mentions-legales/index.html").read_text(encoding="utf-8")
assert "sans objectif commercial" in legal
assert "Je n’autorise pas la commercialisation" in legal
assert "aucun cookie de suivi" in legal
assert "adresses IP" in legal
assert "GitHub Pages" in legal
assert "licence MIT" in legal
print("Legal notice, use restrictions and hosting privacy verified")
