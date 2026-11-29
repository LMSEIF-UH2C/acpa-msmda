"""SEC-08: bounded influence of anonymous opinions; no change to ranking rules."""
import hashlib
import json
import tempfile
from pathlib import Path
from acpa_msmda.real_catalog import recommend, DEFAULT_PATH
from acpa_msmda.experimental_ecosystem import compare_historical_native, solve_fixture
from acpa_msmda import feedback

OUT=Path("a6-journal-feedback-evidence")
OUT.mkdir(exist_ok=True)
query="badminton"
sha=hashlib.sha256(DEFAULT_PATH.read_bytes()).hexdigest()
baseline=recommend(query,votes={})
ids=[x["id"] for x in baseline["matches"]]
assert len(ids)>1 and not baseline["ranking_validated"]
# Select an actual low-ranked eligible candidate, not a manually invented score.
target=baseline["matches"][-1]
tid=target["id"]
(OUT/"vote-target.json").write_text(json.dumps({"id":tid,"name":target["name"]},ensure_ascii=False))
def ranks(votes):
    result=recommend(query,votes={tid:votes})
    assert not result["ranking_validated"]
    assert set(ids)=={x["id"] for x in result["matches"]}
    rows=result["matches"]
    i=next(i for i,r in enumerate(rows) if r["id"]==tid)
    return {"rank":i+1,"fit":rows[i]["fit"],"criteria_total":rows[i]["criteria_total"],"verified":rows[i]["verified"]}
data={str(k):ranks(k) for k in [-100,-3,-2,-1,0,1,2,3,100]}
assert data["100"]==data["3"] and data["-100"]==data["-3"]
assert data["3"]["fit"]-data["0"]["fit"]<=6.000001
assert data["0"]["fit"]-data["-3"]["fit"]<=6.000001
assert all(x["criteria_total"]==data["0"]["criteria_total"] and x["verified"]==data["0"]["verified"] for x in data.values())
assert data["3"]["rank"]<data["0"]["rank"]
# Votes must not admit a known internet-only tool when offline.
offline=recommend("course endurance sans connexion",votes={x["id"]:100 for x in recommend("course endurance")["matches"]})
assert all(x["requirement"]!="internet" for x in offline["matches"])
native=compare_historical_native(query,catalogue_path=DEFAULT_PATH,expected_sha256=sha)
assert native["votes"]=="NEUTRAL" and not native["ranking_validated"] and native["coverage"] is None
assert [x["id"] for x in native["results"]]==ids[:5]
assert hashlib.sha256(DEFAULT_PATH.read_bytes()).hexdigest()==sha
(OUT/"ranking-influence.json").write_text(json.dumps({"query":query,"target":tid,"catalogue_sha256":sha,"ranks":data,"offline_gate_preserved":True,"scientific_comparator_neutral":True,"scope":"synthetic opinion totals; descriptive historical ranking only"},ensure_ascii=False,indent=2))
print("A6_SEC08_RANKING "+json.dumps(data),flush=True)
