"""GoEPS launcher: ACPA/MSMDA V3 plus the GoEPS portal on go-eps.space, in the same service.

Start command (Railway V3 service):
    streamlit run goeps_app.py --server.port $PORT --server.address 0.0.0.0

The V3 script actually served is GOEPS_V3_SCRIPT (default app_preview.py, the entry point of the
deploy/v030-preview branch). Requests for another domain than the portal hosts reach V3 unchanged.
Rollback: restore the previous start command (the V3 script itself is not modified).
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

import streamlit as st
from starlette.middleware import Middleware

from goeps_portal import GoEpsPortal

app = st.App(ROOT / os.environ.get("GOEPS_V3_SCRIPT", "app_preview.py"), middleware=[Middleware(GoEpsPortal)])
