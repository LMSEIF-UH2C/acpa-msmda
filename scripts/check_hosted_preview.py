"""Local browser acceptance of the deployment entrypoint; synthetic data only."""
import json
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright, expect

mode = sys.argv[1]
out = Path("hosted-evidence")
labels = {
    "fr": ("Technothèque expérimentale", "Configuration réelle — revue interne", "Pistes documentaires"),
    "en": ("Experimental technology library", "Real configuration — internal review", "Documentary leads"),
    "ar": ("المكتبة التقنية التجريبية", "منظومة حقيقية — مراجعة داخلية", "موارد موثقة أولياً"),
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
            button = page.get_by_role("button", name=label, exact=True)
            if mode == "on":
                expect(button).to_be_visible()
                button.evaluate("(el)=>el.scrollIntoView({block:'center'})")
                button.click()
                expect(page.get_by_role("heading", name=label, exact=True)).to_be_visible(timeout=60000)
                expect(page.get_by_text(metric, exact=True)).to_be_visible()
                expect(page.get_by_test_id("stMetricValue").first).to_have_text("34")
            else:
                expect(button).to_have_count(0)
                page.goto(f"{base}/experimental-ecosystem?lang={lang}", wait_until="domcontentloaded")
                expect(page.locator(".st-key-core_find")).to_be_visible(timeout=60000)
                expect(page.get_by_role("heading", name=label, exact=True)).to_have_count(0)
            expect(page.get_by_text(internal, exact=True)).to_have_count(0)
            expect(page.get_by_test_id("stException")).to_have_count(0)
            page.screenshot(path=str(out / f"{mode}-{lang}.png"))
            results.append({"mode":mode,"lang":lang,"status":"PASS"})
        except Exception:
            page.screenshot(path=str(out / f"{mode}-{lang}-FAIL.png"))
            raise
        finally:
            (out / "results.json").write_text(json.dumps(results,indent=2))
            page.close()
    b.close()
assert len(results) == 3
