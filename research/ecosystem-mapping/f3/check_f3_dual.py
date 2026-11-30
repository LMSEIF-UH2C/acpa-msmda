"""F3 bounded dual-instance smoke test; synthetic data only."""
import json
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright, expect
out=Path(sys.argv[1])
labels={
    "fr":("Technothèque expérimentale","Configuration réelle — revue interne","Pistes documentaires"),
    "en":("Experimental technology library","Real configuration — internal review","Documentary leads"),
    "ar":("المكتبة التقنية التجريبية","منظومة حقيقية — مراجعة داخلية","موارد موثقة أولياً"),
}
results=[]
with sync_playwright() as p:
    for engine in (p.chromium,p.webkit):
        browser=engine.launch()
        for lang,(entry,internal,metric) in labels.items():
            for mode,port in (("stable",8510),("candidate",8511)):
                context=browser.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True)
                page=context.new_page()
                key=f"{engine.name}-{lang}-{mode}"
                try:
                    page.goto(f"http://127.0.0.1:{port}/?lang={lang}",wait_until="domcontentloaded")
                    expect(page.locator(".st-key-core_find")).to_be_visible(timeout=60000)
                    expect(page.get_by_test_id("stException")).to_have_count(0)
                    button=page.get_by_role("button",name=entry,exact=True)
                    if mode=="stable":
                        expect(button).to_have_count(0)
                        page.goto(f"http://127.0.0.1:{port}/experimental-ecosystem?lang={lang}",wait_until="domcontentloaded")
                        expect(page.locator(".st-key-core_find")).to_be_visible(timeout=60000)
                        expect(page.get_by_role("heading",name=entry,exact=True)).to_have_count(0)
                    else:
                        expect(button).to_be_visible()
                        button.evaluate("(el)=>el.scrollIntoView({block:'center'})")
                        button.click()
                        expect(page.get_by_role("heading",name=entry,exact=True)).to_be_visible(timeout=60000)
                        expect(page.get_by_text(metric,exact=True)).to_be_visible()
                        expect(page.get_by_test_id("stMetricValue").first).to_have_text("34")
                        expect(page.get_by_text(internal,exact=True)).to_have_count(0)
                    expect(page.get_by_test_id("stException")).to_have_count(0)
                    page.screenshot(path=str(out/f"{key}.png"))
                    row={"engine":engine.name,"language":lang,"mode":mode,"status":"PASS"}
                    results.append(row)
                    print("F3_DUAL_PASS "+json.dumps(row),flush=True)
                except Exception as ex:
                    page.screenshot(path=str(out/f"{key}-FAIL.png"))
                    (out/f"{key}-FAIL.html").write_text(page.content(),encoding="utf-8")
                    results.append({"engine":engine.name,"language":lang,"mode":mode,"status":"FAIL","error":str(ex)})
                    raise
                finally:
                    (out/"results.json").write_text(json.dumps(results,indent=2),encoding="utf-8")
                    context.close()
        browser.close()
assert len(results)==12
