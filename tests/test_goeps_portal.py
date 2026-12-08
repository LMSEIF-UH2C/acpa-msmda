"""GoEPS portal: domain routing in front of V3, languages, themes, security headers, launcher."""
import ast
import asyncio
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from goeps_portal.content import APPS, LANGUAGES, SPACES, TEXT
from goeps_portal.portal import GoEpsPortal, browser_language, request_host


async def _v3(scope, receive, send):
    """Stand-in for the Streamlit application."""
    if scope["type"] == "websocket":
        await send({"type": "websocket.accept"}); return
    await send({"type": "http.response.start", "status": 200, "headers": [(b"content-type", b"text/plain")]})
    await send({"type": "http.response.body", "body": b"V3"})


def call(path="/", host="go-eps.space", method="GET", headers=(), kind="http"):
    app = GoEpsPortal(_v3, hosts={"go-eps.space", "www.go-eps.space"})
    raw_path, _, query = path.partition("?")
    scope = {"type": kind, "method": method, "path": raw_path, "query_string": query.encode(), "scheme": "http",
             "headers": [(b"host", host.encode())] + [(k.lower().encode(), v.encode()) for k, v in headers]}
    sent = []
    async def receive(): return {"type": "http.request", "body": b"", "more_body": False}
    async def send(message): sent.append(message)
    asyncio.run(app(scope, receive, send))
    if kind == "websocket":
        return sent
    start = next(m for m in sent if m["type"] == "http.response.start")
    body = b"".join(m.get("body", b"") for m in sent if m["type"] == "http.response.body")
    hdrs = {}
    for k, v in start["headers"]:
        hdrs.setdefault(k.decode().lower(), []).append(v.decode())
    return start["status"], {k: ", ".join(v) for k, v in hdrs.items()}, hdrs, body.decode()


class Routing(unittest.TestCase):
    def test_other_domains_reach_v3_unchanged(self):
        for host in ("v3.go-eps.space", "w2se8bby.up.railway.app", "localhost:8501", "127.0.0.1"):
            self.assertEqual(call(host=host)[3], "V3", host)
        self.assertEqual(call("/_stcore/health", host="v3.go-eps.space")[3], "V3")
        self.assertEqual(call(kind="websocket", host="v3.go-eps.space"), [{"type": "websocket.accept"}])

    def test_portal_domain(self):
        status, headers, _, body = call(host="go-eps.space:443")
        self.assertEqual(status, 200); self.assertIn("text/html", headers["content-type"])
        self.assertIn("<h1>L’EPS pour tous</h1>", body)
        self.assertEqual(call("/_stcore/health")[0], 404)  # V3 internals are not exposed on the portal domain
        self.assertEqual(call(kind="websocket"), [{"type": "websocket.close", "code": 1008}])
        self.assertEqual(call(method="POST")[0], 405)

    def test_canonical_and_https_redirects(self):
        status, headers, _, _ = call("/?lang=en", host="www.go-eps.space")
        self.assertEqual((status, headers["location"]), (301, "https://go-eps.space/?lang=en"))
        status, headers, _, _ = call("/", headers=[("X-Forwarded-Proto", "http")])
        self.assertEqual((status, headers["location"]), (301, "https://go-eps.space/"))
        import os
        os.environ["GOEPS_CANONICAL_HOST"] = "www.go-eps.space"  # fallback when the apex cannot point to Railway
        try:
            self.assertEqual(call(host="www.go-eps.space")[0], 200)
            self.assertIn('href="https://www.go-eps.space/"', call(host="www.go-eps.space")[3])
            self.assertEqual(call(host="go-eps.space")[1]["location"], "https://www.go-eps.space/")
        finally:
            del os.environ["GOEPS_CANONICAL_HOST"]

    def test_forwarded_host(self):
        self.assertEqual(request_host({"x-forwarded-host": "go-eps.space", "host": "internal:8080"}), "go-eps.space")
        self.assertEqual(request_host({"host": "GO-EPS.SPACE:443"}), "go-eps.space")

    def test_assets_and_security_headers(self):
        status, headers, _, body = call("/assets/goeps.css")
        self.assertEqual(status, 200); self.assertIn("text/css", headers["content-type"]); self.assertIn("#142348", body)
        self.assertEqual(call("/favicon.svg")[0], 200)
        self.assertEqual(call("/robots.txt")[0], 200)
        status, headers, _, body = call("/inconnu")
        self.assertEqual(status, 404); self.assertIn("Page introuvable", body)
        headers = call()[1]
        self.assertIn("default-src 'none'", headers["content-security-policy"])
        for name in ("x-content-type-options", "referrer-policy", "x-frame-options", "strict-transport-security"):
            self.assertIn(name, headers)
        self.assertNotIn("<script", call()[3])  # the portal works without JavaScript


class Languages(unittest.TestCase):
    def test_browser_language(self):
        self.assertEqual(browser_language("ar-MA,ar;q=0.9,fr;q=0.8"), "ar")
        self.assertEqual(browser_language("de-DE,en;q=0.5,fr;q=0.7"), "fr")
        self.assertEqual(browser_language("es"), "fr")
        self.assertEqual(browser_language(""), "fr")
        self.assertEqual(browser_language("en-US,en;q=0.9"), "en")

    def test_detected_then_remembered_choice(self):
        body = call(headers=[("Accept-Language", "en-GB,en;q=0.9")])[3]
        self.assertIn('<html lang="en" dir="ltr"', body)
        status, _, headers, body = call("/?lang=ar", headers=[("Accept-Language", "en")])
        self.assertIn('<html lang="ar" dir="rtl"', body)
        cookie = headers["set-cookie"][0]
        self.assertIn("goeps_lang=ar", cookie); self.assertIn("Max-Age=31536000", cookie); self.assertIn("SameSite=lax", cookie)
        body = call(headers=[("Accept-Language", "en"), ("Cookie", "goeps_lang=ar")])[3]
        self.assertIn('<html lang="ar" dir="rtl"', body)  # remembered choice wins over the browser
        self.assertIn('<html lang="fr"', call("/?lang=xx", headers=[("Cookie", "goeps_lang=zz")])[3])
        secure = call("/?lang=en", headers=[("X-Forwarded-Proto", "https")])[2]["set-cookie"][0]
        self.assertIn("Secure", secure)

    def test_themes(self):
        self.assertIn('data-theme="auto"', call()[3])
        status, _, headers, body = call("/?theme=dark")
        self.assertIn('data-theme="dark"', body); self.assertIn("goeps_theme=dark", headers["set-cookie"][0])
        self.assertIn('data-theme="dark"', call(headers=[("Cookie", "goeps_theme=dark")])[3])
        self.assertIn('data-theme="auto"', call("/?theme=rose")[3])
        css = (ROOT / "src/goeps_portal/static/goeps.css").read_text()
        self.assertIn("prefers-color-scheme:dark", css); self.assertIn("[data-theme=dark]", css)

    def test_complete_translations(self):
        keys = set(TEXT["fr"])
        for lang in LANGUAGES:
            self.assertEqual(set(TEXT[lang]), keys, lang)
            self.assertTrue(all(TEXT[lang].values()))
            for item in SPACES + APPS:
                for field in ("name", "description"):
                    if isinstance(item.get(field), dict):
                        self.assertTrue(item[field][lang], (item["id"], field, lang))
        for lang, title in (("fr", "L’EPS pour tous"), ("ar", "التربية البدنية للجميع"), ("en", "PE for all")):
            body = call(f"/?lang={lang}")[3]
            self.assertIn(title, body)
            for item in SPACES:
                self.assertIn(item["name"][lang], body)


class Content(unittest.TestCase):
    def setUp(self):
        self.body = call()[3]

    def test_required_content(self):
        for text in ("GoEPS", "L’EPS pour tous", "Enseigner, apprendre, pratiquer, rechercher et innover.",
                     "Plateforme numérique de l’éducation physique et sportive.", "Applications disponibles"):
            self.assertIn(text, self.body)
        self.assertEqual([s["name"]["fr"] for s in SPACES],
                         ["Enseignants", "Élèves", "Sport scolaire", "Recherche", "Institutions", "Inspection"])
        self.assertEqual([s["description"]["fr"] for s in SPACES],
                         ["Préparation, enseignement et évaluation", "Apprentissage, progression et suivi", "Compétitions et organisation",
                          "Laboratoire et analyses scientifiques", "Ministère, académies et directions", "Accompagnement et pilotage pédagogique"])

    def test_three_applications(self):
        hrefs = re.findall(r'class="button" href="([^"]+)"', self.body)
        self.assertEqual(hrefs, ["https://v3.go-eps.space", "https://v2.go-eps.space", "https://endurance.go-eps.space"])

    def test_coming_soon_spaces_have_no_link(self):
        cards = re.findall(r'<li class="card( card-soon)?">(.*?)</li>(?=<li class="card|</ul>)', self.body.split('id="applications"')[0])
        soon = [c for flag, c in cards if flag]
        self.assertEqual(len(soon), 4)
        for card in soon:
            self.assertIn("À venir", card); self.assertNotIn("href", card)
        ids = {a["id"] for a in APPS}
        for space in SPACES:
            self.assertTrue(set(space["apps"]) <= ids)


class Launcher(unittest.TestCase):
    def test_launcher_is_discovered_and_keeps_v3_script(self):
        from streamlit.web.server.app_discovery import discover_asgi_app
        result = discover_asgi_app(ROOT / "goeps_app.py")
        self.assertTrue(result.is_asgi_app); self.assertEqual(result.app_name, "app")
        source = (ROOT / "goeps_app.py").read_text()
        self.assertIn('"GOEPS_V3_SCRIPT", "app_preview.py"', source)
        ast.parse(source)
        self.assertFalse(discover_asgi_app(ROOT / "app_preview.py").is_asgi_app)  # V3 entry point unchanged
        self.assertFalse(discover_asgi_app(ROOT / "app.py").is_asgi_app)


if __name__ == "__main__":
    unittest.main()
