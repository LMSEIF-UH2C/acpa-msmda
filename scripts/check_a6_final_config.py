"""Final A6 local config acceptance; allowlisted options only, no secrets or remote service."""
import json
import os
from pathlib import Path
import sys
from streamlit import config
from playwright.sync_api import sync_playwright, expect

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from acpa_msmda import experimental_entry
from acpa_msmda.experimental_real_admission import load_operator_review_config

OUT=Path("a6-config-evidence")
OUT.mkdir(exist_ok=True)
EXPECTED={"server.enableCORS":True,"server.enableXsrfProtection":True,
          "server.maxUploadSize":10,"browser.gatherUsageStats":False}
LABELS={"fr":("Technothèque expérimentale","Configuration réelle — revue interne"),
        "en":("Experimental technology library","Real configuration — internal review"),
        "ar":("المكتبة التقنية التجريبية","منظومة حقيقية — مراجعة داخلية")}

def probe(mode):
    opts={key:config.get_option(key) for key in EXPECTED}
    assert opts==EXPECTED,opts
    flags={k:os.environ.get(k) for k in ("ACPA_EXPERIMENTAL_ECOSYSTEM","ACPA_EXPERIMENTAL_INTERNAL_REVIEW")}
    assert set(flags.values())==({None} if mode=="default" else {"0"}),flags
    assert not experimental_entry.enabled()
    assert load_operator_review_config() is None
    result={"mode":mode,"streamlit_options":opts,"flags":flags,
            "experimental_enabled":False,"operator_review_config":None}
    (OUT/f"{mode}-config.json").write_text(json.dumps(result,indent=2))
    print("A6_CONFIG_PASS "+json.dumps(result),flush=True)

def browser():
    results=[]
    with sync_playwright() as p:
        for engine in (p.chromium,p.webkit):
            b=engine.launch()
            for mode,port in (("default",8501),("explicit_off",8502)):
                for lang,(label,internal) in LABELS.items():
                    page=b.new_page(viewport={"width":390,"height":844},is_mobile=True,has_touch=True)
                    try:
                        base=f"http://127.0.0.1:{port}"
                        for suffix in ("","experimental-ecosystem"):
                            page.goto(f"{base}/{suffix}?lang={lang}",wait_until="domcontentloaded")
                            expect(page.locator(".st-key-core_find")).to_be_visible(timeout=60000)
                            expect(page.locator(".st-key-experimental_entry")).to_have_count(0)
                            expect(page.get_by_role("heading",name=label,exact=True)).to_have_count(0)
                            expect(page.get_by_text(internal,exact=True)).to_have_count(0)
                            expect(page.get_by_test_id("stException")).to_have_count(0)
                            page.screenshot(path=str(OUT/f"{engine.name}-{mode}-{lang}-{suffix or 'home'}.png"))
                        row={"engine":engine.name,"mode":mode,"language":lang,"direct_route_hidden":True,"internal_panel_absent":True}
                        results.append(row)
                        print("A6_PUBLIC_BOUNDARY_PASS "+json.dumps(row),flush=True)
                    except Exception:
                        page.screenshot(path=str(OUT/f"{engine.name}-{mode}-{lang}-FAIL.png"))
                        raise
                    finally:
                        page.close()
            b.close()
    assert len(results)==12
    (OUT/"browser-results.json").write_text(json.dumps(results,indent=2))
if __name__=="__main__":
    if sys.argv[1]=="browser":
        browser()
    else:
        probe(sys.argv[1])
