"""SEC-08b: real Streamlit widget state and externally pinned synthetic configs."""
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from streamlit.testing.v1 import AppTest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

class ConfirmationTests(unittest.TestCase):
    def test_confirmation_reset_on_changed_or_invalid_dossier(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp)
            manifest=base/"manifest.json"
            manifest.write_text('{"schema_version":1,"records":[],"pairs":[]}')
            config=base/"config.json"
            data={"schema_version":1,"context":{"required":["F06"],"optional":[],"budget_mad":0,
                "period":"session","devices":1,"offline":True,"unsupported_requirements":[]},
                "scenario":{"id":"TEST_ONLY_CONFIRMATION","platform":"test","data_policy":"no personal data","setting":"test"},
                "manifest_path":str(manifest),"manifest_sha256":hashlib.sha256(manifest.read_bytes()).hexdigest()}
            def pin():
                config.write_text(json.dumps(data))
                os.environ["ACPA_EXPERIMENTAL_REVIEW_CONFIG_SHA256"]=hashlib.sha256(config.read_bytes()).hexdigest()
            with patch.dict(os.environ,{"ACPA_EXPERIMENTAL_INTERNAL_REVIEW":"1","ACPA_EXPERIMENTAL_REVIEW_CONFIG":str(config)}):
                pin()
                app=AppTest.from_string("from acpa_msmda.experimental_decision_ui import render_internal_review\nrender_internal_review('unused.sqlite','en',[])")
                app.run()
                self.assertFalse(app.exception)
                self.assertTrue(app.button(key="a5_internal_evaluate").disabled)
                app.checkbox(key="a5_internal_context").check().run()
                self.assertFalse(app.button(key="a5_internal_evaluate").disabled)
                app.run()
                self.assertTrue(app.checkbox(key="a5_internal_context").value)
                # Same live session, changed context and valid new external pin.
                data["context"]["budget_mad"]=10
                pin()
                app.run()
                self.assertFalse(app.exception)
                self.assertFalse(app.checkbox(key="a5_internal_context").value)
                self.assertTrue(app.button(key="a5_internal_evaluate").disabled)
                app.checkbox(key="a5_internal_context").check().run()
                # Manifest changes (not just budget); require fresh consent.
                manifest.write_text('{"schema_version":1,"records":[],"pairs":[]}\n')
                data["manifest_sha256"]=hashlib.sha256(manifest.read_bytes()).hexdigest()
                pin()
                app.run()
                self.assertFalse(app.exception)
                self.assertFalse(app.checkbox(key="a5_internal_context").value)
                self.assertTrue(app.button(key="a5_internal_evaluate").disabled)
                app.checkbox(key="a5_internal_context").check().run()
                good=os.environ["ACPA_EXPERIMENTAL_REVIEW_CONFIG_SHA256"]
                os.environ["ACPA_EXPERIMENTAL_REVIEW_CONFIG_SHA256"]="0"*64
                app.run()
                self.assertFalse(app.exception)
                self.assertEqual(len(app.checkbox),0)
                os.environ["ACPA_EXPERIMENTAL_REVIEW_CONFIG_SHA256"]=good
                app.run()
                self.assertFalse(app.exception)
                self.assertFalse(app.checkbox(key="a5_internal_context").value)
                self.assertTrue(app.button(key="a5_internal_evaluate").disabled)
                app.checkbox(key="a5_internal_context").check().run()
                os.environ["ACPA_EXPERIMENTAL_INTERNAL_REVIEW"]="0"
                app.run()
                self.assertEqual(len(app.checkbox),0)
                os.environ["ACPA_EXPERIMENTAL_INTERNAL_REVIEW"]="1"
                app.run()
                self.assertFalse(app.exception)
                self.assertFalse(app.checkbox(key="a5_internal_context").value)
                self.assertTrue(app.button(key="a5_internal_evaluate").disabled)
