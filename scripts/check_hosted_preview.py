"""Local browser acceptance of the deployment entrypoint; synthetic data only."""
import json
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright, expect

mode = sys.argv[1]
out = Path("hosted-evidence")
labels = {
    "fr": ("Écosystème pédagogique", "Configuration réelle — revue interne", "Pistes documentaires"),
    "en": ("Pedagogical ecosystem", "Real configuration — internal review", "Documentary leads"),
    "ar": ("المنظومة التربوية", "منظومة حقيقية — مراجعة داخلية", "موارد موثقة أولياً"),
}
results = []
with sync_playwright() as p:
    b = p.chromium.launch()
    for lang, (label, internal, metric) in labels.items():
        page = b.new_page(viewport={"width":390,"height":844}, is_mobile=True, has_touch=True)
        try:
            base = "http://127.0.0.1:8511"
            page.goto(f"{base}/?lang={lang}", wait_until="domcontentloaded")
            expect(page.locator(".st-key-core_find")).to_be_visible(timeout=60000)
            expect(page.locator(".v3-hero-home")).to_be_visible()
            assert page.locator(".st-key-core_find").evaluate("(el)=>getComputedStyle(el).getPropertyValue('--task-accent').trim()") != "#173B80"
            assert page.locator(".st-key-core_prepare").evaluate("(el)=>getComputedStyle(el).getPropertyValue('--task-accent').trim()") == "#8545A0"
            combine = {"fr":"Combiner","en":"Combine","ar":"دمج"}[lang]
            select = {"fr":"Sélectionner","en":"Select","ar":"اختيار"}[lang]
            button = page.locator(".st-key-core_ecosystem").get_by_role("button", name=combine, exact=True)
            expect(page.locator(".st-key-tabbar a[data-testid=stPageLink-NavLink]")).to_have_count(5)
            if mode == "on":
                expect(button).to_be_visible()
                expect(page.locator(".st-key-core_ecosystem")).to_be_visible()
                assert page.locator(".st-key-core_ecosystem").evaluate("(el)=>getComputedStyle(el).getPropertyValue('--task-accent').trim()") == "#173B80"
                button.evaluate("(el)=>el.scrollIntoView({block:'center'})")
                button.click()
                expect(page.get_by_role("heading", name=label, exact=True)).to_be_visible(timeout=60000)
                expect(page.get_by_text(metric, exact=True)).to_have_count(0)
                expect(page.get_by_test_id("stMetricValue")).to_have_count(0)
                expect(page.locator(".v3-hero-ecosystem")).to_be_visible()
                expect(page.locator(".st-key-tab_active_search")).to_be_visible()
                expect(page.locator(".st-key-tabbar a[data-testid=stPageLink-NavLink]")).to_have_count(5)
                expect(page.locator(".st-key-explore_combine_active")).to_be_visible()
                assert page.locator(".st-key-tabbar").bounding_box()["width"] <= 390
                assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
                assert page.locator(".st-key-hero").evaluate("(el)=>getComputedStyle(el).getPropertyValue('--hero-accent').trim()") == "#173B80"
                expect(page.get_by_text({"fr":"Analyser mes besoins","en":"Analyse my needs","ar":"تحليل حاجاتي"}[lang],exact=True)).to_be_visible()
                expect(page.locator("textarea").first).to_be_visible()
                expect(page.locator("iframe[title*=acpa_voice]").first).to_be_visible()
                if lang == "fr":
                    page.locator(".st-key-explore_combine_active").wait_for()
                    page.get_by_role("button",name="Analyser ma situation",exact=True).click()
                    expect(page.get_by_text("Précisez le budget, les appareils et la connexion.",exact=True)).to_be_visible(timeout=60000)
                    page.get_by_role("textbox",name="Activité, objectif et contraintes").fill("Relais, 35 élèves, démontrer, chronométrer et donner un feedback, un seul smartphone, sans Internet et sans budget.")
                    page.get_by_role("textbox",name="Activité, objectif et contraintes").press("Tab")
                    page.get_by_role("button",name="Préparer mes besoins",exact=True).click()
                    expect(page.get_by_text("Proposition à vérifier :",exact=False)).to_be_visible(timeout=60000)
                    expect(page.get_by_role("spinbutton",name="Budget par séance (DH)")).to_have_value("0")
                    expect(page.get_by_role("spinbutton",name="Appareils disponibles simultanément")).to_have_value("1")
                    # Streamlit selectbox may render the chosen label as an input value.
                    connectivity = page.locator("[data-testid=stSelectbox]").filter(has_text="Connexion sur le lieu de pratique")
                    expect(connectivity).to_be_visible()
                    expect(connectivity.locator("input")).to_have_value("Sans Internet")
                    expect(page.get_by_text("Expliquer et démontrer",exact=True).first).to_be_visible()
                    page.get_by_role("button",name="Analyser ma situation",exact=True).click()
                    expect(page.get_by_text("Aucune recommandation opérationnelle validée",exact=True)).to_be_visible(timeout=60000)
                    expect(page.get_by_text("Pistes de composition à vérifier",exact=True)).to_be_visible(timeout=60000)
                    expect(page.get_by_test_id("stException")).to_have_count(0)
                    expect(page.get_by_text("Propositions reliées aux observations",exact=False)).to_have_count(0)
                    expect(page.get_by_text("Technologies admissibles",exact=False)).to_have_count(0)
                    page.get_by_text("Explorer un exemple fictif — relais",exact=True).click()
                    page.get_by_role("button",name="Lancer la simulation",exact=True).click()
                    expect(page.get_by_text("Configuration fictive complète",exact=True)).to_be_visible(timeout=60000)
                    expect(page.get_by_test_id("stException")).to_have_count(0)
                page.locator(".st-key-explore_select").get_by_role("link").click()
                expect(page.locator(".st-key-explore_select_active")).to_be_visible(timeout=60000)
                expect(page.locator("textarea").first).to_be_visible()
                expect(page.locator("iframe[title*=acpa_voice]").first).to_be_visible()
                expect(page.locator(".st-key-tab_active_search")).to_be_visible()
                expect(page.locator(".st-key-explore_select_active").get_by_role("link",name=select,exact=True)).to_be_visible()
                page.locator(".st-key-explore_combine").get_by_role("link").click()
                expect(page.locator(".st-key-explore_combine_active")).to_be_visible(timeout=60000)
                expect(page.get_by_role("heading", name=label, exact=True)).to_be_visible()
                page.goto(f"{base}/experimental-ecosystem?lang={lang}",wait_until="domcontentloaded")
                expect(page.locator(".st-key-explore_combine_active")).to_be_visible(timeout=60000)
                expect(page.locator(".st-key-tab_active_search")).to_be_visible()
                expect(page.locator(".st-key-tabbar a[data-testid=stPageLink-NavLink]")).to_have_count(5)
                page.set_viewport_size({"width":320,"height":740})
                assert page.locator(".st-key-tabbar").bounding_box()["width"] <= 320
                assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
                page.set_viewport_size({"width":390,"height":844})
            else:
                expect(button).to_have_count(0)
                page.locator(".st-key-core_find").get_by_role("button").click()
                expect(page.locator(".v3-hero-search")).to_be_visible(timeout=60000)
                expect(page.locator(".st-key-explore_modes")).to_have_count(0)
                expect(page.locator(".st-key-tabbar a[data-testid=stPageLink-NavLink]")).to_have_count(5)
                page.goto(f"{base}/experimental-ecosystem?lang={lang}", wait_until="domcontentloaded")
                expect(page.locator(".st-key-core_find")).to_be_visible(timeout=60000)
                expect(page.get_by_role("heading", name=label, exact=True)).to_have_count(0)
            expect(page.get_by_text(internal, exact=True)).to_have_count(0)
            expect(page.get_by_test_id("stException")).to_have_count(0)
            page.screenshot(path=str(out / f"{mode}-{lang}.png"))
            results.append({"mode":mode,"lang":lang,"status":"PASS"})
        except Exception:
            (out / f"{mode}-{lang}-FAIL.txt").write_text(page.locator("body").inner_text(),encoding="utf-8")
            page.screenshot(path=str(out / f"{mode}-{lang}-FAIL.png"))
            raise
        finally:
            (out / "results.json").write_text(json.dumps(results,indent=2))
            page.close()
    b.close()
assert len(results) == 3
