"""A6 bounded AppTest isolation and feedback observation; synthetic data only."""
import json
import os
from pathlib import Path
import sys
import tempfile
from streamlit.testing.v1 import AppTest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from acpa_msmda import feedback

def app_on():
    app=AppTest.from_file(str(ROOT/"app.py"),default_timeout=60)
    app.session_state["lang"]="fr"
    app.run()
    app.switch_page("pages/5_Studio_Pedagogique.py").run()
    assert not app.exception
    return app

def main():
    out=Path("a6-test-evidence")
    out.mkdir(exist_ok=True)
    results={}
    try:
        a,b=app_on(),app_on()
        b_activity=b.selectbox(key="w:activity").value
        b_count=b.number_input(key="w:class_size").value
        a.selectbox(key="w:activity").set_value("Gymnastique").run()
        a.number_input(key="w:class_size").set_value(28).run()
        a.switch_page("pages/3_Espace_Enseignant.py").run()
        b.switch_page("pages/3_Espace_Enseignant.py").run()
        assert not a.exception and not b.exception
        assert a.selectbox(key="w:activity").value=="Gymnastique"
        assert a.number_input(key="w:class_size").value==28
        assert b.selectbox(key="w:activity").value==b_activity
        assert b.number_input(key="w:class_size").value==b_count
        results["session_context"]={"status":"PASS_BOUNDED","scope":"Two AppTest instances, context activity/class size only; not two production WebSocket clients."}
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["ACPA_FEEDBACK_PATH"]=str(Path(tmp)/"votes.jsonl")
            try:
                s1,s2={},{}
                assert feedback.apply_vote(s1,"A6_SYNTHETIC",True)
                assert not feedback.apply_vote(s1,"A6_SYNTHETIC",True)
                assert feedback.apply_vote(s2,"A6_SYNTHETIC",True)
                total=feedback.tallies()["A6_SYNTHETIC"]["useful"]
                assert total==2
                results["feedback"]={"status":"OBSERVED_SESSION_SCOPED_DEDUPLICATION","same_session_duplicate_rejected":True,"separate_session_accepted":True,"aggregate":total,"scope":"Two synthetic session dictionaries, not an attack or public test; ranking impact requires separate evaluation."}
            finally:
                os.environ.pop("ACPA_FEEDBACK_PATH",None)
    finally:
        (out/"session-summary.json").write_text(json.dumps(results,indent=2),encoding="utf-8")
        print("A6_SESSION_SUMMARY "+json.dumps(results),flush=True)
    assert len(results)==2

if __name__=="__main__":
    main()
