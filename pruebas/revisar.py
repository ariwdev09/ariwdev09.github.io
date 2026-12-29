"""Revisa cada página en celular y computadora: errores, desborde, enlaces y juego. Uso: python pruebas/revisar.py [carpeta de capturas]"""
import functools, http.server, json, sys, threading, urllib.request, pathlib
from playwright.sync_api import sync_playwright
RAIZ = pathlib.Path(__file__).parent.parent; SAL = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(RAIZ))); threading.Thread(target=s.serve_forever, daemon=True).start()
B = f'http://127.0.0.1:{s.server_port}'; malos = []; fuera = set()
with sync_playwright() as p:
    n = p.chromium.launch()
    for nombre, w, h in (('pc', 1366, 768), ('cel', 375, 812)):
        g = n.new_page(viewport={'width': w, 'height': h})
        g.on('pageerror', lambda e: malos.append(f'{g.url} {e}')); g.on('response', lambda r: r.status >= 400 and malos.append(f'{r.status} {r.url}'))
        for r in ('', 'logros/', 'proyectos/', 'estudios/', 'ideas/', 'contacto/'):
            g.goto(f'{B}/{r}'); g.wait_for_timeout(700)
            if g.evaluate('document.documentElement.scrollWidth>innerWidth'): malos.append(f'desborde {nombre} /{r}')
            if g.locator('h1').count() != 1 or 'Baldeón Macassi' not in g.title(): malos.append(f'título /{r}')
            json.loads(g.locator('script[type="application/ld+json"]').text_content())
            fuera |= {x for x in g.eval_on_selector_all('a[href^=http]', 'l=>l.map(a=>a.href)') if not x.startswith(B)}
            for x in g.eval_on_selector_all('a[href^="/"]', 'l=>l.map(a=>a.pathname)'):
                if not (RAIZ / x.strip('/') / 'index.html').exists(): malos.append('enlace ' + x)
            if SAL:
                if r == '' : g.wait_for_timeout(2500); g.screenshot(path=SAL / f'{nombre}-hero.png')
                for y in range(0, g.evaluate('document.body.scrollHeight'), h): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(120)
                g.screenshot(path=SAL / f'{nombre}-{r.strip("/") or "inicio"}.png', full_page=True)
        g.goto(f'{B}/logros/'); g.locator('#ventanas button').first.click(); assert '1 toque' in g.locator('#marcador').text_content()
        g.goto(f'{B}/proyectos/'); g.locator('#dile button').first.click(); g.wait_for_timeout(2500); assert 'Hoy tienes' in g.locator('#dice').text_content()
    g = n.new_page(viewport={'width': 1200, 'height': 630}); g.goto(B); g.add_style_tag(content='.barra{display:none}.portada{min-height:630px}.portada h1{font-size:104px}'); g.wait_for_timeout(3500)
    if SAL: g.screenshot(path=RAIZ / 'img/portada.jpg', type='jpeg', quality=86)
    n.close()
print('MAL' if malos else 'Bien', *malos, sep='\n'); print(*sorted(fuera), sep='\n')
