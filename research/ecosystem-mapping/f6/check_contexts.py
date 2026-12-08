"""F6: compare preserved historical ranking, then check synthetic ecosystem boundaries.
Run separately under each pinned application's own environment.
No votes, no real admission, no network calls."""
import json
from pathlib import Path
import sys
root=Path(sys.argv[1]).resolve()
mode=sys.argv[2]
out=Path(sys.argv[3]).resolve()
sys.path.insert(0,str(root/"src"))
from acpa_msmda.real_catalog import recommend,load_real_tools
queries=["course endurance sans connexion","basket tactique et score","gymnastique ressources sans connexion","badminton","volley score","zzzzxyz"]
rows=[]
for query in queries:
    r=recommend(query,votes={})
    items=r["matches"]
    if "sans connexion" in query:
        assert all(x["requirement"]!="internet" for x in items)
    if query=="zzzzxyz":
        assert items==[]
    rows.append({"query":query,"matches":[{k:x.get(k) for k in ("id","fit","score","relevance","verified","criteria_total","requirement")} for x in items]})
catalogue=load_real_tools()
assert len(catalogue)==2466
(out/f"{mode}-historical.json").write_text(json.dumps({"catalogue_count":len(catalogue),"contexts":rows},ensure_ascii=False,sort_keys=True,indent=2),encoding="utf-8")
if mode=="candidate":
    from acpa_msmda.experimental_ecosystem import solve_fixture,GATES
    def tool(id,functions,**extra):
        return dict({"id":id,"product":id,"mode":"TEST_FIXTURE","review":"FIXTURE_APPROVED","gates":dict.fromkeys(GATES,"COMPATIBLE"),"offline":True,"cost":0,"period":"session","currency":"MAD","load":1,"device_slots":{"during":0},"functions":functions,"requires":[],"incompatible":[]},**extra)
    ctx={"required":["F04","F06"],"optional":[],"budget_mad":100,"period":"session","devices":1,"offline":True,"unsupported_requirements":[]}
    pair=[tool("fixture-a",["F04"]),tool("fixture-b",["F06"])]
    results={"complementarity":solve_fixture(ctx,pair),"unknown_offline":solve_fixture(ctx,[pair[0],tool("fixture-b",["F06"],offline=None)]),"bounded":solve_fixture(ctx,pair,max_combinations=1)}
    assert results["complementarity"]["selected"]["ids"]==["fixture-a","fixture-b"]
    assert results["complementarity"]["best_individual"]["uncovered_required"]
    assert results["unknown_offline"]["selected"] is None
    assert results["bounded"]["status"]=="INCOMPLETE_SEARCH" and results["bounded"]["selected"] is None
    (out/"candidate-fixture.json").write_text(json.dumps(results,sort_keys=True,indent=2))
print("F6_CONTEXT_PASS",mode,len(rows),flush=True)
