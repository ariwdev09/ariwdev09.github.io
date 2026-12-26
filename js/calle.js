// La calle: cada página es un local encendido. El último se enciende con el nombre del visitante.
import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js';

const SEP = 10, FONDO = 0x0a1128;
const LOCALES = [
  { id: 'dorado', muro: 0x4a2a22, toldo: 0x6d1423, luz: 0xffc766, img: 'dorado', texto: 'EL DORADO', alto: 11 },
  { id: 'rooftop', muro: 0x232c52, toldo: 0x141a36, luz: 0xaebcff, img: 'rooftop', logo: 'logo-rooftop', alto: 12.4 },
  { id: 'oxone', muro: 0x12363f, toldo: 0xd4213a, luz: 0x8f8bff, img: 'oxone', logo: 'logo-oxone', alto: 6.6 },
  { id: 'sanmiguel', muro: 0x7a1f17, toldo: 0xf0a51e, luz: 0xff7a2a, img: 'sanmiguel', logo: 'logo-sanmiguel', alto: 6.6 },
  { id: 'forever', muro: 0x1b1813, toldo: 0x14110c, luz: 0xf2b83c, img: 'gym', logo: 'logo-forever', alto: 6.4 },
  { id: 'tuyo', muro: 0x2a3350, toldo: 0x1c8f7c, luz: 0x4be3c4, alto: 6.4 },
];

export function crearCalle(lienzo, alTocar) {
  const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const render = new THREE.WebGLRenderer({ canvas: lienzo, antialias: true, powerPreference: 'high-performance' });
  render.setPixelRatio(Math.min(devicePixelRatio, innerWidth < 800 ? 1.75 : 2));
  const escena = new THREE.Scene();
  escena.background = new THREE.Color(FONDO);
  escena.fog = new THREE.Fog(FONDO, 26, 78);
  const camara = new THREE.PerspectiveCamera(38, 1, .1, 140);
  escena.add(new THREE.HemisphereLight(0xa9b8f0, 0x3a2f45, 2.5));
  const luna = new THREE.DirectionalLight(0xffe6c8, 1.5); luna.position.set(-14, 18, 16); escena.add(luna);

  const cargador = new THREE.TextureLoader();
  const material = (color, extra) => new THREE.MeshLambertMaterial({ color, ...extra });
  const caja = (g, w, h, d, m, x, y, z) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m.isMaterial ? m : material(m)); o.position.set(x, y, z); g.add(o); return o; };
  const plano = (g, w, h, m, x, y, z) => { const o = new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); o.position.set(x, y, z); g.add(o); return o; };
  const lienzoTextura = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return { c, x: c.getContext('2d'), t }; };
  const halo = (() => { const { x, t } = lienzoTextura(128, 128); const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,.9)'); g.addColorStop(.35, 'rgba(255,255,255,.28)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return t; })();
  const brillo = (g, w, h, color, op, x, y, z) => { const m = new THREE.MeshBasicMaterial({ map: halo, color, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthWrite: false, fog: false }); return plano(g, w, h, m, x, y, z); };

  const calle = new THREE.Group(); escena.add(calle);
  const tocables = [], animar = [];
  let tuyo;

  LOCALES.forEach((L, i) => {
    const g = new THREE.Group(); g.position.x = i * SEP; calle.add(g);
    const muro = caja(g, 8.4, L.alto, 4, L.muro, 0, L.alto / 2, -2); muro.userData.id = L.id; tocables.push(muro);
    caja(g, 8.7, .22, 4.3, new THREE.Color(L.muro).multiplyScalar(.6).getHex(), 0, L.alto + .1, -2);
    caja(g, 8.4, .5, .12, 0x10131f, 0, .25, .05);
    // vitrina con la página real
    caja(g, 5.9, 3.8, .14, 0x0b0d16, -.95, 2.45, .05);
    const vit = plano(g, 5.6, 3.5, new THREE.MeshBasicMaterial({ color: 0xffffff, fog: false }), -.95, 2.45, .14);
    vit.userData.id = L.id; tocables.push(vit);
    if (L.img) cargador.load(`img/${L.img}.webp`, t => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; vit.material.map = t; vit.material.needsUpdate = true; });
    // puerta
    caja(g, 1.55, 3, .14, 0x0b0d16, 3.05, 2, .05);
    const puerta = plano(g, 1.25, 2.7, new THREE.MeshBasicMaterial({ color: new THREE.Color(L.luz).lerp(new THREE.Color(0xffe2b0), .5).multiplyScalar(.62) }), 3.05, 1.97, .14);
    caja(g, .06, .7, .08, 0xe8e2d4, 2.62, 1.9, .2);
    // toldo
    const n = 14; for (let k = 0; k < n; k++) { const t = caja(g, 8.3 / n, .09, 1.35, k % 2 ? L.toldo : 0xf1ece2, -4.15 + (k + .5) * 8.3 / n, 4.55, .62); t.rotation.x = .42; }
    // letrero
    const tablero = caja(g, 5.4, 1.5, .2, 0x0d0f1a, 0, 5.72, .25);
    const letra = plano(g, 1, 1, new THREE.MeshBasicMaterial({ transparent: true, fog: false }), 0, 5.72, .4);
    const h1 = brillo(g, 13, 6.5, L.luz, .85, 0, 5.7, .22);
    const h2 = brillo(g, 10, 7, L.luz, .34, -.9, 2.4, .5);
    const suelo = brillo(g, 13, 8, L.luz, .95, -.5, .03, 2.6); suelo.rotation.x = -Math.PI / 2;
    const ajustar = (t, w, h, mw = 4.7, mh = 1.28) => { const e = Math.min(mw / w, mh / h); letra.scale.set(w * e, h * e, 1); letra.material.map = t; letra.material.needsUpdate = true; };
    if (L.logo) cargador.load(`img/${L.logo}.webp`, t => { t.colorSpace = THREE.SRGBColorSpace; ajustar(t, t.image.width, t.image.height); });
    if (L.texto) { const s = lienzoTextura(1024, 256); s.x.font = '700 150px Georgia,serif'; s.x.textAlign = 'center'; s.x.textBaseline = 'middle'; const d = s.x.createLinearGradient(0, 50, 0, 200); d.addColorStop(0, '#ffe9ad'); d.addColorStop(.5, '#d99a2b'); d.addColorStop(1, '#ffd77a'); s.x.fillStyle = d; s.x.fillText(L.texto, 512, 132, 980); ajustar(s.t, 1024, 256, 5.1); }

    const ventana = (x, y, on) => { caja(g, 1.35, 1.5, .1, 0x141726, x, y, .03); plano(g, 1.1, 1.25, new THREE.MeshBasicMaterial({ color: on ? 0xf4c67a : 0x1c2440 }), x, y, .1); };
    if (L.id === 'dorado') [7.9, 9.9].forEach((y, f) => [-3, -1, 1, 3].forEach((x, k) => ventana(x, y, (k + f) % 3 !== 1)));
    if (L.id === 'rooftop') {
      [7.9, 9.9].forEach((y, f) => [-3, -1, 1, 3].forEach((x, k) => ventana(x, y, (k * f) % 2 === 1)));
      for (let k = 0; k <= 12; k++) { const x = -4 + k * 8 / 12; caja(g, .05, .9, .05, 0x9aa6d8, x, 12.95, -.1); const b = brillo(g, .9, .9, 0xffd58a, .9, x, 14.3 - Math.sin(k / 12 * Math.PI) * .6, -.4); if (!quieto) animar.push(s => { b.material.opacity = .7 + Math.sin(s * 2 + k) * .2; }); }
      caja(g, 8.3, .07, .07, 0x9aa6d8, 0, 13.4, -.1);
      const lu = new THREE.Mesh(new THREE.SphereGeometry(1.5, 32, 24), new THREE.MeshBasicMaterial({ color: 0xf2efe2, fog: false })); lu.position.set(2.2, 16.6, -6); g.add(lu); brillo(g, 9, 9, 0xc9d4ff, .5, 2.2, 16.6, -6.2);
    }
    if (L.id === 'oxone') for (let k = 0; k < 5; k++) { const hx = new THREE.Mesh(new THREE.TorusGeometry(.62, .045, 6, 6), new THREE.MeshBasicMaterial({ color: 0xb9b5ff, fog: false })); hx.position.set(-2.3 + k * 1.15, 7.35 + (k % 2) * .62, .1); g.add(hx); if (!quieto) animar.push(s => { hx.material.color.setHSL(.68, 1, .72 + .14 * Math.sin(s * 1.6 - k * .8)); }); }
    if (L.id === 'forever') { const barra = new THREE.Group(); barra.position.set(0, 7.35, 0); g.add(barra); const oro = material(0xe0a63a, { emissive: 0x5a3a08 }); const tubo = (r, l, x) => { const o = new THREE.Mesh(new THREE.CylinderGeometry(r, r, l, 24), oro); o.rotation.z = Math.PI / 2; o.position.x = x; barra.add(o); }; tubo(.07, 5, 0); [-1, 1].forEach(s => { tubo(.62, .22, s * 1.75); tubo(.48, .2, s * 2.02); }); }
    if (L.id === 'sanmiguel') { caja(g, .9, 1.8, .9, 0x4e1610, 2.6, 7.5, -1.2); for (let k = 0; k < 6; k++) { const hu = brillo(g, 1.6, 1.6, 0xb8a9a6, 0, 2.6, 8.6, -1.1); animar.push(s => { const p = ((quieto ? 2 : s) * .16 + k / 6) % 1; hu.position.y = 8.5 + p * 4; hu.position.x = 2.6 + p * p * 1.4; hu.scale.setScalar(.6 + p * 1.6); hu.material.opacity = .3 * Math.sin(p * Math.PI); }); } }

    if (L.id === 'tuyo') {
      const pag = lienzoTextura(1120, 700), rot = lienzoTextura(1024, 300);
      vit.material.map = pag.t; ajustar(rot.t, 1024, 300, 5, 1.4);
      const cort = lienzoTextura(64, 256); for (let y = 0; y < 256; y += 16) { const d = cort.x.createLinearGradient(0, y, 0, y + 16); d.addColorStop(0, '#8792ad'); d.addColorStop(.6, '#5b6684'); d.addColorStop(1, '#2d3550'); cort.x.fillStyle = d; cort.x.fillRect(0, y, 64, 16); } cort.t.wrapT = THREE.RepeatWrapping;
      const cortina = plano(g, 5.6, 3.5, new THREE.MeshLambertMaterial({ map: cort.t }), -.95, 2.45, .17);
      tuyo = { luces: [[h1, .85], [h2, .34], [suelo, .95]], puerta: puerta.material, colPuerta: puerta.material.color.clone(), letra: letra.material, cortina, abierto: 0, meta: 0,
        pintar(nombre) {
          const n = (nombre || 'Tu negocio').trim() || 'Tu negocio', r = rot.x; r.clearRect(0, 0, 1024, 300); r.textAlign = 'center'; r.textBaseline = 'middle';
          let px = 170; do { r.font = `800 ${px}px "Bricolage Grotesque",sans-serif`; px -= 6; } while (r.measureText(n).width > 960 && px > 40);
          r.shadowColor = '#4be3c4'; r.shadowBlur = 38; r.fillStyle = '#e9fffa'; r.fillText(n, 512, 155); r.shadowBlur = 0; rot.t.needsUpdate = true;
          const p = pag.x; p.fillStyle = '#0d5c50'; p.fillRect(0, 0, 1120, 700); const d = p.createRadialGradient(860, 220, 40, 860, 260, 620); d.addColorStop(0, '#39c9ae'); d.addColorStop(1, 'rgba(13,92,80,0)'); p.fillStyle = d; p.fillRect(0, 0, 1120, 700);
          p.textAlign = 'left'; p.textBaseline = 'alphabetic'; p.fillStyle = '#d9fff6'; p.font = '600 28px "Bricolage Grotesque",sans-serif'; p.fillText(n, 64, 78, 460); ['Carta', 'Reservas', 'Cómo llegar'].forEach((t, k) => p.fillText(t, 600 + k * 160, 78));
          px = 128; do { p.font = `800 ${px}px "Bricolage Grotesque",sans-serif`; px -= 4; } while (p.measureText(n).width > 980 && px > 40);
          p.fillStyle = '#fff'; p.fillText(n, 60, 360); p.font = '500 38px "Bricolage Grotesque",sans-serif'; p.fillStyle = '#c4f5ea'; p.fillText('Abierto en internet, a toda hora.', 64, 430);
          p.fillStyle = '#ffd34d'; p.beginPath(); p.roundRect(64, 500, 330, 84, 14); p.fill(); p.fillStyle = '#17312c'; p.font = '700 32px "Bricolage Grotesque",sans-serif'; p.fillText('Reservar ahora', 108, 553); pag.t.needsUpdate = true;
        } };
      tuyo.pintar('');
    }
  });

  // postes, cables y cerros
  const metal = material(0x222a44);
  for (let i = -1; i <= LOCALES.length; i++) {
    const x = i * SEP + 5; caja(calle, .16, 7.6, .16, metal, x, 3.8, 2.3); caja(calle, .1, .1, 1.3, metal, x, 7.5, 2.9); caja(calle, .34, .12, .6, 0xffe2a8, x, 7.42, 3.4); brillo(calle, 3.4, 3.4, 0xffc67a, .65, x, 7.3, 3.45);
    if (i < LOCALES.length) for (let c = 0; c < 3; c++) { const pts = []; for (let k = 0; k <= 16; k++) pts.push(new THREE.Vector3(x + k / 16 * SEP, 7.35 - c * .28 - Math.sin(k / 16 * Math.PI) * (.55 + c * .14), 2.25)); calle.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: 0x05070f }))); }
  }
  let azar = 7; const rnd = () => (azar = (azar * 16807) % 2147483647) / 2147483647;
  [[-34, 0x18244c, 15], [-26, 0x111a3a, 10]].forEach(([z, color, alto]) => { const f = new THREE.Shape(); f.moveTo(-70, 0); for (let x = -70; x <= 130; x += 7) f.lineTo(x, alto * (.55 + rnd() * .6)); f.lineTo(130, 0); const m = new THREE.Mesh(new THREE.ShapeGeometry(f), new THREE.MeshBasicMaterial({ color, fog: false })); m.position.z = z; escena.add(m); });
  const est = new Float32Array(900); for (let i = 0; i < 900; i += 3) { est[i] = -80 + rnd() * 220; est[i + 1] = 12 + rnd() * 44; est[i + 2] = -50; }
  const cielo = new THREE.BufferGeometry(); cielo.setAttribute('position', new THREE.BufferAttribute(est, 3)); escena.add(new THREE.Points(cielo, new THREE.PointsMaterial({ color: 0xdfe7ff, size: .2, fog: false })));

  // reflejo en la pista mojada: la misma calle, de cabeza
  const espejo = calle.clone(); espejo.scale.y = -1; escena.add(espejo);
  const pista = plano(escena, 260, 46, new THREE.MeshBasicMaterial({ color: 0x0b1024, transparent: true, opacity: .8 }), 25, 0, 14); pista.rotation.x = -Math.PI / 2;
  const vereda = plano(escena, 260, 2.7, new THREE.MeshLambertMaterial({ color: 0x39425f, transparent: true, opacity: .55 }), 25, .012, 1.35); vereda.rotation.x = -Math.PI / 2;
  for (let x = -40; x < 100; x += 4) { const r = plano(escena, 1.9, .14, new THREE.MeshBasicMaterial({ color: 0xd9b65a, transparent: true, opacity: .5 }), x, .015, 6.4); r.rotation.x = -Math.PI / 2; }

  // el perro de la cuadra
  const perro = new THREE.Group(), pelo = material(0xd08a45), claro = material(0xf3dcb8), negro = material(0x17120f); escena.add(perro);
  caja(perro, 1.05, .46, .44, pelo, 0, .72, 0); caja(perro, .34, .3, .46, claro, .38, .62, 0);
  const cabeza = new THREE.Group(); cabeza.position.set(.68, 1.08, 0); perro.add(cabeza);
  caja(cabeza, .46, .42, .42, pelo, 0, 0, 0); caja(cabeza, .26, .2, .26, claro, .32, -.08, 0); caja(cabeza, .08, .08, .1, negro, .46, -.02, 0);
  [-1, 1].forEach(s => { const o = caja(cabeza, .16, .26, .08, 0x8a5426, -.1, .26, s * .16); o.rotation.x = s * .25; caja(cabeza, .05, .08, .06, negro, .2, .06, s * .16); });
  const cola = new THREE.Group(); cola.position.set(-.5, .88, 0); perro.add(cola); const pc = caja(cola, .12, .5, .12, pelo, -.1, .2, 0); pc.rotation.z = .5;
  const patas = [[.38, .15], [.38, -.15], [-.38, .15], [-.38, -.15]].map(([x, z]) => { const p = new THREE.Group(); p.position.set(x, .52, z); perro.add(p); caja(p, .14, .52, .14, pelo, 0, -.26, 0); return p; });
  perro.position.set(-5, 0, 2.1); perro.scale.setScalar(1.15);

  let paso = 0, activa = true, ancho = 0, alto = 0;
  const pos = new THREE.Vector3(), mira = new THREE.Vector3(), actual = new THREE.Vector3(6, 6, 34), actualMira = new THREE.Vector3(6, 4, 0), raton = { x: 0, y: 0 }, corr = { x: 0, y: 0 };
  let ox = 0, oy = 0;
  function destino() {
    const vertical = ancho / alto < .95, tan = Math.tan(camara.fov * Math.PI / 360), asp = ancho / alto;
    if (paso === 0 && vertical) { pos.set(.9, 3.4, Math.max(16, 11.5 / 2 / (tan * asp))); mira.set(.5, 4.9, 0); return { x: 0, y: .2 }; }
    if (paso === 0) { pos.set(-3, 3.6, 28); mira.set(5.2, 7.3, 0); return { x: -.2, y: .03 }; }
    const i = paso - 1, x = i * SEP, d = vertical ? Math.max(12, 9.2 / 2 / (tan * asp)) : Math.max(12.5, 9.6 / 2 / (tan * asp * .56));
    pos.set(x + (vertical ? 0 : -1.6), 3.1, d); mira.set(x, 3.45, 0);
    return vertical ? { x: 0, y: .19 } : { x: -.21, y: .01 };
  }
  function medir() { ancho = lienzo.clientWidth; alto = lienzo.clientHeight; if (!ancho || !alto) return; render.setSize(ancho, alto, false); camara.aspect = ancho / alto; }
  addEventListener('resize', medir); medir();
  addEventListener('pointermove', e => { if (e.pointerType === 'mouse') { raton.x = e.clientX / innerWidth - .5; raton.y = e.clientY / innerHeight - .5; } });
  const rayo = new THREE.Raycaster();
  const apuntar = e => { rayo.setFromCamera(new THREE.Vector2(e.clientX / ancho * 2 - 1, 1 - e.clientY / alto * 2), camara); return rayo.intersectObjects(tocables)[0]?.object.userData.id; };
  lienzo.addEventListener('click', e => { const id = apuntar(e); if (id) alTocar(id); });
  lienzo.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') lienzo.style.cursor = apuntar(e) ? 'pointer' : ''; });

  let antes = performance.now(), primero = true;
  function cuadro(t) {
    requestAnimationFrame(cuadro);
    if (!activa || document.hidden || !ancho) { antes = t; return; }
    const dt = Math.min(.05, (t - antes) / 1000), s = t / 1000; antes = t;
    const m = destino(), k = quieto || primero ? 1 : 1 - Math.exp(-dt * 3.4);
    if (primero && !quieto) { actual.copy(pos).add(new THREE.Vector3(-4, 1.5, 7)); actualMira.copy(mira); ox = m.x; oy = m.y; } else { actual.lerp(pos, k); actualMira.lerp(mira, k); ox += (m.x - ox) * k; oy += (m.y - oy) * k; }
    primero = false; corr.x += (raton.x - corr.x) * .06; corr.y += (raton.y - corr.y) * .06;
    camara.position.set(actual.x + (quieto ? 0 : corr.x * 1.5), actual.y - (quieto ? 0 : corr.y * .7), actual.z); camara.lookAt(actualMira);
    camara.setViewOffset(ancho, alto, ox * ancho, oy * alto, ancho, alto);
    animar.forEach(f => f(s));
    tuyo.meta = paso === LOCALES.length ? 1 : 0; tuyo.abierto += (tuyo.meta - tuyo.abierto) * (quieto ? 1 : 1 - Math.exp(-dt * 2.6));
    const a = tuyo.abierto, parpadeo = !quieto && a > .15 && a < .8 && Math.sin(s * 47) > .4 ? .35 : 1;
    tuyo.luces.forEach(([o, v]) => { o.material.opacity = v * a * parpadeo; }); tuyo.letra.color.setScalar(.16 + .84 * a * parpadeo); tuyo.puerta.color.copy(tuyo.colPuerta).multiplyScalar(.15 + .85 * a);
    const alt = Math.max(.02, 1 - a); tuyo.cortina.scale.y = alt; tuyo.cortina.position.y = 2.45 + 1.75 * (1 - alt); tuyo.cortina.material.map.repeat.y = alt;
    const meta = paso === 0 ? 5 : (paso - 1) * SEP + 1.9, dx = meta - perro.position.x, anda = Math.abs(dx) > .08;
    if (anda) { perro.position.x += Math.sign(dx) * Math.min(Math.abs(dx), dt * Math.min(11, 2.5 + Math.abs(dx) * 1.6)); perro.rotation.y = dx > 0 ? 0 : Math.PI; } else perro.rotation.y += (-.9 - perro.rotation.y) * .08;
    if (quieto) { perro.position.x = meta; }
    patas.forEach((p, i) => { p.rotation.z = anda && !quieto ? Math.sin(s * 15 + (i % 3 ? Math.PI : 0)) * .65 : 0; }); cola.rotation.x = quieto ? 0 : Math.sin(s * 11) * .5; cabeza.rotation.y = anda ? 0 : -.35;
    render.render(escena, camara);
  }
  requestAnimationFrame(cuadro);
  return { ir(n) { paso = n; }, nombre(t) { tuyo.pintar(t); }, activa(v) { activa = v; if (v) medir(); } };
}
