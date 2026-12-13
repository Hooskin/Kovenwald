"""Exercise native disclosures and navigation against the current content."""
from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
import json
from playwright.sync_api import sync_playwright, expect
from content_manifest import collection

npcs = sorted(collection("personnages"), key=lambda d: d.get("order", 0))
relations = json.loads(Path("_data/relations.json").read_text(encoding="utf-8"))
by_url = {row["url"]: row["levels"] for row in relations["entries"]}

def check_extras(scope, doc):
    rel = scope.locator(".npc-relations")
    rel_body = rel.locator(".npc-disclosure-body")
    expect(rel_body).to_be_hidden()
    rel.locator("summary").click()
    expect(rel_body).to_be_visible()
    expected = by_url.get(doc["permalink"], {})
    cards = rel.locator(".relation-card")
    expect(cards).to_have_count(len(expected))
    if expected:
        names = [name for name in relations["players"] if name in expected]
        expect(cards.locator(".relation-name")).to_have_text(names)
        expect(cards.locator(".relation-level")).to_have_text([expected[name] for name in names])
    rel.locator("summary").click()
    expect(rel_body).to_be_hidden()
    sessions = doc.get("sessions", [])
    if sessions:
        expect(scope.locator(".session-list li")).to_have_text(sessions)
    else:
        expect(scope.locator(".npc-sessions")).to_contain_text("Aucune apparition renseignée.")
    trivia = scope.locator(".npc-trivia")
    trivia_body = trivia.locator(".npc-disclosure-body")
    expect(trivia_body).to_be_hidden()
    trivia.locator("summary").click()
    expect(trivia_body).to_be_visible()
    facts = doc.get("trivia", [])
    if facts:
        expect(trivia.locator(".trivia-list li")).to_have_text(facts)
        expect(trivia_body).not_to_contain_text("Pas de trivia...")
    else:
        expect(trivia_body).to_have_text("Pas de trivia...")
    trivia.locator("summary").click()
    expect(trivia_body).to_be_hidden()

with TemporaryDirectory() as temp:
    (Path(temp) / "Kovenwald").symlink_to(Path("_site").resolve(), target_is_directory=True)
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=temp))
    Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_port}/Kovenwald/"
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            desktop = browser.new_page(viewport={"width":1280,"height":800})
            errors = []
            desktop.on("pageerror", lambda error: errors.append(str(error)))
            desktop.goto(url)
            expect(desktop.locator("h1")).to_have_text("Bienvenue à Kovenwald")
            expect(desktop.locator(".brand")).to_have_text("KOVENWALD")
            desktop.locator(".sidebar-legal a").click()
            expect(desktop.locator("h1")).to_have_text("Mentions légales et confidentialité")
            desktop.locator(".brand").click()
            assert desktop.locator(".hero img").evaluate("(e) => e.complete && e.naturalWidth === 549")
            desktop.locator(".tree").get_by_role("link",name="Personnages",exact=True).click()
            expect(desktop.locator("h1")).to_have_text("Personnages")
            expect(desktop.locator("[data-card]")).to_have_count(len(npcs))
            for doc in npcs:
                entry = desktop.locator("[data-card]").filter(has=desktop.locator(".entry-permalink a[href='/Kovenwald" + doc["permalink"] + "']"))
                expect(entry).to_have_count(1)
                expect(entry.locator(".entry-expanded")).to_be_hidden()
                entry.locator(".entry-summary").click()
                expect(entry.locator(".entry-expanded")).to_be_visible()
                check_extras(entry, doc)
                entry.locator(".entry-summary").click()
                expect(entry.locator(".entry-expanded")).to_be_hidden()
            tags = sorted({tag for doc in npcs for tag in doc.get("tags", [])})
            if tags:
                tag = tags[0]
                desktop.locator("[data-tag]").select_option(label=tag)
                expect(desktop.locator("[data-card]:visible")).to_have_count(sum(tag in doc.get("tags", []) for doc in npcs))
            if npcs:
                doc = npcs[0]
                desktop.locator("#global-search").fill(doc["title"])
                desktop.locator("#search-results").locator("a[href='/Kovenwald" + doc["permalink"] + "']").click()
                expect(desktop.locator("h1")).to_have_text(doc["title"])
                check_extras(desktop, doc)
            expect(desktop.locator(".tree").get_by_role("link",name="Relations",exact=True)).to_have_count(0)
            desktop.locator(".tree").get_by_role("link",name="Accueil",exact=True).click()
            expect(desktop).to_have_url(url+'?v=3')
            expect(desktop.locator("h1")).to_have_text("Bienvenue à Kovenwald")
            desktop.locator(".tree").get_by_role("link",name="Le monde",exact=True).click()
            expect(desktop).to_have_url(url+"monde/?v=3")
            expect(desktop.locator("h1")).to_have_text("Le monde")
            for item in json.loads(Path("_data/codex_nav.json").read_text(encoding="utf-8")):
                if item.get("construction"):
                    desktop.goto(url + item["url"].strip("/") + "/")
                    expect(desktop.locator(".construction-notice")).to_have_text("En construction")
            expect(desktop.locator("body")).to_have_css("background-color", "rgb(25, 21, 30)")
            desktop.locator(".brand").click()
            expect(desktop.locator("h1")).to_have_text("Bienvenue à Kovenwald")
            assert not errors, errors
            mobile = browser.new_page(viewport={"width":320,"height":700})
            mobile.goto(url+"personnages/")
            expect(mobile.locator("#sidebar")).to_be_hidden()
            mobile.get_by_role("button",name="Menu").click()
            expect(mobile.locator("#sidebar")).to_be_visible()
            expect(mobile.locator(".sidebar-legal a")).to_be_visible()
            mobile.locator(".tree").get_by_role("link",name="Accueil",exact=True).click()
            expect(mobile.locator("h1")).to_have_text("Bienvenue à Kovenwald")
            assert mobile.evaluate("document.documentElement.scrollWidth <= innerWidth")
            nojs = browser.new_page(java_script_enabled=False, viewport={"width":320,"height":700})
            nojs.goto(url+"personnages/")
            expect(nojs.locator("#sidebar")).to_be_visible()
            expect(nojs.locator("[data-card]")).to_have_count(len(npcs))
            if npcs:
                doc = npcs[0]
                first = nojs.locator("[data-card]").filter(has=nojs.locator(".entry-permalink a[href='/Kovenwald" + doc["permalink"] + "']"))
                expect(first.locator(".entry-expanded")).to_be_hidden()
                first.locator(".entry-summary").click()
                expect(first.locator(".entry-expanded")).to_be_visible()
                check_extras(first, doc)
            nojs.locator(".tree").get_by_role("link",name="Accueil",exact=True).click()
            expect(nojs.locator("h1")).to_have_text("Bienvenue à Kovenwald")
            browser.close()
        print("Chromium : navigation, logo, filtres, recherche, relations, sessions et trivia conformes aux sources, mobile et sans JS validés.")
    finally:
        server.shutdown()
