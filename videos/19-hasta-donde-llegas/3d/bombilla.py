#!/usr/bin/env python3
"""La bombilla con el valle dentro. Un PNG con transparencia por estado de luz.
   python3 bombilla.py ESCALA MUESTRAS CARPETA estado,estado...     estados: off, fil, l0, l1, l2, l3, todo"""
import sys; from base19 import *
random.seed(5); np.random.seed(5)
R_ = 1.0
# ---- vidrio: casi transparente de frente, espejo en los bordes
G = D.materials.new('vidrio'); G.use_nodes = True; nt = G.node_tree; nt.nodes.clear()
out = nt.nodes.new('ShaderNodeOutputMaterial'); mx = nt.nodes.new('ShaderNodeMixShader'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); gl = nt.nodes.new('ShaderNodeBsdfGlossy'); lw = nt.nodes.new('ShaderNodeLayerWeight'); rp = nt.nodes.new('ShaderNodeValToRGB')
gl.inputs['Roughness'].default_value = .03; gl.inputs['Color'].default_value = (.86, .93, 1, 1); tr.inputs[0].default_value = (.95, .97, 1, 1); lw.inputs[0].default_value = .5
e = rp.color_ramp.elements; e[0].position = 0; e[0].color = (.045,) * 3 + (1,); e[1].position = 1; e[1].color = (.95,) * 3 + (1,); m_ = e.new(.60); m_.color = (.13,) * 3 + (1,)
nt.links.new(lw.outputs['Facing'], rp.inputs[0]); nt.links.new(rp.outputs[0], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(gl.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
pf = [(max(.001, math.sin(a)), -math.cos(a)) for a in np.linspace(0, math.radians(141), 60)]           # esfera
r0, z0 = pf[-1]; rn, zn = .40, 1.34
for k in np.linspace(0, 1, 24)[1:]:                                                                  # cuello con curva suave
    b = lambda p0, p1, p2, p3: (1 - k) ** 3 * p0 + 3 * (1 - k) ** 2 * k * p1 + 3 * (1 - k) * k * k * p2 + k ** 3 * p3
    pf.append((b(r0, r0 - .16, rn, rn), b(z0, z0 + .13, zn - .26, zn)))
giro(pf, G, 128)
# ---- casquillo, portalámparas y cable
laton = mat('laton', lin('C9A25A'), .24, 1); grano(laton, 30, .05, .004); negro = mat('baquelita', (.012, .014, .03), .28, coat=.6); cable = mat('cable', AZ, .8, sheen=.4); grano(cable, 90, .6, .01)
th = [(.40, 1.30)]
for i in range(60): a = i / 59; th.append((.395 + .022 * math.sin(a * 5 * 2 * math.pi), 1.32 + .34 * a))
giro(th + [(.36, 1.68)], laton); giro([(.43, 1.60), (.46, 1.62), (.46, 2.02), (.43, 2.10), (.30, 2.20), (.13, 2.25), (.11, 2.40), (.0, 2.41)], negro); giro([(.465, 1.66), (.475, 1.67), (.475, 1.72), (.465, 1.73)], laton)
tubo([(0, 0, 2.3), (0, 0, 9)], .05, cable)
# ---- filamento
cristal = mat('vastago', (.35, .42, .6), .15, coat=1); hilo = mat('hilo', (.25, .24, .26), .3, 1); fil = mat('filamento', (.10, .08, .08), .5, ec=(1, .40, .08))
giro([(.17, 1.34), (.10, 1.22), (.065, 1.02), (.075, .96), (.0, .93)], cristal, 32)
for sg in (-1, 1): tubo([(sg * .04, 0, 1.2), (sg * .05, 0, .95), (sg * .13, 0, .80), (sg * .30, 0, .52)], .009, hilo)
N = 420; co = []
for i in range(N):
    a = i / (N - 1); x = -.30 + .60 * a; zc = .52 + .13 * abs(math.sin(a * 3 * math.pi)); f = a * 2 * math.pi * 46
    co.append((x, .022 * math.cos(f), zc + .022 * math.sin(f)))
tubo(co, .0062, fil, 2)
# ---- valle
P1, P2, P3 = (-.20, -.42), (.43, -.02), (-.22, .40)
cam_r = lambda p: np.array(p)
ctrl = [(.30, -.98), (.16, -.72), (-.02, -.60), (-.02, -.36), (.10, -.18), (.24, -.12), (.26, .06), (.10, .18), (-.02, .26), (-.05, .40), (.06, .60), (.12, .80), (.10, 1.0)]
def catmull(c, n=14):
    c = [np.array(q) for q in c]; c = [2 * c[0] - c[1]] + c + [2 * c[-1] - c[-2]]; o = []
    for i in range(1, len(c) - 2):
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5 * ((2 * c[i]) + (-c[i - 1] + c[i + 1]) * t + (2 * c[i - 1] - 5 * c[i] + 4 * c[i + 1] - c[i + 2]) * t ** 2 + (-c[i - 1] + 3 * c[i] - 3 * c[i + 1] + c[i + 2]) * t ** 3))
    return np.array(o + [c[-2]])
via = catmull(ctrl)
def h0(x, y):
    h = -.47 + .40 * max(0, (y + .75) / 1.6) ** 1.15
    h += .30 * math.exp(-((x + .62) ** 2 / .07 + (y - .55) ** 2 / .12)) + .40 * math.exp(-((x - .52) ** 2 / .10 + (y - .72) ** 2 / .07)) + .20 * math.exp(-((x - .05) ** 2 / .05 + (y - .92) ** 2 / .04))
    return h + .10 * noise.noise((x * 2.3, y * 2.3, 3.1))
def plano(x, y):                       # los pueblos y la carretera van en llano
    h = h0(x, y); 
    for (px, py), r in ((P1, .30), (P2, .25), (P3, .23)):
        d = math.hypot(x - px, (y - py)); k = max(0, 1 - d / r); k = k * k * (3 - 2 * k); h = h * (1 - min(1, 1.8 * k)) + h0(px, py) * min(1, 1.8 * k)
    return h
def H(x, y):
    d = np.hypot(via[:, 0] - x, via[:, 1] - y); i = int(d.argmin()); h = plano(x, y); k = max(0, 1 - max(0, d[i] - .022) / .07); k = k * k * (3 - 2 * k)
    h = h * (1 - k) + plano(*via[i]) * k
    if d[i] > .05: h += .012 * noise.noise((x * 11, y * 11, 1))
    return h
def enc(x, y):                          # encaja el terreno en la bola
    z = H(x, y); s = .972 * math.sqrt(max(.05, 1 - z * z)); return (x * s, y * s, z)
nieve = mat('nieve', (.80, .86, .95), .7, sheen=.2); grano(nieve, 45, .22, .012)
tierra = mat('tierra', lin('1B2350'), .9); grano(tierra, 9, .6, .05, (lin('1C2660'), lin('46559F')))
NR, NT = 110, 260; vs = [enc(0, 0)]; 
for i in range(1, NR + 1):
    for j in range(NT): a = 2 * math.pi * j / NT; vs.append(enc(i / NR * math.cos(a), i / NR * math.sin(a)))
fs = [(0, 1 + j, 1 + (j + 1) % NT) for j in range(NT)] + [(1 + (i - 1) * NT + j, 1 + i * NT + j, 1 + i * NT + (j + 1) % NT, 1 + (i - 1) * NT + (j + 1) % NT) for i in range(1, NR) for j in range(NT)]
malla(vs, fs, nieve)
borde = vs[-NT:]; cap = []                                                              # el corte de tierra, pegado al vidrio
for k in range(30):
    for (x, y, z) in borde:
        zz = z + (-.985 - z) * (k / 29) ** .8; r = .972 * math.sqrt(max(0, 1 - zz * zz)); a = math.atan2(y, x); cap.append((r * math.cos(a), r * math.sin(a), zz - (.0 if k else 0)))
malla(cap, [(i * NT + j, (i + 1) * NT + j, (i + 1) * NT + (j + 1) % NT, i * NT + (j + 1) % NT) for i in range(29) for j in range(NT)], tierra)
asf = mat('asfalto', (.035, .042, .085), .75); lin_ = mat('linea', (.75, .85, 1), .6, ec=CL, e=.25)
def cinta(pts, w0, w1, dz, M, saltos=None):
    q = [np.array(enc(*p)) for p in pts]; vv = []; ff = []
    for i, p in enumerate(q):
        d = q[min(i + 1, len(q) - 1)] - q[max(i - 1, 0)]; n = np.array((-d[1], d[0], 0)); n /= np.linalg.norm(n) + 1e-9
        vv += [tuple(p + n * w0 + (0, 0, dz)), tuple(p + n * w1 + (0, 0, dz))]
    ff = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(len(q) - 1) if not saltos or i % 2 == 0]; malla(vv, ff, M)
fino = catmull(ctrl, 22)
cinta(via, -.034, .034, .007, asf); cinta(fino, -.0025, .0025, .0095, lin_, True)
# ---- pueblos
cal = [mat('cal%d' % i, lin(c), .85) for i, c in enumerate(('E9E4DC', 'D9CDBB', 'C9D3E6', 'E4D6C4'))]; teja = mat('teja', lin('7A3A2C'), .8); marco = mat('marco', lin('20264F'), .6); nv2 = mat('nieve2', (.84, .89, .97), .65, sheen=.2)
pu = [Pueblo(str(i), cal, teja, nv2, marco) for i in range(3)]
def pon(p, lista, k):
    for x, y, a, f, h, r in lista: X = enc(x, y); p.casa(*X, a, f, h, r, k, (1, 1) if h < .09 else (2, 2) if h > .12 else (2, 1))
pon(pu[0], [(-.36, -.60, .15, .12, .085, .12), (-.16, -.66, .13, .11, .08, -.10), (-.50, -.45, .14, .12, .125, .3), (-.29, -.40, .14, .12, .085, -.05), (-.13, -.38, .12, .11, .125, -.15), (-.43, -.25, .14, .12, .085, .2), (-.14, -.20, .13, .11, .08, -.1)], 1.12)
X = enc(-.29, -.22); pu[0].torre(*X, .105, .30, .05, 1.1)
pon(pu[1], [(.42, -.18, .13, .11, .08, -.15), (.58, -.12, .13, .11, .12, -.3), (.39, -.02, .12, .11, .085, -.05), (.54, .05, .13, .11, .08, -.25), (.70, .02, .12, .10, .08, -.4), (.43, .14, .12, .10, .12, -.1)], 1.0)
pon(pu[2], [(-.20, .28, .12, .10, .08, .1), (-.36, .32, .12, .10, .12, .25), (-.14, .42, .11, .10, .08, 0), (-.30, .46, .12, .10, .08, .1), (-.46, .42, .11, .10, .08, .3)], .95)
X = enc(-.22, .50); pu[2].torre(*X, .08, .24, .05, 1.)
for p, l in ((pu[0], [(-.26, -.54, .9), (-.40, -.36, .6), (-.07, -.50, .7), (-.20, -.30, .6)]), (pu[1], [(.49, -.08, .7), (.33, -.08, .5), (.62, -.02, .5), (.49, .10, .4)]), (pu[2], [(-.28, .36, .6), (-.12, .34, .5), (-.40, .38, .4)])):
    for x, y, e in l: q = enc(x, y); p.farola(q[0], q[1], q[2] + .10, e * 2.4)
verde = mat('pino', lin('14313F'), .9); n = 0
while n < 95:
    x, y = random.uniform(-.95, .95), random.uniform(-.9, .95)
    if math.hypot(x, y) > .93 or min(math.hypot(x - a, y - b) for a, b in (P1, P2, P3)) < .27 or np.hypot(via[:, 0] - x, via[:, 1] - y).min() < .075: continue
    if y < -.3 and random.random() < .5: continue
    q = enc(x, y); pino(*q, random.uniform(.10, .19), verde, nv2); n += 1
# ---- luces
BG.inputs[0].default_value = (.05, .10, .34, 1); BG.inputs[1].default_value = .30
area((-3.2, 2.2, 3.4), (0, 0, 0), 2.2, 2.2, (.36, .52, 1), 105, False)                    # luna: contraluz azul
area((3.6, 1.6, 1.2), (0, 0, 0), .8, 3.4, (1, .52, .30), 34)                             # resto del atardecer, a la derecha
area((-3.0, -1.6, 1.0), (0, 0, .2), .5, 3.2, (.55, .72, 1), 26)                          # ventana alta, a la izquierda
area((0, -4, 4.5), (0, 0, .4), 3, 1.2, (.45, .60, 1), 13)
area((2.6, 3.2, -.6), (0, 0, 0), .7, 3, (.30, .42, 1), 60)                                # filo azul por detrás
area((-2.6, 3.2, -.6), (0, 0, 0), .7, 3, (.30, .42, 1), 60)
LF = punto((0, 0, .56), (1, .56, .22), 0, .10)
def estado(n):
    f, a, b, c = dict(off=(0, 0, 0, 0), fil=(.55, 1, .0, .0), l1=(0, 1, 0, 0), l2=(0, 1, 1, 0), l3=(0, 1, 1, 1), todo=(1, 1, 1, 1))[n]
    P(fil)['Emission Strength'].default_value = 24 * f; LF.data.energy = 13 * f
    for p, k in zip(pu, (a, b, c)): p.luz(k)
el_ = math.radians(19); dist = 12.5; T = Vector((0, 0, .36)); cam.lens = 70
mira(T + Vector((0, -dist * math.cos(el_), dist * math.sin(el_))), T)
if __name__ == '__main__':
    import time
    esc, spp, car, es = float(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4].split(','); os.makedirs(car, exist_ok=True)
    cfg(1600, 2000, int(100 * esc), spp); R = S.render; R.use_border = R.use_crop_to_border = True; R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = .19, .81, .17, 1.
    # el color se calcula sobre negro y la silueta aparte: al sumarlos en la página el vidrio queda limpio
    w = W.node_tree; lp = w.nodes.new('ShaderNodeLightPath'); b2 = w.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value = (0, 0, 0, 1); ms = w.nodes.new('ShaderNodeMixShader')
    w.links.new(lp.outputs['Is Camera Ray'], ms.inputs[0]); w.links.new(BG.outputs[0], ms.inputs[1]); w.links.new(b2.outputs[0], ms.inputs[2]); w.links.new(ms.outputs[0], w.nodes['World Output'].inputs[0])
    from bpy_extras.object_utils import world_to_camera_view as wv
    S.view_layers[0].update(); pr = lambda p, dz=0: (lambda q: (round((q.x - .19) / .62, 4), round((1 - q.y) / .83, 4)))(wv(S, CO, Vector(p) + Vector((0, 0, dz))))
    json.dump(dict(via=[pr(enc(*p), .01) for p in via], pueblos=[pr(enc(*p), .1) for p in (P1, P2, P3)]), open(f'{car}/via.json', 'w'))
    for n in es:
        t = time.time(); im = R.image_settings
        if n == 'silueta': R.film_transparent = True; im.file_format = 'PNG'; im.color_mode = 'RGBA'; S.cycles.samples = spp * 3; S.cycles.use_denoising = False; estado('off'); R.filepath = os.path.abspath(f'{car}/silueta_.png')
        else: R.film_transparent = False; S.cycles.samples = spp; S.cycles.use_denoising = True; im.file_format = 'JPEG'; im.quality = 96; estado(n); R.filepath = os.path.abspath(f'{car}/{n}.jpg')
        bpy.ops.render.render(write_still=True)
        if n == 'silueta':                                # la máscara del vidrio se alisa: el ruido solo está donde es casi transparente
            from PIL import Image; from scipy.ndimage import gaussian_filter, minimum_filter, maximum_filter
            A = np.asarray(Image.open(f'{car}/silueta_.png'))[..., 3].astype(float) / 255; sol = maximum_filter((A > .93).astype(float), 3); sol = gaussian_filter(maximum_filter(minimum_filter(sol, 3), 5), 1.0)
            A = A * sol + gaussian_filter(A, 3) * (1 - sol); o = np.zeros(A.shape + (4,), np.uint8); o[..., 3] = (A * 255).clip(0, 255); Image.fromarray(o).save(f'{car}/silueta.png')
        print(n, round(time.time() - t, 1), 's', flush=True)
