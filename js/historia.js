// "Quién soy", primera parte: un enjambre de luces dibuja cada capítulo.
const $ = s => document.querySelector(s), CAP = [
  { n: 'La Oroya', f: '🏔️', t: 'Crecí en una ciudad de altura, a 3.700 metros. Aquí la luz se ve desde lejos.' },
  { n: 'Matemática', f: '2.º', x: 1, t: 'Segundo puesto nacional en la ONEM. Aprendí a no soltar un problema.' },
  { n: 'ParaBot', f: '🤖', t: 'Un robot que guía a corredores que no ven la pista. Finalista de Solve for Tomorrow.' },
  { n: 'Nadir', f: '🎧', t: 'Mi asistente de voz. Lo programé porque quería uno que me conociera.' },
  { n: 'Ninakuru', f: 'ninakuru', x: 1, t: 'Mi taller de páginas web. Es luciérnaga, en quechua: chica, pero con luz propia.' },
  { n: 'Lo que sigue', f: '💡', t: 'Tu negocio. Me cuentas qué te preguntan siempre y lo convierto en una página.' }];
const lista = $('#capitulos'), caja = $('#historia'), QUIETO = matchMedia('(prefers-reduced-motion: reduce)').matches; let E = null, k = 0, toque = false, ve = false, listo = false;
lista.innerHTML = CAP.map((c, i) => `<button type="button" data-i="${i}">${c.n}</button>`).join('');
function pon(i) { k = i; const c = CAP[i]; $('#capitulo').textContent = c.t; caja.dataset.f = c.f; lista.querySelectorAll('button').forEach((b, j) => b.setAttribute('aria-pressed', j === i)); if (listo) E.forma(c.f, !!c.x); }
lista.addEventListener('click', e => { if (e.target.dataset.i) { toque = true; pon(+e.target.dataset.i); } }); pon(0);
if (!QUIETO) new IntersectionObserver(async l => { ve = l.at(-1).isIntersecting; if (ve && !E) { E = {}; try { const { enjambre } = await import('./enjambre.js'); E = enjambre($('#luces')); listo = true; caja.classList.add('viva'); pon(k); setInterval(() => { if (ve && !toque && !document.hidden) pon((k + 1) % CAP.length); }, 4600); } catch (e) { console.warn('Sin enjambre:', e.message); } } if (listo) E.activa(ve); }, { threshold: .15 }).observe(caja);
