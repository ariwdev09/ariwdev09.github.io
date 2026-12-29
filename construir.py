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
CONEMATE = 'https://grupo-mate.com/i-conemate-2-junin-2s/'
FOTO = URL + 'img/ariel-miguel-aldo-baldeon-macassi.webp'
MENU = [('proyectos', 'Proyectos'), ('logros', 'Logros'), ('estudios', 'Estudios'), ('pasatiempos', 'Pasatiempos'), ('ideas', 'Ideas'), ('contacto', 'Contacto')]
INDICE = [('/proyectos/', 'Proyectos', 'Robots, inteligencia artificial y páginas web.'), ('/logros/', 'Logros', 'Olimpiadas y concursos, con sus fuentes.'), ('/estudios/', 'Estudios', 'De La Oroya al COAR Lima.'),
 ('/trabajos/', 'Trabajos', 'Mis investigaciones completas, en PDF.'), ('/pasatiempos/', 'Pasatiempos', 'Lo que hago cuando cierro la laptop.'), ('/ideas/', 'Ideas', 'Lo que pienso sobre la IA y aprender.')]

def a(url, texto): return f'<a href="{url}">{texto}</a>'
def hechos(filas): return '<ul class="hechos">' + ''.join(f'<li><b>{b}</b><div>{t}</div></li>' for b, t in filas) + '</ul>'
def cabeza(t, p, fig, antes=''): return f'<section class="cabeza"><canvas data-fig="{fig}" aria-hidden="true"></canvas><div>{antes}<h1>{t}</h1><p>{p}</p></div></section>'
def img(n, alt, w, h, extra=''): return f'<img src="/img/proyectos/{n}.webp?v=10" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"{extra}>'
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
def pieza(clase, n, w, h, alt, t, x, u): e, f = (f'a href="{u}"', 'a') if u else ('div', 'div'); return f'<li class="{clase}"><{e}><span class="foto-p">{img(n, alt, w, h)}</span><b>{t}</b><span>{x}</span></{f}></li>'

GUSTOS = [('baila', 'Bailar', 'Me gusta bailar.', 'También organizar: juntar a la gente, repartir las tareas y que la cosa salga.'),
 ('libro', 'Leer', 'Filosofía y poesía.', 'Vallejo, Benedetti y Juan Gonzalo Rose. En mi estante están también Platón, Séneca y Marco Aurelio.'),
 ('pesa', 'Entrenar', 'Voy al gimnasio.', f'Y a uno de La Oroya, {a("https://forevergymoroya.com", "Forever Gym")}, le hice su página.'),
 ('nota', 'Escuchar', 'Milo J, casi siempre.', 'Me gusta cuando una letra se sostiene sola, como un poema.'),
 ('charla', 'Discutir', 'Con alguien que no piense como yo.', 'Si me das un buen argumento, cambio de idea.')]
FUERA = '<section class="noche gustos"><canvas aria-hidden="true"></canvas><div><h1>Pasatiempos</h1><p class="guia">Toca uno y mira en qué se convierten las luces.</p><ul class="temas">' + ''.join(f'<li class="dicho"><button type="button" data-fig="{f}">{t}</button><p><b>{b}</b> {x}</p></li>' for f, t, b, x in GUSTOS) + '</ul></div></section>'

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
<p class="enlaces">{a(LINKEDIN, 'LinkedIn')}{a(GITHUB, 'GitHub')}</p></div></section>
<section><h2>¿Qué quieres ver?</h2><ul class="indice">{''.join(f'<li><a href="{u}"><b>{t}</b><span>{x}</span></a></li>' for u, t, x in INDICE)}</ul></section>'''

LOGROS = cabeza('Logros', 'Cada resultado con su fuente.', 'medalla') + f'''
<section class="blanco">{fichas([
(ONEM, 'Medalla de plata nacional en la ONEM 2023', f'<p>Segundo orden de mérito en la etapa nacional de la Olimpiada Nacional Escolar de Matemática, nivel 1, categoría Alfa. Representé a Junín con el colegio José Gálvez Barrenechea.</p><p>{a(MINEDU, "Resultados oficiales del Ministerio de Educación (PDF)")}<br>{a(DREJ, "Clasificados de Junín, nota de la Dirección Regional de Educación")}</p>'),
(SAMS, 'Finalista de Solve for Tomorrow 2026', f'<p>ParaBot fue uno de los cinco proyectos finalistas del Perú. Lo hicimos en equipo, en el COAR Lima.</p><p>{a(SAMSUNG, "Anuncio de Samsung Perú")}<br>{a(ANDINA, "Nota de la agencia Andina")}<br>{a("https://www.solvefortomorrowperu.com/", "Proyectos finalistas en la web del concurso")}</p>'),
(MATE, 'Medalla de plata regional en el CONEMATE 2023', f'<p>Segundo puesto de la sede Junín en segundo de secundaria, y clasificado a la etapa nacional.</p><p>{a(CONEMATE, "Resultados de la sede Junín")}</p>'),
(MATE, 'Semifinales del Campeonato de Juegos Matemáticos y Lógicos, 2024 y 2025', '<p>Participé en la edición 38 por Junín y en la 39 por Lima Metropolitana.</p><p>' + a('https://grupo-mate.com/38-campeonato-2-sede5-c2/', 'Lista de la edición 38') + '<br>' + a('https://grupo-mate.com/39-campeonato-2-sede8-c2/', 'Lista de la edición 39') + '</p>')])}</section>
<section><div class="intro"><h2>Aún sin enlace público</h2></div>{hechos([
('Olimpiada de la UNI<br>2026', '<p>Segundo puesto de Lima Metropolitana.</p>'),
('Presentación ante la presidenta<br>2026', '<p>Mostramos nuestro trabajo de robótica junto al ministro de Educación y la viceministra. Salió en televisión.</p>'),
('Club de Matemática del COAR Lima', '<p>Fui delegado y di mentoría en el COAR Math Project.</p>'),
('Canguro Matemático', '<p>Participaciones destacadas.</p>')])}</section>
{sigue('/logros/fotos/', 'Ver las fotos')}'''

FOTOS = cabeza('Fotos', 'La final de Samsung, la presentación ante la presidenta y la final de la UNI.', 'medalla', volver('/logros/', 'Logros')) + f'''
<section class="noche"><div class="intro"><h2>La final de Samsung</h2><p>Presentamos ParaBot en el escenario y volvimos con medalla. Aquí llevo la tablet con la que se maneja el robot.</p></div><div class="par-fotos"><img src="/img/samsung-escenario.webp" width="1090" height="960" loading="lazy" alt="Ariel Baldeón Macassi en el escenario de Solve for Tomorrow, con una tablet, junto a ParaBot y su equipo"><img src="/img/samsung-medallas.webp" width="1300" height="1065" loading="lazy" alt="Ariel Baldeón Macassi con su medalla en la premiación de Samsung Solve for Tomorrow 2026"></div><p class="pie">Difuminé a las demás personas para cuidar su privacidad.</p></section>
<section class="dos blanco ancho-foto"><div><h2>Ante la presidenta</h2><p>En 2026 presentamos nuestro trabajo de robótica ante la presidenta de la República, el ministro de Educación y la viceministra. Salió dos veces en televisión.</p></div><figure><img src="/img/presentacion-robotica.webp" width="1400" height="640" loading="lazy" alt="Ariel Baldeón Macassi con guardapolvo, segundo desde la derecha, en la presentación de robótica con ParaBot sobre la mesa"><figcaption>Soy el segundo desde la derecha. Foto: Ministerio de Educación, con los demás rostros difuminados.</figcaption></figure></section>
<section class="noche dos inversa"><div><h2>La final de la UNI</h2><p>En 2026 llegué a la gran final de la UNI-Olimpiada Matemática, por los 150 años de la Universidad Nacional de Ingeniería.</p><p>Quedé en el segundo puesto de Lima Metropolitana. Todavía no hay un enlace público con los resultados.</p></div><img class="foto" src="/img/ariel-baldeon-final-uni.webp" width="794" height="735" loading="lazy" alt="Ariel Baldeón Macassi junto al cartel de la gran final de la UNI-Olimpiada Matemática"></section>'''

PROYECTOS = cabeza('Proyectos', 'Entra a uno para verlo por dentro.', 'robot') + f'''
<section class="blanco"><ul class="piezas">
{pieza('ancha', 'parabot', 1280, 960, 'ParaBot, robot azul con ruedas y motores', 'ParaBot', 'Un robot para deportistas con discapacidad.', '/proyectos/parabot/')}
{pieza('', 'nadir', 750, 675, 'Pantalla de Nadir con anillos de luz', 'Nadir', 'Mi asistente de voz. Puedes conversar con él.', '/proyectos/nadir/')}
{pieza('', 'ninakuru', 1100, 688, 'Portada de Ninakuru', 'Páginas web', 'Seis páginas que hice.', '/proyectos/paginas-web/')}
{pieza('ancha', 'experimento', 1400, 788, 'Experimento de frenado regenerativo sobre una mesa', 'Frenado regenerativo', '¿Cuánta energía devuelve un motor al frenar?', '/proyectos/frenado-regenerativo/')}</ul></section>
<section><div class="intro"><h2>Otros proyectos</h2></div>{hechos([
('Trascendencia', '<p>Una plataforma para que las familias encuentren cuidadores de adultos mayores. Está en investigación, con un prototipo de prueba.</p>'),
('LlamaSabIA', '<p>Una aplicación para aprender con IA en lugares sin internet. La hicimos en equipo.</p>'),
('Enerpazo', '<p>Una baldosa que produce electricidad cuando alguien la pisa.</p>'),
('Cuentas de casa', f'<p>Gastos familiares sin internet. {a("https://github.com/ariwdev09/cuentas-casa", "Ver el código")}</p>')])}</section>
<section class="verde"><h2>Cómo construyo</h2><p>Programo con ayuda de inteligencia artificial, sobre todo de Claude. Yo decido qué se hace, lo pruebo y respondo por el resultado. También quiero saber hacerlo sin ella, para entender lo que firmo.</p></section>'''
DE_VUELTA = volver('/proyectos/', 'Proyectos')

PARABOT = cabeza('ParaBot', 'Un robot para que deportistas con discapacidad entrenen con más autonomía. Lo hicimos en equipo en el COAR Lima.', 'robot', DE_VUELTA) + f'''
<section class="noche" id="parabot">{ROBOT}</section>
<section class="dos blanco"><div><h3>Módulo Liebre</h3><p>Guía a un corredor ciego por una línea de la pista. El corredor se sujeta de un asta y el robot mide el tiempo, la distancia y la velocidad.</p>
<h3>Lanzador adaptativo</h3><p>Recoge la pelota, la eleva, apunta y la lanza a una persona en silla de ruedas.</p>
<p>El reconocimiento del corredor con cámara sigue pendiente.</p></div>
<figure class="escena"><canvas id="pista" aria-hidden="true"></canvas><figcaption>El robot sigue la línea y el corredor sigue al robot. Mueve el dedo o el cursor para doblar la pista.</figcaption></figure></section>
<section class="dos inversa"><div class="equipo">{img('parabot-app', 'App de ParaBot en la computadora, con dos joysticks', 1100, 688, ' class="pc"')}{img('cel-parabot', 'La misma app en el celular', 420, 909, ' class="cel"')}</div>
<div><h3>La app que lo maneja</h3><p>Controla el robot por Bluetooth desde el navegador, con joysticks, medición de recorridos y un botón de paro. Puedes abrirla aunque no tengas el robot.</p><p class="enlaces">{a('https://ariwdev09.github.io/parabot-app/', 'Abrir la app')}{a('https://github.com/ariwdev09/parabot-app', 'Ver el código')}</p></div></section>
<section class="noche foto-sola"><img src="/img/samsung-escenario.webp" width="1090" height="960" loading="lazy" alt="Ariel Baldeón Macassi y su equipo presentan ParaBot en la final de Samsung"><div><h3>En la final nacional</h3><p>Lo presentamos en el escenario de Samsung. Soy quien lleva la tablet.</p><p class="enlaces">{a('/logros/fotos/', 'Ver más fotos')}</p></div></section>
{sigue('/proyectos/nadir/', 'Siguiente: Nadir')}'''

NADIR = cabeza('Nadir', 'Mi asistente de voz. Quiero que te haga pensar antes de darte la respuesta.', 'nadir', DE_VUELTA) + f'''
<section class="noche" id="nadir"><div class="nadir"><div class="esfera"><canvas id="orbe" aria-hidden="true"></canvas><p id="estado">Te escucho</p></div>
<div class="hablar"><div id="charla" aria-live="polite"><p class="de-nadir">Hola. ¿Cuál es el plan del día?</p></div><div id="opciones"></div><button type="button" id="voz" aria-pressed="false">Que hable en voz alta</button></div>
<div class="agenda"><h3>El día, según Nadir</h3><ol id="dia"></ol></div></div><p class="pie">Es una demostración con respuestas y horarios de ejemplo. El Nadir real corre en mi computadora, con mi agenda.</p></section>
<section class="dos"><div><h2>Qué busco con Nadir</h2><p>La mayoría de asistentes te da la respuesta y ahí termina. Yo quiero probar que uno puede dejarte más capaz de lo que estabas.</p>{img('nadir', 'Pantalla real de Nadir: anillos de luz con sus partes, cerebro, oído, voz, agenda, correo y micrófono', 750, 675, ' class="orbe"')}</div><div>{hechos([
('Que pregunte primero', '<p>Cuando repaso, me toma la lección y me da pistas. La respuesta llega al final.</p>'),
('Que ordene por metas', '<p>Lee mi agenda y pone primero lo que más me acerca a lo que quiero.</p>'),
('Que pida permiso', '<p>Antes de cambiar algo me muestra cómo está y cómo quedaría. Sin mi sí, no lo toca.</p>'),
('Que también me frene', '<p>Me lee libros, me recuerda dormir y me dice las cosas aunque no me gusten.</p>'),
('Cómo está hecho', '<p>Python y JavaScript, con Claude como cerebro. Funciona en la laptop, la tablet y el celular.</p>')])}</div></section>
{sigue('/proyectos/paginas-web/', 'Siguiente: páginas web')}'''

WEB = cabeza('Páginas web', f'Las hago en {a(NINAKURU, "Ninakuru")}, mi taller. Entra a cualquiera: todas funcionan.', 'web', DE_VUELTA) + f'''
<section class="noche edificio">{EDIFICIO}</section>
{sigue('/proyectos/frenado-regenerativo/', 'Siguiente: frenado regenerativo')}'''

FRENADO = cabeza('Frenado regenerativo', '¿Cuánta energía devuelve un motor al frenar? Armé este experimento para mi monografía de Física.', 'onda', DE_VUELTA) + f'''
<section class="noche" id="experimento">{BANCO}</section>
<section class="noche dos medida"><div><h2>Lo que medí</h2><p>Probé seis niveles, cinco veces cada uno. A más ciclo de trabajo, más energía vuelve, pero cada vez aumenta menos.</p>
<p id="lectura" aria-live="polite">Con 40 % del pulso encendido, el capacitor guarda 3,3 mJ.</p><input type="range" id="mando" min="5" max="100" value="40" aria-label="Ciclo de trabajo de la señal PWM, en porcentaje"></div>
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
('CS50P', '<p>Curso de Python de la Universidad de Harvard. En curso.</p>')])}</section>
<section><h2>De La Oroya a hoy</h2>{hechos([
('2023', '<p>Medalla de plata en la XIX ONEM, etapa nacional, y en la etapa regional de Junín del I CONEMATE.</p>'),
('2024', '<p>Entro al COAR Lima. Participo en la semifinal del 38.º Campeonato Internacional de Juegos Matemáticos y Lógicos.</p>'),
('2025', '<p>Empiezo el Bachillerato Internacional. Compito en la semifinal del 39.º Campeonato con el equipo COAR Golden Team.</p>'),
('2026', '<p>Segundo puesto de Lima Metropolitana en la olimpiada de la UNI. Llego con ParaBot a la final nacional de Solve for Tomorrow. Construyo Nadir, termino el colegio y abro Ninakuru.</p>')])}</section>
{sigue('/trabajos/', 'Leer mis trabajos')}'''

ESCRITOS_PAGINA = cabeza('Trabajos', 'Los que escribí en el Bachillerato Internacional, completos y en PDF.', 'libro', volver('/estudios/', 'Estudios')) + f'''
<section class="blanco" id="trabajos"><ul class="trabajos">{''.join(f'<li><a href="/trabajos/{f}.pdf"><img src="/img/trabajos-{n}.webp" width="720" height="540" loading="lazy" alt=""><b>{t}</b><span>{x}</span><small>{m}, {g} páginas</small></a></li>' for f, n, t, x, m, g in ESCRITOS)}</ul></section>'''

PASATIEMPOS = FUERA + '''
<section class="verde dos"><div><h2>Te dejo un problema</h2><p>Cada ventana que tocas cambia también a sus vecinas de arriba, abajo y los costados. Enciende las nueve.</p><p>Siempre se puede en cuatro toques o menos. Lo que me gusta de la matemática es eso: saber que la salida existe antes de encontrarla.</p></div>
<div id="edificio"><div id="ventanas" role="group" aria-label="Juego de las nueve ventanas"></div><p id="marcador" aria-live="polite"></p><button type="button" id="otra">Otro problema</button></div></section>'''

IDEAS = cabeza('Ideas', 'Lo que pienso hoy. Si me das un buen argumento en contra, lo cambio.', 'foco') + '''
<section class="ideas">
<article><h2>La IA debe hacerte más capaz</h2><div><p>Si una herramienta resuelve todo por ti, terminas con la respuesta y sin la habilidad. Me interesa la otra clase de herramienta: la que te hace una pregunta mejor y te deja llegar.</p><p>Por eso quiero trabajar en inteligencia artificial para la educación.</p></div></article>
<article><h2>Los valores los ponen personas</h2><div><p>Una inteligencia artificial no elige sus valores: alguien los eligió. Conviene saber quién, con qué interés y quién puede reclamarle.</p></div></article>
<article><h2>Refutar acerca a la verdad</h2><div><p>Lo aprendí de Popper y de los problemas de olimpiada. Una idea vale más después de que alguien intentó tumbarla en serio.</p></div></article>
<article><h2>El fracaso enseña con método</h2><div><p>Equivocarse no basta. Hay que medir, entender qué falló y tener a alguien con quien discutirlo.</p></div></article>
<article><h2>Dominas lo que puedes explicar</h2><div><p>Cuando no logro explicar algo con palabras simples, todavía no lo entiendo. Vuelvo a empezar desde ahí.</p></div></article>
</section>
<section class="verde"><h2>Preguntas que me sigo haciendo</h2><ul class="hechos"><li><b>¿Por qué usarías un tutor que te hace pensar, si otra IA te da la respuesta?</b><div><p>Es la pregunta más difícil para cualquiera que quiera hacer tecnología educativa.</p></div></li><li><b>¿Quién pagaría por una IA ética?</b><div><p>Una idea que nadie sostiene se apaga, por buena que sea.</p></div></li><li><b>¿Puede haber una ética universal para la IA?</b><div><p>¿Universal según quién? Me importa que la respuesta incluya a gente de lugares como el mío.</p></div></li></ul></section>
<section class="verde creo"><p>La inteligencia artificial debe potenciar las habilidades de las personas, no reemplazarlas.</p></section>'''

CONTACTO = cabeza('Contacto', 'Si trabajas en educación, robótica o ética de la inteligencia artificial, me gustará conversar.', 'avion') + f'''
<section>{hechos([
('LinkedIn', f'<p>{a(LINKEDIN, "Ariel Baldeón Macassi")}</p><p>Mi trayectoria y la mejor forma de escribirme.</p>'),
('GitHub', f'<p>{a(GITHUB, "ariwdev09")}</p><p>El código de mis proyectos.</p>'),
('Correo', f'<p>{a("mailto:arimibm09@gmail.com", "arimibm09@gmail.com")}</p>'),
('Páginas web', f'<p>{a(NINAKURU, "Ninakuru")}</p><p>Si buscas una página para tu negocio, escríbeme por ahí. También está en {a("https://www.instagram.com/ninakuruweb/", "Instagram")}.</p>')])}</section>'''

PAGINAS = {
 '': (f'{NOMBRE}', f'{NOMBRE}, estudiante peruano de La Oroya. Medalla de plata nacional en la ONEM 2023, finalista de Samsung Solve for Tomorrow 2026 con ParaBot y egresado del COAR Lima.', INICIO),
 'logros': (f'Logros de {NOMBRE}', 'Medalla de plata en la ONEM 2023, finalista de Samsung Solve for Tomorrow 2026 y otros resultados de Ariel Baldeón Macassi, con sus fuentes.', LOGROS),
 'logros/fotos': ('Fotos de Ariel Baldeón Macassi', 'Ariel Baldeón Macassi en la final de Samsung Solve for Tomorrow, ante la presidenta del Perú y en la olimpiada de la UNI.', FOTOS),
 'proyectos': ('Proyectos de Ariel Baldeón Macassi', 'ParaBot, robot para deporte adaptado; Nadir, asistente de voz; Trascendencia, plataforma de cuidadores, y otros proyectos de Ariel Baldeón Macassi.', PROYECTOS),
 'proyectos/parabot': ('ParaBot, de Ariel Baldeón Macassi y su equipo', 'ParaBot, robot para deporte adaptado, finalista nacional de Samsung Solve for Tomorrow 2026.', PARABOT),
 'proyectos/nadir': ('Nadir, asistente de voz de Ariel Baldeón Macassi', 'Conversa con Nadir, el asistente de voz con IA de Ariel Baldeón Macassi que hace pensar antes de responder.', NADIR),
 'proyectos/paginas-web': ('Páginas web de Ariel Baldeón Macassi', 'Páginas web hechas por Ariel Baldeón Macassi en Ninakuru, su taller.', WEB),
 'proyectos/frenado-regenerativo': ('Frenado regenerativo, experimento de Ariel Baldeón Macassi', 'Experimento de Ariel Baldeón Macassi con Arduino: cuánta energía devuelve un motor al frenar.', FRENADO),
 'estudios': ('Estudios e investigación de Ariel Baldeón Macassi', 'COAR Lima, Bachillerato Internacional e investigaciones de Ariel Baldeón Macassi en física, matemática y sociedad digital.', ESTUDIOS),
 'trabajos': ('Trabajos de Ariel Baldeón Macassi', 'Investigaciones de Ariel Baldeón Macassi en física, matemática, sociedad digital, teoría del conocimiento e historia, en PDF.', ESCRITOS_PAGINA),
 'pasatiempos': ('Pasatiempos de Ariel Baldeón Macassi', 'Bailar, leer, entrenar, escuchar música y discutir ideas: los pasatiempos de Ariel Baldeón Macassi.', PASATIEMPOS),
 'ideas': ('Ideas de Ariel Baldeón Macassi', 'Ariel Baldeón Macassi escribe sobre inteligencia artificial, educación, ética y conocimiento.', IDEAS),
 'contacto': ('Contacto de Ariel Baldeón Macassi', 'LinkedIn, GitHub y correo de Ariel Miguel Aldo Baldeón Macassi.', CONTACTO)}

PERSONA = {'@type': 'Person', '@id': URL + '#ariel', 'name': NOMBRE, 'alternateName': ['Ariel Baldeón Macassi', 'Ariel Baldeón', 'ariwdev09'],
 'givenName': 'Ariel Miguel Aldo', 'familyName': 'Baldeón Macassi', 'url': URL, 'image': FOTO, 'nationality': {'@type': 'Country', 'name': 'Perú'},
 'birthPlace': {'@type': 'Place', 'name': 'La Oroya, Junín, Perú'},
 'description': 'Estudiante peruano interesado en inteligencia artificial, robótica asistiva y matemática.',
 'alumniOf': [{'@type': 'HighSchool', 'name': 'Colegio Mayor Secundario Presidente del Perú - COAR Lima'}, {'@type': 'HighSchool', 'name': 'I.E. José Gálvez Barrenechea'}],
 'award': ['Medalla de plata, XIX Olimpiada Nacional Escolar de Matemática (ONEM 2023)', 'Finalista nacional, Samsung Solve for Tomorrow 2026 (ParaBot, en equipo)', 'Medalla de plata, etapa regional Junín, I CONEMATE 2023'],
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
<meta property="og:image" content="{URL}img/portada.jpg?v=10">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/icono.svg?v=10" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..800&display=swap">
<link rel="stylesheet" href="/estilo.css?v=10">
<script type="application/ld+json">{json.dumps(datos, ensure_ascii=False)}</script>
{'<script>' + {'': VIEJOS, **MUDADO}[ruta] + '</script>' if not ruta or ruta in MUDADO else ''}
<script type="module" src="/js/luces.js?v=10"></script>
<script type="module" src="/js/escenas.js?v=10"></script>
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
