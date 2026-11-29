"""A6 journal/feedback acceptance on loopback, disposable data only."""
import io
import json
import os
from pathlib import Path
from openpyxl import Workbook, load_workbook
from playwright.sync_api import sync_playwright, expect

OUT=Path("a6-journal-feedback-evidence")
OUT.mkdir(exist_ok=True)
BASE="http://127.0.0.1:8501"
VOTES=Path(os.environ["ACPA_FEEDBACK_PATH"])
assert VOTES.is_absolute() and VOTES.parent.name.startswith("a6-fixture-")
HEADERS={
    "Cycles":("Cycle","Début","Fin","APS"),
    "Journal":("ID","Date","Groupe","APS","Niveau","Cycle","Séance","Durée (min)","Objectifs","Statut","Bilan pédagogique"),
    "Créneaux":("Groupe","Niveau","Jour (0=lundi)","Durée (min)","Début (min depuis minuit)"),
    "Interruptions":("Début","Fin"),
    "Projets":("Groupe","Cycle","Niveau","Profil","Classe","Module","Objectifs institutionnels","Référence","Diagnostic","Objectif terminal","Progression","Évaluation"),
    "ACPA":("Format","Version"),
}
def expected(tag):
    if not tag:
        return {**{name:[] for name in HEADERS},"ACPA":[["journal",1]]}
    group=f"TEST_{tag}"
    return {
        "Cycles":[[1,"2026-09-07","2026-10-17","Triple saut"]],
        "Journal":[[f"test-{tag}","2026-09-07",group,"Triple saut","Lycée",1,1,60,f"OBJECTIF_{tag}","Prévue",f"BILAN_{tag}"]],
        "Créneaux":[[group,"Lycée",0,60,480]],
        "Interruptions":[["2026-09-14","2026-09-14"]],
        "Projets":[[group,1,"Lycée","MA","TC",f"MODULE_{tag}",None,None,f"DIAG_{tag}",f"CIBLE_{tag}",None,None]],
        "ACPA":[["journal",1]],
    }
def workbook(tag, invalid=False):
    wb=Workbook()
    wb.remove(wb.active)
    for name,header in HEADERS.items():
        ws=wb.create_sheet(name)
        ws.append(header)
        for row in expected(tag)[name]:
            ws.append(row)
    if invalid:
        wb["Journal"]["I2"]="=1+1"
    out=io.BytesIO()
    wb.save(out)
    wb.close()
    return out.getvalue()
def decode(raw):
    wb=load_workbook(io.BytesIO(raw),read_only=True,data_only=False)
    try:
        assert set(wb.sheetnames)==set(HEADERS)
        data={}
        for name,header in HEADERS.items():
            rows=list(wb[name].values)
            assert tuple(rows[0])==header
            data[name]=[list(r) for r in rows[1:]]
        return data
    finally:
        wb.close()
def click(locator):
    locator.evaluate("(el)=>el.scrollIntoView({block:'center',inline:'nearest'})")
    locator.click(timeout=20000)
def btn(page,label):
    return page.get_by_role("button",name=label,exact=True)
def backup_panel(page):
    return page.get_by_test_id("stExpander").filter(has=page.get_by_text("Sauvegarder ou restaurer le journal",exact=True))
def visit(page):
    page.goto(BASE+"/Cahier_Journalier?lang=fr",wait_until="domcontentloaded")
    panel=backup_panel(page)
    expect(panel).to_have_count(1,timeout=60000)
    summary=panel.locator("summary")
    click(summary)
    expect(btn(page,"Sauvegarder mes données")).to_be_visible()
def export(page,tag,prefix):
    with page.expect_download(timeout=30000) as event:
        click(btn(page,"Sauvegarder mes données"))
    raw=Path(event.value.path()).read_bytes()
    actual=decode(raw)
    assert actual==expected(tag),(prefix,actual,expected(tag))
    (OUT/f"{prefix}.xlsx").write_bytes(raw)
    return actual
def upload(page,tag,invalid=False):
    page.locator(".st-key-journal_upload input[type=file]").set_input_files(
        {"name":f"test-{tag}.xlsx","mimeType":"application/vnd.openxmlformats-officedocument.spreadsheetml.sheet","buffer":workbook(tag,invalid)})
    if invalid:
        expect(page.get_by_text("Fichier de sauvegarde invalide ou incompatible.",exact=True)).to_be_visible(timeout=30000)
        expect(page.locator(".st-key-journal_restore")).to_have_count(0)
    else:
        action=page.locator(".st-key-journal_restore").get_by_role("button")
        expect(action).to_be_visible(timeout=30000)
        click(action)
        expect(page.get_by_test_id("stException")).to_have_count(0)
        # Wait for restored entry selection, proving the rerun completed.
        expect(page.get_by_role("combobox",name="Séance à consulter")).to_have_value(
            __import__("re").compile(f"TEST_{tag}"),timeout=30000)
def journal(engine):
    browser=engine.launch()
    a=browser.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True,accept_downloads=True)
    b=browser.new_context(viewport={"width":1280,"height":900},accept_downloads=True)
    pa,pb=a.new_page(),b.new_page()
    prefix=engine.name
    try:
        visit(pa)
        export(pa,None,prefix+"-A-empty")
        upload(pa,"A")
        export(pa,"A",prefix+"-A-restored")
        visit(pb)
        export(pb,None,prefix+"-B-empty-after-A")
        upload(pb,"B")
        export(pb,"B",prefix+"-B-restored")
        upload(pb,"X",invalid=True)
        export(pb,"B",prefix+"-B-after-invalid")
        export(pa,"A",prefix+"-A-after-B")
        # Restoration of a different valid dossier must replace only B.
        upload(pb,"C")
        export(pb,"C",prefix+"-B-replaced")
        export(pa,"A",prefix+"-A-final")
        print("A6_JOURNAL_PASS "+json.dumps({"engine":prefix,"contexts":2,"backups":8,"sheets":6,"invalid_restore_retained":True}),flush=True)
    except Exception:
        for p,tag in ((pa,"A"),(pb,"B")):
            p.screenshot(path=str(OUT/f"{prefix}-{tag}-FAIL.png"))
            (OUT/f"{prefix}-{tag}-FAIL.html").write_text(p.content())
        raise
    finally:
        a.close();b.close();browser.close()
def vote_count():
    if not VOTES.exists():
        return []
    return [json.loads(x) for x in VOTES.read_text().splitlines()]
def votes(engine):
    # Test feedback explicitly in a disposable local file, never actual user votes.
    assert not VOTES.exists()
    target=json.loads((OUT/"vote-target.json").read_text())
    browser=engine.launch()
    contexts=[browser.new_context(viewport={"width":1280,"height":900}) for _ in range(2)]
    pages=[c.new_page() for c in contexts]
    try:
        for p in pages:
            p.goto(BASE+"/Technologies_Reelles?lang=fr",wait_until="domcontentloaded")
            field=p.get_by_role("textbox",name="Nom de l'outil",exact=True)
            expect(field).to_be_visible(timeout=60000)
            field.fill(target["name"])
            field.press("Tab")
            # The button exists in the closed expander DOM, but is not yet accessible by role.
            wrapper=p.locator(".st-key-yes_"+target["id"])
            expect(wrapper).to_have_count(1,timeout=30000)
            panel=p.get_by_test_id("stExpander").filter(has=wrapper)
            expect(panel).to_have_count(1)
            click(panel.locator("summary"))
            yes=wrapper.get_by_role("button")
            expect(yes).to_be_visible(timeout=15000)
        a,b=pages
        def button(p,prefix):
            return p.locator(".st-key-"+prefix+"_"+target["id"]).get_by_role("button")
        click(button(a,"yes"))
        expect(button(a,"yes")).to_have_attribute("kind","primary",timeout=15000)
        assert len(vote_count())==1
        click(button(a,"yes"))
        expect(button(a,"yes")).to_have_attribute("kind","primary",timeout=15000)
        assert len(vote_count())==1
        click(button(b,"yes"))
        expect(button(b,"yes")).to_have_attribute("kind","primary",timeout=15000)
        assert len(vote_count())==2
        click(button(b,"no"))
        expect(button(b,"no")).to_have_attribute("kind","primary",timeout=15000)
        rows=vote_count()
        assert len(rows)==4
        assert all(set(row)=={"tool","useful","delta","day"} and row["tool"]==target["id"] for row in rows)
        assert sum(row["delta"] for row in rows if row["useful"])==1
        assert sum(row["delta"] for row in rows if not row["useful"])==1
        (OUT/"votes-observed.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2))
        print("A6_FEEDBACK_BROWSER_PASS two sessions, duplicate ignored, change replaces, final 1+1",flush=True)
    except Exception:
        for i,p in enumerate(pages):
            p.screenshot(path=str(OUT/f"votes-{i}-FAIL.png"))
            (OUT/f"votes-{i}-FAIL.html").write_text(p.content())
        raise
    finally:
        for c in contexts:c.close()
        browser.close()
def main():
    failures=[]
    with sync_playwright() as p:
        for engine in (p.chromium,p.webkit):
            try:journal(engine)
            except Exception as exc:
                import traceback;traceback.print_exc();failures.append(str(exc))
        try:votes(p.chromium)
        except Exception as exc:
            import traceback;traceback.print_exc();failures.append(str(exc))
    assert not failures,failures
if __name__=="__main__": main()
