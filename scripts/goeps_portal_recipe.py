"""Browser recipe of the GoEPS portal (Chromium, WebKit, Firefox; iPhone-sized viewport).

Local:      python scripts/goeps_portal_recipe.py --local 127.0.0.1:8600 [engine ...]
Production: python scripts/goeps_portal_recipe.py [engine ...]
Local mode maps go-eps.space to the local server (Chromium only resolves the mapping; WebKit and
Firefox send the Host header through a routed request). Screenshots: recipe-evidence/goeps-<engine>.
Optional accessibility audit when AXE_JS points to axe.min.js.
"""
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ENGINES = ('chromium', 'webkit', 'firefox')
EXPECTED = {
    'fr': ('L’EPS pour tous', 'Enseignants', 'À venir', 'Applications disponibles'),
    'ar': ('التربية البدنية للجميع', 'الأساتذة', 'قريبًا', 'التطبيقات المتاحة'),
    'en': ('PE for all', 'Teachers', 'Coming soon', 'Available applications'),
}

def run(engine, local):
    out = Path('recipe-evidence') / f'goeps-{engine}'; out.mkdir(parents=True, exist_ok=True)
    base = 'http://go-eps.space' if local else 'https://go-eps.space'
    problems = []
    with sync_playwright() as p:
        browser = getattr(p, engine).launch()
        ctx = browser.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=engine != 'firefox',
                                  has_touch=True, locale='fr-FR', bypass_csp=bool(os.environ.get('AXE_JS')))
        if local:  # send the portal Host header to the local server
            import http.client
            def route(r):
                conn = http.client.HTTPConnection(local, timeout=20)
                path = r.request.url.split('go-eps.space', 1)[1] or '/'
                headers = {k: v for k, v in r.request.headers.items() if k.lower() not in ('host',)}
                headers['Host'] = 'go-eps.space'
                cookie = ctx.cookies('http://go-eps.space')
                if cookie: headers['Cookie'] = '; '.join(f"{c['name']}={c['value']}" for c in cookie)
                conn.request(r.request.method, path, headers=headers)
                resp = conn.getresponse(); body = resp.read()
                r.fulfill(status=resp.status, headers={k: v for k, v in resp.getheaders()}, body=body)
            ctx.route('http://go-eps.space/**', route)
        page = ctx.new_page()
        errors = []; page.on('pageerror', lambda e: errors.append(str(e)))
        for lang in ('fr', 'ar', 'en'):
            page.goto(f'{base}/?lang={lang}')
            body = page.content()
            for text in EXPECTED[lang]:
                if text not in body: problems.append(f'{lang}: « {text} » absent')
            if page.evaluate('document.documentElement.dir') != ('rtl' if lang == 'ar' else 'ltr'): problems.append(f'{lang}: direction')
            if not page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'): problems.append(f'{lang}: débordement horizontal')
            columns = page.evaluate("getComputedStyle(document.querySelector('.grid')).gridTemplateColumns.split(' ').length")
            if columns != 2: problems.append(f'{lang}: {columns} colonne(s) à 390 px au lieu de 2')
            if page.locator('.grid .card').count() != 9: problems.append(f'{lang}: nombre de cartes')
            page.screenshot(path=str(out / f'portail-{lang}.png'), full_page=True)
            if os.environ.get('AXE_JS'):
                page.add_script_tag(path=os.environ['AXE_JS'])
                violations = page.evaluate("async()=>(await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}})).violations.map(v=>v.id+' ('+v.nodes.length+')')")
                if violations: problems.append(f'{lang}: axe {violations}')
        # Remembered manual choice: after ?lang=ar, the plain address stays in Arabic.
        page.goto(f'{base}/?lang=ar'); page.goto(f'{base}/')
        if page.evaluate('document.documentElement.lang') != 'ar': problems.append('choix de langue non mémorisé')
        page.goto(f'{base}/?theme=dark')
        page.goto(f'{base}/?lang=fr')
        if page.evaluate('document.documentElement.dataset.theme') != 'dark': problems.append('thème non mémorisé')
        bg = page.evaluate("getComputedStyle(document.body).backgroundColor")
        if bg != 'rgb(11, 19, 36)': problems.append(f'thème sombre non appliqué ({bg})')
        page.screenshot(path=str(out / 'portail-fr-sombre.png'), full_page=True)
        if os.environ.get('AXE_JS'):
            page.add_script_tag(path=os.environ['AXE_JS'])
            violations = page.evaluate("async()=>(await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}})).violations.map(v=>v.id+' ('+v.nodes.length+')')")
            if violations: problems.append(f'sombre: axe {violations}')
        links = page.eval_on_selector_all('.app .button', 'els=>els.map(e=>e.href)')
        if links != ['https://v3.go-eps.space/', 'https://v2.go-eps.space/', 'https://endurance.go-eps.space/']: problems.append(f'liens {links}')
        page.goto(f'{base}/?theme=auto')
        browser.close()
    problems += [f'erreur JS {e}' for e in errors]
    print(f'{engine} : ' + ('recette portail réussie' if not problems else 'ÉCHEC ' + ' ; '.join(problems)))
    return not problems

if __name__ == '__main__':
    args = sys.argv[1:]
    local = None
    if args and args[0] == '--local':
        local = args[1]; args = args[2:]
    results = [run(e, local) for e in (args or ENGINES)]
    sys.exit(0 if all(results) else 1)
