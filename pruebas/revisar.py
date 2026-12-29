"""Revisa cada página en celular y computadora: errores, desborde, enlaces y juego. Uso: python pruebas/revisar.py [carpeta de capturas]. Son cuatro partes, de dos en dos: ver páginas y tocar botones, en celular y computadora"""
import functools, http.server, json, re, subprocess, sys, threading, urllib.request, pathlib
from playwright.sync_api import sync_playwright
RAIZ = pathlib.Path(__file__).parent.parent; SAL = next((pathlib.Path(a) for a in sys.argv[1:] if not a.startswith('--')), None); SOLO = next((a[2:] for a in sys.argv if a.startswith('--')), '')
if not SOLO:   # de dos en dos: con cuatro navegadores a la vez la memoria no alcanza y las páginas no cargan
    from concurrent.futures import ThreadPoolExecutor
    sys.exit(max(ThreadPoolExecutor(2).map(lambda t: subprocess.call([sys.executable, __file__, *sys.argv[1:], '--' + t]), ('pc-ver', 'cel-tocar', 'pc-tocar', 'cel-ver'))))
SOLO, PARTE = SOLO.split('-')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def copyfile(self, f, w):
        try: super().copyfile(f, w)
        except ConnectionError: self.close_connection = True   # la página cambió antes de terminar la descarga
s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(RAIZ))); threading.Thread(target=s.serve_forever, daemon=True).start()
B = f'http://127.0.0.1:{s.server_port}'; malos = []; fuera = set()
RUTAS = re.findall(r'<loc>https://[^/]+/(.*?)</loc>', (RAIZ / 'sitemap.xml').read_text(encoding='utf8'))
with sync_playwright() as p:
    n = p.chromium.launch()
    for nombre, w, h in (('pc', 1366, 768), ('cel', 375, 812)):
        if nombre != SOLO: continue
        g = n.new_page(viewport={'width': w, 'height': h})
        g.on('pageerror', lambda e: malos.append(f'{g.url} {e}')); g.on('response', lambda r: r.status >= 400 and malos.append(f'{r.status} {r.url}'))
        for r in RUTAS if PARTE == 'ver' else ():
            g.goto(f'{B}/{r}'); g.wait_for_timeout(700)
            if g.evaluate('document.documentElement.scrollWidth>innerWidth'): malos.append(f'desborde {nombre} /{r}')
            if g.locator('h1').count() != 1 or 'Baldeón Macassi' not in g.title(): malos.append(f'título /{r}')
            json.loads(g.locator('script[type="application/ld+json"]').text_content())
            fuera |= {x for x in g.eval_on_selector_all('a[href^=http]', 'l=>l.map(a=>a.href)') if not x.startswith(B)}
            for x in g.eval_on_selector_all('a[href^="/"]', 'l=>l.map(a=>a.pathname)'):
                if not (RAIZ / x.strip('/') / ('' if '.' in x else 'index.html')).exists(): malos.append('enlace ' + x)
            if SAL:
                if r == '':
                    for k in range(5): g.evaluate(f"scrollTo(0,(document.querySelector('.viaje').offsetHeight-innerHeight)*{k}/4)"); g.wait_for_timeout(2300); g.screenshot(path=SAL / f'{nombre}-v{k}.png')
                    g.evaluate("scrollTo(0,(document.querySelector('.viaje').offsetHeight-innerHeight)*.375)"); g.wait_for_timeout(1200); g.screenshot(path=SAL / f'{nombre}-v9.png')
                else: g.wait_for_timeout(1800); g.screenshot(path=SAL / f'{nombre}-c-{r.strip("/").replace("/", "-")}.png')
                for y in range(0, g.evaluate('document.body.scrollHeight'), h): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(120)
                g.screenshot(path=SAL / f'{nombre}-{r.strip("/").replace("/", "-") or "inicio"}.png', full_page=True)
        if PARTE == 'ver': continue
        g.goto(f'{B}/pasatiempos/'); g.locator('#ventanas button').first.click(); assert '1 toque' in g.locator('#marcador').text_content()
        g.goto(f'{B}/proyectos/frenado-regenerativo/'); g.locator('.lente button').nth(1).click(); assert 'PWM' in g.locator('.toca figcaption').text_content(); g.wait_for_timeout(1100); g.locator('#mando').fill('100'); assert '5,0 mJ' in g.locator('#lectura').text_content(), 'lectura'
        if SAL: g.locator('.toca').screenshot(path=SAL / f'{nombre}-toca.png')
        g.goto(f'{B}/'); assert g.evaluate("document.querySelector('.viaje').classList.contains('vivo')"), 'sin luces'
        if nombre == 'cel': assert not g.locator('#menu').is_visible(); g.locator('.abre').click(); assert g.locator('#menu a:visible').count() == 6
        for v, n_ in (('#pasatiempos', '/pasatiempos/'), ('proyectos/#nadir', '/proyectos/nadir/'), ('estudios/#trabajos', '/trabajos/')): g.goto('about:blank'); g.goto(f'{B}/{v}'); g.wait_for_url(f'**{n_}', timeout=9000)
        g.goto(f'{B}/pasatiempos/'); g.locator('.temas button').nth(1).click(); assert g.locator('.gustos p:visible').count() == 6 and 'Vallejo' in g.locator('.dicho.ve').text_content(); g.wait_for_timeout(2600); SAL and g.locator('.gustos').screenshot(path=SAL / f'{nombre}-gustos.png')
        g.goto(f'{B}/proyectos/nadir/'); toca = lambda t: g.locator('#opciones button', has_text=t).click(timeout=9000)
        toca('Planea mi día'); toca('Matemática'); g.locator('#opciones button', has_text='Sí, hazlo').wait_for(timeout=9000); assert 'Libre' in g.locator('#dia .borrador s').text_content() and 'Matemática' not in ''.join(g.locator('#dia li:not(.borrador)').all_text_contents())
        SAL and g.locator('#nadir').screenshot(path=SAL / f'{nombre}-nadir.png'); toca('Sí, hazlo'); g.locator('#dia .nuevo').wait_for(timeout=9000); assert 'Matemática' in g.locator('#dia .nuevo').text_content()
        toca('¿Y ahora?'); toca('Mueve robótica'); toca('Déjala ahí'); g.locator('#opciones button').wait_for(timeout=9000); assert '18:00' in g.locator('#dia').text_content(); g.locator('#voz').click(); assert g.locator('#voz').get_attribute('aria-pressed') == 'true'
    if SAL and SOLO == 'pc' and PARTE == 'ver':
        g = n.new_page(viewport={'width': 1200, 'height': 630}); g.goto(B); g.add_style_tag(content='.barra,.baja{display:none!important}.paso h1{font-size:92px!important}'); g.wait_for_timeout(3500); g.screenshot(path=RAIZ / 'img/portada.jpg', type='jpeg', quality=86)
    n.close()
print('MAL' if malos else 'Bien', *malos, sep='\n'); print(*sorted(fuera), sep='\n')
