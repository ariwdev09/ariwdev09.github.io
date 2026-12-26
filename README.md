# Portafolio de Ariel Baldeón

Una calle de noche donde cada página que hice es un local encendido: https://ariwdev09.github.io/

HTML, CSS y JavaScript con Three.js. No hay nada que instalar.

- `index.html`: textos.
- `estilo.css`: colores y diseño.
- `js/calle.js`: la calle en 3D. Los locales están en la lista del inicio.
- `js/sitio.js`: menú, letrero y formulario. El orden de `PASOS` debe ser el de los locales.
- Ejemplos y planes: secciones `#ejemplos` y `#planes` de `index.html`. Los precios son los de `finanzas/ventas/calculo.js`: si cambian, cámbialos en los dos.
- `img/`: vitrinas de 1120 × 700, letreros y `portada.jpg`, la imagen al compartir el enlace.
- `pruebas/revisar.py`: comprueba imágenes, orden de los locales y enlaces.

Para mandarle a un negocio su letrero encendido:
`https://ariwdev09.github.io/?negocio=Bodega%20Rosa`

```
python -m http.server 5590
python pruebas/revisar.py
```
