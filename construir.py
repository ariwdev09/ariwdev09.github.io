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
MENU = [('logros', 'Logros'), ('proyectos', 'Proyectos'), ('estudios', 'Estudios'), ('ideas', 'Ideas'), ('contacto', 'Contacto')]

def a(url, texto): return f'<a href="{url}">{texto}</a>'
def hechos(filas): return '<ul class="hechos">' + ''.join(f'<li><b>{b}</b><div>{t}</div></li>' for b, t in filas) + '</ul>'
def cabeza(t, p): return f'<div class="cabeza"><h1>{t}</h1><p>{p}</p></div>'

INICIO = f'''<section class="portada"><canvas id="cerros" aria-hidden="true"></canvas><div>
<h1><span>Ariel Miguel Aldo </span><span>Baldeón Macassi</span></h1><p>Nací en La Oroya, a 3.700 metros. Hago robots, resuelvo problemas de matemática y me pregunto qué debería hacer la inteligencia artificial por las personas.</p></div></section>
<section class="dos"><img class="foto" src="/img/ariel-miguel-aldo-baldeon-macassi.webp" width="800" height="999" alt="{NOMBRE}">
<div><h2>Quién soy</h2>
<p>Soy {NOMBRE}, estudiante peruano nacido en La Oroya, Junín. Casi todos me dicen Ariel Baldeón.</p>
<p>Empecé por la matemática. En 2023, cuando estudiaba en el colegio José Gálvez Barrenechea, gané la medalla de plata en la etapa nacional de la ONEM. En 2024 entré al COAR Lima, el Colegio Mayor Secundario Presidente del Perú, donde cursé el Programa del Diploma del Bachillerato Internacional.</p>
<p>Ahí llegué a la robótica. Con mi equipo hice ParaBot, un robot para deporte adaptado con el que fuimos uno de los cinco finalistas de Samsung Solve for Tomorrow 2026 en el Perú.</p>
<p>Ahora programo en Python, C++ y JavaScript, y quiero especializarme en inteligencia artificial. Me interesa una en particular: la que ayuda a una persona a pensar mejor en lugar de pensar por ella.</p></div></section>
<section class="blanco"><h2>De La Oroya a hoy</h2>{hechos([
('2023', '<p>Medalla de plata en la XIX ONEM, etapa nacional, y medalla de plata en la etapa regional de Junín del I CONEMATE.</p>'),
('2024', '<p>Entro al COAR Lima. Participo en la semifinal del 38.º Campeonato Internacional de Juegos Matemáticos y Lógicos, sede Junín.</p>'),
('2025', '<p>Empiezo el Bachillerato Internacional. Compito en la semifinal del 39.º Campeonato con el equipo COAR Golden Team. Termino un curso de C/C++ para el microcontrolador ESP32.</p>'),
('2026', '<p>Segundo puesto de Lima Metropolitana en la olimpiada de la UNI por sus 150 años. Llego con ParaBot a la final nacional de Solve for Tomorrow. Construyo Nadir, mi asistente de voz. Termino el colegio y abro Ninakuru, mi taller de páginas web.</p>')])}</section>
<section class="verde"><h2>Lo que creo</h2><p style="font-size:clamp(1.4rem,2.8vw,2.3rem);line-height:1.3;font-weight:600;max-width:32ch">La inteligencia artificial debe potenciar las habilidades de las personas, no reemplazarlas.</p></section>'''

LOGROS = cabeza('Logros', 'Cada resultado con su fuente. Si un logro todavía no tiene un enlace público, lo digo.') + f'''
<section>{hechos([
('Medalla de plata nacional en la ONEM<br>2023', f'<p>Olimpiada Nacional Escolar de Matemática, edición XIX. Segundo orden de mérito en la etapa nacional, nivel 1, categoría Alfa. Representé a Junín con el colegio José Gálvez Barrenechea.</p><p>{a(MINEDU, "Resultados oficiales del Ministerio de Educación (PDF)")}<br>{a(DREJ, "Clasificados de Junín, nota de la Dirección Regional de Educación")}</p>'),
('Finalista de Samsung Solve for Tomorrow<br>2026', f'<p>ParaBot fue uno de los cinco proyectos finalistas del Perú. Lo hicimos en equipo, en el COAR Lima.</p><p>{a(SAMSUNG, "Anuncio de Samsung Perú")}<br>{a(ANDINA, "Nota de la agencia Andina")}<br>{a("https://www.solvefortomorrowperu.com/", "Proyectos finalistas en la web del concurso")}</p>'),
('Medalla de plata regional en el CONEMATE<br>2023', f'<p>Primer Concurso Nacional Escolar de Matemática. Segundo puesto de la sede Junín en segundo de secundaria, y clasificado a la etapa nacional.</p><p>{a(CONEMATE, "Resultados de la sede Junín")}</p>'),
('Semifinales del Campeonato de Juegos Matemáticos y Lógicos<br>2024 y 2025', '<p>Participé en la edición 38 por Junín y en la 39 por Lima Metropolitana, en la categoría C2.</p><p>' + a('https://grupo-mate.com/38-campeonato-2-sede5-c2/', 'Lista de la edición 38') + '<br>' + a('https://grupo-mate.com/39-campeonato-2-sede8-c2/', 'Lista de la edición 39') + '</p>')])}</section>
<section class="blanco"><h2>Aún sin enlace público</h2>{hechos([
('Olimpiada de la UNI<br>2026', '<p>Segundo puesto de Lima Metropolitana en la olimpiada de matemática que organizó la Universidad Nacional de Ingeniería por sus 150 años.</p>'),
('Presentación ante autoridades<br>2026', '<p>Presentamos nuestro trabajo de robótica ante la presidenta de la República, el ministro de Educación y la viceministra. Salió dos veces en televisión.</p>'),
('Canguro Matemático', '<p>Participaciones destacadas.</p>'),
('Club de Matemática del COAR Lima', '<p>Fui delegado del club y di mentoría en el COAR Math Project.</p>')])}</section>
<section class="verde dos"><div><h2>Te dejo un problema</h2><p>Cada ventana que tocas cambia también a sus vecinas de arriba, abajo y los costados. Enciende las nueve.</p><p>Siempre se puede en cuatro toques o menos. Lo que me gusta de la matemática es eso: saber que la salida existe antes de encontrarla.</p></div>
<div id="edificio"><div id="ventanas" role="group" aria-label="Juego de las nueve ventanas"></div><p id="marcador" aria-live="polite"></p><button type="button" id="otra">Otro problema</button></div></section>'''

PROYECTOS = cabeza('Proyectos', 'Robots, programas y experimentos. Los que hice en equipo lo dicen, y también lo que todavía les falta.') + f'''
<section class="dos blanco" id="parabot"><div><h2>ParaBot</h2>
<p>Un robot para que deportistas con discapacidad entrenen con más autonomía. Lo hicimos en equipo en el COAR Lima y llegó a la final nacional de Samsung Solve for Tomorrow 2026.</p>
<p><strong>Módulo Liebre.</strong> Guía a un corredor ciego por una línea de la pista. El corredor se sujeta de un asta y el robot mide el tiempo, la distancia y la velocidad.</p>
<p><strong>Lanzador adaptativo.</strong> Recoge la pelota, la eleva, apunta y la lanza a una persona en silla de ruedas.</p>
<p>Usa un Arduino Mega y se maneja por Bluetooth desde una página web. Si se pierde la señal, se detiene solo. El reconocimiento del corredor con cámara sigue pendiente.</p>
<p>{a('https://ariwdev09.github.io/parabot-app/', 'Abrir la app que lo maneja')}<br>{a('https://github.com/ariwdev09/parabot-app', 'Ver el código de la app')}</p></div>
<figure class="escena"><canvas id="pista" aria-hidden="true"></canvas><figcaption>El robot sigue la línea y el corredor sigue al robot. Mueve el dedo o el cursor para doblar la pista.</figcaption></figure></section>
<section class="dos noche" id="nadir"><div><h2>Nadir</h2>
<p>Mi asistente de voz. Lee mi agenda, planifica el día, me hace repasar lo que estudio y me lee libros en voz alta. Funciona en la laptop, la tablet y el celular.</p>
<p>Lo construí en Python y JavaScript, con Claude como cerebro. Tiene una regla: no envía, gasta ni guarda nada sin avisarme.</p></div>
<div><canvas id="onda" aria-hidden="true"></canvas><p id="dice" aria-live="polite">Te escucho.</p><div id="dile"><button type="button" data-r="agenda">¿Qué me toca hoy?</button><button type="button" data-r="animo">No tengo ganas</button><button type="button" data-r="dormir">Un rato más</button></div><p>Respuestas de ejemplo.</p></div></section>
<section><h2>Más cosas que hice</h2>{hechos([
('LlamaSabIA', '<p>Una aplicación de escritorio para aprender con inteligencia artificial en lugares sin internet. Trae cursos, pruebas y un asistente que corre en la propia computadora, incluso desde un USB. Participé como parte del equipo.</p>'),
('Trascendencia', '<p>Una plataforma para que las familias encuentren cuidadores de adultos mayores. Está en etapa de investigación, con un prototipo que usa datos de prueba.</p>'),
('Enerpazo', '<p>Una baldosa que produce electricidad cuando alguien la pisa, con sensores piezoeléctricos. La idea es aprovechar el paso de la gente en lugares concurridos.</p>'),
('Frenado regenerativo', '<p>Un experimento con Arduino para medir cuánta energía se recupera al frenar un motor. Fue mi monografía de Física.</p>'),
('Ninakuru', f'<p>Mi taller de páginas web. El nombre significa luciérnaga en quechua. {a(NINAKURU, "Entrar a Ninakuru")}</p>'),
('Forever Gym', f'<p>La página de un gimnasio de La Oroya, con una cuenta donde cada socio ve su rutina. {a("https://forevergymoroya.com", "Visitar forevergymoroya.com")}</p>'),
('Cuentas de casa', f'<p>Una app de gastos familiares que funciona sin internet. {a("https://github.com/ariwdev09/cuentas-casa", "Ver el código")}</p>')])}</section>
<section class="verde"><h2>Cómo construyo</h2><p>Programo con ayuda de inteligencia artificial, sobre todo de Claude. Yo decido qué se hace, lo pruebo y respondo por el resultado. También quiero saber hacerlo sin ella, para entender lo que firmo.</p></section>'''

ESTUDIOS = cabeza('Estudios', 'Dónde estudié, qué investigué y con qué trabajo.') + f'''
<section>{hechos([
('COAR Lima<br>2024 a 2026', '<p>Colegio Mayor Secundario Presidente del Perú, el colegio público de alto rendimiento de Lima. Fui delegado del Club de Matemática.</p>'),
('Bachillerato Internacional<br>2025 a 2026', '<p>Cursé el Programa del Diploma, con Matemática: Análisis y Enfoques en nivel superior, Física, Historia, Sociedad Digital y Teoría del Conocimiento.</p>'),
('José Gálvez Barrenechea', '<p>El colegio de la provincia de Yauli, en Junín, con el que fui a mis primeras olimpiadas nacionales.</p>'),
('C/C++ para ESP32<br>2025', '<p>Curso de programación de microcontroladores, en LatinCode.</p>'),
('CS50P', '<p>Curso de Python de la Universidad de Harvard. En curso.</p>')])}</section>
<section class="blanco"><h2>Lo que investigué</h2>{hechos([
('Física', '<p>¿Cómo cambia la energía que recupera un motor al frenar según el ciclo de trabajo de la señal PWM? Armé el experimento con Arduino y medí un motor de corriente continua.</p>'),
('Sociedad Digital', '<p>Los asistentes de código con inteligencia artificial pueden convertir al programador en alguien que solo valida. Estudié qué autonomía pierde y qué gana.</p>'),
('Matemática', '<p>Modelé un circuito RLC con la transformada de Laplace.</p>'),
('Teoría del Conocimiento', '<p>¿Hasta qué punto el fracaso es esencial para producir conocimiento? Un ensayo con Popper, Kuhn y Lakatos.</p>'),
('Historia', '<p>Las operaciones soviéticas y el cerco del Sexto Ejército alemán en Stalingrado.</p>')])}</section>
<section><h2>Con qué trabajo</h2>{hechos([
('Programación', '<p>Python, C y C++, JavaScript, HTML y CSS. Git y GitHub.</p>'),
('Electrónica', '<p>Arduino, ESP32, sensores, control de motores, Bluetooth y simulación en Multisim.</p>'),
('Matemática', '<p>Problemas de olimpiada, lógica, conjuntos y ecuaciones diferenciales.</p>'),
('Lo que aprendo ahora', '<p>Matemática discreta, programación competitiva y redes neuronales desde cero.</p>')])}</section>'''

IDEAS = cabeza('Ideas', 'Lo que pienso hoy. Si me das un buen argumento en contra, lo cambio.') + '''
<section class="ideas">
<article><h2>La IA debe hacerte más capaz</h2><div><p>Si una herramienta resuelve todo por ti, terminas con la respuesta y sin la habilidad. Me interesa la otra clase de herramienta: la que te hace una pregunta mejor y te deja llegar.</p><p>Por eso quiero trabajar en inteligencia artificial para la educación.</p></div></article>
<article><h2>Los valores los ponen personas</h2><div><p>Una inteligencia artificial no elige sus valores: alguien los eligió. Conviene saber quién, con qué interés y quién puede reclamarle.</p></div></article>
<article><h2>Refutar acerca a la verdad</h2><div><p>Lo aprendí de Popper y de los problemas de olimpiada. Una idea vale más después de que alguien intentó tumbarla en serio.</p></div></article>
<article><h2>El fracaso enseña con método</h2><div><p>Equivocarse no basta. Hay que medir, entender qué falló y tener a alguien con quien discutirlo.</p></div></article>
<article><h2>Dominas lo que puedes explicar</h2><div><p>Cuando no logro explicar algo con palabras simples, todavía no lo entiendo. Vuelvo a empezar desde ahí.</p></div></article>
</section>
<section class="verde"><h2>Preguntas que me sigo haciendo</h2><ul class="hechos"><li><b>¿Por qué usarías un tutor que te hace pensar, si otra IA te da la respuesta?</b><div><p>Es la pregunta más difícil para cualquiera que quiera hacer tecnología educativa.</p></div></li><li><b>¿Quién pagaría por una IA ética?</b><div><p>Una idea que nadie sostiene se apaga, por buena que sea.</p></div></li><li><b>¿Puede haber una ética universal para la IA?</b><div><p>¿Universal según quién? Me importa que la respuesta incluya a gente de lugares como el mío.</p></div></li></ul></section>
<section><h2>Fuera de la pantalla</h2><p>Leo filosofía y poesía: Vallejo, Benedetti, Juan Gonzalo Rose. Me gusta bailar, entreno y converso mejor cuando alguien no está de acuerdo conmigo.</p></section>'''

CONTACTO = cabeza('Contacto', 'Si trabajas en educación, robótica o ética de la inteligencia artificial, me gustará conversar.') + f'''
<section>{hechos([
('LinkedIn', f'<p>{a(LINKEDIN, "Ariel Baldeón Macassi")}</p><p>Mi trayectoria y la mejor forma de escribirme.</p>'),
('GitHub', f'<p>{a(GITHUB, "ariwdev09")}</p><p>El código de mis proyectos.</p>'),
('Correo', f'<p>{a("mailto:arimibm09@gmail.com", "arimibm09@gmail.com")}</p>'),
('Páginas web', f'<p>{a(NINAKURU, "Ninakuru")}</p><p>Si buscas una página para tu negocio, escríbeme por ahí. También está en {a("https://www.instagram.com/ninakuruweb/", "Instagram")}.</p>')])}</section>'''

PAGINAS = {
 '': (f'{NOMBRE}', f'{NOMBRE}, estudiante peruano de La Oroya. Medalla de plata nacional en la ONEM 2023, finalista de Samsung Solve for Tomorrow 2026 con ParaBot y egresado del COAR Lima.', INICIO),
 'logros': (f'Logros de {NOMBRE}', 'Medalla de plata en la ONEM 2023, finalista de Samsung Solve for Tomorrow 2026 y otros resultados de Ariel Baldeón Macassi, con sus fuentes.', LOGROS),
 'proyectos': ('Proyectos de Ariel Baldeón Macassi', 'ParaBot, robot para deporte adaptado; Nadir, asistente de voz; Trascendencia, plataforma de cuidadores Enerpazo y otros proyectos de Ariel Baldeón Macassi.', PROYECTOS),
 'estudios': ('Estudios e investigación de Ariel Baldeón Macassi', 'COAR Lima, Bachillerato Internacional e investigaciones de Ariel Baldeón Macassi en física, matemática y sociedad digital.', ESTUDIOS),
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
VIEJOS = "const v=location.hash.slice(1),n=new URLSearchParams(location.search).get('negocio');if(n||['ejemplos','planes','servicio','tuyo','dorado','rooftop','oxone','sanmiguel','forever'].includes(v))location.replace('https://ninakuru.github.io/'+(n?'?negocio='+encodeURIComponent(n):''));else if(v==='contacto')location.replace('/contacto/')"

for ruta, (titulo, desc, cuerpo) in PAGINAS.items():
    url = URL + (ruta + '/' if ruta else '')
    datos = {'@context': 'https://schema.org', '@graph': [{'@type': 'ProfilePage' if not ruta else 'WebPage', '@id': url, 'url': url, 'name': titulo, 'inLanguage': 'es', ('mainEntity' if not ruta else 'about'): {'@id': URL + '#ariel'}}, PERSONA]}
    menu = ''.join(f'<a href="/{r}/"{" aria-current=\"page\"" if r == ruta else ""}>{t}</a>' for r, t in MENU)
    html = f'''<!doctype html>
<html lang="es">
<head>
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
<meta property="og:image" content="{URL}img/portada.jpg?v=6">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/icono.svg?v=6" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..800&display=swap">
<link rel="stylesheet" href="/estilo.css?v=6">
<script type="application/ld+json">{json.dumps(datos, ensure_ascii=False)}</script>
{'<script>' + VIEJOS + '</script>' if not ruta else ''}
<script type="module" src="/js/escenas.js?v=6"></script>
</head>
<body>
<header class="barra"><a class="marca" href="/">Ariel Baldeón</a><nav aria-label="Secciones">{menu}</nav></header>
<main>{cuerpo}</main>
<footer><p>{NOMBRE}</p><a href="{LINKEDIN}" rel="me">LinkedIn</a><a href="{GITHUB}" rel="me">GitHub</a></footer>
</body>
</html>
'''
    d = RAIZ / ruta; d.mkdir(exist_ok=True); (d / 'index.html').write_text(html, encoding='utf8', newline='\n')
(RAIZ / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{URL}{r + "/" if r else ""}</loc><lastmod>2026-12-29</lastmod></url>' for r in PAGINAS) + '</urlset>\n', encoding='utf8', newline='\n')
print(len(PAGINAS), 'páginas')
