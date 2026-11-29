"""A6 local browser acceptance, synthetic longitudinal data only; no production."""
import csv
import io
import json
import math
import statistics
import traceback
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright, expect

OUT = Path("a6-lab-browser-evidence")
OUT.mkdir(exist_ok=True)
BASE = "http://127.0.0.1:8501"
LABELS = {
    "fr": ("Étude longitudinale (CSV)", "t apparié", "Investiguer", "Import accepté"),
    "en": ("Longitudinal study (CSV)", "Paired t", "Investigate", "Import accepted"),
    "ar": ("دراسة طولية (CSV)", "ت للعينات المترابطة", None, "تم قبول الاستيراد"),
}
DATA = {
    "A": [(1500, 1520), (1600, 1640), (1700, 1760), (1800, 1880)],
    "B": [(2100, 2080), (2200, 2160), (2300, 2240), (2400, 2320), (2500, 2400)],
}
def key(page, name):
    return page.locator(".st-key-" + name)

def click(el):
    el.evaluate("(el) => el.scrollIntoView({block:'center',inline:'nearest'})")
    el.click()

def interact(page, el, *, scroll=True):
    # Real pointer interaction: touch on the mobile context, mouse on desktop.
    if scroll:
        el.scroll_into_view_if_needed(timeout=15000)
    if page.viewport_size["width"] == 390:
        el.tap(timeout=15000)
    else:
        el.click(timeout=15000)

def check_checkbox(page, name):
    wrap = key(page, name)
    box = wrap.get_by_role("checkbox")
    expect(box).to_have_count(1)
    if not box.is_checked():
        label = wrap.locator('label[data-react-aria-pressable="true"]').get_by_test_id("stWidgetLabel")
        expect(label).to_have_count(1)
        interact(page, label)
    expect(box).to_be_checked(timeout=15000)

def prepare(page, lang):
    page.goto(BASE + "/Performance_Lab?lang=" + lang, wait_until="domcontentloaded")
    label = LABELS[lang][0]
    summary = page.get_by_test_id("stExpander").locator("summary").filter(has_text=label)
    expect(summary).to_have_count(1, timeout=60000)
    click(summary)
    check_checkbox(page, "lab_study_enabled")
    expect(key(page, "lab_study_upload").locator("input[type=file]")).to_have_count(1)
    expect(key(page, "lab_study_export")).to_have_count(0)

def source(tag):
    rows = ["participant;group;instrument;unit;occasion;date;protocol;value"]
    for i, pair in enumerate(DATA[tag]):
        for j, value in enumerate(pair, 1):
            rows.append(f"{tag}{i};{tag};cooper;m;T{j};2026-01-0{j};P1;{value}")
    return ("\n".join(rows) + "\n").encode()

def upload(page, lang, tag):
    key(page, "lab_study_upload").locator("input[type=file]").set_input_files(
        {"name": f"synthetic-{tag}.csv", "mimeType": "text/csv", "buffer": source(tag)})
    button = key(page, "lab_study_import").get_by_role("button")
    expect(button).to_be_enabled(timeout=30000)
    click(button)
    expect(page.get_by_text(LABELS[lang][3], exact=True)).to_be_visible(timeout=30000)
    expect(key(page, "lab_study_export")).to_be_visible()

def geometry(page, name):
    return key(page,name).evaluate("""el => {
        const rect=e=>{const r=e.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height}};
        const hit=e=>{const r=e.getBoundingClientRect();const h=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);
            return {rect:rect(e),hit:h?.outerHTML?.slice(0,300),contains:!!h&&e.contains(h)}};
        const combo=el.querySelector('[role=combobox]');
        const list=document.querySelector('[role=listbox]');
        return {viewport:{width:innerWidth,height:innerHeight,visualHeight:visualViewport?.height,offsetTop:visualViewport?.offsetTop},
            field:hit(combo),expanded:combo.getAttribute('aria-expanded'),
            list:list?hit(list):null, options:list?[...list.querySelectorAll('[role=option]')].map(hit):[]};
    }""")

def select(page, name, option, prefix, issues):
    wrap = key(page, name)
    combo = wrap.get_by_role("combobox")
    expect(wrap).to_have_attribute("data-stale", "false", timeout=15000)
    toggle = wrap.locator('button[aria-haspopup="listbox"]')
    expect(toggle).to_have_count(1)
    # Center the field before opening a popup, not after it is open.
    wrap.evaluate("(el)=>el.scrollIntoView({block:'center',inline:'nearest'})")
    page.wait_for_timeout(350)
    records = [{"phase":"before","geometry":geometry(page,name)}]
    multiselect = name == "lab_study_occasions"
    def selected():
        if multiselect:
            return wrap.get_by_test_id("stMultiSelectTagsContainer").get_by_text(option,exact=True).is_visible()
        return combo.input_value() == option
    try:
        if combo.get_attribute("aria-expanded") != "true":
            interact(page, toggle, scroll=False)
        records.append({"phase":"after_toggle","geometry":geometry(page,name)})
        expect(combo).to_have_attribute("aria-expanded", "true", timeout=8000)
        item = page.get_by_role("option", name=option, exact=True)
        expect(item).to_be_visible(timeout=8000)
        records.append({"phase":"before_option","geometry":geometry(page,name)})
        interact(page, item, scroll=False)
        if multiselect:
            expect(wrap.get_by_test_id("stMultiSelectTagsContainer").get_by_text(option, exact=True)).to_be_visible(timeout=8000)
        else:
            expect(combo).to_have_value(option, timeout=8000)
    except Exception as exc:
        # Preserve failed pointer test; a keyboard continuation is a DIFFERENT result.
        issues.append({"widget":name,"option":option,"error":str(exc)})
        records.append({"phase":"pointer_failure","error":str(exc),"geometry":geometry(page,name)})
        page.screenshot(path=str(OUT/f"{prefix}-{name}-{len(issues)}-pointer-fail.png"))
        if not selected():
            combo.press("Escape")
            combo.fill(option)
            item = page.get_by_role("option", name=option, exact=True)
            expect(item).to_be_visible(timeout=15000)
            # Select through the public keyboard interface, never mutate session state.
            combo.press("ArrowDown")
            combo.press("Enter")
            if multiselect:
                expect(wrap.get_by_test_id("stMultiSelectTagsContainer").get_by_text(option, exact=True)).to_be_visible(timeout=15000)
            else:
                expect(combo).to_have_value(option, timeout=15000)
        records.append({"phase":"keyboard_continuation","geometry":geometry(page,name)})
    finally:
        (OUT/f"{prefix}-{name}-{option.replace(' ','_')}-geometry.json").write_text(json.dumps(records,ensure_ascii=False,indent=2))
    if multiselect and combo.get_attribute("aria-expanded") == "true":
        combo.press("Escape")
    expect(wrap).to_have_attribute("data-stale", "false", timeout=15000)

def download(page, name):
    with page.expect_download(timeout=30000) as event:
        click(key(page, name).get_by_role("button"))
    result = event.value
    return Path(result.path()).read_bytes()

def assert_csv(page, tag):
    raw = download(page, "lab_study_export")
    actual = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig")), delimiter=";"))
    expected = list(csv.DictReader(io.StringIO(source(tag).decode()), delimiter=";"))
    assert len(actual) == len(expected)
    assert {tuple(r[k] for k in r if k != "value") + (float(r["value"]),) for r in actual} == {
        tuple(r[k] for k in r if k != "value") + (float(r["value"]),) for r in expected}
    return len(actual)

def analyze(page, lang, tag, prefix, issues):
    select(page, "lab_study_group", tag, prefix, issues)
    select(page, "lab_study_occasions", "T1", prefix, issues)
    select(page, "lab_study_occasions", "T2", prefix, issues)
    select(page, "lab_study_method", LABELS[lang][1], prefix, issues)
    check_checkbox(page, "lab_study_assumptions")
    click(key(page, "lab_study_panel").get_by_role("button"))
    understand = key(page, "lab_study_analysis_export_understand")
    expect(understand).to_be_visible(timeout=30000)
    expect(page.get_by_test_id("stException")).to_have_count(0)
    # A painted chart is required, not merely an enqueued Streamlit element.
    chart = understand.locator("canvas, svg.marks, svg[role='graphics-document']")
    expect(chart.first).to_be_visible(timeout=30000)
    chart.first.evaluate("(el) => el.scrollIntoView({block:'center'})")
    image_path = OUT / f"{prefix}-chart.png"
    # Wait for a painted blue mean series; record actual screenshot pixels.
    # Exact RGB with tolerance for antialiasing, not an arbitrary nonblank canvas.
    blue = 0
    for _ in range(20):
        chart.first.screenshot(path=str(image_path), animations="disabled")
        with Image.open(image_path) as im:
            w, h = im.size
            blue = sum(1 for r,g,b in im.convert("RGB").getdata()
                       if abs(r-21) <= 24 and abs(g-82) <= 24 and abs(b-248) <= 24)
        if w >= 100 and h >= 80 and blue >= 15:
            break
        page.wait_for_timeout(250)
    assert w >= 100 and h >= 80 and blue >= 15, (w,h,blue)
    # Preserve DOM and accessibility evidence; canvas may not expose axis text.
    dom = chart.first.evaluate("(el) => ({tag:el.tagName, label:el.getAttribute('aria-label'), text:el.textContent, labels:[...el.querySelectorAll('[aria-label]')].map(x=>x.getAttribute('aria-label'))})")
    # Strengthen oracle: verify rendered SVG accessibility axes and mean labels.
    labels = dom["labels"]
    assert any("X-axis" in label and "T1, T2" in label for label in labels), labels
    assert any("Y-axis titled 'm'" in label for label in labels), labels
    mean_label = {"fr":"Moyenne","en":"Mean","ar":"المتوسط"}[lang]
    for j in (0,1):
        expected_mean=statistics.mean(row[j] for row in DATA[tag])
        assert any(f"T{j+1}; m: {expected_mean}; {mean_label}: {expected_mean:.2f}" in label for label in labels), labels
    page.screenshot(path=str(OUT / f"{prefix}-page.png"), animations="disabled")
    delta = [y-x for x,y in DATA[tag]]
    avg = statistics.mean(delta)
    sd = statistics.stdev(delta)
    expected = {"n":len(delta), "df":len(delta)-1,"mean_difference":avg,
                "dz":avg/sd,"t":avg/(sd/math.sqrt(len(delta)))}
    # Scope the metric to the actual result card; compare displayed signed delta.
    shown = understand.get_by_test_id("stMetricValue").all_text_contents()
    displayed = f"{avg:+.2f}".replace(".", ",") if lang=="fr" else f"{avg:+.2f}"
    assert any(displayed in x for x in shown), (displayed,shown)
    # Find the collapsed export expander by its actual contained widget (not translated text).
    panel = page.get_by_test_id("stExpander").filter(has=key(page,"lab_study_analysis_export"))
    # Select the innermost of the two nested expanders.
    summary = panel.last.locator(":scope > details > summary")
    expect(summary).to_have_count(1)
    click(summary)
    raw = download(page,"lab_study_analysis_export")
    result = json.loads(raw)
    for k,v in expected.items():
        assert math.isclose(result[k],v,rel_tol=1e-10,abs_tol=1e-10), (k,result[k],v)
    assert result["method"]=="paired_t" and result["unit"]=="m"
    assert result["group"]==tag and result["occasions"]==["T1","T2"]
    assert result["n_complete"]==len(delta) and result["n_excluded"]==0
    (OUT/f"{prefix}-result.json").write_bytes(raw)
    evidence = {"expected":expected,"displayed_metrics":shown,"chart":{"width":w,"height":h,"blue_pixels":blue,"dom":dom},
                "scope":"Pixel proof plus rendered SVG axis and mean labels; not exhaustive coordinate validation.",
                "csv_rows":assert_csv(page,tag)}
    (OUT/f"{prefix}-evidence.json").write_text(json.dumps(evidence,ensure_ascii=False,indent=2))
    return evidence

def run(engine, lang):
    browser = engine.launch()
    a = browser.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True,accept_downloads=True)
    b = browser.new_context(viewport={"width":1280,"height":900},accept_downloads=True)
    pa,pb = a.new_page(), b.new_page()
    prefix = engine.name+"-"+lang
    issues = []
    try:
        prepare(pa,lang)
        upload(pa,lang,"A")
        prepare(pb,lang)
        # B starts empty even after A imports; actual distinct browser contexts on same server.
        upload(pb,lang,"B")
        analyze(pa,lang,"A",prefix+"-A",issues)
        analyze(pb,lang,"B",prefix+"-B",issues)
        assert_csv(pa,"A")
        assert_csv(pb,"B")
        click(key(pb,"lab_study_clear").get_by_role("button"))
        expect(key(pb,"lab_study_export")).to_have_count(0,timeout=30000)
        assert_csv(pa,"A")
        if issues:
            print("A6_LAB_KEYBOARD_CONTINUATION "+json.dumps({"engine":engine.name,"language":lang,"pointer_issues":issues},ensure_ascii=False),flush=True)
            return {"engine":engine.name,"language":lang,"status":"POINTER_FAIL_KEYBOARD_COMPLETE","contexts":2,"issues":issues}
        print("A6_LAB_BROWSER_PASS "+json.dumps({"engine":engine.name,"language":lang,"contexts":2,"A_rows":8,"B_rows":10,"clear_isolation":True}),flush=True)
        return {"engine":engine.name,"language":lang,"status":"PASS","contexts":2}
    except Exception as exc:
        for page,tag in ((pa,"A"),(pb,"B")):
            try:
                page.screenshot(path=str(OUT/f"{prefix}-{tag}-FAIL.png"))
                (OUT/f"{prefix}-{tag}-FAIL.html").write_text(page.content())
            except Exception:
                pass
        traceback.print_exc()
        return {"engine":engine.name,"language":lang,"status":"FAIL","error":str(exc),"pointer_issues":issues}
    finally:
        a.close()
        b.close()
        browser.close()

def main():
    rows=[]
    with sync_playwright() as p:
        for engine in (p.chromium,p.webkit):
            for lang in ("fr","en","ar"):
                rows.append(run(engine,lang))
    (OUT/"summary.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2))
    assert len(rows)==6 and all(x["status"]=="PASS" for x in rows), rows

if __name__=="__main__":
    main()
