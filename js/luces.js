// Luces: las mismas 8500 luces del cerro se ordenan y forman lo que hago. WebGL sin librerías.
const QUIETO = matchMedia('(prefers-reduced-motion: reduce)').matches, N = 8500;
const lim = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), suave = v => v * v * (3 - 2 * v);
const VERT = `attribute vec3 a,b,ca,cb;attribute float s;uniform vec2 R,P;uniform vec4 A,B;uniform float m,t,d,q;varying vec4 v;
vec2 pon(vec3 p,vec4 e){float c=cos(e.w),n=sin(e.w);vec3 r=vec3(p.x*c+p.z*n,p.y,p.z*c-p.x*n);return e.xy+r.xy*e.z/(1.-r.z*.3);}
void main(){float k=smoothstep(s*.4,s*.4+.6,m),f=sin(k*3.1416);vec2 p=mix(pon(a,A),pon(b,B),k);
p+=vec2(sin(s*91.),cos(s*57.))*f*R.y*.13;p+=vec2(sin(t*.9+s*400.),cos(t*.8+s*300.))*(.6+f*5.);
vec2 l=p-P;float g=exp(-dot(l,l)/5200.);p+=normalize(l+.01)*g*34.;
gl_Position=vec4(p/R*2.,0,1);float y=fract(s*77.);gl_PointSize=d*(1.9+y*y*2.4)*(1.+f*.5+g)*q;
v=vec4(mix(ca,cb,k)*(1.12+.25*sin(t*(1.+y*2.)+s*600.)),1);}`;
const FRAG = `precision mediump float;varying vec4 v;void main(){float r=length(gl_PointCoord-.5)*2.;float a=smoothstep(1.,.25,r);gl_FragColor=vec4(v.rgb*a,max(v.r,max(v.g,v.b))*a);}`;

export async function trae(n) {
  const b = await (await fetch(`/datos/${n}.bin?v=8`)).arrayBuffer(), i = new Int16Array(b, 0, N * 3), p = new Float32Array(N * 3); for (let k = 0; k < p.length; k++) p[k] = i[k] / 27000; return { p, c: new Uint8Array(b, N * 6, N * 3) };
}
export function motor(canvas) {
  const g = canvas.getContext('webgl', { alpha: true, antialias: false, powerPreference: 'low-power' }); if (!g) return null;
  const pr = g.createProgram(); for (const [t, s] of [[g.VERTEX_SHADER, VERT], [g.FRAGMENT_SHADER, FRAG]]) { const o = g.createShader(t); g.shaderSource(o, s); g.compileShader(o); g.attachShader(pr, o); } g.linkProgram(pr); if (!g.getProgramParameter(pr, g.LINK_STATUS)) return null; g.useProgram(pr);
  const u = Object.fromEntries(['R', 'P', 'A', 'B', 'm', 't', 'd', 'q'].map(n => [n, g.getUniformLocation(pr, n)])), at = n => g.getAttribLocation(pr, n), buf = d => { const b = g.createBuffer(); g.bindBuffer(g.ARRAY_BUFFER, b); g.bufferData(g.ARRAY_BUFFER, d, g.STATIC_DRAW); return b; };
  const une = (n, b, t, nor, k = 3) => { const l = at(n); g.bindBuffer(g.ARRAY_BUFFER, b); g.enableVertexAttribArray(l); g.vertexAttribPointer(l, k, t, nor, 0, 0); };
  une('s', buf(Float32Array.from({ length: N }, (_, i) => (i * .61803398875) % 1)), g.FLOAT, false, 1); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE);
  const M = { figs: [], w: 0, h: 0, d: 1, P: [9999, 9999],
    pon(i, f) { const o = M.figs[i] || {}; if (o.p) { g.deleteBuffer(o.p); g.deleteBuffer(o.c); } M.figs[i] = { p: buf(f.p), c: buf(f.c) }; M.par = ''; },
    mide() { const r = canvas.getBoundingClientRect(); M.d = Math.min(1.75, devicePixelRatio || 1); M.w = r.width; M.h = r.height; canvas.width = r.width * M.d; canvas.height = r.height * M.d; g.viewport(0, 0, canvas.width, canvas.height); },
    pinta(i, j, m, A, B, t) { const a = M.figs[i], b = M.figs[j]; if (!a || !b || !M.w) return; if (M.par !== i + '-' + j) { M.par = i + '-' + j; une('a', a.p, g.FLOAT, false); une('b', b.p, g.FLOAT, false); une('ca', a.c, g.UNSIGNED_BYTE, true); une('cb', b.c, g.UNSIGNED_BYTE, true); }
      g.uniform2f(u.R, M.w, M.h); g.uniform2f(u.P, ...M.P); g.uniform4f(u.A, ...A); g.uniform4f(u.B, ...B); g.uniform1f(u.m, m); g.uniform1f(u.t, t); g.uniform1f(u.d, M.d); g.uniform1f(u.q, M.w < 700 ? .86 : 1.12); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT); g.drawArrays(g.POINTS, 0, N); } };
  return M;
}
function corre(el, cuadro) { let ve = false, id = 0; const f = t => { cuadro(t / 1000); id = ve && !QUIETO ? requestAnimationFrame(f) : 0; }; new IntersectionObserver(l => { ve = l.at(-1).isIntersecting; cancelAnimationFrame(id); if (ve) id = requestAnimationFrame(f); }).observe(el); return () => { if (!id || QUIETO) requestAnimationFrame(f); }; }
function dedo(M, zona) { zona.addEventListener('pointermove', e => { const r = zona.getBoundingClientRect(); M.P = [e.clientX - r.x - r.width / 2, r.height / 2 - (e.clientY - r.y)]; }); zona.addEventListener('pointerleave', () => { M.P = [9999, 9999]; }); }
const polvo = (w, h) => { const p = new Float32Array(N * 3), c = new Uint8Array(N * 3); for (let i = 0; i < N; i++) { p[i * 3] = (Math.random() - .5) * w * 1.1; p[i * 3 + 1] = (Math.random() - .5) * h * 1.1; c.set([255, 200, 130], i * 3); } return { p, c }; };
// En el cerro: unas pocas luces son estrellas y las demás son casas, más juntas abajo
const cerro = (w, h) => { const p = new Float32Array(N * 3), c = new Uint8Array(N * 3); for (let i = 0; i < N; i++) { const casa = i % 9 < 4, x = (Math.random() - .5) * w * 1.06, y = casa ? -h * (.17 + .33 * Math.random() ** .7) - 14 * Math.sin(x / 90) : h * (.5 - Math.random() * .62); p[i * 3] = x; p[i * 3 + 1] = y; const k = casa ? .35 + Math.random() * .65 : Math.random() ** 4 * .8; c.set(casa ? [255 * k, 196 * k, 110 * k] : [220 * k, 235 * k, 230 * k], i * 3); } return { p, c }; };

// Portada: al bajar, cada tramo convierte una figura en la siguiente
const viaje = document.querySelector('.viaje');
if (viaje) {
  const M = motor(viaje.querySelector('#luces')), pasos = [...viaje.querySelectorAll('.paso')], fondo = viaje.querySelector('#cerros');
  if (M) {
    viaje.classList.add('vivo'); const tarima = viaje.querySelector('.tarima'); let av = 0, giro = 0, act = -1;
    const lee = () => { const r = viaje.getBoundingClientRect(); return lim(-r.top / Math.max(1, r.height - innerHeight)) * (pasos.length - 1); };
    const lugar = (i, g) => { if (!i) return [0, 0, 1, 0]; const an = M.w > 860; return an ? [M.w * .235, -M.h * .02, Math.min(M.w * .25, M.h * .39), g] : [0, M.h * .17, Math.min(M.w * .43, M.h * .245), g]; };
    const cuadro = t => {
      const meta = lee(); av += QUIETO ? meta - av : (meta - av) * .14; if (Math.abs(meta - av) < .0005) av = meta; const i = Math.min(pasos.length - 2, Math.floor(av)); let m = suave(lim((av - i - .18) / .64)); if (QUIETO) m = Math.round(m);
      const meneo = M.P[0] < 9000 ? M.P[0] / M.w * .7 : 0; giro += ((QUIETO ? 0 : Math.sin(t * .45) * .3) + meneo - giro) * .05;
      const j = M.figs[i + 1] ? i + 1 : i; M.pinta(i, j, m, lugar(i, giro), lugar(j, giro), QUIETO ? 1 : t); fondo.style.transform = `translateY(${lim(av * 1.3) * 60}%)`; fondo.style.opacity = 1 - lim(av * 1.2 - .1);
      const n = Math.round(av); if (n !== act) { act = n; pasos.forEach((p, k) => { p.classList.toggle('ve', k === n); p.inert = k !== n; }); }
    };
    const otra = corre(viaje, cuadro); addEventListener('scroll', otra, { passive: true }); dedo(M, tarima);
    let ancho = 0; new ResizeObserver(() => { M.mide(); if (ancho !== M.w) { ancho = M.w; M.pon(0, cerro(M.w, M.h)); } otra(); }).observe(tarima);
    pasos.forEach((p, k) => p.dataset.fig && trae(p.dataset.fig).then(f => { M.pon(k, f); otra(); }).catch(() => {}));
  }
}
// Cabecera de cada página: las luces llegan dispersas y arman la figura
const cab = document.querySelector('.cabeza canvas');
if (cab) { const M = motor(cab); if (M) { let ini = 0, giro = 0; const zona = cab.parentElement, lugar = g => M.w > 860 ? [M.w * .27, 0, Math.min(M.w * .2, M.h * .43), g] : [0, M.h * .5 - M.w * .44, M.w * .36, g];
  const otra = corre(cab, t => { if (!M.figs[1]) return; ini ||= t; const meneo = M.P[0] < 9000 ? M.P[0] / M.w * .8 : 0; giro += (Math.sin(t * .5) * .35 + meneo - giro) * .05; M.pinta(0, 1, QUIETO ? 1 : lim((t - ini) / 2.1), [0, 0, 1, 0], lugar(QUIETO ? 0 : giro), QUIETO ? 1 : t); }); dedo(M, zona);
  new ResizeObserver(() => { M.mide(); M.pon(0, polvo(M.w, M.h)); otra(); }).observe(cab); trae(cab.dataset.fig).then(f => { M.pon(1, f); otra(); }).catch(() => {}); } }
// Lo que me gusta: un solo grupo de luces que cambia de figura al elegir un tema
const gus = document.querySelector('.gustos');
if (gus) { const c = gus.querySelector('canvas'), M = motor(c), bs = [...gus.querySelectorAll('button')], ts = [...gus.querySelectorAll('.dicho')]; let de = 0, a = 0, ini = -9, giro = 0, tocado = false, reloj = 0;
  const elige = i => { if (i === a && bs[i].getAttribute('aria-pressed') === 'true') return; de = a; a = i; ini = performance.now() / 1000; bs.forEach((b, k) => b.setAttribute('aria-pressed', k === i)); ts.forEach((t, k) => t.classList.toggle('ve', k === i)); otra(); };
  let otra = () => {}; gus.classList.add('vivo');
  if (M) { otra = corre(c, t => { if (!M.figs[a]) return; const m = QUIETO ? 1 : lim((t - ini) / 1.5), g = M.P[0] < 9000 ? M.P[0] / M.w * .9 : 0; giro += ((QUIETO ? 0 : Math.sin(t * .6) * .4) + g - giro) * .05; const l = [0, 0, Math.min(M.w, M.h) * .43, giro]; M.pinta(M.figs[de] ? de : a, a, m, l, l, QUIETO ? 1 : t); }); dedo(M, c); new ResizeObserver(() => { M.mide(); otra(); }).observe(c); bs.forEach((b, i) => trae(b.dataset.fig).then(f => { M.pon(i, f); otra(); }).catch(() => {})); } else c.hidden = true;
  bs.forEach((b, i) => b.addEventListener('click', () => { tocado = true; elige(i); })); elige(0);
  if (!QUIETO) new IntersectionObserver(l => { clearInterval(reloj); if (l.at(-1).isIntersecting) reloj = setInterval(() => { if (!tocado) elige((a + 1) % bs.length); }, 5200); }, { threshold: .4 }).observe(gus); }
// En celular el menú se abre con un botón
const abre = document.querySelector('.abre'); abre?.addEventListener('click', () => abre.setAttribute('aria-expanded', abre.getAttribute('aria-expanded') !== 'true'));
