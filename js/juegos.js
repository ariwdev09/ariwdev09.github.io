// Lo que se toca en Nadir, Pasatiempos e Ideas
import { $, lim, QUIETO, escena } from './escenas.js?v=12';
const todos = (s, d = document) => [...d.querySelectorAll(s)];

// Fichas: un grupo de botones y un panel por cada uno. Solo se ve el elegido
export function fichero(zona, alElegir = () => {}) {
  const bs = todos('[data-panel]', zona), ps = bs.map(b => document.getElementById(b.dataset.panel));
  const elige = i => { bs.forEach((b, k) => b.setAttribute('aria-pressed', k === i)); ps.forEach((p, k) => { p.hidden = k !== i; }); alElegir(i); };
  bs.forEach((b, i) => b.addEventListener('click', () => elige(i))); elige(0);
}
todos('.fichero').forEach(z => fichero(z));

// Correr: el corredor avanza por los cerros y salta las piedras cuando tocas
if ($('#carrera')) {
  let y = 0, vy = 0, ant = 0, metros = 0, mejor = 0, cae = 0, empezo = false, piedras = [320, 640, 980];
  const salta = () => { empezo = true; if (y <= 0.5) vy = 430; };
  $('#salta').addEventListener('click', salta); $('#carrera').addEventListener('pointerdown', salta);
  escena('#carrera', (x, w, h, t) => {
    const dt = Math.min(.04, Math.max(0, t - ant)); ant = t; const suelo = h * .78, z = Math.min(1.1, h / 340), cx = w * .24, v = (cae > 0 ? 70 : 230) * (empezo ? 1 : .55);
    if (!QUIETO || empezo) { metros += v * dt / 42; vy -= 1150 * dt; y = Math.max(0, y + vy * dt); if (y === 0) vy = 0; cae -= dt; piedras = piedras.map(p => p - v * dt); if (piedras[0] < -40) { piedras.shift(); piedras.push(Math.max(w, piedras.at(-1)) + 260 + Math.random() * 260); } }
    if (!empezo) { const p = piedras.find(q => q > cx - 10 && q < cx + 60); if (p && y === 0) vy = 430; }
    else if (cae <= 0 && y < 24 * z && piedras.some(p => Math.abs(p - cx) < 20 * z)) { cae = .9; mejor = Math.max(mejor, metros); metros = 0; }
    const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#12413b'); g.addColorStop(.75, '#d07a4a'); x.fillStyle = g; x.fillRect(0, 0, w, h); x.fillStyle = '#ffe0b0'; x.beginPath(); x.arc(w * .78, h * .3, 26 * z, 0, 7); x.fill();
    [['#2b4b45', .5, .12, .2], ['#17332f', .64, .1, .5]].forEach(([c, b, a, s], i) => { x.fillStyle = c; x.beginPath(); x.moveTo(0, h); for (let k = 0; k <= w + 12; k += 12) { const u = (k + metros * 42 * s) / 210; x.lineTo(k, h * (b - a * Math.sin(u + i * 2) - a * .45 * Math.sin(u * 2.3))); } x.lineTo(w, h); x.fill(); });
    x.fillStyle = '#0b1c1a'; x.fillRect(0, suelo, w, h - suelo); x.fillStyle = '#ffc48a'; for (let k = -(metros * 42 % 70); k < w; k += 70) x.fillRect(k, suelo + 18, 30, 3);
    x.fillStyle = '#8fa39d'; piedras.forEach(p => { x.beginPath(); x.moveTo(p - 17 * z, suelo + 1); x.lineTo(p - 9 * z, suelo - 19 * z); x.lineTo(p + 7 * z, suelo - 23 * z); x.lineTo(p + 17 * z, suelo + 1); x.fill(); });
    const f = metros * 42 / 26, py = suelo - y - 4, L = (a, c, g) => { x.strokeStyle = c; x.lineWidth = g * z; x.lineCap = x.lineJoin = 'round'; x.beginPath(); a.forEach(([m, n], i) => x[i ? 'lineTo' : 'moveTo'](cx + m * z, py - n * z)); x.stroke(); }, s = y > 0 ? .9 : Math.sin(f), i = cae > 0 ? 14 : 5;
    L([[0, 34], [s * 13, 19], [s * 13 - 11 * Math.max(0, -s) - 3, 1 + 12 * Math.max(0, -s)]], '#cdd9d5', 8); L([[0, 34], [-s * 13, 19], [-s * 13 - 11 * Math.max(0, s) - 3, 1 + 12 * Math.max(0, s)]], '#f4f7f5', 8);
    L([[0, 36], [i, 62]], '#ff9a5c', 14); L([[i, 60], [i - s * 12, 48], [i - s * 12 + 11, 44]], '#e8b98f', 6); L([[i, 60], [i + s * 12, 48], [i + s * 12 + 11, 47]], '#e8b98f', 6); x.fillStyle = '#e8b98f'; x.beginPath(); x.arc(cx + (i + 3) * z, py - 78 * z, 10 * z, 0, 7); x.fill();
    x.fillStyle = '#fff'; x.font = `800 ${Math.round(30 * z)}px Archivo`; x.textAlign = 'left'; x.fillText(empezo ? `${metros | 0} m` : 'Toca para saltar', 22, 46); if (mejor >= 1) { x.font = '600 16px Archivo'; x.fillText(`Tu mejor carrera: ${mejor | 0} m`, 22, 72); }
  });
}

// Ajedrez: tú mueves las blancas y das mate en una. El mate se calcula, no está escrito
const PASOS = { r: [[1, 0], [-1, 0], [0, 1], [0, -1]], b: [[1, 1], [1, -1], [-1, 1], [-1, -1]], n: [[1, 2], [2, 1], [-1, 2], [-2, 1], [1, -2], [2, -1], [-1, -2], [-2, -1]] }; PASOS.q = PASOS.k = [...PASOS.r, ...PASOS.b];
const blanca = p => p === p.toUpperCase();
export function destinos(t, i, soloAtaque) {
  const p = t[i], m = p.toLowerCase(), f = i >> 3, c = i & 7, l = [];
  if (m === 'p') { const d = blanca(p) ? -1 : 1; for (const e of [-1, 1]) if (c + e >= 0 && c + e < 8 && f + d >= 0 && f + d < 8) { const j = (f + d) * 8 + c + e; if (soloAtaque || (t[j] && blanca(t[j]) !== blanca(p))) l.push(j); }
    if (!soloAtaque && f + d >= 0 && f + d < 8 && !t[i + 8 * d]) { l.push(i + 8 * d); if (f === (d > 0 ? 1 : 6) && !t[i + 16 * d]) l.push(i + 16 * d); } return l; }
  for (const [a, b] of PASOS[m]) for (let k = 1; k < (m === 'n' || m === 'k' ? 2 : 8); k++) { const y = f + a * k, x = c + b * k; if (y < 0 || y > 7 || x < 0 || x > 7) break; const j = y * 8 + x; if (t[j]) { if (blanca(t[j]) !== blanca(p)) l.push(j); break; } l.push(j); }
  return l;
}
const jaque = (t, deBlancas) => { const r = t.indexOf(deBlancas ? 'K' : 'k'); return t.some((p, i) => p && blanca(p) !== deBlancas && destinos(t, i, true).includes(r)); };
const mueve = (t, a, b) => { const n = [...t]; n[b] = n[a]; n[a] = ''; return n; };
export const legales = (t, i) => destinos(t, i).filter(j => !jaque(mueve(t, i, j), blanca(t[i])));
export const mate = t => jaque(t, false) && !t.some((p, i) => p && !blanca(p) && legales(t, i).length);
const lee = f => f.split('/').flatMap(r => [...r].flatMap(c => +c ? Array(+c).fill('') : [c]));
export const PROBLEMAS = [['6k1/5ppp/8/8/8/8/5PPP/R5K1', 'El rey negro está encerrado por sus propios peones.'], ['6rk/6pp/8/6N1/8/8/5PPP/6K1', 'Ahora el rey no puede moverse. Falta que alguien lo alcance.'], ['7k/3R4/5N2/8/8/8/5PPP/6K1', 'La torre no llega sola: necesita que la cuiden.']];
const FIG = { k: '♚', q: '♛', r: '♜', b: '♝', n: '♞', p: '♟' }, NOM = { k: 'rey', q: 'dama', r: 'torre', b: 'alfil', n: 'caballo', p: 'peón' };
if ($('#tablero')) {
  let n = 0, t, sel = -1, fin = false; const caja = $('#tablero'), dice = $('#dice'), sig = $('#sigue');
  caja.innerHTML = Array.from({ length: 64 }, (_, i) => `<button type="button" class="${(i + (i >> 3)) % 2 ? 'osc' : ''}"></button>`).join('');
  const pinta = () => { const v = sel >= 0 ? legales(t, sel) : []; todos('button', caja).forEach((b, i) => { const p = t[i]; b.innerHTML = p ? `<span class="${blanca(p) ? 'bl' : 'ne'}">${FIG[p.toLowerCase()]}\uFE0E</span>` : ''; b.classList.toggle('sel', i === sel); b.classList.toggle('va', v.includes(i)); b.classList.toggle('mate', fin && p === 'k'); b.setAttribute('aria-label', 'abcdefgh'[i & 7] + (8 - (i >> 3)) + (p ? `, ${NOM[p.toLowerCase()]} ${blanca(p) ? 'blanco' : 'negro'}` : ', vacía')); }); };
  const pon = () => { t = lee(PROBLEMAS[n][0]); sel = -1; fin = false; dice.textContent = PROBLEMAS[n][1] + ' Da mate en una jugada.'; sig.hidden = true; pinta(); };
  caja.addEventListener('click', e => { const b = e.target.closest('button'); if (!b || fin) return; const i = todos('button', caja).indexOf(b);
    if (t[i] && blanca(t[i])) sel = sel === i ? -1 : i; else if (sel >= 0 && legales(t, sel).includes(i)) { const u = mueve(t, sel, i); if (mate(u)) { t = u; fin = true; dice.textContent = n === PROBLEMAS.length - 1 ? 'Jaque mate. Resolviste los tres.' : 'Jaque mate. Muy bien visto.'; sig.textContent = n === PROBLEMAS.length - 1 ? 'Volver al primero' : 'Siguiente problema'; sig.hidden = false; } else dice.textContent = 'Con esa el rey todavía se salva. Mira otra.'; sel = -1; } pinta(); });
  sig.addEventListener('click', () => { n = (n + 1) % PROBLEMAS.length; pon(); }); pon();
}

// Programar: tres líneas de Python que dibujan. Cambias los números y cambia el dibujo
if ($('#tortuga')) {
  const gi = $('#giro'), pa = $('#pasos'); let va = 0, clave = ''; const lee = () => { $('#c-giro').textContent = gi.value; $('#c-pasos').textContent = pa.value; }; [gi, pa].forEach(o => o.addEventListener('input', lee)); lee();
  escena('#tortuga', (x, w, h, t) => { const k = gi.value + '-' + pa.value; if (k !== clave) { clave = k; va = 0; } const n = +pa.value; va = QUIETO ? n : Math.min(n, va + Math.max(1.2, n / 50)); x.fillStyle = '#071a1b'; x.fillRect(0, 0, w, h);
    const l = [[0, 0]]; let a = 0, p = 0, q = 0; for (let i = 0; i < n; i++) { p += Math.cos(a) * i * 2; q += Math.sin(a) * i * 2; a += gi.value * Math.PI / 180; l.push([p, q]); }
    const X = l.map(o => o[0]), Y = l.map(o => o[1]), x0 = Math.min(...X), x1 = Math.max(...X), y0 = Math.min(...Y), y1 = Math.max(...Y), e = Math.min((w - 40) / (x1 - x0 || 1), (h - 40) / (y1 - y0 || 1)), U = ([m, o]) => [w / 2 + (m - (x0 + x1) / 2) * e, h / 2 + (o - (y0 + y1) / 2) * e];
    x.lineWidth = 2; for (let i = 1; i <= va; i++) { x.strokeStyle = `hsl(${28 + i / n * 140} 85% 66%)`; x.beginPath(); x.moveTo(...U(l[i - 1])); x.lineTo(...U(l[i])); x.stroke(); } const f = U(l[Math.min(n, va | 0)]); x.fillStyle = '#fff'; x.beginPath(); x.arc(...f, 5, 0, 7); x.fill(); });
}

// Ideas: las luces son la habilidad. Mientras más hace la máquina, más se quedan en ella
if ($('#reparto')) {
  const r = $('#cuanto'), d = $('#reparte'), DICE = [[12, 'La haces solo. Aprendes mucho, aunque a veces te quedas atascado.'], [45, 'Te pregunta y te da pistas. Llegas tú, y la próxima vez ya sabes el camino.'], [75, 'Te hace la mitad. Terminas antes, pero hay partes que no podrías explicar.'], [101, 'Tienes la respuesta. La habilidad se quedó en la máquina.']]; let va = 30;
  const lee = () => { d.textContent = DICE.find(q => r.value < q[0])[1]; }; r.addEventListener('input', lee); lee();
  const P = Array.from({ length: 420 }, (_, i) => ({ s: (i * .7548777) % 1, a: i * 2.399963, r: Math.sqrt((i + .5) / 420) }));
  escena('#reparto', (x, w, h, t) => { va += (r.value - va) * (QUIETO ? 1 : .08); x.clearRect(0, 0, w, h); const R = Math.min(w * .2, h * .36), ya = h * .46, A = w * .25, B = w * .75;
    [[A, 'Tú'], [B, 'La máquina']].forEach(([c, n], i) => { x.strokeStyle = i ? '#6fc3b2' : '#ffc48a'; x.lineWidth = 2; x.globalAlpha = .55; x.beginPath(); if (i) x.roundRect(c - R * 1.12, ya - R * 1.12, R * 2.24, R * 2.24, 18); else x.arc(c, ya, R * 1.18, 0, 7); x.stroke(); x.globalAlpha = 1; x.fillStyle = '#f4f7f5'; x.font = '700 18px Archivo'; x.textAlign = 'center'; x.fillText(n, c, h - 12); });
    P.forEach((p, i) => { const k = lim((va / 100 * 1.25 - p.s) / .25), s = k * k * (3 - 2 * k), g = p.a + t * .12, ax = A + Math.cos(g) * p.r * R, ay = ya + Math.sin(g) * p.r * R, c = i % 21, f = i / 21 | 0, bx = B + (c - 10) / 10 * R * .92, by = ya + (f - 9.5) / 9.5 * R * .92; x.fillStyle = s < .5 ? '#ffc48a' : '#6fc3b2'; x.beginPath(); x.arc(ax + (bx - ax) * s, ay + (by - ay) * s - Math.sin(s * Math.PI) * 60 * (p.r - .3), 2.5, 0, 7); x.fill(); }); });
}
// Un argumento en contra por idea, y mi respuesta. Las preguntas contestan según lo que elijas
todos('.contra').forEach(b => { const p = b.nextElementSibling; p.hidden = true; b.addEventListener('click', () => { p.hidden = !p.hidden; b.setAttribute('aria-expanded', !p.hidden); b.textContent = p.hidden ? 'Dame un argumento en contra' : 'Ocultar'; }); });
todos('.duda').forEach(d => { const s = d.querySelector('.replica'); s.textContent = ''; todos('button', d).forEach((b, _, l) => b.addEventListener('click', () => { l.forEach(o => o.setAttribute('aria-pressed', o === b)); s.textContent = b.dataset.r; })); });
