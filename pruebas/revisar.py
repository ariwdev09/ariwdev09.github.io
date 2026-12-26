"""Revisa la página antes de publicar: archivos, anclas, textos alternativos y enlaces."""
import re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
html = (raiz / "index.html").read_text(encoding="utf-8")
fallas = []

for ruta in set(re.findall(r'(?:src|href)="(?!https?:|mailto:|#)([^"]+)"', html)):
    if not (raiz / ruta.split('?')[0]).is_file():
        fallas.append(f"falta el archivo {ruta}")
calle = (raiz / "js/calle.js").read_text(encoding="utf-8")
for nombre in re.findall(r"(?:img|logo): '([^']+)'", calle):
    if not (raiz / f"img/{nombre}.webp").is_file():
        fallas.append(f"falta la imagen de la calle {nombre}")
locales = re.findall(r"\{ id: '(\w+)'", calle)
pasos = re.findall(r"'([\w-]+)'", (raiz / "js/sitio.js").read_text(encoding="utf-8").split("PASOS = [")[1].split("]")[0])
if pasos != ["inicio", *locales]:
    fallas.append("el orden de los locales no coincide entre calle.js y sitio.js")
ids = set(re.findall(r'\bid="([^"]+)"', html))
for ancla in set(re.findall(r'href="#([^"]+)"', html)):
    if ancla not in ids:
        fallas.append(f"ancla sin destino #{ancla}")
for img in re.findall(r"<img[^>]*>", html):
    if "alt=" not in img:
        fallas.append(f"imagen sin alt: {img[:60]}")
if not (raiz / "img/portada.jpg").is_file():
    fallas.append("falta la imagen para compartir")

def abre(url):
    try:
        pedido = urllib.request.Request(url, headers={"User-Agent": "revisar-portafolio"})
        with urllib.request.urlopen(pedido, timeout=20) as r:
            return None if r.status == 200 else f"{url} responde {r.status}"
    except Exception as e:
        return f"{url}: {e}"

enlaces = sorted(set(re.findall(r'<a[^>]*href="(https://[^"]+)"', html)))
with ThreadPoolExecutor(8) as hilos:
    fallas += [f for f in hilos.map(abre, enlaces) if f]

print("\n".join(fallas) or f"Todo bien: {len(ids)} secciones, {len(enlaces)} enlaces abren.")
sys.exit(bool(fallas))
