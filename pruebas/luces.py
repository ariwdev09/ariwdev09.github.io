"""Convierte fotos y dibujos en nubes de luces para la portada. Uso: python pruebas/luces.py FOTO_ROBOT CAPTURA_WEB
Guarda datos/FIGURA.bin: N puntos con x, y, z (int16) y luego r, g, b (uint8)."""
import sys, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
RAIZ = pathlib.Path(__file__).parent.parent; N = 8500; az = np.random.default_rng(9)
def puntos(im, peso, fondo=.25, prof=None):
    """Elige N puntos con probabilidad según peso y los centra entre -1 y 1 (y hacia arriba)."""
    h, w = peso.shape; i = az.choice(h * w, N, p=(peso / peso.sum()).ravel(), replace=(peso > 0).sum() < N); y, x = np.divmod(i, w); c = np.asarray(im.convert('RGB'), float)[y, x]
    x = x + az.random(N) - .5; y = y + az.random(N) - .5; e = max(w, h) / 2; z = az.normal(0, fondo * .25, N) if prof is None else prof(x / w, y / h) + az.normal(0, .015, N)
    c = c * np.maximum(1, 190 / np.maximum(c.max(1), 1))[:, None]; return np.stack([(x - w / 2) / e, -(y - h / 2) / e, z], 1), np.clip(c, 0, 255)
def bordes(im): return np.asarray(im.convert('L').filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(1)), float) / 255
def mascara(t, pol):
    m = Image.new('L', t, 0); [ImageDraw.Draw(m).polygon(p, fill=255) for p in pol]; return np.asarray(m) > 0
def fuente(t): return ImageFont.truetype('arialbd.ttf', t)
def robot(ruta):
    im = Image.open(ruta).convert('RGB'); m = mascara(im.size, [[(40, 745), (110, 560), (262, 495), (385, 545), (385, 340), (310, 330), (308, 238), (380, 200), (385, 145), (418, 145), (420, 190), (497, 165), (497, 82), (538, 82), (538, 170), (640, 150), (660, 215), (750, 215), (775, 200), (775, 150), (1000, 98), (1025, 108), (1018, 800), (930, 800), (930, 745), (690, 815), (520, 850), (430, 870), (430, 935), (310, 955), (290, 830), (180, 860), (60, 800)]])
    a = np.asarray(im, float); r, g, b = a[..., 0], a[..., 1], a[..., 2]; sat = (a.max(2) - a.min(2)) / 255
    azul = (b > r + 60) & (g > 85); amarillo = (r > 150) & (b < 110) & (g > 110); claro = (a.min(2) > 175); e = bordes(im)
    hueco = mascara(im.size, [[(800, 170), (995, 130), (960, 470), (800, 560)]]); w = np.where(m, .03 + e * 1.6 + azul * .55 + amarillo * 1.5 + claro * e * 2, 0); w[hueco & ~(e > .22)] *= .05
    return puntos(im, np.maximum(w, 0), .3)
def medalla():
    T = 900; im = Image.new('RGB', (T, T)); d = ImageDraw.Draw(im); c = T // 2
    d.polygon([(250, 0), (390, 0), (530, 330), (390, 390)], fill='#c8102e'); d.polygon([(650, 0), (510, 0), (370, 330), (510, 390)], fill='#d9152f'); d.polygon([(297, 0), (343, 0), (483, 350), (437, 370)], fill='#ffffff'); d.polygon([(603, 0), (557, 0), (417, 350), (463, 370)], fill='#ffffff')
    d.ellipse([c - 268, 340, c + 268, 876], fill='#e9f0f4'); d.ellipse([c - 238, 370, c + 238, 846], fill='#5f7680'); d.ellipse([c - 226, 382, c + 226, 834], fill='#6d818a')
    d.text((c, 565), 'ONEM', font=fuente(158), fill='#ffffff', anchor='mm'); d.text((c, 712), '2023', font=fuente(124), fill='#ffffff', anchor='mm'); l = np.asarray(im.convert('L'), float) / 255; a = np.asarray(im, float); rojo = (a[..., 0] > 150) & (a[..., 1] < 60)
    return puntos(im, l ** 5 + .035 * (l > .05) + bordes(im) * .35 * (l > .05) + rojo * .5, .12)
def nadir():
    T = 900; im = Image.new('RGB', (T, T)); d = ImageDraw.Draw(im); c = 450
    def aro(r, g, col, tr=[(0, 360)]): [d.arc([c - r, c - r, c + r, c + r], a, b, fill=col, width=g) for a, b in tr]
    aro(430, 16, '#ff6b6b', [(10, 60), (100, 150), (190, 240), (280, 330)]); aro(372, 6, '#53d8ff'); aro(300, 14, '#9d8bff', [(k, k + 6) for k in range(0, 360, 12)]); aro(228, 18, '#53d8ff', [(30, 110), (150, 230), (270, 350)])
    hexa = lambda r: [(c + r * np.sin(np.pi / 3 * k), c - r * np.cos(np.pi / 3 * k)) for k in range(7)]
    d.line(hexa(150), fill='#ffffff', width=15); d.line(hexa(92), fill='#53d8ff', width=9); [d.ellipse([x - 20, y - 20, x + 20, y + 20], fill='#5dffb0') for x, y in [(c + 372 * np.sin(k * np.pi / 3), c - 372 * np.cos(k * np.pi / 3)) for k in range(6)]]
    d.text((c, c), 'NADIR', font=fuente(44), fill='#ffffff', anchor='mm'); l = np.asarray(im.convert('L'), float) / 255
    return puntos(im, (l > .05) * (.4 + l), .1, lambda x, y: .34 * (np.hypot(x - .5, y - .5) - .25))
def web(ruta):
    cap = Image.open(ruta).convert('RGB').resize((1000, 625)); im = Image.new('RGB', (1040, 720)); d = ImageDraw.Draw(im); im.paste(cap, (20, 75)); m = np.asarray(im.convert('L'), float) / 255; w = m ** 1.5 * .9 + bordes(im) * 1.3
    d.rounded_rectangle([4, 4, 1035, 715], 22, outline='#ffc48a', width=9); d.line([(8, 72), (1032, 72)], fill='#ffc48a', width=5)
    for x, k in ((42, '#ff6b6b'), (82, '#ffc48a'), (122, '#5dffb0')): d.ellipse([x - 13, 26, x + 13, 52], fill=k)
    n = np.asarray(im.convert('L'), float) / 255; marco = np.zeros_like(n, bool); marco[:75] = marco[:, :16] = marco[-14:] = marco[:, -16:] = True; w = np.where(marco, (n > .15) * 1.5, w); return puntos(im, w, .06)
def lienzo(): im = Image.new('RGB', (900, 900)); return im, ImageDraw.Draw(im)
def suma(im, fino=.1): l = np.asarray(im.convert('L'), float) / 255; return puntos(im, (l > .05) * (.35 + l), fino)
def onda():
    im, d = lienzo(); d.rounded_rectangle([20, 130, 880, 770], 40, outline='#ffc48a', width=14)
    for k in range(1, 8): d.line([(20 + k * 107, 150), (20 + k * 107, 750)], fill='#1f5a52', width=4)
    for k in range(1, 6): d.line([(40, 130 + k * 107), (860, 130 + k * 107)], fill='#1f5a52', width=4)
    d.line([(60 + a * 2, 450 - 270 * np.exp(-a / 130) * np.cos(a / 17)) for a in range(390)], fill='#7dffcf', width=17); return suma(im)
def foco():
    im, d = lienzo(); d.arc([200, 60, 700, 560], 140, 400, fill='#ffd98a', width=20); d.line([(258, 470), (350, 610), (350, 680)], fill='#ffd98a', width=20); d.line([(642, 470), (550, 610), (550, 680)], fill='#ffd98a', width=20)
    d.line([(400, 670), (380, 400), (420, 350), (450, 420), (480, 350), (520, 400), (500, 670)], fill='#ff9a5c', width=15)
    for y in (715, 760, 805): d.line([(355, y), (545, y - 14)], fill='#cfe3dd', width=20)
    for k in range(-3, 4): u = np.pi / 2 + k * .5; d.line([(450 + 320 * np.cos(u), 310 - 320 * np.sin(u)), (450 + 400 * np.cos(u), 310 - 400 * np.sin(u))], fill='#7dffcf', width=12)
    return suma(im, .2)
def avion():
    im, d = lienzo(); d.line([(60, 430), (850, 90), (610, 790), (400, 560), (60, 430)], fill='#f4f7f5', width=17, joint='curve'); d.line([(850, 90), (400, 560), (395, 780), (490, 650)], fill='#7dffcf', width=14)
    d.arc([-300, 480, 330, 1000], 270, 350, fill='#ffc48a', width=9); return suma(im, .3)
def baila():
    im, d = lienzo(); T = dict(fill='#f4f7f5', joint='curve'); d.arc([90, 120, 830, 860], 200, 330, fill='#ffc48a', width=10); d.arc([150, 220, 780, 900], 20, 130, fill='#7dffcf', width=10); d.ellipse([412, 62, 528, 188], fill='#ffd98a')
    for l, g in (([(462, 215), (430, 440)], 84), ([(465, 235), (610, 190), (700, 50)], 38), ([(455, 235), (300, 300), (190, 200)], 38)): d.line(l, width=g, **T)
    for l in ([(440, 440), (520, 620), (440, 820), (520, 836)], [(420, 440), (240, 510), (150, 690), (90, 660)]): d.line(l, width=50, fill='#53b8d8', joint='curve')
    return suma(im, .3)
def libro():
    im, d = lienzo()
    for s in (-1, 1):
        x = lambda v: 450 + s * v; d.polygon([(x(8), 300), (x(150), 235), (x(400), 270), (x(400), 700), (x(150), 660), (x(8), 730)], outline='#f4f7f5', width=16)
        for k in range(6): d.line([(x(55), 372 + k * 56), (x(150), 330 + k * 56), (x(345 - 60 * (k % 3)), 352 + k * 56)], fill='#7dffcf', width=9)
    for k in range(-3, 4): d.line([(450 + k * 60, 190 - 14 * (3 - abs(k))), (450 + k * 105, 60 - 20 * (3 - abs(k)))], fill='#ffc48a', width=11)
    return suma(im, .2)
def pesa():
    im, d = lienzo(); d.line([(150, 640), (750, 260)], fill='#cfe3dd', width=40)
    for t, g, c in ((.12, 200, '#ffc48a'), (.22, 260, '#ff9a5c'), (.78, 260, '#ff9a5c'), (.88, 200, '#ffc48a')):
        x, y = 60 + 780 * t, 697 - 494 * t; n = np.array([494, 780]) / 923 * g / 1; d.line([(x - n[0], y - n[1]), (x + n[0], y + n[1])], fill=c, width=62)
    return suma(im, .25)
def nota():
    im, d = lienzo(); d.ellipse([150, 610, 350, 780], fill='#ffc48a'); d.ellipse([560, 530, 760, 700], fill='#ffc48a'); d.line([(335, 690), (335, 190)], fill='#f4f7f5', width=28); d.line([(745, 610), (745, 110)], fill='#f4f7f5', width=28); d.polygon([(321, 180), (759, 100), (759, 215), (321, 295)], fill='#f4f7f5')
    for k in range(3): d.arc([-10 - k * 45, 330 - k * 45, 130 + k * 45, 470 + k * 45], 300, 60, fill='#7dffcf', width=11)
    return suma(im, .2)
def charla():
    im, d = lienzo(); d.rounded_rectangle([40, 90, 590, 430], 70, outline='#ffc48a', width=20); d.line([(150, 430), (120, 540), (260, 430)], fill='#ffc48a', width=20, joint='curve'); d.rounded_rectangle([310, 480, 860, 780], 70, outline='#7dffcf', width=20); d.line([(740, 780), (780, 880), (630, 780)], fill='#7dffcf', width=20, joint='curve')
    d.text((315, 262), '¿Y si no?', font=fuente(112), fill='#f4f7f5', anchor='mm'); d.text((585, 632), 'A ver...', font=fuente(112), fill='#f4f7f5', anchor='mm'); return suma(im, .15)
FIG = {'robot': robot(sys.argv[1]), 'medalla': medalla(), 'nadir': nadir(), 'web': web(sys.argv[2]), 'onda': onda(), 'foco': foco(), 'avion': avion(), 'baila': baila(), 'libro': libro(), 'pesa': pesa(), 'nota': nota(), 'charla': charla()}
for n, (p, c) in FIG.items(): o = az.permutation(N); (RAIZ / 'datos' / f'{n}.bin').write_bytes((np.clip(p[o], -1.2, 1.2) * 27000).astype('<i2').tobytes() + c[o].astype('u1').tobytes())
if len(sys.argv) > 3:
    v = Image.new('RGB', (3600, 300), '#07181a')
    for k, (p, c) in enumerate(FIG.values()):
        for (x, y, z), q in zip(p, c): v.putpixel((min(3599, max(0, int(k * 300 + 150 + x * 140))), min(299, max(0, int(150 - y * 140)))), tuple(int(t) for t in q))
    v.save(sys.argv[3])
print(*FIG)
