"""GoEPS portal served by the existing V3 service, selected by the requested domain.

A pure ASGI middleware placed in front of the Streamlit application: requests whose host is a
portal domain (go-eps.space by default) receive the static portal; every other request, including
v3.go-eps.space and the Railway domain, goes unchanged to ACPA/MSMDA V3. The portal page is
rendered on the server, without JavaScript: language from ?lang=, then the remembered choice
(cookie), then the browser language; theme from ?theme=, then the cookie, then the system setting.
"""
import hashlib
import html
import os
from pathlib import Path
from urllib.parse import parse_qs

from starlette.responses import HTMLResponse, RedirectResponse, Response

from .content import APPS, DEFAULT_LANGUAGE, LANGUAGE_NAMES, LANGUAGES, RTL, SPACES, TEXT

STATIC = Path(__file__).resolve().parent / 'static'
def canonical_host():
    """Address that serves the portal; the other portal hosts redirect to it (default: the apex)."""
    return os.environ.get('GOEPS_CANONICAL_HOST', 'go-eps.space').strip().lower()

THEMES = ('auto', 'light', 'dark')
YEAR = 365 * 24 * 3600
ASSETS = {
    '/assets/goeps.css': 'text/css; charset=utf-8',
    '/assets/goeps.svg': 'image/svg+xml',
    '/favicon.svg': 'image/svg+xml',
}
SECURITY_HEADERS = {
    'content-security-policy': "default-src 'none'; style-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'",
    'x-content-type-options': 'nosniff',
    'referrer-policy': 'strict-origin-when-cross-origin',
    'x-frame-options': 'DENY',
    'permissions-policy': 'camera=(), microphone=(), geolocation=()',
    'strict-transport-security': 'max-age=15552000',
}

def portal_hosts():
    raw = os.environ.get('GOEPS_PORTAL_HOSTS', 'go-eps.space,www.go-eps.space')
    return {h.strip().lower() for h in raw.split(',') if h.strip()}

def _asset_version():
    digest = hashlib.sha256()
    for name in sorted(p.name for p in STATIC.iterdir()):
        digest.update((STATIC / name).read_bytes())
    return digest.hexdigest()[:10]

ASSET_VERSION = _asset_version()

def _headers(scope):
    return {k.decode('latin-1').lower(): v.decode('latin-1') for k, v in scope.get('headers', [])}

def request_host(headers):
    """Host requested by the browser (Railway forwards it unchanged), without port."""
    raw = headers.get('x-forwarded-host') or headers.get('host') or ''
    raw = raw.split(',')[0].strip().lower()
    if raw.startswith('['):
        return raw.split(']')[0] + ']'
    return raw.rsplit(':', 1)[0] if ':' in raw else raw

def _cookies(headers):
    jar = {}
    for part in headers.get('cookie', '').split(';'):
        if '=' in part:
            k, v = part.split('=', 1)
            jar[k.strip()] = v.strip()
    return jar

def browser_language(accept):
    """First supported language of the Accept-Language header, by quality then order."""
    choices = []
    for i, part in enumerate(accept.split(',')):
        bits = part.strip().split(';')
        tag = bits[0].strip().lower()
        q = 1.0
        for b in bits[1:]:
            b = b.strip()
            if b.startswith('q='):
                try: q = float(b[2:])
                except ValueError: q = 0.0
        base = tag.split('-')[0]
        if base in LANGUAGES and q > 0:
            choices.append((-q, i, base))
    return min(choices)[2] if choices else DEFAULT_LANGUAGE

def choose(query, cookies, headers):
    """(language, theme, cookies to set): explicit choice > remembered choice > browser."""
    to_set = {}
    lang = (query.get('lang') or [''])[0]
    if lang in LANGUAGES:
        to_set['goeps_lang'] = lang
    else:
        lang = cookies.get('goeps_lang') if cookies.get('goeps_lang') in LANGUAGES else browser_language(headers.get('accept-language', ''))
    theme = (query.get('theme') or [''])[0]
    if theme in THEMES:
        to_set['goeps_theme'] = theme
    else:
        theme = cookies.get('goeps_theme') if cookies.get('goeps_theme') in THEMES else 'auto'
    return lang, theme, to_set

ICONS = {
    'teach': '<path d="M4 5h16v10H4z"/><path d="M8 19h8M12 15v4"/>',
    'learn': '<path d="M3 9l9-5 9 5-9 5z"/><path d="M7 11.5V16c0 1.5 2.5 3 5 3s5-1.5 5-3v-4.5"/>',
    'trophy': '<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M9 20h6"/>',
    'lab': '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/><path d="M7.5 15h9"/>',
    'building': '<path d="M3 20h18M5 20V9l7-5 7 5v11"/><path d="M9 20v-6h6v6"/>',
    'compass': '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
}

def _icon(name):
    return (f'<svg class="icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" '
            f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')

def render(lang, theme):
    t = TEXT[lang]; e = html.escape
    apps = {a['id']: a for a in APPS}
    direction = 'rtl' if lang in RTL else 'ltr'
    langs = ''.join(
        f'<a href="/?lang={code}" lang="{code}" hreflang="{code}"{" aria-current=\"true\"" if code == lang else ""}>{e(name)}</a>'
        for code, name in LANGUAGE_NAMES.items())
    themes = ''.join(
        f'<a href="/?theme={code}"{" aria-current=\"true\"" if code == theme else ""}>{e(t["theme_" + code])}</a>'
        for code in THEMES)
    spaces = []
    for s in SPACES:
        links = ''.join(f'<li><a href="{e(apps[a]["url"])}" lang="en" dir="ltr">{e(apps[a]["name"])}</a></li>' for a in s['apps'])
        status = (f'<p class="access">{e(t["access"])}</p><ul class="links">{links}</ul>' if links
                  else f'<p class="badge">{e(t["soon"])}</p>')
        spaces.append(f'<li class="card{"" if links else " card-soon"}">{_icon(s["icon"])}<h3>{e(s["name"][lang])}</h3>'
                      f'<p>{e(s["description"][lang])}</p>{status}</li>')
    cards = []
    for a in APPS:
        version = f' <span class="version">{e(a["version"])}</span>' if a['version'] else ''
        domain = a['url'].split('://', 1)[1]
        cards.append(f'<li class="card app"><h3><span dir="ltr">{e(a["name"])}{version}</span></h3>'
                     f'<p>{e(a["description"][lang])}</p><p class="domain" dir="ltr">{e(domain)}</p>'
                     f'<a class="button" href="{e(a["url"])}">{e(t["open"])}<span class="visually-hidden"> {e(a["name"])}</span></a></li>')
    canonical = canonical_host()
    alternates = ''.join(f'<link rel="alternate" hreflang="{c}" href="https://{canonical}/?lang={c}">' for c in LANGUAGES)
    return f'''<!doctype html>
<html lang="{lang}" dir="{direction}" data-theme="{theme}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>GoEPS · {e(t["title"])}</title>
<meta name="description" content="{e(t["meta"])}">
<meta name="theme-color" content="#142348">
<meta name="color-scheme" content="{'light dark' if theme == 'auto' else theme}">
<link rel="canonical" href="https://{canonical}/">{alternates}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/goeps.css?v={ASSET_VERSION}">
</head>
<body>
<a class="skip" href="#contenu">{e(t["skip"])}</a>
<header class="top">
<div class="wrap top-row">
<a class="brand" href="/" lang="en" dir="ltr"><img src="/assets/goeps.svg?v={ASSET_VERSION}" alt="" width="36" height="36"><span>GoEPS</span></a>
<nav class="switches">
<div class="switch" role="group" aria-label="{e(t["language"])}">{langs}</div>
<div class="switch" role="group" aria-label="{e(t["theme"])}">{themes}</div>
</nav>
</div>
</header>
<main id="contenu">
<section class="hero">
<div class="wrap">
<p class="identity" lang="en" dir="ltr">GoEPS</p>
<h1>{e(t["title"])}</h1>
<p class="subtitle">{e(t["subtitle"])}</p>
<p class="description">{e(t["description"])}</p>
</div>
</section>
<section class="wrap block" aria-labelledby="espaces">
<h2 id="espaces">{e(t["spaces"])}</h2>
<ul class="grid">{"".join(spaces)}</ul>
</section>
<section class="wrap block" aria-labelledby="applications">
<h2 id="applications">{e(t["apps"])}</h2>
<ul class="grid apps">{"".join(cards)}</ul>
</section>
</main>
<footer class="wrap foot"><p><span lang="en" dir="ltr">GoEPS</span> · {e(t["title"])}</p><p>{e(t["footer"])}</p></footer>
</body>
</html>
'''

def render_not_found(lang):
    t = TEXT[lang]; e = html.escape
    direction = 'rtl' if lang in RTL else 'ltr'
    return (f'<!doctype html><html lang="{lang}" dir="{direction}" data-theme="auto"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1"><title>GoEPS · {e(t["not_found"])}</title>'
            f'<link rel="stylesheet" href="/assets/goeps.css?v={ASSET_VERSION}"></head><body><main class="wrap block">'
            f'<h1>{e(t["not_found"])}</h1><p><a href="/">{e(t["home"])}</a></p></main></body></html>')

class GoEpsPortal:
    """ASGI middleware: serve the portal on portal hosts, pass everything else to V3 unchanged."""
    def __init__(self, app, hosts=None):
        self.app = app
        self.hosts = set(hosts) if hosts else portal_hosts()

    async def __call__(self, scope, receive, send):
        if scope['type'] not in ('http', 'websocket'):
            return await self.app(scope, receive, send)
        headers = _headers(scope)
        host = request_host(headers)
        if host not in self.hosts:
            return await self.app(scope, receive, send)
        if scope['type'] == 'websocket':  # no Streamlit session on the portal domain
            return await send({'type': 'websocket.close', 'code': 1008})
        response = self.respond(scope, headers, host)
        await response(scope, receive, send)

    def respond(self, scope, headers, host):
        path = scope.get('path', '/')
        query_string = scope.get('query_string', b'').decode('latin-1')
        secure = headers.get('x-forwarded-proto', scope.get('scheme', 'http')).split(',')[0].strip() == 'https'
        if scope.get('method') not in ('GET', 'HEAD'):
            return self._secure(Response(status_code=405, headers={'allow': 'GET, HEAD'}))
        canonical = canonical_host()
        if host != canonical:  # one canonical address (www.go-eps.space -> go-eps.space by default)
            target = f'https://{canonical}{path}' + (f'?{query_string}' if query_string else '')
            return RedirectResponse(target, status_code=301)
        if headers.get('x-forwarded-proto', '').split(',')[0].strip() == 'http':
            target = f'https://{host}{path}' + (f'?{query_string}' if query_string else '')
            return RedirectResponse(target, status_code=301)
        if path in ASSETS:
            body = (STATIC / Path(path).name).read_bytes()
            return self._secure(Response(body, media_type=ASSETS[path], headers={'cache-control': 'public, max-age=86400'}))
        if path == '/robots.txt':
            return self._secure(Response('User-agent: *\nAllow: /\n', media_type='text/plain; charset=utf-8'))
        lang, theme, to_set = choose(parse_qs(query_string), _cookies(headers), headers)
        if path not in ('/', '/index.html'):
            return self._secure(HTMLResponse(render_not_found(lang), status_code=404))
        response = HTMLResponse(render(lang, theme), headers={
            'cache-control': 'no-cache', 'vary': 'Accept-Language, Cookie', 'content-language': lang})
        for name, value in to_set.items():
            response.set_cookie(name, value, max_age=YEAR, path='/', samesite='lax', secure=secure, httponly=True)
        return self._secure(response)

    @staticmethod
    def _secure(response):
        for k, v in SECURITY_HEADERS.items():
            response.headers[k] = v
        return response
