"""Arma las páginas del portafolio. Edita los textos aquí y corre: python construir.py"""
import json, pathlib
RAIZ = pathlib.Path(__file__).parent
URL = 'https://ariwdev09.github.io/'
NOMBRE = 'Ariel Miguel Aldo Baldeón Macassi'
LINKEDIN = 'https://www.linkedin.com/in/ariel-baldeon-macassi/'
GITHUB = 'https://github.com/ariwdev09'
NINAKURU = 'https://ninakuru.github.io/'
MINEDU = 'https://www.minedu.gob.pe/onem/pdf/2023/resultados-actual-onem-2023.pdf'
SAMSUNG = 'https://news.samsung.com/pe/solve-for-tomorrow-2026-conoce-a-los-cinco-equipos-finalistas-que-convierten-desafios-de-sus-comunidades-en-soluciones-con-proposito'
ANDINA = 'https://andina.pe/agencia/noticia-conoce-a-los-cinco-equipos-escolares-finalistas-concurso-innovacion-tecnologica-1097643.aspx'
DREJ = 'https://www.gob.pe/institucion/regionjunin-dre/noticias/870378-15-estudiantes-de-junin-clasifican-a-la-xix-olimpiada-nacional-escolar-de-matematica-onem-2023'
UNI = 'https://uniolimpiadas.uni.edu.pe/resultados-fase'
CONEMATE = 'https://grupo-mate.com/i-conemate-2-junin-2s/'
FOTO = URL + 'img/ariel-miguel-aldo-baldeon-macassi.webp'
MENU = [('proyectos', 'Proyectos'), ('logros', 'Logros'), ('estudios', 'Estudios'), ('pasatiempos', 'Pasatiempos'), ('ideas', 'Ideas'), ('contacto', 'Contacto')]
INDICE = [('/proyectos/', 'Proyectos', 'Robots, inteligencia artificial y páginas web.'), ('/logros/', 'Logros', 'Olimpiadas y concursos, con sus fuentes.'), ('/estudios/', 'Estudios', 'De La Oroya al COAR Lima.'),
 ('/trabajos/', 'Trabajos', 'Mis investigaciones completas, en PDF.'), ('/pasatiempos/', 'Pasatiempos', 'Lo que hago cuando cierro la laptop.'), ('/ideas/', 'Ideas', 'Lo que pienso sobre la IA y aprender.')]

MANO = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 11V4.5a1.5 1.5 0 0 1 3 0V10l5.6 1.2a2 2 0 0 1 1.5 2.4l-1 4.6A3.5 3.5 0 0 1 14.700 21H12a4 4 0 0 1-3.200-1.600L5 14.300a1.500 1.500 0 0 1 2.300-1.900L9 14z"/></svg>'
def prueba(texto): return f'<p class="prueba">{MANO}{texto}</p>'
def puedes(filas): return '<nav class="puedes" aria-label="Lo que puedes tocar en esta página"><b>' + MANO + 'Aquí puedes</b>' + ''.join(f'<a href="{u}">{t}</a>' for u, t in filas) + '</nav>'
def a(url, texto): return f'<a href="{url}">{texto}</a>'
def hechos(filas): return '<ul class="hechos">' + ''.join(f'<li><b>{b}</b><div>{t}</div></li>' for b, t in filas) + '</ul>'
def cabeza(t, p, fig, antes=''): return f'<section class="cabeza"><canvas data-fig="{fig}" aria-hidden="true"></canvas><div>{antes}<h1>{t}</h1><p>{p}</p></div></section>'
def img(n, alt, w, h, extra=''): return f'<img src="/img/proyectos/{n}.webp?v=12" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"{extra}>'
def logo(n, alt, w, h, clase=''): return f'<span class="logo {clase}"><img src="/img/logos/{n}" width="{w}" height="{h}" alt="{alt}" loading="lazy"></span>'
ONEM = logo('onem.svg', 'Logo de la ONEM', 160, 160); SAMS = logo('samsung.webp', 'Logo de Samsung', 700, 107); MATE = logo('grupomate.webp', 'Logo de Grupo Mate', 170, 162); COAR = logo('coar.webp', 'Escudo de la red COAR', 360, 360, 'redondo')
def fichas(filas, clase=''): return f'<ul class="fichas {clase}">' + ''.join(f'<li>{l}<div><h3>{t}</h3>{x}</div></li>' for l, t, x in filas) + '</ul>'
def toca(n, alt, w, h, guia, pts):
    """Foto con puntos: al tocar uno, la foto se acerca a esa parte y la explica."""
    b = ''.join(f'<button type="button" style="left:{x}%;top:{y}%" data-t="{t}" data-d="{d}" aria-label="{t}"></button>' for x, y, t, d in pts)
    return f'<figure class="toca"><div class="marco"><div class="lente">{img(n, alt, w, h)}{b}</div></div><figcaption aria-live="polite"><b>{guia}</b><span></span></figcaption></figure>'
ROBOT = toca('parabot', 'ParaBot en el taller: estructura azul de metal con ruedas, motores amarillos y cables', 1280, 960, 'Toca un punto para ver cada parte del robot.', [
 (25, 72, 'Recogedor', 'Un cepillo de cintillos que gira y mete la pelota.'), (49, 57, 'Elevación', 'Cuatro ruedas con motores amarillos suben la pelota.'), (34.5, 25, 'Lanzador', 'Dos motores rápidos la disparan, y otro regula la inclinación.'),
 (70, 32, 'Asta', 'Sube por estas varillas para que el corredor ciego se sujete.'), (65, 62, 'Cerebro', 'Un Arduino Mega recibe las órdenes por Bluetooth y se detiene si pierde la señal.'), (76, 79, 'Ruedas', 'Cuatro ruedas con rodillos mueven la base.')])
BANCO = toca('experimento', 'Mesa con laptop, multímetro, osciloscopio, fuente, motor y circuito con Arduino', 1400, 788, 'Toca un punto para recorrer mi experimento.', [
 (60, 53, 'Motor', 'El motor de corriente continua que freno para recuperar su energía.'), (37, 65, 'Arduino', 'Genera la señal PWM y cambia cuánto dura cada pulso.'), (44, 75, 'Capacitor', 'Guarda la energía que se recupera al frenar.'), (54, 34, 'Osciloscopio', 'Muestra cómo sube y cae el voltaje en cada frenado.'), (7, 52, 'Multímetro', 'Mide el voltaje con el que calculo la energía.')])
SITIOS = [('ninakuru', 'Ninakuru', 'Mi taller', NINAKURU), ('forever', 'Forever Gym', 'Gimnasio en La Oroya, en línea', 'https://forevergymoroya.com'), ('rooftop', 'Rooftop 164', 'Propuesta para un restaurante', 'https://ariwdev09.github.io/rooftop-164-demo/'),
 ('hotel', 'Modelo de hotel', 'Muestra con marca inventada', 'https://ariwdev09.github.io/modelo-hotel-demo/'), ('sanmiguel', 'Pollería San Miguel', 'Propuesta con carta y pedidos', 'https://ariwdev09.github.io/polleria-san-miguel-demo/'), ('oxone', 'Oxone', 'Propuesta para una barbería', 'https://ariwdev09.github.io/barberia-oxone-demo/')]
EDIFICIO = '<ul class="fachada">' + ''.join(f'<li><a href="{u}"><span class="ventana">{img(n, "Portada de la página de " + t, 1100, 688)}</span><b>{t}</b><small>{d}</small></a></li>' for n, t, d, u in SITIOS) + '</ul>'
ESCRITOS = [('monografia-fisica-frenado-regenerativo', 'fisica', 'Energía recuperada al frenar un motor', 'Construí el circuito, medí treinta frenados y busqué la ecuación que los describe.', 'Monografía de Física', 44),
 ('matematica-circuito-rlc-laplace', 'matematica', 'La corriente en un circuito RLC', 'La resolví a mano con la transformada de Laplace y separé lo que se apaga de lo que permanece.', 'Matemática', 18),
 ('sociedad-digital-agentes-de-codigo', 'digital', 'Los agentes de código en Amazon', '¿Cuánto ha cambiado la inteligencia artificial el trabajo de quien programa?', 'Sociedad Digital', 26),
 ('teoria-del-conocimiento-fracaso', 'tdc', '¿Hace falta fracasar para conocer?', 'Un ensayo que va de Popper y la física a Picasso y los huacos retrato moche.', 'Teoría del Conocimiento', 9),
 ('historia-stalingrado', 'historia', 'El cerco de Stalingrado', '¿Fueron las operaciones soviéticas lo que decidió la suerte del Sexto Ejército alemán?', 'Historia', 10)]
def pieza(clase, n, w, h, alt, t, x, u, toque=''): e, f = (f'a href="{u}"', 'a') if u else ('div', 'div'); return f'<li class="{clase}"><{e}><span class="foto-p">{img(n, alt, w, h)}{f'<span class="prueba">{MANO}{toque}</span>' if toque else ""}</span><b>{t}</b><span>{x}</span></{f}></li>'

LUCES = [('baila', 'Bailar', 'También me gusta organizar: juntar a la gente, repartir las tareas y que la cosa salga.'), ('pesa', 'Entrenar', f'Voy al gimnasio. A uno de La Oroya, {a("https://forevergymoroya.com", "Forever Gym")}, le hice su página.'),
 ('nota', 'Escuchar', 'Milo J, casi siempre. Me gusta cuando una letra se sostiene sola, como un poema.'), ('charla', 'Discutir', f'Con alguien que no piense como yo. Si me das un buen argumento, cambio de idea. Puedes empezar por {a("/ideas/", "mis ideas")}.')]
ESTANTE = [('Vallejo', '#a8431a', 'Hay golpes en la vida, tan fuertes... ¡Yo no sé!', 'El primer verso de Los heraldos negros.'), ('Benedetti', '#1d5c54', 'Escribe del amor y de la oficina con palabras de todos los días.', 'Poesía'), ('J. G. Rose', '#6b4a7a', 'Poeta peruano. Se deja leer en voz alta.', 'Poesía'), ('Platón', '#8a6a2f', 'Sus libros son conversaciones: alguien pregunta hasta que la respuesta fácil se cae.', 'Filosofía'), ('Séneca', '#34566e', 'Dice que el tiempo no es poco, sino que perdemos mucho.', 'Filosofía'), ('M. Aurelio', '#7a2f3a', 'Un emperador que se escribía a sí mismo para portarse mejor.', 'Filosofía')]

GUSTA = [('correr', 'Correr', prueba('Toca para saltar') + '<h2>Correr</h2><p>Salta las piedras y mira cuántos metros aguantas.</p><canvas id="carrera" aria-hidden="true"></canvas><button type="button" class="accion" id="salta">Saltar</button>'),
 ('ajedrez', 'Ajedrez', prueba('Toca una pieza blanca y luego su casilla') + '<div class="juega"><div><h2>Ajedrez</h2><p id="dice" aria-live="polite">Tú llevas las blancas. Da mate en una jugada.</p><button type="button" class="accion" id="sigue" hidden>Siguiente problema</button><img src="/img/ajedrez.webp" width="1200" height="760" loading="lazy" alt="Un caballo blanco de pie entre piezas caídas"><small class="credito">Foto de Unsplash</small></div><div id="tablero" role="group" aria-label="Tablero de ajedrez"></div></div>'),
 ('programar', 'Programar', prueba('Desliza los números') + '<div class="juega"><div><h2>Programar</h2><p>Tres líneas bastan para dibujar esto. Cambia un número y mira qué pasa.</p><pre><code>for i in range(<b id="c-pasos">120</b>):\n    avanza(i * 2)\n    gira(<b id="c-giro">91</b>)</code></pre><label>Repeticiones<input type="range" id="pasos" min="10" max="240" value="120"></label><label>Giro, en grados<input type="range" id="giro" min="20" max="179" value="91"></label></div><canvas id="tortuga" role="img" aria-label="Dibujo que resulta del programa"></canvas></div>'),
 ('resolver', 'Resolver', prueba('Toca una ventana') + '<div class="juega"><div><h2>Resolver problemas</h2><p>Cada ventana que tocas cambia también a sus vecinas de arriba, abajo y los costados. Enciende las nueve.</p><p>Lo que me gusta de la matemática es eso: saber que la salida existe antes de encontrarla.</p></div><div id="edificio"><div id="ventanas" role="group" aria-label="Juego de las nueve ventanas"></div><p id="marcador" aria-live="polite"></p><button type="button" id="otra">Otro problema</button></div></div>'),
 ('leer', 'Leer', prueba('Saca un libro del estante') + '<div class="juega"><div><h2>Leer</h2><div class="fichero"><div class="estante" role="group" aria-label="Autores de mi estante">' + ''.join(f'<button type="button" data-panel="l-{i}" style="--c:{c};--h:{h}px">{n}</button>' for i, ((n, c, *_), h) in enumerate(zip(ESTANTE, (232, 206, 220, 238, 200, 226)))) + '</div>' + ''.join(f'<blockquote id="l-{i}"><p>{x}</p><small>{y}</small></blockquote>' for i, (_, _, x, y) in enumerate(ESTANTE)) + '</div></div><div><img src="/img/libros.webp" width="900" height="850" loading="lazy" alt="Una pila de libros antiguos frente a un estante"><small class="credito">Foto de Unsplash</small></div></div>')]
FUERA = '<section class="noche gustos"><div class="titulo"><h1>Pasatiempos</h1><p class="guia">Elige uno y pruébalo.</p></div><div class="elige" role="group" aria-label="Pasatiempos">' + ''.join(f'<button type="button" data-panel="p-{k}">{t}</button>' for k, t, _ in GUSTA) + ''.join(f'<button type="button" data-panel="p-{f}" data-fig="{f}">{t}</button>' for f, t, _ in LUCES) + '</div><div class="escenario">' + ''.join(f'<article id="p-{k}">{x}</article>' for k, _, x in GUSTA) + '<canvas id="figura" aria-hidden="true"></canvas>' + ''.join(f'<article class="junto" id="p-{f}"><h2>{t}</h2><p>{x}</p></article>' for f, t, x in LUCES) + '</div></section>'

def volver(ruta, texto): return f'<p class="volver"><a href="{ruta}">{texto}</a></p>'
def sigue(ruta, texto): return f'<section class="sigue"><a class="boton" href="{ruta}">{texto}</a></section>'
INICIO = f'''<section class="viaje"><div class="tarima"><canvas id="cerros" aria-hidden="true"></canvas><canvas id="luces" aria-hidden="true"></canvas>
<div class="paso ve"><h1><span>Ariel Miguel Aldo </span><span>Baldeón Macassi</span></h1><p>Nací en La Oroya, a 3.700 metros. Hago robots, resuelvo problemas de matemática y construyo con inteligencia artificial.</p><p class="baja">Baja y mira lo que hacen estas luces</p></div>
<div class="paso" data-fig="robot"><h2>Hago robots</h2><p>ParaBot ayuda a deportistas con discapacidad a entrenar. Con mi equipo llegué a la final nacional de Samsung Solve for Tomorrow 2026.</p><a class="boton" href="/proyectos/parabot/">Ver ParaBot</a></div>
<div class="paso" data-fig="medalla"><h2>Resuelvo problemas</h2><p>Medalla de plata nacional en la ONEM 2023, la olimpiada escolar de matemática del Perú.</p><a class="boton" href="/logros/">Ver mis logros</a></div>
<div class="paso" data-fig="nadir"><h2>Construyo con IA</h2><p>Nadir es mi asistente de voz. Lee mi agenda, planifica mi día y me hace repasar lo que estudio.</p><a class="boton" href="/proyectos/nadir/">Hablar con Nadir</a></div></section>
<section class="dos blanco"><div class="marco-foto"><img class="foto" src="/img/ariel-miguel-aldo-baldeon-macassi.webp" width="800" height="999" alt="{NOMBRE}"></div>
<div><h2>Quién soy</h2>
<p>Soy {NOMBRE}, estudiante peruano nacido en La Oroya, Junín. Casi todos me dicen Ariel Baldeón.</p>
<p>Empecé por la matemática y en el COAR Lima llegué a la robótica. Ahí cursé el Programa del Diploma del Bachillerato Internacional.</p>
<p>Ahora programo en Python, C++ y JavaScript, y quiero especializarme en inteligencia artificial. Me interesa la que ayuda a una persona a pensar mejor en lugar de pensar por ella.</p>
<p class="enlaces">{a('/sobre-mi/', 'Conóceme mejor')}{a(LINKEDIN, 'LinkedIn')}{a(GITHUB, 'GitHub')}</p></div></section>
<section><h2>¿Qué quieres ver?</h2><ul class="indice">{''.join(f'<li><a href="{u}"><b>{t}</b><span>{x}</span></a></li>' for u, t, x in INDICE)}</ul></section>'''

LOGROS = cabeza('Logros', 'Cada resultado con su fuente.', 'medalla') + f'''
<section class="blanco">{fichas([
(ONEM, 'Medalla de plata nacional en la ONEM 2023', f'<p>Segundo orden de mérito en la etapa nacional de la Olimpiada Nacional Escolar de Matemática, nivel 1, categoría Alfa. Representé a Junín con el colegio José Gálvez Barrenechea.</p><p>{a(MINEDU, "Resultados oficiales del Ministerio de Educación (PDF)")}<br>{a(DREJ, "Clasificados de Junín, nota de la Dirección Regional de Educación")}</p>'),
(SAMS, 'Finalista de Solve for Tomorrow 2026', f'<p>ParaBot fue uno de los cinco proyectos finalistas del Perú, entre 2.186 que se presentaron. Lo hicimos en equipo, en el COAR Lima.</p><p>{a("/proyectos/parabot/", "Ver ParaBot")}<br>{a(SAMSUNG, "Anuncio de Samsung Perú")}<br>{a(ANDINA, "Nota de la agencia Andina")}<br>{a("https://www.solvefortomorrowperu.com/", "Proyectos finalistas en la web del concurso")}</p>'),
('<span class="logo siglas">UNI</span>', 'Finalista de la Olimpiada de Matemática de la UNI 2026', f'<p>Mérito 2 de la sede Lima en la segunda fase, entre estudiantes de quinto de colegios públicos. Con eso clasifiqué a la gran final nacional.</p><p>{a("/logros/olimpiada-uni-2026/", "Ver cómo fue")}<br>{a(UNI, "Consulta oficial de resultados de la UNI")}</p>'),
(MATE, 'Medalla de plata regional en el CONEMATE 2023', f'<p>Segundo puesto de la sede Junín en segundo de secundaria, y clasificado a la etapa nacional.</p><p>{a(CONEMATE, "Resultados de la sede Junín")}</p>'),
(MATE, 'Semifinales del Campeonato de Juegos Matemáticos y Lógicos, 2024 y 2025', '<p>Participé en la edición 38 por Junín y en la 39 por Lima Metropolitana.</p><p>' + a('https://grupo-mate.com/38-campeonato-2-sede5-c2/', 'Lista de la edición 38') + '<br>' + a('https://grupo-mate.com/39-campeonato-2-sede8-c2/', 'Lista de la edición 39') + '</p>')])}</section>
<section><div class="intro"><h2>Aún sin enlace público</h2></div>{hechos([
('Presentación ante la presidenta<br>2026', '<p>Mostramos nuestro trabajo de robótica junto al ministro de Educación y la viceministra. Salió en televisión.</p>'),
('Club de Matemática del COAR Lima', '<p>Fui delegado y di mentoría en el COAR Math Project.</p>'),
('Canguro Matemático', '<p>Participaciones destacadas.</p>')])}</section>
{sigue('/logros/fotos/', 'Ver las fotos')}'''

FOTOS = cabeza('Fotos', 'La final de Samsung, la presentación ante la presidenta y la final de la UNI.', 'medalla', volver('/logros/', 'Logros')) + f'''
<section class="noche"><div class="intro"><h2>La final de Samsung</h2><p>Presentamos ParaBot en el escenario y volvimos con medalla. Aquí llevo la tablet con la que se maneja el robot.</p></div><div class="par-fotos"><img src="/img/samsung-escenario.webp" width="1090" height="960" loading="lazy" alt="Ariel Baldeón Macassi en el escenario de Solve for Tomorrow, con una tablet, junto a ParaBot y su equipo"><img src="/img/samsung-medallas.webp" width="1300" height="1065" loading="lazy" alt="Ariel Baldeón Macassi con su medalla en la premiación de Samsung Solve for Tomorrow 2026"></div><p class="pie">Difuminé a las demás personas para cuidar su privacidad.</p></section>
<section class="dos blanco ancho-foto"><div><h2>Ante la presidenta</h2><p>En 2026 presentamos nuestro trabajo de robótica ante la presidenta de la República, el ministro de Educación y la viceministra. Salió dos veces en televisión.</p></div><figure><img src="/img/presentacion-robotica.webp" width="1400" height="640" loading="lazy" alt="Ariel Baldeón Macassi con guardapolvo, segundo desde la derecha, en la presentación de robótica con ParaBot sobre la mesa"><figcaption>Soy el segundo desde la derecha. Foto: Ministerio de Educación, con los demás rostros difuminados.</figcaption></figure></section>
<section class="noche dos inversa"><div><h2>La final de la UNI</h2><p>En 2026 llegué a la gran final de la UNI-Olimpiada Matemática, por los 150 años de la Universidad Nacional de Ingeniería.</p><p class="enlaces">{a("/logros/olimpiada-uni-2026/", "Ver cómo llegué")}</p></div><img class="foto" src="/img/ariel-baldeon-final-uni.webp" width="794" height="735" loading="lazy" alt="Ariel Baldeón Macassi junto al cartel de la gran final de la UNI-Olimpiada Matemática"></section>'''

UNI_2026 = cabeza('Olimpiada de la UNI 2026', 'Así llegué a la gran final nacional de matemática.', 'onda', volver('/logros/', 'Logros')) + f'''
<section class="noche dos inversa"><div><h2>La gran final</h2><p>La Universidad Nacional de Ingeniería organizó la UNI-Olimpiada Matemática por sus 150 años, para escolares de cuarto y quinto de secundaria y para universitarios.</p><p>Competí en quinto por el COAR Lima. Pasé las dos primeras fases y llegué a la final, el 28 de junio de 2026.</p></div><img class="foto" src="/img/ariel-baldeon-final-uni.webp" width="794" height="735" loading="lazy" alt="Ariel Baldeón Macassi junto al cartel de la gran final de la UNI-Olimpiada Matemática"></section>
<section class="blanco"><div class="intro"><h2>Lo que publicó la UNI</h2><p>Resultados de la segunda fase, rendida el 31 de mayo de 2026.</p></div>{hechos([
('Mérito', '<p>2</p>'), ('Sede', '<p>Lima</p>'), ('Grado', '<p>Quinto de secundaria</p>'), ('Gestión', '<p>Colegio público</p>'), ('Observación', '<p>Clasificado a la tercera fase</p>')])}
<p class="tras">Para comprobarlo, abre la {a(UNI, "consulta de resultados de la UNI")} y busca «Baldeon Macassi».</p></section>
{sigue('/logros/', 'Ver todos mis logros')}'''

SOBRE = cabeza('Sobre mí', 'Lo que suelen preguntarme, en corto.', 'foco') + f'''
<section class="dos blanco"><div>{hechos([
('¿Quién soy?', f'<p>{NOMBRE}. Nací en La Oroya, Junín, y egresé del COAR Lima. Casi todos me dicen Ariel Baldeón.</p>'),
('¿Qué he logrado?', f'<p>Medalla de plata nacional en la ONEM 2023, {a("/proyectos/parabot/", "finalista de Samsung Solve for Tomorrow 2026")} con mi equipo y {a("/logros/olimpiada-uni-2026/", "finalista de la olimpiada de la UNI 2026")}.</p>'),
('¿Qué construyo?', f'<p>{a("/proyectos/parabot/", "ParaBot")}, un robot para deporte adaptado. {a("/proyectos/nadir/", "Nadir")}, mi asistente de voz. Trascendencia, una plataforma de cuidadores. Y páginas web en {a(NINAKURU, "Ninakuru")}.</p>'),
('¿Qué investigué?', f'<p>Cuánta energía devuelve un motor al frenar, con {a("/proyectos/frenado-regenerativo/", "treinta frenados medidos")}. También cómo la inteligencia artificial cambia el trabajo de quien programa. {a("/trabajos/", "Están completos en PDF")}.</p>')])}</div>
<div class="marco-foto"><img class="foto" src="/img/ariel-baldeon-laboratorio.webp" width="840" height="1052" loading="lazy" alt="Ariel Baldeón Macassi con guardapolvo junto a su circuito, el multímetro y el osciloscopio"></div></section>
<section>{hechos([
('¿Con qué trabajo?', '<p>Python, C++ y JavaScript. Para lo que se mueve, Arduino y ESP32.</p>'),
('¿Qué hago con otros?', '<p>Fui delegado del Club de Matemática del COAR Lima y di mentoría en el COAR Math Project.</p>'),
('¿Qué me gusta?', f'<p>Correr, el ajedrez, bailar y leer. {a("/pasatiempos/", "Pruébalos")}.</p>'),
('¿Qué busco?', f'<p>Especializarme en inteligencia artificial y aportar a una ética global para usarla en educación. {a("/ideas/", "Lo que pienso")}.</p>')])}</section>
{sigue('/contacto/', 'Escribirme')}'''

PROYECTOS = cabeza('Proyectos', 'Todos se pueden probar. Elige uno y tócalo.', 'robot') + f'''
<section class="blanco"><ul class="piezas">
{pieza('ancha', 'parabot', 1280, 960, 'ParaBot, robot azul con ruedas y motores', 'ParaBot', 'Un robot para deportistas con discapacidad.', '/proyectos/parabot/', 'Toca sus partes')}
{pieza('', 'nadir', 750, 675, 'Pantalla de Nadir con anillos de luz', 'Nadir', 'Mi asistente de voz. Puedes conversar con él.', '/proyectos/nadir/', 'Habla con él')}
{pieza('', 'ninakuru', 1100, 688, 'Portada de Ninakuru', 'Páginas web', 'Seis páginas que hice.', '/proyectos/paginas-web/', 'Entra a las seis')}
{pieza('ancha', 'experimento', 1400, 788, 'Experimento de frenado regenerativo sobre una mesa', 'Frenado regenerativo', '¿Cuánta energía devuelve un motor al frenar?', '/proyectos/frenado-regenerativo/', 'Mueve el freno')}</ul></section>
<section><div class="intro"><h2>Otros proyectos</h2></div>{hechos([
('Trascendencia', '<p>Una plataforma para que las familias encuentren cuidadores de adultos mayores. Está en investigación, con un prototipo de prueba.</p>'),
('LlamaSabIA', '<p>Una aplicación para aprender con IA en lugares sin internet. La hicimos en equipo.</p>'),
('Enerpazo', '<p>Una baldosa que produce electricidad cuando alguien la pisa.</p>'),
('Cuentas de casa', f'<p>Gastos familiares sin internet. {a("https://github.com/ariwdev09/cuentas-casa", "Ver el código")}</p>')])}</section>
<section class="verde"><h2>Cómo construyo</h2><p>Programo con ayuda de inteligencia artificial, sobre todo de Claude. Yo decido qué se hace, lo pruebo y respondo por el resultado. También quiero saber hacerlo sin ella, para entender lo que firmo.</p></section>'''
DE_VUELTA = volver('/proyectos/', 'Proyectos')

PARABOT = cabeza('ParaBot', 'Un robot para que deportistas con discapacidad entrenen con más autonomía. Lo hicimos en equipo en el COAR Lima.', 'robot', DE_VUELTA) + f'''
{puedes([('#parabot', 'Tocar las partes del robot'), ('#guia', 'Doblar la pista'), ('https://ariwdev09.github.io/parabot-app/', 'Abrir la app')])}
<section class="noche" id="parabot">{prueba('Toca los puntos')}{ROBOT}</section>
<section class="dos blanco"><div><h3>Módulo Liebre</h3><p>Guía a un corredor ciego por una línea de la pista. El corredor se sujeta de un asta y el robot mide el tiempo, la distancia y la velocidad.</p>
<h3>Lanzador adaptativo</h3><p>Recoge la pelota, la eleva, apunta y la lanza a una persona en silla de ruedas.</p>
<p>El reconocimiento del corredor con cámara sigue pendiente.</p></div>
<figure class="escena" id="guia">{prueba('Pasa el dedo por la pista')}<canvas id="pista" aria-hidden="true"></canvas><figcaption>El robot sigue la línea y el corredor sigue al robot. Mueve el dedo o el cursor para doblar la pista.</figcaption></figure></section>
<section class="dos inversa"><div class="equipo">{img('parabot-app', 'App de ParaBot en la computadora, con dos joysticks', 1100, 688, ' class="pc"')}{img('cel-parabot', 'La misma app en el celular', 420, 909, ' class="cel"')}</div>
<div><h3>La app que lo maneja</h3><p>Controla el robot por Bluetooth desde el navegador, con joysticks, medición de recorridos y un botón de paro. Puedes abrirla aunque no tengas el robot.</p><p class="enlaces">{a('https://ariwdev09.github.io/parabot-app/', 'Abrir la app')}{a('https://github.com/ariwdev09/parabot-app', 'Ver el código')}</p></div></section>
<section class="noche foto-sola"><img src="/img/samsung-escenario.webp" width="1090" height="960" loading="lazy" alt="Ariel Baldeón Macassi y su equipo presentan ParaBot en la final de Samsung"><div><h3>Finalista de Samsung Solve for Tomorrow 2026</h3><p>ParaBot representó a Lima entre los cinco finalistas del Perú. Ese año se presentaron 2.186 proyectos escolares. En el escenario, soy quien lleva la tablet.</p><p class="enlaces">{a(SAMSUNG, 'Anuncio de Samsung')}{a(ANDINA, 'Nota de Andina')}{a('/logros/fotos/', 'Más fotos')}</p></div></section>
{sigue('/proyectos/nadir/', 'Siguiente: Nadir')}'''

PANTALLAS = [('parte', 'Mi día', 'Junta mi horario, lo que me falta y mis pendientes. En la mañana me da el parte en voz alta.', 'Pantalla de Nadir con el parte del día y el horario', 425, 500),
 ('correo', 'Correo', 'Lee mi Gmail y me avisa de lo importante. Puede prepararme una respuesta, pero no enviarla.', 'Nadir muestra dos correos sin leer', 425, 500),
 ('agenda', 'Agenda', 'Crea, mueve o borra eventos de mi Google Calendar. Siempre me enseña el antes y el después, y espera mi sí.', 'Nadir propone mover robótica de cinco a seis y espera un sí', 716, 314),
 ('avance', 'Avance', 'Consulta Codeforces y GitHub: cuántos problemas resolví, mi racha y lo que subí en la semana.', 'Nadir resume el avance en Codeforces y GitHub', 425, 500),
 ('estudio', 'Estudio', 'Mide mis bloques de estudio, me toma tarjetas de repaso y me da una pista a la vez.', 'Temporizador de estudio de 45 minutos', 600, 719),
 ('plan', 'Semana', 'Reparte mis cursos en la semana. Si un día se me complica, busca dónde mover lo que quedó.', 'Cronograma de siete días', 750, 684),
 ('crecer', 'Diario', 'Me pregunta qué avancé, qué aprendí y qué haré distinto mañana. Lo guarda para que pueda releerlo.', 'Diario de Nadir con preguntas', 563, 388)]
VENTANA = '<div class="fichero"><div class="elige" role="group" aria-label="Pantallas de Nadir">' + ''.join(f'<button type="button" data-panel="n-{k}">{t}</button>' for k, t, *_ in PANTALLAS) + '</div>' + ''.join(f'<figure class="pantalla" id="n-{k}"><figcaption>{d}</figcaption><picture><source media="(max-width:700px)" srcset="/img/proyectos/nadir-{k}-cel.webp?v=12" width="{w}" height="{h}">{img("nadir-" + k, a_, 1280, 800)}</picture></figure>' for k, t, d, a_, w, h in PANTALLAS) + '</div>'
NADIR = cabeza('Nadir', 'Mi asistente de voz. Conoce mi agenda, mi correo y mis metas, y me ayuda a cumplirlas.', 'nadir', DE_VUELTA) + f'''
{puedes([('#nadir', 'Conversar con él'), ('#pantallas', 'Abrir sus pantallas')])}
<section class="noche" id="nadir">{prueba('Elige una respuesta y conversa')}<div class="nadir"><div class="esfera"><canvas id="orbe" aria-hidden="true"></canvas><p id="estado">Te escucho</p></div>
<div class="hablar"><div id="charla" aria-live="polite"><p class="de-nadir">Hola. ¿Cuál es el plan del día?</p></div><div id="opciones"></div><button type="button" id="voz" aria-pressed="false">Que hable en voz alta</button></div>
<div class="agenda"><h3>El día, según Nadir</h3><ol id="dia"></ol></div></div><p class="pie">Es una demostración con respuestas y horarios de ejemplo.</p></section>
<section class="noche" id="pantallas"><div class="intro"><h2>Todo lo que hace por mí</h2></div>{prueba('Toca una función para ver su pantalla')}{VENTANA}<p class="pie">Son las pantallas reales del programa, con datos de ejemplo para cuidar los míos.</p></section>
<section class="blanco"><div class="intro"><h2>Con qué está conectado</h2></div><ul class="conecta"><li><b>Gmail</b>Lee mis correos. No puede enviar ni borrar.</li><li><b>Google Calendar</b>Cambia mi agenda solo si le digo que sí.</li><li><b>Codeforces y GitHub</b>Mira mi avance en programación.</li><li><b>Mis notas y libros</b>Busca en ellos y me los lee en voz alta.</li><li><b>YouTube</b>Pone la canción o la lista que le pido.</li><li><b>Su memoria</b>Recuerda lo que le cuento de un día a otro.</li></ul></section>
<section class="verde"><h2>Lo que busco con él</h2><p>La mayoría de asistentes te da la respuesta y ahí termina. Yo quiero que Nadir pregunte primero, me recuerde lo que dije que haría y me diga las cosas aunque no me gusten.</p><p>Lo hice con Python y JavaScript, y usa Claude como cerebro. Funciona en mi laptop, mi tablet y mi celular.</p></section>
{sigue('/proyectos/paginas-web/', 'Siguiente: páginas web')}'''

WEB = cabeza('Páginas web', f'Las hago en {a(NINAKURU, "Ninakuru")}, mi taller. Entra a cualquiera: todas funcionan.', 'web', DE_VUELTA) + f'''
<section class="noche edificio">{prueba('Toca una ventana para abrir la página')}{EDIFICIO}</section>
{sigue('/proyectos/frenado-regenerativo/', 'Siguiente: frenado regenerativo')}'''

FRENADO = cabeza('Frenado regenerativo', '¿Cuánta energía devuelve un motor al frenar? Armé este experimento para mi monografía de Física.', 'onda', DE_VUELTA) + f'''
{puedes([('#experimento', 'Tocar el experimento'), ('#medir', 'Mover el freno'), ('/trabajos/monografia-fisica-frenado-regenerativo.pdf', 'Leer la monografía')])}
<section class="noche" id="experimento">{prueba('Toca los puntos')}{BANCO}</section>
<section class="noche dos medida" id="medir"><div><h2>Lo que medí</h2><p>Probé seis niveles, cinco veces cada uno. A más ciclo de trabajo, más energía vuelve, pero cada vez aumenta menos.</p>
<p id="lectura" aria-live="polite">Con 40 % del pulso encendido, el capacitor guarda 3,3 mJ.</p>{prueba('Desliza')}<input type="range" id="mando" min="5" max="100" value="40" aria-label="Ciclo de trabajo de la señal PWM, en porcentaje"></div>
<figure class="escena"><canvas id="medida" role="img" aria-label="Gráfico de la energía recuperada según el ciclo de trabajo: sube de 0,9 milijulios al 10,7 por ciento a 5,1 milijulios al 100 por ciento"></canvas><figcaption>Energía recuperada, en milijulios, según el ciclo de trabajo. Los círculos son mis mediciones y la línea es el modelo que ajusté (R² de 0,996).</figcaption></figure></section>
<section class="blanco"><div class="intro"><h2>¿A dónde se fue la energía?</h2><p>Solo recuperé el 6,5 % de la energía del motor. Buscar el resto fue lo más interesante del trabajo.</p></div>
<ul class="reparto"><li style="flex-grow:70.6"><b>70,6 %</b><span>Se perdió en rozamiento y en la resistencia del circuito.</span></li><li style="flex-grow:19.9"><b>19,9 %</b><span>Se quedó girando en el motor.</span></li><li style="flex-grow:9.5"><b>6,5 %</b><span>Llegó al capacitor.</span></li></ul><p class="nota">El 3 % que falta se lo llevó el diodo.</p>
<div class="par-plano"><figure class="plano">{img('circuito', 'Esquema del circuito con motor, relés, transistores, diodo y capacitor', 1302, 859)}<figcaption>El circuito que diseñé en Multisim. Los relés pasan el motor de la fuente al capacitor, y el transistor decide cuánto frena.</figcaption></figure><figure class="plano"><img src="/img/ariel-baldeon-laboratorio.webp" width="840" height="1052" loading="lazy" alt="Ariel Baldeón Macassi con guardapolvo junto a su circuito, el multímetro y el osciloscopio"><figcaption>Con el montaje, en el laboratorio del COAR Lima.</figcaption></figure></div></section>
{sigue('/trabajos/monografia-fisica-frenado-regenerativo.pdf', 'Leer la monografía')}'''

ESTUDIOS = cabeza('Estudios', 'De La Oroya al COAR Lima.', 'onda') + f'''
<section class="dos inversa"><div>{fichas([
(COAR, 'COAR Lima, 2024 a 2026', '<p>Colegio Mayor Secundario Presidente del Perú, el colegio público de alto rendimiento de Lima. Fui delegado del Club de Matemática.</p>')])}<p class="tras">Llegué desde La Oroya en 2024. Ahí pasé de resolver problemas en papel a construir cosas: el robot, los circuitos y mis primeros programas grandes salieron de esos tres años.</p></div><div class="marco-foto"><img class="foto" src="/img/ariel-baldeon-coar-lima.webp" width="800" height="1067" loading="lazy" alt="Ariel Baldeón Macassi con el uniforme del COAR Lima"></div></section>
<section class="blanco">{hechos([
('Bachillerato Internacional<br>2025 a 2026', '<p>Cursé el Programa del Diploma, con Matemática: Análisis y Enfoques en nivel superior, Física, Historia, Sociedad Digital y Teoría del Conocimiento.</p>'),
('José Gálvez Barrenechea', '<p>El colegio de la provincia de Yauli, en Junín, con el que fui a mis primeras olimpiadas nacionales.</p>'),
('C/C++ para ESP32<br>2025', '<p>Curso de programación de microcontroladores, en LatinCode.</p>'),
('CS50P, Universidad de Harvard', '<p>Programación en Python: funciones, archivos, pruebas y clases. Termino en enero de 2027, con proyecto final.</p>')])}</section>
<section><h2>De La Oroya a hoy</h2>{hechos([
('2023', '<p>Medalla de plata en la XIX ONEM, etapa nacional, y en la etapa regional de Junín del I CONEMATE.</p>'),
('2024', '<p>Entro al COAR Lima. Participo en la semifinal del 38.º Campeonato Internacional de Juegos Matemáticos y Lógicos.</p>'),
('2025', '<p>Empiezo el Bachillerato Internacional. Compito en la semifinal del 39.º Campeonato con el equipo COAR Golden Team.</p>'),
('2026', '<p>Llego a la gran final de la olimpiada de la UNI. Llego también con ParaBot a la final nacional de Solve for Tomorrow. Construyo Nadir, termino el colegio y abro Ninakuru.</p>')])}</section>
{sigue('/trabajos/', 'Leer mis trabajos')}'''

ESCRITOS_PAGINA = cabeza('Trabajos', 'Los que escribí en el Bachillerato Internacional, completos y en PDF.', 'libro', volver('/estudios/', 'Estudios')) + f'''
<section class="blanco" id="trabajos"><ul class="trabajos">{''.join(f'<li><a href="/trabajos/{f}.pdf"><img src="/img/trabajos-{n}.webp" width="720" height="540" loading="lazy" alt=""><b>{t}</b><span>{x}</span><small>{m}, {g} páginas</small></a></li>' for f, n, t, x, m, g in ESCRITOS)}</ul></section>'''

PASATIEMPOS = FUERA

PIENSO = [('La IA debe hacerte más capaz', 'Si una herramienta resuelve todo por ti, terminas con la respuesta y sin la habilidad. Me interesa la otra clase: la que te hace una pregunta mejor y te deja llegar. Por eso quiero trabajar en inteligencia artificial para la educación.', 'También usamos calculadora, y nadie extraña sacar raíces a mano.', 'De acuerdo con las cuentas. Pero si siempre delego el razonamiento, un día no sabré si la máquina se equivocó.'),
 ('Los valores los ponen personas', 'Una inteligencia artificial no elige sus valores: alguien los eligió. Conviene saber quién, con qué interés y quién puede reclamarle.', 'Nadie escribió cada respuesta: salieron de los datos.', 'Alguien escogió esos datos y decidió qué corregir. Eso también es elegir.'),
 ('Refutar acerca a la verdad', 'Lo aprendí de Popper y de los problemas de olimpiada. Una idea vale más después de que alguien intentó tumbarla en serio.', 'Si dudas de todo, nunca decides nada.', 'Decido con la idea que sigue en pie. Si mañana cae, la cambio.'),
 ('El fracaso enseña con método', 'Equivocarse no basta. Hay que medir, entender qué falló y tener a alguien con quien discutirlo.', 'Hay gente que aprende acertando, sin haber fallado antes.', 'Pasa. Pero quien nunca falló no sabe hasta dónde funciona lo que sabe.'),
 ('Dominas lo que puedes explicar', 'Cuando no logro explicar algo con palabras simples, todavía no lo entiendo. Vuelvo a empezar desde ahí.', 'Un ciclista no sabe explicar el equilibrio, y no se cae.', 'Buen punto: hay saberes del cuerpo. Yo hablo de los que quieres enseñar o corregir.')]
DUDAS = [('¿Usarías un tutor que te hace pensar, si otra IA te da la respuesta?', 'Sí', '¿También la noche antes del examen? Ahí se decide si un tutor así sirve de verdad.', 'No', 'Es lo que contestaría casi todo el mundo. Por eso es la pregunta más difícil para quien quiera hacer tecnología educativa.'),
 ('¿Pagarías por una IA ética?', 'Sí', '¿Cuánto más que por una que no lo es? Una idea que nadie sostiene se apaga, por buena que sea.', 'No', 'Entonces alguien más paga por ella y decide por ti qué es lo correcto.'),
 ('¿Puede haber una ética universal para la IA?', 'Sí', '¿Universal según quién? Me importa que la respuesta incluya a gente de lugares como el mío.', 'No', 'Entonces una misma máquina tratará distinto a dos personas según dónde nacieron. ¿Eso te parece bien?')]
IDEAS = cabeza('Ideas', 'Lo que pienso hoy. Si me das un buen argumento en contra, lo cambio.', 'foco') + '''
<section class="noche dos medida"><div><h2>¿Cuánto le dejas hacer a la IA?</h2><p id="reparte" aria-live="polite"></p>''' + prueba('Desliza') + '''<input type="range" id="cuanto" min="0" max="100" value="30" aria-label="Cuánto hace la inteligencia artificial por ti"></div><figure class="escena"><canvas id="reparto" aria-hidden="true"></canvas><figcaption>Cada luz es una parte de lo que aprendes. Es un dibujo de mi idea, no una medición.</figcaption></figure></section>
<section><div class="intro"><h2>Cinco cosas que creo</h2></div>''' + prueba('Elige una y discútela') + '<div class="fichero creencias"><div class="elige" role="group" aria-label="Mis ideas">' + ''.join(f'<button type="button" data-panel="i-{i}">{t}</button>' for i, (t, *_) in enumerate(PIENSO)) + '</div>' + ''.join(f'<article id="i-{i}"><h3>{t}</h3><p>{x}</p><button type="button" class="accion contra" aria-expanded="false">Dame un argumento en contra</button><div class="contesta"><p><b>En contra:</b> {c}</p><p><b>Lo que respondo:</b> {r}</p></div></article>' for i, (t, x, c, r) in enumerate(PIENSO)) + '''</div></section>
<section class="verde"><div class="intro"><h2>¿Tú qué dices?</h2></div>''' + prueba('Responde sí o no') + '<div class="dudas">' + ''.join(f'<div class="duda"><h3>{q}</h3><button type="button" class="accion" data-r="{r1}">{b1}</button><button type="button" class="accion" data-r="{r2}">{b2}</button><p class="replica" aria-live="polite">{r1}</p></div>' for q, b1, r1, b2, r2 in DUDAS) + '''</div></section>
<section class="verde creo"><p>La inteligencia artificial debe potenciar las habilidades de las personas, no reemplazarlas.</p></section>''' + sigue('/contacto/', 'Dime en qué no estás de acuerdo')

CONTACTO = cabeza('Contacto', 'Si trabajas en educación, robótica o ética de la inteligencia artificial, me gustará conversar.', 'avion') + f'''
<section>{hechos([
('LinkedIn', f'<p>{a(LINKEDIN, "Ariel Baldeón Macassi")}</p><p>Mi trayectoria y la mejor forma de escribirme.</p>'),
('GitHub', f'<p>{a(GITHUB, "ariwdev09")}</p><p>El código de mis proyectos.</p>'),
('Correo', f'<p>{a("mailto:arimibm09@gmail.com", "arimibm09@gmail.com")}</p>'),
('Páginas web', f'<p>{a(NINAKURU, "Ninakuru")}</p><p>Si buscas una página para tu negocio, escríbeme por ahí. También está en {a("https://www.instagram.com/ninakuruweb/", "Instagram")}.</p>')])}</section>'''

PAGINAS = {
 '': (f'{NOMBRE}', f'{NOMBRE}, estudiante peruano de La Oroya. Medalla de plata nacional en la ONEM 2023, finalista de Samsung Solve for Tomorrow 2026 con ParaBot y egresado del COAR Lima.', INICIO),
 'logros': (f'Logros de {NOMBRE}', 'Medalla de plata en la ONEM 2023, finalista de Samsung Solve for Tomorrow 2026 y otros resultados de Ariel Baldeón Macassi, con sus fuentes.', LOGROS),
 'sobre-mi': ('Quién es Ariel Baldeón Macassi', 'Ariel Miguel Aldo Baldeón Macassi es de La Oroya y egresó del COAR Lima. Finalista de Samsung Solve for Tomorrow 2026 y de la olimpiada de la UNI, y plata en la ONEM 2023.', SOBRE),
 'logros/olimpiada-uni-2026': ('Olimpiada de Matemática de la UNI 2026 | Ariel Baldeón Macassi', 'Ariel Baldeón Macassi obtuvo el mérito 2 de la sede Lima, entre estudiantes de quinto de colegios públicos, y llegó a la gran final nacional de la olimpiada de la UNI 2026.', UNI_2026),
 'logros/fotos': ('Fotos de Ariel Baldeón Macassi', 'Ariel Baldeón Macassi en la final de Samsung Solve for Tomorrow, ante la presidenta del Perú y en la olimpiada de la UNI.', FOTOS),
 'proyectos': ('Proyectos de Ariel Baldeón Macassi', 'ParaBot, robot para deporte adaptado; Nadir, asistente de voz; Trascendencia, plataforma de cuidadores, y otros proyectos de Ariel Baldeón Macassi.', PROYECTOS),
 'proyectos/parabot': ('ParaBot, finalista de Samsung Solve for Tomorrow 2026 | Ariel Baldeón Macassi', 'ParaBot es el robot para deporte adaptado que Ariel Baldeón Macassi hizo con su equipo del COAR Lima. Fue uno de los cinco finalistas de Samsung Solve for Tomorrow 2026 en el Perú.', PARABOT),
 'proyectos/nadir': ('Nadir, asistente de voz de Ariel Baldeón Macassi', 'Conversa con Nadir, el asistente de voz con IA de Ariel Baldeón Macassi que hace pensar antes de responder.', NADIR),
 'proyectos/paginas-web': ('Páginas web de Ariel Baldeón Macassi', 'Páginas web hechas por Ariel Baldeón Macassi en Ninakuru, su taller.', WEB),
 'proyectos/frenado-regenerativo': ('Frenado regenerativo, experimento de Ariel Baldeón Macassi', 'Experimento de Ariel Baldeón Macassi con Arduino: cuánta energía devuelve un motor al frenar.', FRENADO),
 'estudios': ('Estudios e investigación de Ariel Baldeón Macassi', 'COAR Lima, Bachillerato Internacional e investigaciones de Ariel Baldeón Macassi en física, matemática y sociedad digital.', ESTUDIOS),
 'trabajos': ('Trabajos de Ariel Baldeón Macassi', 'Investigaciones de Ariel Baldeón Macassi en física, matemática, sociedad digital, teoría del conocimiento e historia, en PDF.', ESCRITOS_PAGINA),
 'pasatiempos': ('Pasatiempos de Ariel Baldeón Macassi', 'Correr, ajedrez, programar, leer y bailar: los pasatiempos de Ariel Baldeón Macassi, para probarlos.', PASATIEMPOS),
 'ideas': ('Ideas de Ariel Baldeón Macassi', 'Ariel Baldeón Macassi escribe sobre inteligencia artificial, educación, ética y conocimiento.', IDEAS),
 'contacto': ('Contacto de Ariel Baldeón Macassi', 'LinkedIn, GitHub y correo de Ariel Miguel Aldo Baldeón Macassi.', CONTACTO)}

PERSONA = {'@type': 'Person', '@id': URL + '#ariel', 'name': NOMBRE, 'alternateName': ['Ariel Baldeón Macassi', 'Ariel Baldeón', 'ariwdev09'],
 'givenName': 'Ariel Miguel Aldo', 'familyName': 'Baldeón Macassi', 'url': URL, 'image': FOTO, 'nationality': {'@type': 'Country', 'name': 'Perú'},
 'birthPlace': {'@type': 'Place', 'name': 'La Oroya, Junín, Perú'},
 'description': 'Estudiante peruano interesado en inteligencia artificial, robótica asistiva y matemática.',
 'alumniOf': [{'@type': 'HighSchool', 'name': 'Colegio Mayor Secundario Presidente del Perú - COAR Lima'}, {'@type': 'HighSchool', 'name': 'I.E. José Gálvez Barrenechea'}],
 'award': ['Medalla de plata, XIX Olimpiada Nacional Escolar de Matemática (ONEM 2023)', 'Finalista nacional, Samsung Solve for Tomorrow 2026 (ParaBot, en equipo)', 'Finalista nacional, UNI-Olimpiada Matemática 2026', 'Medalla de plata, etapa regional Junín, I CONEMATE 2023'],
 'knowsAbout': ['Inteligencia artificial', 'Ética de la inteligencia artificial', 'Robótica asistiva', 'Matemática', 'Python', 'C++', 'Arduino'],
 'sameAs': [LINKEDIN, GITHUB]}
VIEJOS = "const v=location.hash.slice(1),n=new URLSearchParams(location.search).get('negocio');if(n||['ejemplos','planes','servicio','tuyo','dorado','rooftop','oxone','sanmiguel','forever'].includes(v))location.replace('https://ninakuru.github.io/'+(n?'?negocio='+encodeURIComponent(n):''));else if(['contacto','pasatiempos'].includes(v))location.replace('/'+v+'/')"
MUDADO = {'proyectos': "const v=location.hash.slice(1);if(v==='nadir'||v==='parabot')location.replace('/proyectos/'+v+'/');else if(v==='paginas')location.replace('/proyectos/paginas-web/')", 'estudios': "const v=location.hash.slice(1);if(v==='trabajos')location.replace('/trabajos/');else if(v==='experimento')location.replace('/proyectos/frenado-regenerativo/')"}

for ruta, (titulo, desc, cuerpo) in PAGINAS.items():
    url = URL + (ruta + '/' if ruta else '')
    datos = {'@context': 'https://schema.org', '@graph': [{'@type': 'ProfilePage' if not ruta else 'WebPage', '@id': url, 'url': url, 'name': titulo, 'inLanguage': 'es', ('mainEntity' if not ruta else 'about'): {'@id': URL + '#ariel'}}, PERSONA]}
    menu = ''.join(f'<a href="/{r}/"{" aria-current=\"page\"" if r == ruta.split("/")[0] else ""}>{t}</a>' for r, t in MENU)
    html = f'''<!doctype html>
<html lang="es">
<head>
<script>document.documentElement.classList.add('js')</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<meta name="author" content="{NOMBRE}">
<meta name="theme-color" content="#0b2422">
<link rel="canonical" href="{url}">
<link rel="me" href="{LINKEDIN}"><link rel="me" href="{GITHUB}">
<meta property="og:type" content="{'profile' if not ruta else 'website'}">
<meta property="og:locale" content="es_PE">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{URL}img/portada.jpg?v=12">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/icono.svg?v=12" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..800&display=swap">
<link rel="stylesheet" href="/estilo.css?v=12">
<script type="application/ld+json">{json.dumps(datos, ensure_ascii=False)}</script>
{'<script>' + {'': VIEJOS, **MUDADO}[ruta] + '</script>' if not ruta or ruta in MUDADO else ''}
<script type="module" src="/js/luces.js?v=12"></script>
<script type="module" src="/js/escenas.js?v=12"></script>
{'<script type="module" src="/js/juegos.js?v=12"></script>' if ruta in ('proyectos/nadir', 'pasatiempos', 'ideas') else ''}
</head>
<body>
<header class="barra"><a class="marca" href="/">Ariel Baldeón</a><button type="button" class="abre" aria-expanded="false" aria-controls="menu">Menú</button><nav id="menu" aria-label="Secciones">{menu}</nav></header>
<main>{cuerpo}</main>
<footer><p>{NOMBRE}</p><a href="{LINKEDIN}" rel="me">LinkedIn</a><a href="{GITHUB}" rel="me">GitHub</a></footer>
</body>
</html>
'''
    d = RAIZ / ruta; d.mkdir(parents=True, exist_ok=True); (d / 'index.html').write_text(html, encoding='utf8', newline='\n')
(RAIZ / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{URL}{r + "/" if r else ""}</loc><lastmod>2026-12-29</lastmod></url>' for r in PAGINAS) + '</urlset>\n', encoding='utf8', newline='\n')
print(len(PAGINAS), 'páginas')
