"""Exercise the actual generated Pages site under its production subpath."""
from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright, expect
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
            assert desktop.locator(".hero img").evaluate("(e) => e.complete && e.naturalWidth === 549")
            desktop.locator(".tree").get_by_role("link",name="Personnages",exact=True).click()
            expect(desktop.locator("h1")).to_have_text("Personnages")
            expect(desktop.locator("[data-card]")).to_have_count(7)
            entry = desktop.locator("[data-card]").filter(has=desktop.locator(".directory-title", has_text="Luminelle"))
            expect(entry.locator(".entry-expanded")).to_be_hidden()
            entry.locator("summary").click()
            expect(entry.locator(".entry-expanded")).to_be_visible()
            expect(entry.locator(".entry-expanded")).to_contain_text("C’est une bien curieuse créature que Luminelle")
            expect(entry.locator(".relation-card")).to_have_count(6)
            expect(entry.locator(".relation-card").first).to_contain_text("Familiarité")
            entry.locator("summary").click()
            expect(entry.locator(".entry-expanded")).to_be_hidden()
            desktop.locator("[data-tag]").select_option(label="Sorcière")
            expect(desktop.locator("[data-card]:visible")).to_have_count(3)
            desktop.locator("#global-search").fill("luminelle")
            desktop.locator("#search-results").get_by_role("link",name="Luminelle",exact=True).click()
            expect(desktop.locator("h1")).to_have_text("Luminelle")
            expect(desktop.locator(".relation-card")).to_have_count(6)
            expect(desktop.locator(".tree").get_by_role("link",name="Relations",exact=True)).to_have_count(0)
            desktop.locator(".related").get_by_role("link",name="La Troupe de l’Oiseau Moqueur").click()
            expect(desktop.locator("h1")).to_have_text("La Troupe de l’Oiseau Moqueur")
            desktop.locator(".tree").get_by_role("link",name="Accueil",exact=True).click()
            expect(desktop).to_have_url(url+'?v=3')
            expect(desktop.locator("h1")).to_have_text("Bienvenue à Kovenwald")
            desktop.locator(".tree").get_by_role("link",name="Le monde",exact=True).click()
            expect(desktop).to_have_url(url+"monde/?v=3")
            expect(desktop.locator("h1")).to_have_text("Le monde")
            desktop.locator(".brand").click()
            expect(desktop.locator("h1")).to_have_text("Bienvenue à Kovenwald")
            assert not errors, errors
            mobile = browser.new_page(viewport={"width":320,"height":700})
            mobile.goto(url+"personnages/luminelle/")
            expect(mobile.locator("#sidebar")).to_be_hidden()
            mobile.get_by_role("button",name="Menu").click()
            expect(mobile.locator("#sidebar")).to_be_visible()
            mobile.locator(".tree").get_by_role("link",name="Accueil",exact=True).click()
            expect(mobile.locator("h1")).to_have_text("Bienvenue à Kovenwald")
            assert mobile.evaluate("document.documentElement.scrollWidth <= innerWidth")
            nojs = browser.new_page(java_script_enabled=False, viewport={"width":320,"height":700})
            nojs.goto(url+"personnages/")
            expect(nojs.locator("#sidebar")).to_be_visible()
            expect(nojs.locator("[data-card]")).to_have_count(7)
            first = nojs.locator(".entry-disclosure").first
            expect(first.locator(".entry-expanded")).to_be_hidden()
            first.locator("summary").click()
            expect(first.locator(".entry-expanded")).to_be_visible()
            nojs.locator(".tree").get_by_role("link",name="Accueil",exact=True).click()
            expect(nojs.locator("h1")).to_have_text("Bienvenue à Kovenwald")
            browser.close()
        print("Chromium : navigation, logo, filtres, recherche, mobile et sans JS validés.")
    finally:
        server.shutdown()
