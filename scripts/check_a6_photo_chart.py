"""A6 actual browser photo/PDF and complementary chart acceptance; synthetic fixtures only."""
import io
import json
import math
import statistics
import traceback
from pathlib import Path
from PIL import Image, PngImagePlugin
from pypdf import PdfReader
from playwright.sync_api import sync_playwright, expect
import check_a6_lab_browser as lab

OUT=Path("a6-photo-chart-evidence")
OUT.mkdir(exist_ok=True)
lab.OUT=OUT
COLORS={"A":(210,35,45),"B":(25,160,60)}
VALUES={"A":[(1500,1530),(1600,1670),(1700,1720),(1800,1890)],
        "B":[(2100,2080),(2200,2170),(2300,2230),(2400,2390)]}
def fixture(tag):
    image=Image.new("RGB",(240,120),COLORS[tag])
    meta=PngImagePlugin.PngInfo()
    meta.add_text("Comment","TEST_METADATA_"+tag)
    raw=io.BytesIO()
    image.save(raw,format="PNG",pnginfo=meta)
    return raw.getvalue()

def download_pdf(page,prefix,tag,photo):
    button=page.get_by_role("button",name="Scénario (PDF)",exact=True)
    # Evidence from the failed Chromium download: button ancestor was data-stale=true.
    wrapper=button.locator("xpath=ancestor::*[@data-testid='stElementContainer'][1]")
    expect(wrapper).to_have_attribute("data-stale","false",timeout=30000)
    with page.expect_download(timeout=30000) as event:
        lab.click(button)
    raw=Path(event.value.path()).read_bytes()
    (OUT/f"{prefix}.pdf").write_bytes(raw)
    pdf=PdfReader(io.BytesIO(raw),strict=True)
    text="\n".join(p.extract_text() or "" for p in pdf.pages)
    assert "ACPA/MSMDA" in text and "Déroulement" in text and "60 min" in text,text[:500]
    assert f"TEST_OBJECTIF_{tag}" in text,text[:1000]
    other="B" if tag=="A" else "A"
    assert f"TEST_OBJECTIF_{other}" not in text
    found=[]
    for p in pdf.pages:
        for item in p.images:
            image=item.image.convert("RGB")
            if image.size!=(240,120):
                continue
            pixel=image.getpixel((120,60))
            matches=[k for k,c in COLORS.items() if max(abs(a-b) for a,b in zip(c,pixel))<=12]
            found.extend(matches)
            assert "TEST_METADATA_" not in str(item.image.info)
            assert not item.image.getexif()
    assert found==([tag] if photo else []),(prefix,found)
    assert b"TEST_METADATA_" not in raw
    return {"pages":len(pdf.pages),"marker":tag,"embedded_fixture":found,"metadata_marker_absent":True}

def studio(page,tag):
    page.goto(lab.BASE+"/Studio_Pedagogique?lang=fr",wait_until="domcontentloaded")
    # The captured DOM shows the shared context expander closed by default.
    summary=page.get_by_test_id("stExpander").locator("summary").filter(has_text="Votre séance :")
    expect(summary).to_have_count(1,timeout=60000)
    if summary.locator("..").get_attribute("open") is None:
        lab.click(summary)
    field=page.get_by_role("textbox",name="Objectifs de la séance",exact=True)
    expect(field).to_be_visible(timeout=30000)
    field.fill("TEST_OBJECTIF_"+tag)
    field.press("Tab")
    expect(field).to_have_value("TEST_OBJECTIF_"+tag)
    summary=page.get_by_test_id("stExpander").locator("summary").filter(has_text="Photo pédagogique personnelle")
    expect(summary).to_have_count(1)
    lab.click(summary)
    expect(lab.key(page,"photo_upload")).to_have_count(0)
    expect(page.get_by_role("button",name="Supprimer la photo du scénario")).to_have_count(0)

def add_photo(page,tag):
    lab.check_checkbox(page,"photo_permission")
    lab.key(page,"photo_upload").locator("input[type=file]").set_input_files(
        {"name":f"synthetic-{tag}.png","mimeType":"image/png","buffer":fixture(tag)})
    add=page.get_by_role("button",name="Ajouter la photo au scénario",exact=True)
    expect(add).to_be_visible(timeout=20000)
    lab.click(add)
    expect(page.get_by_role("button",name="Supprimer la photo du scénario",exact=True)).to_be_visible(timeout=20000)
    expect(page.get_by_test_id("stException")).to_have_count(0)

def photos(engine):
    browser=engine.launch()
    a=browser.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True,accept_downloads=True)
    b=browser.new_context(viewport={"width":1280,"height":900},accept_downloads=True)
    pa,pb=a.new_page(),b.new_page()
    name=engine.name
    results={}
    try:
        studio(pa,"A")
        results["A-empty"]=download_pdf(pa,name+"-A-empty","A",False)
        add_photo(pa,"A")
        results["A-photo"]=download_pdf(pa,name+"-A-photo","A",True)
        studio(pb,"B")
        results["B-empty-after-A"]=download_pdf(pb,name+"-B-empty-after-A","B",False)
        add_photo(pb,"B")
        results["B-photo"]=download_pdf(pb,name+"-B-photo","B",True)
        results["A-after-B"]=download_pdf(pa,name+"-A-after-B","A",True)
        lab.click(pb.get_by_role("button",name="Supprimer la photo du scénario",exact=True))
        expect(pb.get_by_role("button",name="Supprimer la photo du scénario",exact=True)).to_have_count(0,timeout=20000)
        results["B-removed"]=download_pdf(pb,name+"-B-removed","B",False)
        results["A-final"]=download_pdf(pa,name+"-A-final","A",True)
        print("A6_PHOTO_PDF_PASS "+json.dumps({"engine":name,"pdfs":len(results),"contexts":2}),flush=True)
    except Exception:
        for p,tag in ((pa,"A"),(pb,"B")):
            p.screenshot(path=str(OUT/f"{name}-photo-{tag}-FAIL.png"))
            (OUT/f"{name}-photo-{tag}-FAIL.html").write_text(p.content())
        raise
    finally:
        (OUT/f"{name}-photo-pdf.json").write_text(json.dumps(results,indent=2))
        a.close();b.close();browser.close()

def data():
    rows=["participant;group;instrument;unit;occasion;date;protocol;value"]
    for group,values in VALUES.items():
        for i,pair in enumerate(values):
            for j,v in enumerate(pair,1):
                rows.append(f"{group}{i};{group};cooper;m;T{j};2026-01-0{j};P1;{v}")
    return ("\n".join(rows)+"\n").encode()

def graph_case(engine,method,label,group,occasions):
    browser=engine.launch()
    context=browser.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True,accept_downloads=True)
    page=context.new_page()
    prefix=engine.name+"-"+method
    issues=[]
    try:
        lab.prepare(page,"en")
        lab.key(page,"lab_study_upload").locator("input[type=file]").set_input_files(
            {"name":"synthetic-groups.csv","mimeType":"text/csv","buffer":data()})
        lab.click(lab.key(page,"lab_study_import").get_by_role("button"))
        expect(page.get_by_text("Import accepted",exact=True)).to_be_visible(timeout=30000)
        if group:
            lab.select(page,"lab_study_group",group,prefix,issues)
        for occasion in occasions:
            lab.select(page,"lab_study_occasions",occasion,prefix,issues)
        if method!="descriptive":
            lab.select(page,"lab_study_method",label,prefix,issues)
            lab.check_checkbox(page,"lab_study_assumptions")
        lab.click(lab.key(page,"lab_study_panel").get_by_role("button"))
        understand=lab.key(page,"lab_study_analysis_export_understand")
        expect(understand).to_be_visible(timeout=30000)
        chart=understand.locator("svg.marks, svg[role='graphics-document']").first
        expect(chart).to_be_visible(timeout=30000)
        chart.evaluate("(el)=>el.scrollIntoView({block:'center'})")
        # Verify actual SVG marks, not just existence of an empty SVG.
        labels=chart.evaluate("(el)=>[...el.querySelectorAll('[aria-label]')].map(x=>x.getAttribute('aria-label'))")
        chart.screenshot(path=str(OUT/f"{prefix}-chart.png"),animations="disabled")
        assert len(labels)>=4,labels
        with Image.open(OUT/f"{prefix}-chart.png") as im:
            assert im.width>=100 and im.height>=80
            assert len(im.convert("RGB").getcolors(maxcolors=im.width*im.height))>8
        panel=page.get_by_test_id("stExpander").filter(has=lab.key(page,"lab_study_analysis_export"))
        lab.click(panel.last.locator(":scope > details > summary"))
        raw=lab.download(page,"lab_study_analysis_export")
        (OUT/f"{prefix}-downloaded-result.json").write_bytes(raw)
        result=json.loads(raw)
        assert result["method"]==method and result["unit"]=="m"
        if method=="mixed_anova":
            assert result["selected_group"] is None and result["occasions"]==2
            assert result["occasion_labels"]==occasions
            # Independent balanced 2x2 oracle: between-group t on subject averages,
            # interaction t on changes; time tests the average change with pooled error.
            avg_a=[statistics.mean(pair) for pair in VALUES["A"]]
            avg_b=[statistics.mean(pair) for pair in VALUES["B"]]
            d_a=[b-a for a,b in VALUES["A"]]; d_b=[b-a for a,b in VALUES["B"]]
            def f_reference(a,b,sign=-1):
                return (statistics.mean(a)+sign*statistics.mean(b))**2/(statistics.variance(a)/len(a)+statistics.variance(b)/len(b))
            reference={"group":(f_reference(avg_a,avg_b),0.0010582462245915564),
                       "time":(f_reference(d_a,d_b,1),0.3801043611196269),
                       "group_time":(f_reference(d_a,d_b),0.006914577539409441)}
            for effect,(f,p) in reference.items():
                observed=result[effect]
                assert (observed["df1"],observed["df2"])==(1,6)
                assert math.isclose(observed["F"],f,rel_tol=1e-10),observed
                assert math.isclose(observed["p"],p,rel_tol=1e-10),observed
                assert math.isclose(observed["partial_eta2"],f/(f+6),rel_tol=1e-10),observed
            assert "Mean (m)" in chart.evaluate("(el)=>el.textContent") or any("Mean (m)" in v for v in labels)
        else:
            assert result["group"]==group and result["occasions"]==occasions
        if method=="pearson":
            a,b=zip(*VALUES["A"])
            assert result["n"]==len(a) and math.isclose(result["r"],statistics.correlation(a,b),rel_tol=1e-10)
            assert all(any(f"T1: {x}" in s and f"T2: {y}" in s for s in labels) for x,y in VALUES["A"]),labels
        elif method=="descriptive":
            for j,o in enumerate(occasions):
                mean=statistics.mean(x[j] for x in VALUES["A"])
                assert any(o in s and f"{mean:.2f}" in s for s in labels),labels
            assert result["n_complete"]==4
        elif method=="welch":
            a=[x[0] for x in VALUES["A"]]; b=[x[0] for x in VALUES["B"]]
            delta=statistics.mean(a)-statistics.mean(b)
            t=delta/math.sqrt(statistics.variance(a)/len(a)+statistics.variance(b)/len(b))
            assert result["n1"]==result["n2"]==4 and math.isclose(result["t"],t,rel_tol=1e-10)
            assert math.isclose(result["mean_difference"],delta,rel_tol=1e-10)
            for g,v in (("A",a),("B",b)):
                assert any(g in s and f"{statistics.mean(v):.2f}" in s for s in labels),labels
        elif method=="mixed_anova":
            assert result["included"]==[4,4] and result["group_labels"]==["A","B"]
            for g,vals in VALUES.items():
                for j,o in enumerate(occasions):
                    mean=statistics.mean(x[j] for x in vals)
                    assert any(g in s and o in s and f"{mean:.2f}" in s for s in labels),labels
        assert not issues,issues
        expect(page.get_by_test_id("stException")).to_have_count(0)
        (OUT/f"{prefix}-proof.json").write_text(json.dumps({"result":result,"labels":labels},ensure_ascii=False,indent=2))
        print("A6_CHART_PASS "+json.dumps({"engine":engine.name,"method":method,"labels":len(labels)}),flush=True)
    except Exception:
        page.screenshot(path=str(OUT/f"{prefix}-FAIL.png"))
        (OUT/f"{prefix}-FAIL.html").write_text(page.content())
        raise
    finally:
        context.close();browser.close()

def main():
    failures=[]
    with sync_playwright() as p:
        for engine in (p.chromium,p.webkit):
            try:photos(engine)
            except Exception as exc:traceback.print_exc();failures.append(str(exc))
            for method,label,group,occasions in (("descriptive","Descriptive","A",["T1","T2"]),("pearson","Pearson","A",["T1","T2"]),("welch","Welch t",None,["T1"]),("mixed_anova","Mixed ANOVA",None,["T1","T2"])):
                try:graph_case(engine,method,label,group,occasions)
                except Exception as exc:traceback.print_exc();failures.append(str(exc))
    assert not failures,failures
if __name__=="__main__":main()
