"""Dedicated hosted preview of the accepted v0.3.0 candidate.
No experimental route without explicit operator opt-in.
Use only in an independently access-controlled Streamlit application.
"""
import json
import os
from pathlib import Path
import runpy
import sys
import tempfile

import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
# Never allow the internal real-configuration review on this hosted entrypoint.
os.environ["ACPA_EXPERIMENTAL_INTERNAL_REVIEW"] = "0"
os.environ.pop("ACPA_EXPERIMENTAL_REVIEW_CONFIG", None)
os.environ.pop("ACPA_EXPERIMENTAL_REVIEW_CONFIG_SHA256", None)

@st.cache_resource(show_spinner=False)
def preview_register():
    from acpa_msmda.experimental_registry import import_snapshot, read_preview
    from acpa_msmda.real_catalog import DEFAULT_PATH
    directory = tempfile.TemporaryDirectory(prefix="acpa-v030-preview-")
    path = Path(directory.name) / "documentary.sqlite"
    manifest = json.loads((ROOT / "data/experimental_documentary_leads.json").read_text(encoding="utf-8"))
    qualifications = json.loads((ROOT / "data/experimental_qualification_proposals.json").read_text(encoding="utf-8"))
    import_snapshot(path, DEFAULT_PATH, manifest, observed_on="2026-11-28", qualification=qualifications)
    result = read_preview(path)
    if result["documentary_leads"] != 34 or result["new_recommendable"] != 0:
        raise RuntimeError("Unexpected preview register")
    return directory, path

# Top-level Streamlit secret read also works when the hosting platform has
# not yet populated environment variables. Missing secret is fail-closed.
try:
    enabled = st.secrets.get("ACPA_HOSTED_PREVIEW", "0") == "1"
except (FileNotFoundError, KeyError):
    enabled = False
os.environ["ACPA_EXPERIMENTAL_ECOSYSTEM"] = "1" if enabled else "0"
if not enabled:
    os.environ.pop("ACPA_EXPERIMENTAL_DB", None)
if enabled:
    try:
        directory, db = preview_register()
        os.environ["ACPA_EXPERIMENTAL_DB"] = str(db)
        os.environ["ACPA_FEEDBACK_PATH"] = str(Path(directory.name) / "preview-votes.jsonl")
    except Exception:
        os.environ["ACPA_EXPERIMENTAL_ECOSYSTEM"] = "0"
        os.environ.pop("ACPA_EXPERIMENTAL_DB", None)
        st.error("Experimental register unavailable; preview disabled.")
        st.stop()
runpy.run_path(str(ROOT / "app.py"), run_name="__main__")
