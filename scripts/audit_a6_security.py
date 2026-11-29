"""A6 read-only scan. Never emit secret values, raw scanner reports or locations."""
import collections
import datetime
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import tempfile

def run():
    binary, target = sys.argv[1:]
    output = pathlib.Path(target)
    output.mkdir(parents=True, exist_ok=True)
    report = {"utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
              "commit": subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
              "requirements_sha256": hashlib.sha256(pathlib.Path("requirements.txt").read_bytes()).hexdigest(),
              "reachable_refs": len(subprocess.check_output(["git","for-each-ref","--format=%(objectname)"],text=True).splitlines()),
              "reachable_commits": int(subprocess.check_output(["git","rev-list","--all","--count"],text=True)),
              "shallow": subprocess.check_output(["git","rev-parse","--is-shallow-repository"],text=True).strip(),
              "limits": ["reachable fetched refs only; not deleted refs or external storage", "pattern scanner may miss secrets", "pinned requirements list only; no dependency resolution, no OS or runtime audit", "advisory source PyPI; time-dependent"]}
    with tempfile.TemporaryDirectory(prefix="a6-private-") as tmp:
        tmp=pathlib.Path(tmp)
        secret_path=tmp/"secret.json"
        with (tmp/"secret.log").open("wb") as log:
            r=subprocess.run([binary,"git","--log-opts=--all","--redact=100","--report-format=json",
                              "--report-path",str(secret_path),"--exit-code=3","."],stdout=log,stderr=log,timeout=600)
        secret={"tool":"gitleaks","version":"8.30.1","returncode":r.returncode,"status":"BLOCKED"}
        try:
            raw=json.loads(secret_path.read_text()) if secret_path.exists() else None
            if isinstance(raw,list) and all(isinstance(x,dict) for x in raw):
                counts=collections.Counter(str(x.get("RuleID","unknown")) for x in raw)
                secret.update({"findings":len(raw),"rule_counts":{k:v for k,v in counts.items() if re.fullmatch("[a-zA-Z0-9_-]{1,80}",k)}})
                if r.returncode==3 and raw:
                    secret["status"]="FINDINGS_NEED_PRIVATE_TRIAGE"
                elif r.returncode==0 and not raw and report["shallow"]=="false":
                    secret["status"]="NO_MATCHES_IN_SCANNED_HISTORY"
            # If a zero-result report is missing, remain blocked rather than infer success.
        except (ValueError,OSError,TypeError):
            pass
        report["secret_scan"]=secret
        dep_path=tmp/"dep.json"
        with (tmp/"dep.log").open("wb") as log:
            r=subprocess.run([sys.executable,"-m","pip_audit","--no-deps","--disable-pip","--vulnerability-service","pypi","-r","requirements.txt","-f","json","-o",str(dep_path)],stdout=log,stderr=log,timeout=600)
        dep={"tool":"pip-audit","version":"2.10.1","returncode":r.returncode,"status":"BLOCKED"}
        try:
            raw=json.loads(dep_path.read_text())
            rows=raw["dependencies"]
            declared={line.split("==",1)[0].strip().lower().replace("_","-") for line in pathlib.Path("requirements.txt").read_text().splitlines() if "==" in line and not line.lstrip().startswith("#")}
            audited={str(x.get("name","")).lower().replace("_","-") for x in rows if "vulns" in x and "skip_reason" not in x}
            findings=[{"package":x["name"],"version":x["version"],"id":v["id"],"fix_versions":v.get("fix_versions",[])}
                      for x in rows for v in x.get("vulns",[])]
            dep.update({"declared_packages":len(declared),"audited_packages":len(audited),"missing_or_skipped":sorted(declared-audited),"findings":findings})
            if declared==audited and r.returncode in (0,1):
                if r.returncode==0 and not findings: dep["status"]="NO_KNOWN_ADVISORIES_IN_LIST"
                elif r.returncode==1 and findings: dep["status"]="ADVISORIES_FOUND"
        except (ValueError,OSError,TypeError,KeyError):
            pass
        report["dependency_scan"]=dep
    (output/"summary.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    print("A6_SCAN_SUMMARY "+json.dumps(report),flush=True)
    if report["secret_scan"]["status"]!="NO_MATCHES_IN_SCANNED_HISTORY" or report["dependency_scan"]["status"]!="NO_KNOWN_ADVISORIES_IN_LIST":
        raise SystemExit(1)

if __name__=="__main__":
    run()
