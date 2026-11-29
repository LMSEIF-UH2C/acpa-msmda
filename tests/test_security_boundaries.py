"""Bounded local regression probes for SEC-03/07/09; no network or real data."""
import csv
import io
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from acpa_msmda import longitudinal as l, teaching_photos as photos
from acpa_msmda.experimental_registry import SCHEMA, _add, _documentary_rows, read_preview
from acpa_msmda.experimental_ecosystem import GATES, solve_fixture
from acpa_msmda import teacher_workbooks as x
from PIL import Image

REG={"sprint":{"unit":"s"}}
HEADER=";".join(l.FIELDS)+"\n"
ROW="E01;G1;sprint;s;T1;2026-01-01;P1;4\n"

class SecurityBoundaryTests(unittest.TestCase):
    def test_secret_ignore_rules(self):
        # Fresh temp git repo, not the working tree; create no secret contents.
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git","init","-q",tmp],check=True)
            (Path(tmp)/".gitignore").write_bytes((ROOT/".gitignore").read_bytes())
            ignored=[".env",".env.local","nested/.env.prod",".streamlit/secrets.toml","deploy.key","nested/id_ed25519","cert.pem","secret.p12","secret.pfx"]
            allowed=[".env.example",".env.sample","docs/readme.md","data/sample.json","src/example.py"]
            for name in ignored+allowed:
                result=subprocess.run(["git","-C",tmp,"check-ignore","-q","--",name])
                self.assertEqual(result.returncode,0 if name in ignored else 1,name)
    def test_long_csv_byte_limit(self):
        with self.assertRaisesRegex(ValueError,"file size"):
            l.parse_long_csv(b"x"*(l.MAX_BYTES+1),REG)
    def test_long_csv_row_limit_real_boundary(self):
        data=(HEADER+"".join(f"E{i};G1;sprint;s;T1;2026-01-01;P1;4\n" for i in range(l.MAX_ROWS+1))).encode()
        self.assertLess(len(data),l.MAX_BYTES)
        rows=l.parse_long_csv(data.rsplit(b"\n",2)[0]+b"\n",REG)
        self.assertEqual(len(rows),l.MAX_ROWS)
        with self.assertRaisesRegex(ValueError,"row limit"):
            l.parse_long_csv(data,REG)
    def test_csv_parser_errors_are_controlled(self):
        for data in [b'"'+b'x'*(csv.field_size_limit()+1)+b'"\n',
                     HEADER.encode()+b'"'+b'x'*(csv.field_size_limit()+1)+b'"\n',
                     HEADER.encode()+b'"unterminated\n']:
            self.assertLess(len(data),l.MAX_BYTES)
            with self.subTest(size=len(data)),self.assertRaisesRegex(ValueError,"Invalid CSV"):
                l.parse_long_csv(data,REG)
        self.assertEqual(l.parse_long_csv((HEADER+ROW).encode(),REG)[0]["value"],4)
    def test_csv_coded_fields_cannot_be_formulas(self):
        for code in ("=1+1","+1","-1","@A","<b>test</b>","../test"):
            with self.subTest(code=code),self.assertRaises(ValueError):
                l.parse_long_csv((HEADER+ROW.replace("E01",code,1)).encode(),REG)
    def test_xlsx_rejects_external_or_nonworksheet_targets(self):
        ns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"
        for target,mode in [("../fixture.xml","Internal"),("worksheets/sheet1.xml","External"),("https://example.invalid/test.xml","External"),("worksheets/other.xml","Internal")]:
            out=io.BytesIO()
            with zipfile.ZipFile(out,"w") as z:
                z.writestr("xl/workbook.xml",f'<workbook xmlns="{ns}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="Study" sheetId="1" r:id="rId1"/></sheets></workbook>')
                z.writestr("xl/_rels/workbook.xml.rels",f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Target="{target}" TargetMode="{mode}"/></Relationships>')
                z.writestr("xl/worksheets/sheet1.xml","<worksheet/>")
            with self.subTest(target=target),self.assertRaisesRegex(ValueError,"External worksheet|Unsupported sheet path"):
                l.parse_long_xlsx(out.getvalue(),REG)
    def test_zip_entry_count_limits(self):
        for count,func in [(501,lambda raw:l.parse_long_xlsx(raw,REG)),(101,x.restore_journal_xlsx)]:
            out=io.BytesIO()
            with zipfile.ZipFile(out,"w") as z:
                for i in range(count):
                    z.writestr(f"fixture-{i}.txt","")
            with self.subTest(count=count),self.assertRaises(ValueError):
                func(out.getvalue())
    def test_sql_values_literal_and_table_allowlist(self):
        with tempfile.TemporaryDirectory() as tmp:
            db=sqlite3.connect(Path(tmp)/"fixture.sqlite")
            try:
                db.executescript(SCHEMA)
                literal="test' OR '1'='1"
                self.assertEqual(_add(db,"record",(literal,"doc_web","x","fixture")),1)
                self.assertEqual(_add(db,"record",(literal,"doc_web","x","fixture")),0)
                self.assertEqual(db.execute("SELECT id FROM record").fetchall(),[(literal,)])
                with self.assertRaises(KeyError):
                    _add(db,"record; invalid",("x","doc_web","y","fixture"))
                self.assertEqual(db.execute("SELECT COUNT(*) FROM record").fetchone()[0],1)
            finally:
                db.close()
    def test_documentary_links_policy(self):
        row={"source":"doc_web","id":"test","name":"Synthetic","category":"test","kind":"software","url":"https://example.invalid/test","date":"2026-01-01"}
        self.assertEqual(len(_documentary_rows({"schema_version":1,"records":[row]})),1)
        for url in ("http://example.invalid","file:///tmp/test","javascript:alert(1)","https://user:pass@example.invalid","https:///test"):
            with self.subTest(url=url),self.assertRaises(ValueError):
                _documentary_rows({"schema_version":1,"records":[{**row,"url":url}]})
    def test_photo_guard_and_valid_decode(self):
        with self.assertRaises(ValueError):
            photos.clean_photo(b"x"*(photos.MAX_BYTES+1))
        out=io.BytesIO()
        Image.new("RGB",(16,16),"blue").save(out,format="PNG")
        with patch.object(photos,"MAX_PIXELS",255):
            with self.assertRaises(ValueError):
                photos.clean_photo(out.getvalue())
        with Image.open(io.BytesIO(photos.clean_photo(out.getvalue()))) as img:
            self.assertEqual((img.format,img.size),("JPEG",(16,16)))
    def test_solver_bounded_abstention(self):
        c={"required":["F04","F06"],"optional":[],"budget_mad":0,"period":"session","devices":1,"offline":True,"unsupported_requirements":[]}
        candidates=[{"id":str(i),"product":str(i),"mode":"TEST_FIXTURE","review":"FIXTURE_APPROVED","gates":dict.fromkeys(GATES,"COMPATIBLE"),"offline":True,"cost":0,"currency":"MAD","period":"session","load":1,"device_slots":{"during":0},"functions":["F04","F06"],"requires":[],"incompatible":[]} for i in range(12)]
        result=solve_fixture(c,candidates,max_combinations=25)
        self.assertEqual((result["status"],result["evaluated"]),("INCOMPLETE_SEARCH",25))
        for key in ("selected","best_individual","simple_pair","uncovered_required"):
            self.assertIsNone(result[key])
    def test_header_html_escaped(self):
        from streamlit.testing.v1 import AppTest
        app=AppTest.from_string("from acpa_msmda.ui import page_header, JOURNAL\npage_header(JOURNAL, eyebrow='<b>TEST</b>', tagline='<i>TEST</i>')")
        app.run()
        self.assertFalse(app.exception)
        values=[m.value for m in app.markdown]
        self.assertTrue(any("&lt;b&gt;TEST&lt;/b&gt;" in v for v in values),values)
        self.assertTrue(any("&lt;i&gt;TEST&lt;/i&gt;" in v for v in values),values)
