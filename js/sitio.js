const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const letrero = $('#letrero'), negocio = $('#negocio');
const PASOS = ['inicio', 'dorado', 'rooftop', 'oxone', 'sanmiguel', 'forever', 'tuyo'], VISTAS = ['ejemplos', 'planes', 'servicio', 'quien-soy', 'contacto'];
const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches, cortina = $('.cortina');
let calle = null, paso = 0, vista = null, ocupado = false;
const espera = ms => new Promise(r => setTimeout(r, quieto ? 0 : ms));

function mostrar(id) {
  const esVista = VISTAS.includes(id); vista = esVista ? id : null;
  if (!esVista) paso = Math.max(0, PASOS.indexOf(id));
  document.body.classList.toggle('en-vista', esVista);
  VISTAS.forEach(v => { $('#' + v).hidden = v !== id; });
  $('.calle').hidden = esVista;
  PASOS.forEach((p, i) => { const e = $('#' + p); e.classList.toggle('on', i === paso); e.inert = i !== paso; });
  $$('.barra nav a').forEach(a => a.toggleAttribute('aria-current', a.hash === '#' + id));
  $$('.cuadra a').forEach((a, i) => a.toggleAttribute('aria-current', !esVista && i === paso));
  $('.antes').disabled = paso === 0; $('.despues').disabled = paso === PASOS.length - 1;
  calle?.activa(!esVista); calle?.ir(paso);
  if (id === 'ejemplos' && !$('#visor').src) probar($('#rubros button'));
  document.title = (esVista ? $('#' + id + ' h2').textContent + ' · ' : '') + 'Ariel Baldeón · Páginas web para negocios';
}
// ejemplos: la página elegida se usa dentro del celular
function probar(b) {
  const n = negocio.value.trim(), url = b.dataset.url + (n && b.dataset.url.includes('modelo-') ? '?negocio=' + encodeURIComponent(n) : '');
  $$('#rubros button').forEach(x => x.setAttribute('aria-pressed', x === b));
  const visor = $('#visor'), nuevo = document.createElement('iframe'); // iframe nuevo: no ensucia el botón Atrás
  nuevo.id = 'visor'; nuevo.title = b.dataset.nombre; nuevo.src = url; visor.replaceWith(nuevo); $('#abrir').href = url;
}
$('#rubros').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; probar(b); if (innerWidth < 821) $('.celular').scrollIntoView({ block: 'start', behavior: quieto ? 'auto' : 'smooth' }); });
async function navegar() {
  const id = location.hash.slice(1) || 'inicio';
  if (![...PASOS, ...VISTAS].includes(id)) return;
  if (!VISTAS.includes(id) && !vista) return mostrar(id);
  if (id === vista || ocupado) return;
  ocupado = true; cortina.classList.remove('arriba'); await espera(480); mostrar(id); scrollTo(0, 0); await espera(60); cortina.classList.add('arriba'); ocupado = false;
  if (vista) $('#' + id + ' h2').focus({ preventScroll: true });
  const ahora = location.hash.slice(1) || 'inicio'; if (ahora !== id) navegar();
}
const ir = n => { if (!vista && n >= 0 && n < PASOS.length) location.hash = PASOS[n]; };
addEventListener('hashchange', navegar);
$('.antes').onclick = () => ir(paso - 1); $('.despues').onclick = () => ir(paso + 1);
addEventListener('keydown', e => { if (e.target.matches('input,textarea')) return; if (e.key === 'ArrowRight') ir(paso + 1); if (e.key === 'ArrowLeft') ir(paso - 1); });
let rueda = 0;
$('.calle').addEventListener('wheel', e => { if (e.ctrlKey) return; e.preventDefault(); const d = Math.abs(e.deltaY) > Math.abs(e.deltaX) ? e.deltaY : e.deltaX, t = Date.now(); if (Math.abs(d) < 12 || t - rueda < 750) return; rueda = t; ir(paso + Math.sign(d)); }, { passive: false });
let tx = null, ty, deslizo = 0;
$('.calle').addEventListener('touchstart', e => { tx = e.target.matches('input') ? null : e.touches[0].clientX; ty = e.touches[0].clientY; }, { passive: true });
$('.calle').addEventListener('touchend', e => { if (tx === null) return; const dx = e.changedTouches[0].clientX - tx, dy = e.changedTouches[0].clientY - ty; if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy)) { deslizo = Date.now(); ir(paso - Math.sign(dx)); } });

// el letrero del visitante
letrero.addEventListener('input', () => { calle?.nombre(letrero.value); negocio.value = letrero.value; });
negocio.addEventListener('input', () => { letrero.value = negocio.value; calle?.nombre(negocio.value); });
$('#tuyo form').addEventListener('submit', e => { e.preventDefault(); location.hash = 'contacto'; });
$('#contacto form').addEventListener('submit', e => {
  e.preventDefault(); const n = negocio.value.trim(), q = $('#vende').value.trim();
  location.href = `mailto:arimibm09@gmail.com?subject=${encodeURIComponent('Página web para ' + (n || 'mi negocio'))}&body=${encodeURIComponent(`Hola, Ariel.\n\nMi negocio: ${n}\nQué vendo y qué me preguntan siempre: ${q}\n`)}`;
});

const hora = () => { $('#hora').textContent = new Date().toLocaleTimeString('es-PE', { hour: 'numeric', minute: '2-digit', timeZone: 'America/Lima' }); }; hora(); setInterval(hora, 20000);

(async () => {
  try {
    const { crearCalle } = await Promise.race([import('./calle.js'), new Promise((_, no) => setTimeout(() => no(new Error('tardó demasiado')), 9000))]);
    await Promise.race([document.fonts.load('800 60px "Bricolage Grotesque"'), espera(1500)]);
    calle = crearCalle($('#lienzo'), id => { if (Date.now() - deslizo < 400) return; if (id === PASOS[paso]) { const a = $('#' + id + ' a.entrar'); a ? a.click() : letrero.focus(); } else location.hash = id; });
  } catch (e) { console.warn('Sin escena 3D:', e.message); document.body.classList.add('sin3d'); }
  // enlace para un cliente: /?negocio=Bodega%20Rosa#tuyo abre con su letrero encendido
  const invitado = (new URLSearchParams(location.search).get('negocio') || '').slice(0, 26);
  if (invitado) { letrero.value = negocio.value = invitado; calle?.nombre(invitado); }
  mostrar(location.hash.slice(1) || (invitado ? 'tuyo' : 'inicio'));
  await espera(250); cortina.classList.add('arriba');
})();
