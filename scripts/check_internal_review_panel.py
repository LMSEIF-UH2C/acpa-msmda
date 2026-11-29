"""A5 browser acceptance: empty, invalid pin and positive synthetic dossier; no real admission."""
import hashlib
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

OUT=Path("internal-review-evidence")
OUT.mkdir(exist_ok=True)
LABELS={
    "fr":("Technothèque expérimentale","Configuration réelle — revue interne","Ce contexte correspond à la situation examinée","Évaluer la configuration interne","Abstention : aucune configuration complète admise.","Aucun candidat admissible","Configuration interne absente ou non vérifiable."),
    "ar":("المكتبة التقنية التجريبية","منظومة حقيقية — مراجعة داخلية","هذا السياق يطابق الحالة المدروسة","تقييم المنظومة الداخلية","امتناع: لا توجد منظومة كاملة مقبولة.","لا يوجد مرشح مقبول","التهيئة الداخلية غائبة أو غير قابلة للتحقق."),
    "en":("Experimental technology library","Real configuration — internal review","This context matches the situation under review","Evaluate internal configuration","Abstention: no complete admitted configuration.","No admissible candidate","Internal configuration missing or unverifiable."),
}
def main():
    results=[]
    try:
        with sync_playwright() as p:
            for engine in (p.chromium,p.webkit):
                browser=engine.launch()
                for lang,labels in LABELS.items():
                    for mode,port in (("empty",8504),("invalid_pin",8505),("positive",8506)):
                        page=browser.new_page(viewport={"width":390,"height":844},is_mobile=True,has_touch=True)
                        try:
                            page.goto(f"http://127.0.0.1:{port}/?lang={lang}",wait_until="domcontentloaded")
                            button=page.get_by_role("button",name=labels[0],exact=True)
                            expect(button).to_be_visible(timeout=60000)
                            button.click()
                            panel=page.get_by_test_id("stExpander").filter(has=page.get_by_text(labels[1],exact=True))
                            expect(panel).to_be_visible(timeout=60000)
                            panel.locator("summary").scroll_into_view_if_needed()
                            panel.locator("summary").click()
                            if mode in ("empty","positive"):
                                action=panel.get_by_role("button",name=labels[3],exact=True)
                                expect(action).to_be_disabled()
                                # Streamlit uses a visually hidden input and a visible indicator.
                                # Use the actual visible control, as a touch user would.
                                checkbox=panel.get_by_role("checkbox",name=labels[2],exact=True)
                                expect(checkbox).not_to_be_checked(timeout=15000)
                                # Playwright has= locator must be relative to each widget,
                                # not an already panel-scoped locator.
                                widget=panel.get_by_test_id("stCheckbox").filter(
                                    has=page.get_by_role("checkbox",name=labels[2],exact=True))
                                expect(widget).to_have_count(1,timeout=15000)
                                # Streamlit 1.52 uses BaseWeb; 1.67 uses React Aria.
                                # Both selectors target the visible indicator, not the hidden input.
                                old_indicator=widget.locator('label[data-baseweb="checkbox"] > span').first
                                new_indicator=widget.locator('label[data-react-aria-pressable="true"] > div:not([data-testid])')
                                if old_indicator.count():
                                    indicator=old_indicator
                                else:
                                    expect(new_indicator).to_have_count(1,timeout=15000)
                                    # The actual React Aria label is also a visible touch target.
                                    # Exercise the text label rather than the narrow decorative square.
                                    indicator=widget.locator('label[data-react-aria-pressable="true"]').get_by_test_id("stWidgetLabel")
                                    expect(indicator).to_have_count(1,timeout=15000)
                                expect(indicator).to_be_visible(timeout=15000)
                                indicator.scroll_into_view_if_needed(timeout=15000)
                                # Record real browser hit-test geometry for any further failure.
                                hit=indicator.evaluate("""el => {
                                    const r=el.getBoundingClientRect();
                                    const x=r.x+r.width/2,y=r.y+r.height/2;
                                    const h=document.elementFromPoint(x,y);
                                    return {rect:[r.x,r.y,r.width,r.height],hit_tag:h?.tagName,
                                            hit_testid:h?.getAttribute('data-testid'),inside:!!h&&el.contains(h)};
                                }""")
                                print("A5_CONFIRM_TARGET "+json.dumps({"engine":engine.name,"language":lang,"mode":mode,"hit":hit}),flush=True)
                                indicator.tap(timeout=15000)
                                expect(checkbox).to_be_checked(timeout=15000)
                                expect(action).to_be_enabled(timeout=15000)
                                action.click()
                                if mode=="empty":
                                    expect(panel.get_by_text(labels[4],exact=True)).to_be_visible(timeout=60000)
                                    expect(panel.get_by_text(labels[5],exact=True)).to_be_visible()
                                else:
                                    warning,success,role,coverage={
                                        "fr":("Dossier synthétique de test — aucune admission réelle.","Configuration de test complète — résultat synthétique","Candidat de test 1","Couverture obligatoire : 1/1"),
                                        "ar":("ملف اختبار اصطناعي — لا قبول حقيقي.","منظومة اختبار كاملة — نتيجة اصطناعية","مرشح اختبار 1","التغطية الإلزامية : 1/1"),
                                        "en":("Synthetic test dossier — no real admission.","Complete test configuration — synthetic result","Test candidate 1","Required coverage : 1/1"),
                                    }[lang]
                                    expect(panel.get_by_text(warning,exact=True)).to_be_visible()
                                    expect(panel.get_by_text(success,exact=True)).to_be_visible(timeout=60000)
                                    expect(panel.get_by_text(role,exact=False)).to_be_visible()
                                    expect(panel.get_by_text(coverage,exact=True)).to_be_visible()
                                    expect(panel.get_by_text("LibreOffice Calc",exact=False)).to_have_count(0)
                            else:
                                expect(panel.get_by_text(labels[6],exact=True)).to_be_visible()
                                expect(panel.get_by_role("button",name=labels[3],exact=True)).to_have_count(0)
                            expect(page.get_by_test_id("stException")).to_have_count(0)
                            page.screenshot(path=str(OUT/f"{engine.name}-{lang}-{mode}.png"))
                            row={"engine":engine.name,"language":lang,"mode":mode,"status":"PASS"}
                            results.append(row)
                            print("A5_INTERNAL_PANEL_PASS "+json.dumps(row),flush=True)
                        except Exception as exc:
                            results.append({"engine":engine.name,"language":lang,"mode":mode,"status":"FAIL","error":str(exc)})
                            print("A5_INTERNAL_PANEL_FAIL "+json.dumps(results[-1]),flush=True)
                            try:
                                page.screenshot(path=str(OUT/f"{engine.name}-{lang}-{mode}-failure.png"))
                                (OUT/f"{engine.name}-{lang}-{mode}-failure.html").write_text(page.content(),encoding="utf-8")
                            except Exception as capture_error:
                                print("Failure capture unavailable: "+str(capture_error),flush=True)
                        finally:
                            page.close()

                browser.close()
    finally:
        (OUT/"results.json").write_text(json.dumps(results,indent=2),encoding="utf-8")
    assert len(results)==18 and all(r['status']=='PASS' for r in results), 'One or more panel cases failed'
if __name__=="__main__":
    main()
