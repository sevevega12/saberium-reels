#!/usr/bin/env python3
"""La web recorrida como una carretera de noche: pórticos, frenazo y cartel de pueblo en blanco.
   python3 carretera.py foto  PCT SPP CARPETA t1,t2..        fotogramas sueltos (faros dados)
   python3 carretera.py rango PCT SPP CARPETA f0 f1          30 fps, con desenfoque de movimiento
   python3 carretera.py luces PCT SPP CARPETA                plano final: faros, sin, encendido"""
import sys, time; from base19 import *
random.seed(8); np.random.seed(8)
TM = json.load(open(V + '/out/timing.json'))
def Wd(n, w, k='start'): return next(x for x in next(l for l in TM['lines'] if l['id'] == n)['words'] if x['w'].lower().strip('.,').startswith(w))[k]
cl = lambda k: min(1., max(0., k)); sm = lambda k: k * k * k * (k * (6 * k - 15) + 10)
T0, TF = 4.5, Wd(2, 'pueblo') + .12                      # arranca a oscuras dentro de la bombilla; se para en «pueblo»
VEL = 27.; FR = 1.75                                      # m/s y segundos de frenada
def avance(t):
    a = TF - FR; return VEL * (t - T0) if t < a else VEL * (a - T0) + VEL * (lambda u: u - u ** 3 + u ** 4 / 2)(cl((t - a) / FR)) * FR
YF = avance(TF)
# ---------------------------------------------------------------- cielo: anochecer de invierno
w = W.node_tree; tc = w.nodes.new('ShaderNodeTexCoord'); sx = w.nodes.new('ShaderNodeSeparateXYZ'); cr = w.nodes.new('ShaderNodeValToRGB'); w.links.new(tc.outputs['Generated'], sx.inputs[0]); w.links.new(sx.outputs[2], cr.inputs[0]); w.links.new(cr.outputs[0], BG.inputs[0])
el = cr.color_ramp.elements; el[0].position = 0; el[0].color = (*lin('E8875A'), 1); el[1].position = .62; el[1].color = (*lin('060829'), 1)
for p, c in ((.045, 'C9608A'), (.12, '5A3FB0'), (.26, '1B2A9C'), (.42, '0D145C')): q = el.new(p); q.color = (*lin(c), 1)
BG.inputs[1].default_value = .62
# ---------------------------------------------------------------- suelo
nieve = mat('nieve', (.74, .81, .93), .75, sheen=.2); grano(nieve, 1.6, .35, .12); asf = mat('asf', (.035, .04, .06), .55); grano(asf, 40, .5, .02, ((.022, .026, .042), (.06, .066, .09)))
pint = mat('pint', (.85, .88, .95), .6, e=.05)
X0, X1 = -3.9, 3.9
def suelo(x, y):
    d = max(0, abs(x) - 4.6); h = .16 * min(1, d / .6) + .05 * d ** 1.12 * (.6 + .5 * noise.noise((x * .05, y * .03, 2))) + .22 * min(1, d) * noise.noise((x * .4, y * .4, 7))
    return h
xs = np.concatenate([-np.geomspace(90, 4.6, 46), np.linspace(-4.5, 4.5, 4), np.geomspace(4.6, 90, 46)]); ys = np.concatenate([np.arange(-10, YF + 40, .8), np.geomspace(YF + 41, YF + 420, 50)])
vs = [(x, y, suelo(x, y)) for y in ys for x in xs]; n = len(xs); malla(vs, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(len(ys) - 1) for i in range(n - 1)], nieve)
malla([(-4.4, -10, .02), (4.4, -10, .02), (4.4, 900, .02), (-4.4, 900, .02)], [(0, 1, 2, 3)], asf)
for x in (X0, X1): malla([(x - .08, -10, .028), (x + .08, -10, .028), (x + .08, 900, .028), (x - .08, 900, .028)], [(0, 1, 2, 3)], pint)
y = -8.
while y < YF + 260: malla([(-.07, y, .028), (.07, y, .028), (.07, y + 3.4, .028), (-.07, y + 3.4, .028)], [(0, 1, 2, 3)], pint); y += 8
blanco = mat('hito', (.8, .83, .9), .5, e=.04); neg = mat('neg', (.01, .012, .03), .5); refl = mat('refl', (1, .55, .12), .3, e=3); acero = mat('acero', (.45, .5, .6), .35, 1)
y = 4.
while y < YF + 120:
    for sg in (-1, 1):
        if sg > 0 and abs(y - YF) < 9: continue
        x = sg * 4.75; caja(x, y, .55, .13, .07, 1.1, blanco, .02); caja(x, y, .88, .134, .074, .26, neg, 0); caja(x, y - .04, .88, .055, .02, .16, refl, 0)
    y += 12
# ---------------------------------------------------------------- pórticos: los apartados de la web
azul = mat('azul', lin('0A22F1'), .45, ec=AZ, e=.55, coat=.3); letra = mat('letra', (.95, .97, 1), .5, e=.95)
def portico(y, t):
    for x in (-5.1, 5.1): cil((x, y, 0), (x, y, 7.3), .13, acero)
    for z in (6.9, 5.2): cil((-5.1, y, z), (5.1, y, z), .07, acero)
    for i in range(10): a = -5.1 + i * 1.02; cil((a, y, 6.9 if i % 2 else 5.2), (a + 1.02, y, 5.2 if i % 2 else 6.9), .035, acero, 8)
    caja(0, y - .16, 5.55, 6.7, .08, 2.5, letra, .12); caja(0, y - .19, 5.55, 6.5, .08, 2.3, azul, .10); texto(t, dict(Inicio=2.35).get(t, 2.1), (0, y - .245, 5.5), letra)
for w_, t in ((Wd(2, 'web') + .42, 'Inicio'), (Wd(2, 'recorre') + .42, 'Servicios'), (Wd(2, 'entera') + .84, 'Contacto')): portico(avance(w_) + 4.0, t)
# ---------------------------------------------------------------- tendido eléctrico
mad = mat('mad', lin('2A2233'), .9); hilo = mat('hilo', (.01, .012, .03), .6); pY = list(np.arange(-8, YF + 190, 27)); 
for i, y in enumerate(pY):
    x = -8.6; cil((x, y, 0), (x, y, 8.2), .13, mad, 12, .09); caja(x, y, 7.6, 1.9, .12, .12, mad, .02)
    if i:
        for dx in (-.8, 0, .8): tubo([(x + dx, pY[i - 1] + (y - pY[i - 1]) * k, 7.72 - 1.3 * (4 * k * (1 - k))) for k in np.linspace(0, 1, 14)], .016, hilo, 1)
# ---------------------------------------------------------------- sierra del fondo
for (dy, hh, c, sd) in ((520, 46, '2A2F86', 3), (340, 24, '151C5C', 9)):
    q = [(x, YF + dy, max(2, hh * (.45 + .75 * noise.noise((x * .006, sd, 0)) + .18 * noise.noise((x * .03, sd, 1))))) for x in np.linspace(-620, 620, 300)]
    malla([(x, y, -4) for x, y, z in q] + q, [(i, i + 1, 300 + i + 1, 300 + i) for i in range(299)], mat('s%d' % dy, (0, 0, 0), 1, ec=lin(c), e=.55), False)
# ---------------------------------------------------------------- cartel de entrada al pueblo, girado hacia la cámara
CX, CY, CZ, AN = 4.55, YF + 4.75, 2.02, math.radians(-13)     # centro de la placa y giro
CAMF = Vector((CX + math.sin(AN) * 5.15, CY - math.cos(AN) * 5.15, 1.42))
placa = mat('placa', (.62, .65, .72), .42, coat=.25); grano(placa, 3, .04, .01); bor = mat('bor', NO, .5)
E0 = bpy.data.objects.new('cartel', None); S.collection.objects.link(E0); E0.location = (CX, CY, CZ); E0.rotation_euler = (0, 0, AN)
def hijo(o): o.parent = E0; return o
hijo(caja(0, 0, 0, 2.02, .045, 1.04, placa, .09)); hijo(caja(0, -.012, 0, 1.90, .045, .92, bor, .08)); hijo(caja(0, -.018, 0, 1.83, .045, .85, placa, .07))
for x in (-.62, .62): hijo(cil((x, .07, -2.1), (x, .07, .48), .04, acero)); hijo(caja(x, .035, .30, .14, .04, .06, acero, .01)); hijo(caja(x, .035, -.30, .14, .04, .06, acero, .01))
hijo(caja(0, 0, .545, 1.96, .12, .05, mat('nv', (.86, .9, .97), .7), .02))          # nieve encima de la placa
# ---------------------------------------------------------------- el pueblo, detrás del cartel
cal = [mat('cal%d' % i, lin(c), .85) for i, c in enumerate(('E9E4DC', 'D9CDBB', 'C9D3E6', 'E4D6C4'))]; pb = Pueblo('v', cal, mat('teja', lin('7A3A2C'), .8), mat('nt', (.80, .86, .96), .7), mat('marco', lin('20264F'), .6))
d0 = Vector((-math.sin(AN), math.cos(AN), 0)); lat = Vector((math.cos(AN), math.sin(AN), 0))
def sit(u, v): p = CAMF + d0 * v + lat * u; return p.x, p.y, max(0, suelo(p.x, p.y)) - .2
for u, v, a, f, h, r in [(-9.5, 62, 7, 6, 6.2, .1), (-3.5, 56, 6, 6, 4, -.1), (3.0, 58, 7, 6, 6.2, .12), (9.6, 60, 7, 6, 4.2, -.2), (-14.5, 70, 8, 7, 4.4, .3), (14.8, 72, 8, 7, 6.4, -.1), (-6, 74, 7, 6, 6.5, 0), (6.5, 76, 8, 6, 6.8, .1), (0, 80, 8, 7, 7, -.1)]:
    pb.casa(*sit(u, v), a, f, h, r + AN, 1., (2, 2) if h > 5 else (2, 1))
pb.torre(*sit(2.2, 84), 5, 22, AN)
for u, v in ((-6.5, 53), (0, 52), (6.5, 54), (12, 62)): x, y, z = sit(u, v); pb.farola(x, y, z + 4.2, 850, .2); cil((x, y, z), (x, y, z + 4), .07, neg, 8)
verde = mat('pino', lin('122B3C'), .9); nv2 = mat('nv2', (.76, .83, .94), .7)
for i in range(120):
    sg = random.choice((-1, 1)); x = sg * random.uniform(9.5, 44); y = random.uniform(0, YF + 150)
    p = Vector((x, y, 0)) - CAMF; u, v = p.dot(lat), p.dot(d0)
    if v > 3 and abs(u) < v * .34 and v < 100: continue
    pino(x, y, suelo(x, y) - .3, random.uniform(3.5, 7.5), verde, nv2)
# ---------------------------------------------------------------- faros, en la cámara
faros = []
for dx in (-.62, .62):
    l = D.lights.new('f', 'SPOT'); l.spot_size = math.radians(58); l.spot_blend = .85; l.color = (1, .90, .74); l.energy = 0; l.shadow_soft_size = .07; o = D.objects.new('f', l); S.collection.objects.link(o); o.parent = CO; o.location = (dx, -.55, 0); o.rotation_euler = (math.radians(-3.5), 0, 0); faros.append(o)
haz = []
for dx in (-.5, .5):                                        # largas: alumbran los carteles de lejos
    l = D.lights.new('g', 'SPOT'); l.spot_size = math.radians(26); l.spot_blend = 1; l.color = (1, .93, .8); l.energy = 0; l.shadow_soft_size = .1; o = D.objects.new('g', l); S.collection.objects.link(o); o.parent = CO; o.location = (dx, -.5, 0); o.rotation_euler = (math.radians(2), 0, 0); haz.append(o)
def faro(k, cerca=0):
    for o in faros: o.data.energy = (2600 - 2440 * cerca) * k
    for o in haz: o.data.energy = (5200 - 4100 * cerca) * k; o.data.spot_size = math.radians(26 + 34 * cerca); o.rotation_euler.x = math.radians(2 + 5 * cerca)
luna = D.lights.new('sol', 'SUN'); luna.color = (.45, .58, 1); luna.energy = .22; luna.angle = .05; lo = D.objects.new('sol', luna); S.collection.objects.link(lo); lo.rotation_euler = (math.radians(50), 0, math.radians(-40))
cam.lens = 24 / (2 * math.tan(math.radians(26.5)))
def coloca(t):
    k = sm(cl((t - (TF - 1.25)) / 1.25)); y = avance(t); bote = (.012 * math.sin(t * 23) + .010 * math.sin(t * 37 + 1)) * (1 - k)
    p = Vector((.0, y, 1.45 + bote)).lerp(Vector((CAMF.x, y, CAMF.z)), k); p.y = min(p.y, CAMF.y) if t < TF else CAMF.y
    obj = Vector((.0, y + 30, 1.45 + 30 * math.tan(math.radians(1.2)))).lerp(CAMF + d0 * 30 + Vector((0, 0, 30 * math.tan(math.radians(1.2)))), k)
    mira(p, obj, math.radians(2.2) * math.sin(math.pi * k)); CO.keyframe_insert('location', frame=t * 30); CO.keyframe_insert('rotation_euler', frame=t * 30)
CAMF.y = avance(TF)
def anima():
    for f in range(int(T0 * 30) - 2, int(TF * 30) + 12): coloca(f / 30)
    for fc in (CO.animation_data.action.layers[0].strips[0].channelbags[0].fcurves if hasattr(CO.animation_data.action, 'layers') else CO.animation_data.action.fcurves):
        for k in fc.keyframe_points: k.interpolation = 'LINEAR'
if __name__ == '__main__':
    modo, pct, spp, car = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; os.makedirs(car, exist_ok=True)
    cfg(1080, 1920, pct, spp, modo != 'luces'); R = S.render; R.image_settings.file_format = 'JPEG'; R.image_settings.quality = 95; pb.luz(0)
    if modo == 'luces':
        coloca(TF); CO.animation_data_clear()
        for n, k, b in (('faros', 1, 0), ('sin', 0, 0), ('encendido', .55, 1)):
            t = time.time(); faro(k, 1); pb.luz(b, 14); R.filepath = os.path.abspath(f'{car}/{n}.jpg'); bpy.ops.render.render(write_still=True); print(n, round(time.time() - t, 1), 's', flush=True)
    else:
        anima(); R.use_motion_blur = True; R.motion_blur_shutter = .5
        L = [round(float(x) * 30) for x in sys.argv[5].split(',')] if modo == 'foto' else range(int(sys.argv[5]), int(sys.argv[6]))
        for f in L:
            fn = os.path.abspath(f'{car}/{f:04d}.jpg')
            if modo == 'rango' and os.path.exists(fn): continue
            t = time.time(); u = f / 30 - 4.80; faro(0 if u < 0 else .5 if u < .05 else .15 if u < .10 else 1, sm(cl((f / 30 - TF + 1.3) / 1.2))); S.frame_set(f); R.filepath = fn; bpy.ops.render.render(write_still=True); print(f, round(time.time() - t, 1), 's', flush=True)
