// Escenas que se pueden tocar. Cada página usa la suya y cada una dibuja solo mientras se ve.
export const $ = s => document.querySelector(s), QUIETO = matchMedia('(prefers-reduced-motion: reduce)').matches;
export const lim = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export function escena(id, pinta, mide = () => {}) {
  const c = $(id); if (!c) return; const x = c.getContext('2d'); let w = 0, h = 0, ve = false, ini = 0, id_ = 0; const p = { x: -1, y: -1, on: false };
  const cuadro = t => { if (!ini) ini = t; x.setTransform(e, 0, 0, e, 0, 0); pinta(x, w, h, QUIETO ? 60 : (t - ini) / 1000, p); if (ve && !QUIETO) id_ = requestAnimationFrame(cuadro); }; let e = 1;
  const una = () => { cancelAnimationFrame(id_); id_ = requestAnimationFrame(cuadro); };
  new ResizeObserver(() => { const r = c.getBoundingClientRect(); if (!r.width) return; e = Math.min(2, devicePixelRatio || 1); w = r.width; h = r.height; c.width = w * e; c.height = h * e; mide(w, h); una(); }).observe(c);
  new IntersectionObserver(l => { const a = l.at(-1).isIntersecting; if (a && !ve) ini = 0; ve = a; if (ve) una(); else cancelAnimationFrame(id_); }).observe(c);
  c.addEventListener('pointermove', q => { const r = c.getBoundingClientRect(); p.x = q.clientX - r.x; p.y = q.clientY - r.y; p.on = true; if (QUIETO) una(); }); c.addEventListener('pointerleave', () => { p.on = false; });
}
let s = 7; const az = () => (s = s * 16807 % 2147483647) / 2147483647;

// 1. La Oroya de noche: las casas se encienden de abajo hacia arriba, y también donde pasas el dedo
let cerros = [], casas = [], astros = [];
escena('#cerros', (x, w, h, t, p) => {
  const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#0b2422'); g.addColorStop(.42, '#1d5c54'); g.addColorStop(.72, '#d07a4a'); x.fillStyle = g; x.fillRect(0, 0, w, h);
  astros.forEach(([a, b, r, f]) => { x.globalAlpha = .35 + .5 * Math.abs(Math.sin(t * .7 + f)); x.fillStyle = '#f4f7f5'; x.fillRect(a * w, b * h * .55, r, r); }); x.globalAlpha = 1;
  const m = p.on ? (p.x / w - .5) : Math.sin(t * .15) * .3;
  cerros.forEach((l, i) => { const dx = -m * (8 + i * 16); x.fillStyle = ['#2b4b45', '#17332f', '#0b1c1a'][i]; x.beginPath(); x.moveTo(-60, h); l.forEach(([a, b]) => x.lineTo(a + dx, b)); x.lineTo(w + 60, h); x.fill();
    casas.filter(c => c.i === i).forEach(c => { const cx = c.x + dx; let k = lim((t - .4 - c.n * 3.2) * 3); const d = p.on ? Math.hypot(p.x - cx, p.y - c.y) : 999; if (d < 130) c.luz = 1; else c.luz = (c.luz || 0) * .985; k = Math.max(k * (c.f ? .95 : .22), c.luz); if (k < .02) return; const z = c.r * (1 + c.luz * .5); x.fillStyle = `rgba(255,205,110,${.16 * k})`; x.beginPath(); x.arc(cx, c.y, z * 3.4, 0, 7); x.fill(); x.fillStyle = `rgba(255,222,150,${k})`; x.fillRect(cx - z / 2, c.y - z / 2, z, z * 1.15); }); });
}, (w, h) => {
  s = 7; astros = Array.from({ length: 110 }, () => [az(), az(), az() < .15 ? 2.4 : 1.3, az() * 6]); const alto = w < 700 ? [.7, .79, .89] : [.6, .72, .86]; casas = [];
  cerros = alto.map((b, i) => { const f = az() * 9, y = a => h * (b - .13 * Math.sin(a * 3.1 + f) - .07 * Math.sin(a * 7.3 + f * 2) - .015 * Math.sin(a * 31)), l = []; for (let a = -60; a <= w + 60; a += 14) l.push([a, y(a / Math.max(w, 700))]);
    for (let k = 0; k < Math.min(170, w / 6); k++) { const a = az() * (w + 80) - 40, arriba = y(a / Math.max(w, 700)), yy = arriba + 16 + az() ** 1.5 * h * (i === 2 ? .2 : .13); casas.push({ i, x: a, y: yy, r: 2.4 + i * 1.3, n: lim(1 - yy / h + az() * .3), f: az() < .62 }); } return l; });
});

// 2. El robot sigue la línea y el corredor sigue al robot. La línea se dobla con el dedo
let curva = 0;
escena('#pista', (x, w, h, t, p) => {
  curva += ((p.on ? (p.y / h - .5) * 1.7 : .55 * Math.sin(t * .6)) - curva) * .06; x.fillStyle = '#c2572b'; x.fillRect(0, 0, w, h);
  const v = t * 150, y = a => h / 2 + curva * h * .3 * Math.sin(a / w * 4.2 + .5) + h * .05 * Math.sin((a + v) / 130);
  const traza = (dy, g, c, d = []) => { x.strokeStyle = c; x.lineWidth = g; x.setLineDash(d); x.lineDashOffset = v; x.beginPath(); for (let a = -20; a <= w + 20; a += 10) x.lineTo(a, y(a) + dy); x.stroke(); x.setLineDash([]); };
  traza(0, h * .5, '#a94720'); traza(-h * .25, 5, '#ffe9dc'); traza(h * .25, 5, '#ffe9dc'); traza(0, 11, '#14211f'); traza(0, 3, '#ffc48a', [26, 26]);
  const rx = w * .68, ry = y(rx), an = Math.atan2(y(rx + 20) - y(rx - 20), 40), cx = w * .36, cy = y(cx), z = Math.min(1.25, w / 520);
  x.strokeStyle = '#ffc48a'; x.lineWidth = 3; x.beginPath(); x.moveTo(cx + 22 * z, cy); x.quadraticCurveTo((cx + rx) / 2, (cy + ry) / 2 + 26, rx - 46 * z, ry); x.stroke();
  x.save(); x.translate(rx, ry); x.rotate(an); x.scale(z, z); x.fillStyle = '#14211f'; [[-30, -36], [18, -36], [-30, 24], [18, 24]].forEach(([a, b]) => x.fillRect(a, b, 22, 12)); x.fillStyle = '#f4f7f5'; x.beginPath(); x.roundRect(-46, -28, 92, 56, 14); x.fill(); x.fillStyle = '#14211f'; x.beginPath(); x.roundRect(10, -18, 28, 36, 7); x.fill(); for (let k = 0; k < 5; k++) { x.fillStyle = Math.abs(k - 2 - an * 5) < .8 ? '#ffc48a' : '#5d716c'; x.beginPath(); x.arc(24, -12 + k * 6, 2.4, 0, 7); x.fill(); } x.restore();
  x.save(); x.translate(cx, cy); x.rotate(Math.atan2(y(cx + 20) - y(cx - 20), 40)); x.scale(z, z); const b = Math.sin(t * 9) * 17; x.lineCap = 'round'; x.strokeStyle = '#14211f'; x.lineWidth = 11; x.beginPath(); x.moveTo(0, -9); x.lineTo(b, -11); x.moveTo(0, 9); x.lineTo(-b, 11); x.stroke(); x.strokeStyle = '#c98a5b'; x.lineWidth = 8; x.beginPath(); x.moveTo(2, -19); x.lineTo(-b * .9 + 5, -23); x.moveTo(2, 19); x.lineTo(b * .9 + 5, 23); x.stroke(); x.fillStyle = '#1d5c54'; x.beginPath(); x.ellipse(0, 0, 13, 22, 0, 0, 7); x.fill(); x.fillStyle = '#3a2417'; x.beginPath(); x.arc(5, 0, 11, 0, 7); x.fill(); x.restore();
});

// 3. Las nueve ventanas: cada toque cambia la tuya y las de al lado. Siempre tiene solución
if ($('#ventanas')) {
const ORDEN = [0, 1, 2, 3, 4, 5, 6, 7, 8], toca = (l, i) => ORDEN.map(k => { const d = Math.abs(k % 3 - i % 3) + Math.abs((k / 3 | 0) - (i / 3 | 0)); return d <= 1 ? !l[k] : l[k]; });
let luces, pasos = 0; const nuevo = () => { luces = ORDEN.map(() => true); [...ORDEN].sort(() => Math.random() - .5).slice(0, 4).forEach(i => { luces = toca(luces, i); }); pasos = 0; pintaLuces(); };
function pintaLuces() { const n = luces.filter(Boolean).length; [...$('#ventanas').children].forEach((b, i) => { b.classList.toggle('on', luces[i]); b.setAttribute('aria-label', `Ventana ${i + 1}, ${luces[i] ? 'encendida' : 'apagada'}`); }); $('#marcador').textContent = n === 9 ? `Lo lograste en ${pasos} ${pasos === 1 ? 'toque' : 'toques'}.` : pasos ? `Llevas ${pasos} ${pasos === 1 ? 'toque' : 'toques'}. Se puede en 4.` : 'Enciende las nueve. Se puede en 4 toques.'; $('#edificio').classList.toggle('gana', n === 9); }
$('#ventanas').innerHTML = ORDEN.map(() => '<button type="button"></button>').join(''); $('#ventanas').addEventListener('click', e => { const i = [...$('#ventanas').children].indexOf(e.target); if (i < 0 || luces.every(Boolean)) return; luces = toca(luces, i); pasos++; pintaLuces(); }); $('#otra').addEventListener('click', nuevo); nuevo();
}

// 4. Nadir: una conversación con decisiones. El borrador cambia la agenda solo después del sí
const DIA = [['07:00', 'Correr'], ['16:00', 'Libre'], ['18:00', 'Robótica'], ['22:00', 'Dormir']];
const VUELVE = [['¿Y ahora?', 'inicio']];
const HABLA = {
  inicio: ['¿Qué hacemos?', [['Planea mi día', 'plan'], ['Hazme repasar', 'repaso'], ['Mueve robótica', 'mover'], ['No tengo ganas', 'ganas']]],
  plan: ['Tienes libre de cuatro a seis. Quieres aprobar matemática y también terminar el robot. ¿Cuál de los dos te duele más dejar para mañana?', [['Matemática', 'mate'], ['El robot', 'robot'], ['Decide tú', 'decide']]],
  decide: ['Puedo ordenar tus horas, pero no elegir lo que te importa. Piensa cuál vas a lamentar no haber hecho.', [['Matemática', 'mate'], ['El robot', 'robot']]],
  mate: ['Bien. Dos horas de problemas, con el celular en otro cuarto. ¿Lo pongo en tu agenda?', [['Sí, hazlo', 'si'], ['No', 'no']], [1, '16:00', 'Matemática']],
  robot: ['Entonces termina una sola pieza: el lanzador. ¿Lo pongo en tu agenda?', [['Sí, hazlo', 'si'], ['No', 'no']], [1, '16:00', 'Robot: el lanzador']],
  mover: ['Puedo pasarla a las cinco, pero se junta con tu rato libre. Mira cómo quedaría. ¿Lo cambio?', [['Sí, hazlo', 'si'], ['Déjala ahí', 'no']], [2, '17:00', 'Robótica']],
  si: ['Listo, ya está en tu día. Te aviso cinco minutos antes.', VUELVE], no: ['No toqué nada. Tu día sigue igual.', VUELVE],
  repaso: ['Sin mirar el cuaderno: si apagas un motor que está girando, ¿puede encender un foco?', [['Sí', 'pq'], ['No', 'pista'], ['Dame la respuesta', 'aun']]],
  aun: ['Todavía no. Primero una pista: por dentro, el motor tiene imanes y cables. ¿Qué pasa cuando uno se mueve cerca del otro?', [['Aparece corriente', 'bien'], ['No pasa nada', 'pista']]],
  pista: ['Piensa en la dinamo de una bicicleta. La rueda gira y la luz prende. ¿De dónde sale esa energía?', [['Del movimiento', 'bien'], ['De una pila', 'pila']]],
  pila: ['La dinamo no lleva pila. Si dejas de pedalear, se apaga. ¿Qué era lo único que cambiaba?', [['El movimiento', 'bien']]],
  pq: ['Correcto, pero acertar no me basta. ¿Por qué puede?', [['Por el movimiento', 'bien'], ['No sé', 'pista']]],
  bien: ['Eso es. Al girar, el motor trabaja como generador. Llegaste tú, y por eso mañana te vas a acordar.', [['Otra pregunta', 'otra'], ['Ya está', 'inicio']]],
  otra: ['Ahora explícamelo como si yo tuviera ocho años. Si te trabas en una parte, esa es la que falta estudiar.', VUELVE],
  ganas: ['Te creo. ¿Es cansancio o es que no sabes por dónde empezar?', [['Cansancio', 'cansa'], ['No sé empezar', 'empieza']]],
  cansa: ['Entonces descansa veinte minutos, lejos de la pantalla. Después haces un solo problema y decides si sigues.', VUELVE],
  empieza: ['Abre el cuaderno y copia el enunciado del primer problema. Solo eso. Lo difícil era sentarse.', VUELVE] };
if ($('#orbe')) {
  const charla = $('#charla'), op = $('#opciones'), est = $('#estado'), voz = $('#voz'); let modo = 'oye', fuerza = 0, pide = null, dia = DIA.map(d => [...d]), turno = 0, conVoz = false;
  const di = m => { modo = m; est.textContent = { oye: 'Te escucho', piensa: 'Pensando', habla: 'Hablando', espera: 'Espero tu sí' }[m]; };
  const pintaDia = (nuevo = -1) => { $('#dia').innerHTML = dia.map((d, i) => { const b = pide && pide[0] === i; return `<li class="${b ? 'borrador' : i === nuevo ? 'nuevo' : ''}"><time>${d[0]}</time>${b ? `<span><s>${d[1]}${d[0] !== pide[1] ? ', ' + d[0] : ''}</s> <b>${pide[2]}${d[0] !== pide[1] ? ', ' + pide[1] : ''}</b><small>Borrador</small></span>` : `<span>${d[1]}</span>`}</li>`; }).join(''); };
  const burbuja = (c, t = '') => { const p = document.createElement('p'); p.className = c; p.textContent = t; charla.append(p); while (charla.children.length > 4) charla.firstChild.remove(); return p; };
  const botones = l => { op.innerHTML = ''; l.forEach(([t, k]) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = t; b.addEventListener('click', () => sigue(k, t)); op.append(b); }); };
  const espera = ms => new Promise(r => setTimeout(r, QUIETO ? 0 : ms));
  async function sigue(k, dicho) {
    const yo = ++turno, [t, sal, cambio] = HABLA[k], foco = op.contains(document.activeElement); globalThis.speechSynthesis?.cancel(); op.innerHTML = ''; if (dicho) burbuja('de-ti', dicho); di('piensa'); await espera(650); if (yo !== turno) return;
    let nuevo = -1; if (k === 'si' && pide) { nuevo = pide[0]; dia[nuevo] = [pide[1], pide[2]]; dia.sort((a, b) => a[0] < b[0] ? -1 : 1); } pide = cambio || null; pintaDia(nuevo);
    di('habla'); if (conVoz) { const v = new SpeechSynthesisUtterance(t); v.lang = 'es-PE'; const e = speechSynthesis.getVoices().filter(o => o.lang.startsWith('es')); v.voice = e.find(o => /PE|MX|US|419/.test(o.lang)) || e[0] || null; v.rate = 1.03; speechSynthesis.speak(v); }
    const p = burbuja('de-nadir', t); if (!QUIETO) { p.setAttribute('aria-hidden', 'true'); const letras = p.textContent; p.style.minHeight = p.offsetHeight + 'px'; for (let i = 0; i <= letras.length; i += 2) { if (yo !== turno) { p.textContent = letras; return; } p.textContent = letras.slice(0, i); await espera(26); } p.textContent = letras; p.removeAttribute('aria-hidden'); p.style.minHeight = ''; }
    di(cambio ? 'espera' : 'oye'); botones(sal); if (foco) op.firstChild?.focus({ preventScroll: true });
  }
  voz.hidden = !('speechSynthesis' in globalThis); voz.addEventListener('click', () => { conVoz = !conVoz; voz.setAttribute('aria-pressed', conVoz); voz.textContent = conVoz ? 'Con voz: tocar para callar' : 'Que hable en voz alta'; if (!conVoz) speechSynthesis.cancel(); });
  pintaDia(); botones(HABLA.inicio[1]);
  const COL = { oye: ['#6fc3b2', '#ffc48a'], piensa: ['#ffc48a', '#e07a4d'], habla: ['#ffc48a', '#f4f7f5'], espera: ['#e07a4d', '#ffc48a'] }; let giro = 0, ant = 0;
  escena('#orbe', (x, w, h, t, p) => {
    const dt = Math.min(.05, Math.max(0, t - ant)); ant = t; giro += dt * ({ piensa: 2.6, habla: .8, espera: .15 }[modo] || .35); const meta = modo === 'habla' ? .55 + .45 * Math.abs(Math.sin(t * 7) * Math.sin(t * 3.1)) : modo === 'piensa' ? .3 : .12 + .06 * Math.sin(t * 1.6); fuerza += (meta - fuerza) * .16;
    x.clearRect(0, 0, w, h); const cx = w / 2, cy = h / 2, R = Math.min(w, h) * .43, [c1, c2] = COL[modo], dx = p.on ? (p.x - cx) / w : 0, dy = p.on ? (p.y - cy) / h : 0;
    const g = x.createRadialGradient(cx, cy, 0, cx, cy, R * (.5 + fuerza * .5)); g.addColorStop(0, c2 + 'cc'); g.addColorStop(.35, c1 + '44'); g.addColorStop(1, c1 + '00'); x.fillStyle = g; x.fillRect(0, 0, w, h);
    for (let k = 0; k < 5; k++) { const n = 46 + k * 18, r0 = R * (.34 + k * .15), s = k % 2 ? -1 : 1; x.fillStyle = k % 2 ? c2 : c1; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + giro * s * (1 - k * .14), o = Math.sin(a * (3 + k) + t * (2 + k * .6)) * fuerza * R * .11, r = r0 + o; let px = cx + Math.cos(a) * r + dx * k * 16, py = cy + Math.sin(a) * r * (1 - .05 * k * Math.abs(Math.sin(giro * .3))) + dy * k * 16; if (p.on) { const ex = px - p.x, ey = py - p.y, d = Math.hypot(ex, ey) || 1; if (d < 60) { px += ex / d * (60 - d) * .45; py += ey / d * (60 - d) * .45; } } x.globalAlpha = .35 + .65 * Math.abs(Math.sin(a * 2 + t + k)); x.beginPath(); x.arc(px, py, 1.3 + fuerza * 1.5 + (k === 0 ? .8 : 0), 0, 7); x.fill(); } }
    x.globalAlpha = 1; x.fillStyle = '#fff'; x.beginPath(); x.arc(cx, cy, R * (.1 + fuerza * .09), 0, 7); x.fill();
  });
}

// 5. Foto con puntos: tocar uno acerca la imagen a esa parte. Volver a tocarlo muestra todo
document.querySelectorAll('.toca').forEach(f => { const l = f.querySelector('.lente'), bs = [...l.querySelectorAll('button')], [b, d] = f.querySelector('figcaption').children, guia = b.textContent; let act = null;
  l.addEventListener('click', e => { const q = e.target.closest('button'); act = q === act ? null : q; bs.forEach(o => o.setAttribute('aria-pressed', o === act)); f.classList.toggle('elige', !!act);
    if (!act) { l.style.transform = ''; l.style.setProperty('--inv', 1); b.textContent = guia; d.textContent = ''; return; }
    const z = innerWidth < 700 ? 2 : 1.7, x = parseFloat(act.style.left), y = parseFloat(act.style.top), t = v => -lim(v * z - 50, 0, 100 * z - 100); l.style.transform = `translate(${t(x)}%,${t(y)}%) scale(${z})`; l.style.setProperty('--inv', 1 / z); b.textContent = act.dataset.t; d.textContent = act.dataset.d; }); });
// 6. Las ventanas del edificio se encienden una tras otra cuando llegas
const ojo = new IntersectionObserver(l => l.filter(e => e.isIntersecting).forEach((e, i) => { ojo.unobserve(e.target); setTimeout(() => e.target.classList.add('on'), QUIETO ? 0 : 180 + i * 230); }), { threshold: .35 }); document.querySelectorAll('.ventana').forEach(v => ojo.observe(v));
// 7. Las piezas se inclinan hacia el cursor
if (!QUIETO && matchMedia('(hover:hover)').matches) document.querySelectorAll('.piezas li>*').forEach(a => { const f = a.querySelector('.foto-p'); a.addEventListener('pointermove', e => { const r = f.getBoundingClientRect(); f.style.setProperty('--ry', ((e.clientX - r.x) / r.width - .5) * 9 + 'deg'); f.style.setProperty('--rx', (.5 - lim((e.clientY - r.y) / r.height)) * 9 + 'deg'); }); a.addEventListener('pointerleave', () => { f.style.removeProperty('--rx'); f.style.removeProperty('--ry'); }); });

// 8. Mi experimento: los seis puntos que medí y la curva que los une. Mueve el control para leerla
const mando = $('#mando');
if (mando) { const DATOS = [[10.72, .909], [20.46, 1.992], [40.23, 3.147], [60.14, 4.014], [80.03, 4.56], [100, 5.122]], E = d => 7.11 * (d / (d + 19.1)) ** 2, num = v => v.toFixed(1).replace('.', ','); let va = 40;
  const lee = () => { $('#lectura').innerHTML = `Con <b>${mando.value} %</b> del pulso encendido, el capacitor guarda <b>${num(E(+mando.value))} mJ</b>.`; }; mando.addEventListener('input', lee); lee();
  escena('#medida', (x, w, h, t) => { va += (+mando.value - va) * (QUIETO ? 1 : .16); x.clearRect(0, 0, w, h); const iz = 46, ab = h - 44, X = d => iz + d / 100 * (w - iz - 22), Y = e => ab - e / 6 * (ab - 18); x.font = '500 15px Archivo'; x.textBaseline = 'middle';
    for (let e = 0; e <= 6; e += 2) { x.strokeStyle = '#ffffff24'; x.lineWidth = 1; x.beginPath(); x.moveTo(iz, Y(e)); x.lineTo(w - 22, Y(e)); x.stroke(); x.fillStyle = '#c4d4ce'; x.textAlign = 'right'; x.fillText(e, iz - 12, Y(e)); }
    x.textAlign = 'center'; for (let d = 0; d <= 100; d += 25) x.fillText(d + ' %', Math.min(X(d), w - 24), ab + 22);
    const llega = QUIETO ? 100 : lim(t / 1.8) * 100; x.beginPath(); x.moveTo(X(0), Y(0)); for (let d = 0; d <= va; d++) x.lineTo(X(d), Y(E(d))); x.lineTo(X(va), Y(E(va))); x.lineTo(X(va), Y(0)); x.fillStyle = '#ffc48a26'; x.fill();
    x.beginPath(); for (let d = 0; d <= llega; d += 1) x.lineTo(X(d), Y(E(d))); x.strokeStyle = '#ffc48a'; x.lineWidth = 3; x.stroke();
    DATOS.forEach(([d, e]) => { if (d > llega + 1) return; x.fillStyle = '#0b2422'; x.strokeStyle = '#7dffcf'; x.lineWidth = 3; x.beginPath(); x.arc(X(d), Y(e), 6, 0, 7); x.fill(); x.stroke(); });
    x.strokeStyle = '#ffffff8c'; x.lineWidth = 1.5; x.setLineDash([4, 5]); x.beginPath(); x.moveTo(X(va), Y(0)); x.lineTo(X(va), Y(E(va))); x.stroke(); x.setLineDash([]); x.fillStyle = '#fff'; x.beginPath(); x.arc(X(va), Y(E(va)), 8, 0, 7); x.fill(); }); }
