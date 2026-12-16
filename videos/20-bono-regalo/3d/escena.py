#!/usr/bin/env python3
"""Vídeo 20 · escena 3D (Blender como módulo de Python: pip install bpy, Cycles en CPU).
    python3 escena.py fondo                      estantería desenfocada del local (una vez)
    python3 escena.py tela                       simula la tela que cae y la guarda (una vez)
    python3 escena.py foto ESCALA MUESTRAS CARPETA t1,t2,...
    python3 escena.py rango ESCALA MUESTRAS CARPETA f0 f1 [paso]   fotogramas a 30 fps (se puede reanudar)
Unidades: el sobre mide 2,6 x 2,4. x derecha, y hacia el fondo, z arriba. Mostrador en z=0."""
import bpy, math, sys, random, os, json, time
import numpy as np
from mathutils import Vector, Euler
import addon_utils
AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(AQ); WK = V + '/work'; TX = WK + '/tex'
MODO = sys.argv[1]
TM = json.load(open(V + '/out/timing.json'))
def Wd(n, w, k='start'):
    return next(x for x in next(l for l in TM['lines'] if l['id'] == n)['words'] if x['w'].lower().strip('.,').startswith(w))[k]
# ---------------------------------------------------------------- anclas en la voz
A = dict(apaga=Wd(1, 'sin') + .10, puerta=Wd(1, 'mostrador', 'end') - .25, domingo=Wd(2, 'domingo') - .12, billete=Wd(2, 'vive') - .22,
         tela=Wd(2, 'ciudad', 'end') + .30, sorpresa=Wd(2, 'sorpresa'), movil=Wd(3, 'si') - .45, no=Wd(3, 'vende'), fuera=Wd(3, 'acaba') - .05, tiron=Wd(3, 'regalando') - .02, otra=Wd(3, 'regalando') + .50, asoma=Wd(2, 'regalar') - .10,
         movil2=Wd(4, 'con') - .45, elige=Wd(4, 'elige') + .26, paga=Wd(4, 'paga'), llega=Wd(4, 'y') - .05, correo=Wd(4, 'correo') - .1, cierra=Wd(4, 'correo', 'end') + .02,
         cinta=Wd(4, 'listo') + .05, lazo=Wd(4, 'imprimir', 'end') - .15, reenv=Wd(4, 'reenviar'), hora=Wd(4, 'a'), fin=Wd(4, 'hora', 'end') + .15, cta=Wd(5, 'comenta'))
clamp = lambda k: min(1., max(0., k)); sg = lambda t, a, d: clamp((t - a) / d)
io = lambda k: k * k * k * (k * (6 * k - 15) + 10)                     # suave a la salida y a la llegada
ex = lambda k: 1 - (1 - k) ** 4                                        # sale rápido, llega lento
def mu(k, s=1.5): return 0 if k <= 0 else (1 if k >= 1 else 1 + (s + 1) * (k - 1) ** 3 + s * (k - 1) ** 2)  # pasa y vuelve
lerp = lambda a, b, k: a + (b - a) * k
def osc(t, t0, amp, w, d): return 0 if t < t0 else amp * math.sin((t - t0) * w) * math.exp(-(t - t0) * d)
# ---------------------------------------------------------------- base
bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
S = bpy.context.scene; D = bpy.data; random.seed(11); np.random.seed(4)
lin = lambda h: tuple((c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)))
AZ = lin('0A22F1'); CL = lin('9CC8FF'); NO = lin('04051C'); MAR = lin('10163F')
def mat(n, c, r=.5, m=0, e=0, coat=0, ec=None, sheen=0, aniso=0, spec=.5):
    M = D.materials.new(n); M.use_nodes = True; b = M.node_tree.nodes['Principled BSDF']; I = b.inputs
    I['Base Color'].default_value = (*c, 1); I['Roughness'].default_value = r; I['Metallic'].default_value = m; I['Coat Weight'].default_value = coat
    I['Sheen Weight'].default_value = sheen; I['Anisotropic'].default_value = aniso; I['Specular IOR Level'].default_value = spec
    if e: I['Emission Color'].default_value = (*(ec or c), 1); I['Emission Strength'].default_value = e
    return M
P = lambda M: M.node_tree.nodes['Principled BSDF'].inputs
def nodo(M, k, **a):
    n = M.node_tree.nodes.new(k)
    for q, v in a.items(): setattr(n, q, v)
    return n
def enl(M, a, b): M.node_tree.links.new(a, b)
def imagen(M, path, emi=0):
    i = nodo(M, 'ShaderNodeTexImage'); i.image = D.images.load(path); i.extension = 'EXTEND'
    enl(M, i.outputs[0], P(M)['Base Color'])
    if emi: enl(M, i.outputs[0], P(M)['Emission Color']); P(M)['Emission Strength'].default_value = emi
    return i
def grano(M, esc=60, f=.15, dist=.01):
    c = nodo(M, 'ShaderNodeTexCoord'); n = nodo(M, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = esc; n.inputs['Detail'].default_value = 5
    b = nodo(M, 'ShaderNodeBump'); b.inputs['Strength'].default_value = f; b.inputs['Distance'].default_value = dist
    enl(M, c.outputs['Object'], n.inputs['Vector']); enl(M, n.outputs[0], b.inputs['Height']); enl(M, b.outputs[0], P(M)['Normal']); return n
def kraft():
    """papel kraft: fibras largas, motas y un grano fino que se nota con la luz de lado"""
    M = mat('kraft', lin('B98A58'), .82, sheen=.15); c = nodo(M, 'ShaderNodeTexCoord')
    mp = nodo(M, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (3, 1, 9); enl(M, c.outputs['Object'], mp.inputs[0])
    f = nodo(M, 'ShaderNodeTexNoise'); f.inputs['Scale'].default_value = 16; f.inputs['Detail'].default_value = 8; enl(M, mp.outputs[0], f.inputs['Vector'])
    g = nodo(M, 'ShaderNodeTexNoise'); g.inputs['Scale'].default_value = 110; g.inputs['Detail'].default_value = 3; enl(M, c.outputs['Object'], g.inputs['Vector'])
    r = nodo(M, 'ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .30; r.color_ramp.elements[0].color = (*lin('B08A62'), 1); r.color_ramp.elements[1].position = .72; r.color_ramp.elements[1].color = (*lin('D6B185'), 1); enl(M, f.outputs[0], r.inputs[0])
    r2 = nodo(M, 'ShaderNodeValToRGB'); r2.color_ramp.elements[0].position = .30; r2.color_ramp.elements[0].color = (.45, .36, .27, 1); r2.color_ramp.elements[1].position = .42; r2.color_ramp.elements[1].color = (1, 1, 1, 1); enl(M, g.outputs[0], r2.inputs[0])
    m = nodo(M, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); m.inputs[0].default_value = .42; enl(M, r.outputs[0], m.inputs[6]); enl(M, r2.outputs[0], m.inputs[7]); enl(M, m.outputs[2], P(M)['Base Color'])
    b = nodo(M, 'ShaderNodeBump'); b.inputs['Strength'].default_value = .28; b.inputs['Distance'].default_value = .012; enl(M, g.outputs[0], b.inputs['Height']); enl(M, b.outputs[0], P(M)['Normal']); return M
def obj(me, M=None, par=None, n='o'):
    o = D.objects.new(n, me); S.collection.objects.link(o)
    if M: o.data.materials.append(M)
    if par: o.parent = par
    return o
def vac(x=0, y=0, z=0, par=None): o = obj(None, par=par); o.location = (x, y, z); return o
def rejilla(nu, nv, M, par=None, grosor=0, M2=None, sub=0, uv=True):
    """malla (nu x nv) cuyos vértices se ponen a mano en cada fotograma con pon()"""
    me = D.meshes.new('r'); vs = [(u / (nu - 1), 0, v / (nv - 1)) for v in range(nv) for u in range(nu)]
    fs = [(v * nu + u, v * nu + u + 1, (v + 1) * nu + u + 1, (v + 1) * nu + u) for v in range(nv - 1) for u in range(nu - 1)]
    me.from_pydata(vs, [], fs); U = me.uv_layers.new()
    for l in me.loops: q = vs[l.vertex_index]; U.data[l.index].uv = (q[0], q[2])
    for p in me.polygons: p.use_smooth = True
    o = obj(me, M, par)
    if M2: me.materials.append(M2)
    if grosor: s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = grosor; s.offset = 0; s.material_offset = 1 if M2 else 0; s.material_offset_rim = 0
    if sub: s = o.modifiers.new('u', 'SUBSURF'); s.levels = s.render_levels = sub
    return o
def pon(o, X): o.data.vertices.foreach_set('co', np.asarray(X, dtype=np.float32).reshape(-1)); o.data.update()
def caja(x, y, z, sx, sy, sz, M, par=None, bev=.02, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object
    for v in o.data.vertices: v.co = (v.co.x * sx, v.co.y * sy, v.co.z * sz)
    if bev:
        d = o.modifiers.new('b', 'BEVEL'); d.width = min(bev, min(sx, sy, sz) * .45); d.segments = 3; d.harden_normals = True
        for p in o.data.polygons: p.use_smooth = True
    o.location = (x, y, z); o.rotation_euler = rot; o.data.materials.append(M); o.parent = par; return o
def cil(x, y, z, r, h, M, par=None, rot=(0, 0, 0), v=40, r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r if r2 is None else r2, depth=h); o = bpy.context.object
    d = o.modifiers.new('b', 'BEVEL'); d.width = min(.02, r * .25, h * .3); d.segments = 3; d.limit_method = 'ANGLE'; d.harden_normals = True
    for p in o.data.polygons: p.use_smooth = True
    o.location = (x, y, z); o.rotation_euler = rot; o.data.materials.append(M); o.parent = par; return o
def losa(w, h, g, r, M, par=None, bis=.012, uv=False):
    """placa de esquinas redondas en el plano XZ, frente hacia -Y"""
    pts = []
    for cx, cz, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        for k in range(13): a = math.radians(a0 + k * 90 / 12); pts.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    n = len(pts); me = D.meshes.new('l')
    me.from_pydata([(a, -g / 2, b) for a, b in pts] + [(a, g / 2, b) for a, b in pts], [], [tuple(range(n - 1, -1, -1))[::-1], tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)])
    U = me.uv_layers.new()
    for l in me.loops: q = me.vertices[l.vertex_index].co; U.data[l.index].uv = (q.x / w + .5, q.z / h + .5)
    o = obj(me, M, par)
    if bis: d = o.modifiers.new('b', 'BEVEL'); d.width = bis; d.segments = 2; d.limit_method = 'ANGLE'; d.harden_normals = True
    for p in me.polygons: p.use_smooth = True
    if not bis:
        for p in me.polygons: p.use_smooth = False
    import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); return o
def area(loc, tgt, sx, sy, c, e, refl=True):
    l = D.lights.new('a', 'AREA'); l.shape = 'RECTANGLE'; l.size = sx; l.size_y = sy; l.color = c; l.energy = e
    o = D.objects.new('a', l); o.visible_glossy = refl; S.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
W = D.worlds.new('w'); S.world = W; W.use_nodes = True; BG = W.node_tree.nodes['Background']; BG.inputs[0].default_value = (.10, .16, .42, 1); BG.inputs[1].default_value = .22
cam = D.cameras.new('c'); CO = D.objects.new('c', cam); S.collection.objects.link(CO); S.camera = CO; cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 24; cam.lens = 50; cam.clip_end = 200
def camara(loc, tgt, roll=0):
    CO.location = loc; CO.rotation_euler = ((Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ Euler((0, 0, roll)).to_matrix().to_4x4()).to_euler()
def render_cfg(x, y, spp, rapido=True):
    R = S.render; R.engine = 'CYCLES'; R.resolution_x = x; R.resolution_y = y; R.resolution_percentage = 100; C = S.cycles; C.device = 'CPU'; C.samples = spp; C.use_denoising = True; C.denoiser = 'OPENIMAGEDENOISE'
    C.denoising_prefilter = 'FAST' if rapido else 'ACCURATE'; C.denoising_quality = 'BALANCED' if rapido else 'HIGH'; C.max_bounces = 4; C.diffuse_bounces = 2; C.glossy_bounces = 2; C.transparent_max_bounces = 12; C.transmission_bounces = 2
    C.sample_clamp_indirect = 3; C.sample_clamp_direct = 12; C.caustics_reflective = False; C.caustics_refractive = False; C.use_adaptive_sampling = False; C.use_light_tree = not rapido; C.seed = 3; C.pixel_filter_type = 'BLACKMAN_HARRIS'
    R.use_persistent_data = True; S.view_settings.view_transform = 'Khronos PBR Neutral'; R.image_settings.file_format = 'JPEG'; R.image_settings.quality = 95

# ================================================================ estantería del fondo (una imagen)
if MODO == 'fondo':
    BG.inputs[1].default_value = .35
    pared = mat('p', lin('131B4A'), .8); grano(pared, 8, .3, .04); caja(0, 1.2, 0, 30, .2, 40, pared, None, 0)
    mad = mat('m', lin('5A3620'), .45); led = mat('led', (1, .62, .28), .5, e=5, ec=(1, .55, .22))
    cols = [mat('b%d' % i, lin(c), .25, coat=.4) for i, c in enumerate(('F3EAD8', 'D8B48A', '9CC8FF', '2A3AA8', 'E9DCC6', 'A9744A', 'F8F4EA'))]; oro = mat('oro', lin('D9A441'), .25, 1); toa = mat('toa', lin('E9E2D4'), .95)
    for k, z in enumerate((-4.6, -1.9, .8, 3.5, 6.2)):
        caja(0, 0, z, 13, 2.0, .16, mad, None, .03); caja(0, -.75, z - .12, 12.6, .06, .04, led, None, 0)
        x = -5.6
        while x < 5.6:
            q = random.random()
            if q < .55:
                r = random.uniform(.16, .30); h = random.uniform(.6, 1.35); cil(x, random.uniform(-.4, .3), z + .08 + h / 2, r, h, random.choice(cols)); cil(x, 0, z + .08 + h + .12, r * .45, .24, random.choice((oro, cols[0]))); x += r * 2 + random.uniform(.12, .35)
            elif q < .75:
                for j in range(random.randint(2, 4)): caja(x + .4, 0, z + .22 + j * .25, 1.0, 1.0, .23, toa if j % 2 else cols[2], None, .1)
                x += 1.35
            elif q < .9:
                cil(x + .25, 0, z + .3, .22, .42, cols[5], r2=.28)
                for j in range(9):
                    bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(.14, .24), segments=16, ring_count=10); o = bpy.context.object; o.location = (x + .25 + random.uniform(-.25, .25), random.uniform(-.2, .2), z + .65 + random.uniform(0, .5)); o.data.materials.append(mat('h', lin('2F5D3A'), .7))
                x += .95
            else: x += random.uniform(.4, .9)
    area((-5, -7, 6), (0, 0, 1), 5, 5, (1, .85, .65), 350); area((6, -6, -2), (0, 0, 0), 5, 5, (.4, .55, 1), 260)
    camara((0, -30, .8), (0, 0, .8)); cam.lens = 24 / (16.5 / 30) ; cam.dof.use_dof = True; cam.dof.focus_distance = 14; cam.dof.aperture_fstop = .16
    render_cfg(900, 1350, 110, False); S.render.image_settings.file_format = 'PNG'; S.render.filepath = TX + '/fondo.png'; bpy.ops.render.render(write_still=True); sys.exit()

# ================================================================ la tela (simulación)
TELA_N = 84; TELA_F = 60
if MODO == 'tela':
    me = D.meshes.new('t'); n = TELA_N; L = 6.0
    vs = [((u / (n - 1) - .5) * L, (v / (n - 1) - .5) * L * .86 + .25 * math.sin(u * .22), 3.35 + .16 * math.sin(u * .35 + v * .12) + .1 * math.cos(v * .4)) for v in range(n) for u in range(n)]
    me.from_pydata(vs, [], [(v * n + u, v * n + u + 1, (v + 1) * n + u + 1, (v + 1) * n + u) for v in range(n - 1) for u in range(n - 1)]); T = obj(me)
    d = mat('x', (1, 1, 1)); B = caja(0, 0, 1.23, 2.50, .34, 2.40, d, None, .10); B.modifiers.new('c', 'COLLISION'); F = caja(0, 0, -.1, 14, 14, .2, d, None, 0); F.modifiers.new('c', 'COLLISION')
    for q in (B, F): q.collision.thickness_outer = .025; q.collision.cloth_friction = 12
    c = T.modifiers.new('c', 'CLOTH'); s = c.settings; s.quality = 10; s.mass = .32; s.tension_stiffness = 18; s.compression_stiffness = 18; s.shear_stiffness = 6; s.bending_stiffness = .35; s.air_damping = 1.2; s.time_scale = 1.5
    c.collision_settings.use_self_collision = True; c.collision_settings.self_distance_min = .015; c.collision_settings.distance_min = .02; c.collision_settings.collision_quality = 4
    c.point_cache.frame_start = 1; c.point_cache.frame_end = 120; S.frame_start = 1; S.frame_end = 120; out = []
    for f in range(1, TELA_F * 2 + 1):
        S.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); m = T.evaluated_get(dg).data; a = np.empty(len(m.vertices) * 3, np.float32); m.vertices.foreach_get('co', a); out.append(a.reshape(-1, 3).copy())
    np.save(WK + '/tela.npy', np.array(out)); a = np.array(out); print('tela', a.shape, a[-1].min(0), a[-1].max(0)); sys.exit()

# ================================================================ decorado
SW, SH = 2.6, 2.4                                       # sobre
KR = kraft(); FORRO = mat('forro', lin('1330E8'), .55, sheen=.2); grano(FORRO, 90, .12)
SAT = mat('saten', (.005, .034, .66), .40, sheen=.6, aniso=.8, coat=.05, spec=.7)
def saten(M, esc=220):
    c = nodo(M, 'ShaderNodeTexCoord'); mp = nodo(M, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.2, esc, 1); n = nodo(M, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1; b = nodo(M, 'ShaderNodeBump'); b.inputs['Strength'].default_value = .10; b.inputs['Distance'].default_value = .004
    enl(M, c.outputs['UV'], mp.inputs[0]); enl(M, mp.outputs[0], n.inputs['Vector']); enl(M, n.outputs[0], b.inputs['Height']); enl(M, b.outputs[0], P(M)['Normal'])
saten(SAT, 60)
TELA_M = mat('telam', (.006, .035, .50), .50, sheen=1, aniso=.5, coat=0, spec=.45)
# mostrador: nogal oscuro pulido, con el canto y el frente de listones
NOG = mat('nogal', lin('2A1A14'), .22, coat=.5); tc = nodo(NOG, 'ShaderNodeTexCoord'); mp = nodo(NOG, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.5, 5, 5); nz = nodo(NOG, 'ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.2; nz.inputs['Detail'].default_value = 9; nz.inputs['Distortion'].default_value = 1.4
rr = nodo(NOG, 'ShaderNodeValToRGB'); rr.color_ramp.elements[0].position = .32; rr.color_ramp.elements[0].color = (*lin('160D0C'), 1); rr.color_ramp.elements[1].position = .7; rr.color_ramp.elements[1].color = (*lin('54331F'), 1)
enl(NOG, tc.outputs['Object'], mp.inputs[0]); enl(NOG, mp.outputs[0], nz.inputs['Vector']); enl(NOG, nz.outputs[0], rr.inputs[0]); enl(NOG, rr.outputs[0], P(NOG)['Base Color'])
mr = nodo(NOG, 'ShaderNodeMapRange'); enl(NOG, nz.outputs[0], mr.inputs[0]); mr.inputs[3].default_value = .16; mr.inputs[4].default_value = .34; enl(NOG, mr.outputs[0], P(NOG)['Roughness'])
caja(0, .9, -.14, 16, 5.0, .28, NOG, None, .05)
LIS = mat('liston', lin('1A2160'), .42, coat=.2); caja(0, -1.1, -4, 16, .2, 7.2, mat('zoc', lin('0A0E30'), .6), None, 0)
for k in range(44): cil(-5.4 + k * .25, -1.22, -4, .105, 7.2, LIS, v=20)

# fondo del local y guirnalda desenfocada
FO = mat('fondo', (0, 0, 0), 1, spec=0); ifo = nodo(FO, 'ShaderNodeTexImage'); emF = None
if os.path.exists(TX + '/fondo.png'): ifo.image = D.images.load(TX + '/fondo.png'); enl(FO, ifo.outputs[0], P(FO)['Emission Color'])
P(FO)['Emission Strength'].default_value = 1
fo = rejilla(2, 2, FO); pon(fo, [(-6.2, 6.5, -7), (6.2, 6.5, -7), (-6.2, 6.5, 11.6), (6.2, 6.5, 11.6)]); fo.visible_diffuse = False; fo.visible_shadow = False
def disco(x, y, z, r, c):
    M = D.materials.new('bk'); M.use_nodes = True; N = M.node_tree; N.nodes.clear(); o_ = N.nodes.new('ShaderNodeOutputMaterial'); e = N.nodes.new('ShaderNodeEmission'); tr = N.nodes.new('ShaderNodeBsdfTransparent'); ad = N.nodes.new('ShaderNodeAddShader')
    tc = N.nodes.new('ShaderNodeTexCoord'); ln = N.nodes.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; rm = N.nodes.new('ShaderNodeValToRGB'); mu_ = N.nodes.new('ShaderNodeMath'); mu_.operation = 'MULTIPLY'
    cr = rm.color_ramp; cr.elements[0].position = 0; cr.elements[0].color = (.52,) * 3 + (1,); cr.elements[1].position = 1; cr.elements[1].color = (0, 0, 0, 1)
    for p_, v_ in ((.78, .62), (.90, 1.0), (.955, .75)): q = cr.elements.new(p_); q.color = (v_,) * 3 + (1,)
    N.links.new(tc.outputs['Object'], ln.inputs[0]); N.links.new(ln.outputs['Value'], rm.inputs[0]); N.links.new(rm.outputs[0], mu_.inputs[0]); mu_.inputs[1].default_value = 1; N.links.new(mu_.outputs[0], e.inputs[1]); e.inputs[0].default_value = (*c, 1)
    N.links.new(e.outputs[0], ad.inputs[0]); N.links.new(tr.outputs[0], ad.inputs[1]); N.links.new(ad.outputs[0], o_.inputs[0])
    bpy.ops.mesh.primitive_circle_add(vertices=48, radius=1, fill_type='NGON', rotation=(math.pi / 2, 0, 0)); o = bpy.context.object; o.location = (x, y, z); o.scale = (r, r, r); o.data.materials.append(M); o.visible_shadow = False; o.visible_diffuse = False; return mu_.inputs[1]
BOK = []
for fila, (z0, caida, n, y, r) in enumerate(((5.1, .8, 9, 5.6, .34), (3.5, .7, 8, 5.0, .27), (6.7, .9, 8, 6.0, .42))):
    for k in range(n):
        u = (k + .5 * (fila % 2)) / (n - 1); x = -4.3 + 8.6 * u; z = z0 - caida * 4 * (u - u * u) * (1 if fila != 1 else 1.25) + random.uniform(-.06, .06)
        BOK.append((disco(x, y, z, r * random.uniform(.86, 1.12), (1, .56, .20) if random.random() < .82 else (.45, .62, 1)), random.uniform(0, 6.28), random.uniform(.8, 1.9)))
# luces
KEY = area((-4.2, -6.5, 6.2), (0, 0, 1.3), 2.6, 2.6, (1, .90, .78), 560); RIM = area((4.6, 2.6, 3.8), (0, 0, 1.5), .9, 4.0, (.28, .45, 1), 620); RIM2 = area((-4.4, 2.8, 3.2), (0, 0, 1.4), .7, 3.4, (1, .62, .32), 330)
LAMP = area((0, -1.4, 7.5), (0, 0, 0), 2.2, 2.2, (1, .74, .46), 520); FRON = area((1.5, -15, 3.0), (0, 0, 1.4), 4, 5, (.62, .74, 1), 260, False)

# ---------------- sobre
xs = np.linspace(-1, 1, 41)
def yF(x, z): return -.045 - .13 * np.clip(np.cos(np.pi * x / SW), 0, 1) ** .7 * np.clip(np.sin(np.pi * np.clip(z / SH, 0, 1)), 0, 1) ** .6
def panel(o, lo, hi, dy, nv, atras=False):
    X = []
    for v in np.linspace(0, 1, nv):
        x = xs * SW / 2; z = lo + (hi - lo) * v; y = np.full_like(x, .035) if atras else yF(x, z) + dy
        X.append(np.stack([x, y, z], 1))
    pon(o, np.concatenate(X))
SOB = vac(); u_ = np.abs(xs)
esq = .05 * np.clip((u_ - .955) / .045, 0, 1) ** 2
tras = rejilla(41, 12, KR, SOB, .016, FORRO); panel(tras, esq, np.full(41, SH) - esq, 0, 12, True)
bolsa = rejilla(41, 24, KR, SOB, .014); panel(bolsa, esq, SH - .52 * np.cos(np.pi * xs / 2) ** 1.3 - esq * .5, 0, 24)
pico = rejilla(41, 18, KR, SOB, .014); panel(pico, esq, np.maximum(1.42 * (1 - u_ ** 1.15) ** .92, esq + .005), -.016, 18)
NS = 26; solapa = rejilla(41, NS, FORRO, SOB, .014, KR)
dS = 1.52 * np.clip(1 - u_ ** 1.25, 0, 1) ** .88 + .012
def pon_solapa(a):
    """a=1 abierta hacia arriba, a=0 cerrada sobre el frente"""
    ang = math.radians(lerp(180, -14, a)); X = []; py = np.full(41, .035); pz = np.full(41, SH); s = np.linspace(0, 1, NS); pr = 0
    P_ = []
    for k in range(NS):
        P_.append(np.stack([xs * SW / 2, py.copy(), pz.copy()], 1))
        if k < NS - 1:
            ds = dS * (s[k + 1] - s[k]); dist = dS * s[k]; q = np.clip((dist + ds * .5) / .17, 0, 1); q = q * q * (3 - 2 * q)
            ph = ang * q + (a * (1 - a)) * 1.1 * s[k] + a * .22 * s[k] ** 2
            py = py - np.sin(ph) * ds; pz = pz + np.cos(ph) * ds
    X = np.stack(P_)
    if a < .35:                                         # al cerrarse se apoya en la curva del frente
        w = (1 - a / .35) ** 2; yy = yF(X[..., 0], X[..., 2]) - .040; m = (np.linspace(0, 1, NS)[:, None] * dS[None, :]) > .12; X[..., 1] = np.where(m, np.minimum(X[..., 1], yy) * w + X[..., 1] * (1 - w), X[..., 1])
    pon(solapa, X)
# ---------------- bono
BM = mat('bono', (1, 1, 1), .5, coat=.12); imagen(BM, TX + '/bono.png'); grano(BM, 140, .08, .004); BO = vac(); bono = losa(2.30, 2.00, .026, .10, BM, BO, .006)
# ---------------- cinta
def tira_cinta(n=90, M=SAT): return rejilla(n, 5, M, None, .006)
def barrido(o, C, N, w):
    """C: centros (n,3), N: dirección del ancho (n,3), w: medio ancho (n,)"""
    v = np.linspace(-1, 1, 5)[:, None, None]; pon(o, C[None] + v * (N * w[:, None])[None])
def unit(a): return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-6)
CAE = tira_cinta(170)
def pon_cae(t):
    t = min(t, 1.72) + .16 * ex(sg(t, 1.72, .5)); n = 170; s = np.linspace(0, 1, n); L = 5.4; zt = 4.5 - 3.0 * max(0, t + .05) ** 1.15; l = s * L          # l: longitud desde la punta de abajo
    z = zt - 2.2 + l * .80 + 0 * l; am = .26 + .10 * np.sin(l * 1.1); fa = 2.6 * l - 2.2 * t
    x = 1.42 + am * np.cos(fa) * .9; y = -1.25 + am * np.sin(fa); C = np.stack([x, y, z], 1); N = np.stack([.25 * np.sin(fa), .25 * np.cos(fa), np.full(n, .95)], 1)
    b = C[:, 2] < .16                                    # lo que ya ha llegado al mostrador se recoge en una voluta
    if b.any():
        d = (.16 - C[b, 2]) / .80; r = .42 - .045 * d; g = 2.3 * d + fa[b][-1]; C[b, 0] = 1.42 + r * np.cos(g) * 1.0; C[b, 1] = -1.05 + r * np.sin(g) * .8; C[b, 2] = .145 + .012 * np.sin(g * 2); N[b] = np.stack([.10 * np.cos(g), .10 * np.sin(g), np.full(b.sum(), 1.)], 1)
    barrido(CAE, C, unit(N), np.full(n, .125))
LAZO = vac(par=SOB); ZL = 1.28
bandaV = tira_cinta(90); bandaH = tira_cinta(90); bandaV.parent = bandaH.parent = SOB
def pon_banda(o, k, vert):
    n = 90; o.hide_render = k <= .002
    if k <= .002: return
    L = SH if vert else SW; s = np.linspace(0, 1, n) * L * k; tot = L * k; lead = np.clip(1 - (tot - s) / .55, 0, 1) * (1 - sg(k, .93, .07))
    if vert: z = s; x = np.zeros(n); y = yF(x, z) - .066 - .55 * lead ** 2; z = z - .25 * lead ** 2; C = np.stack([x, y, z], 1); N = np.tile([1., 0, 0], (n, 1))
    else: x = -SW / 2 + s; z = np.full(n, ZL) + .10 * lead ** 2; y = yF(x, z) - .070 - .60 * lead ** 2; x = x - .25 * lead ** 2; C = np.stack([x, y, z], 1); N = np.tile([0, 0, 1.], (n, 1))
    barrido(o, C, N, np.full(n, .135))
lz = [rejilla(70, 9, SAT, None, .006, None, 1) for _ in range(4)]; colas = [tira_cinta(50) for _ in range(2)]; nudo = rejilla(21, 15, SAT)
for o in lz + colas + [nudo]: o.parent = LAZO
def pon_lazo(k, kc, t):
    for o in lz + colas + [nudo]: o.hide_render = k <= .01
    if k <= .01: return
    u = np.linspace(0, 1, 70); su = np.sin(np.pi * u); bal = osc(t, A['lazo'] + .25, .10, 11, 3.2)
    for i, o in enumerate(lz):
        sx = 1 if i % 2 else -1; det = i >= 2; L = (.98 if not det else .74) * k; inc = (.20 if not det else .62) + bal * sx; h = (.30 if not det else .25) * (.35 + .65 * k)
        x = L * su ** .62; y = -.10 - (.12 if not det else .02) - .21 * k * np.sin(2 * np.pi * u) ; z = x * math.tan(inc) * .60 + .17 * k * np.sin(np.pi * np.clip(u * 1.25 - .25, 0, 1)) * (1 if not det else .6)
        w = .080 + h * su ** .55 * (1 - .30 * np.exp(-((u - .5) / .15) ** 2)); y = y - .04 * su
        N = unit(np.stack([-.30 * np.cos(np.pi * u) - .12, .16 * np.sin(2 * np.pi * u), np.ones(70)], 1)) * [sx, 1, 1]
        C = np.stack([sx * x, y, z], 1); vv = np.linspace(-1, 1, 9)[:, None, None]; X = C[None] + vv * (N * w[:, None])[None]
        pl = .030 * np.cos(vv[:, :, 0] * 8.5 + i) * (1 - su[None] ** 1.5) + .05 * (vv[:, :, 0] ** 2) * su[None]; X[:, :, 1] += pl; pon(o, X)
    v = np.linspace(0, 1, 50)
    for i, o in enumerate(colas):
        sx = 1 if i else -1; L = (1.12 if i else .96) * kc; x = sx * (.10 + .52 * v * kc + .07 * np.sin(v * 5 + i) * v); z = -v * L; y = -.12 - .07 * np.sin(v * 6 + i * 1.3) * kc - .05; w = .075 + .085 * np.clip(v * 5, 0, 1)
        C = np.stack([x, y, z], 1); N = np.tile([.90, .18 * sx, .42 * sx], (50, 1)); vv = np.linspace(-1, 1, 5); X = C[None] + vv[:, None, None] * (unit(N) * w[:, None])[None]
        X[:, :, 2] += (np.abs(vv)[:, None] - 1) * -.0; X[:, -6:, 2] += ((1 - np.abs(vv))[:, None] * np.linspace(0, 1, 6)[None] * .15 * kc); pon(o, X)
    a = np.linspace(-1, 1, 21); c = np.linspace(-1, 1, 15); X = np.stack([np.stack([a * .155 * k * (1 - .12 * cc * cc), -.19 - .10 * np.sqrt(np.clip(1 - a ** 2, 0, 1)) * k - .02 * np.cos(a * 9), np.full(21, cc * .165 * k) + .02 * a * cc], 1) for cc in c]); pon(nudo, X)
# ---------------- puerta de cristal con el cartel
PU = vac(-1.98, -4, 0); MET = mat('met', lin('141B52'), .30, .55, coat=.3); LAT = mat('lat', lin('D9A441'), .28, .75, e=.10, ec=(1, .6, .2))
for x in (.09, 3.87): caja(x, 0, 1.5, .18, .12, 7.4, MET, PU, .03)
for z in (4.9, -2.05): caja(1.98, 0, z, 3.6, .12, .34, MET, PU, .03)
cil(3.60, -.20, 1.05, .045, 1.9, LAT, PU); [cil(3.60, -.11, z, .028, .2, LAT, PU, (math.pi / 2, 0, 0)) for z in (.25, 1.85)]
CRI = D.materials.new('cristal'); CRI.use_nodes = True; N_ = CRI.node_tree; N_.nodes.clear(); o_ = N_.nodes.new('ShaderNodeOutputMaterial'); tr = N_.nodes.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (.93, .96, 1, 1); em = N_.nodes.new('ShaderNodeEmission'); ad = N_.nodes.new('ShaderNodeAddShader')
tc = N_.nodes.new('ShaderNodeTexCoord'); mp = N_.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, math.radians(-24)); wv = N_.nodes.new('ShaderNodeTexNoise'); wv.noise_dimensions = '1D'; wv.inputs['Scale'].default_value = 3.1; sp = N_.nodes.new('ShaderNodeSeparateXYZ'); rp = N_.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .52; rp.color_ramp.elements[0].color = (0, 0, 0, 1); rp.color_ramp.elements[1].position = .70; rp.color_ramp.elements[1].color = (1, 1, 1, 1)
off = N_.nodes.new('ShaderNodeMath'); off.operation = 'ADD'
N_.links.new(tc.outputs['UV'], mp.inputs[0]); N_.links.new(mp.outputs[0], sp.inputs[0]); N_.links.new(sp.outputs[0], off.inputs[0]); N_.links.new(off.outputs[0], wv.inputs['W']); N_.links.new(wv.outputs[0], rp.inputs[0]); mm = N_.nodes.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; mm.inputs[1].default_value = .06
N_.links.new(rp.outputs[0], mm.inputs[0]); N_.links.new(mm.outputs[0], em.inputs[1]); em.inputs[0].default_value = (.55, .70, 1, 1); N_.links.new(em.outputs[0], ad.inputs[0]); N_.links.new(tr.outputs[0], ad.inputs[1]); N_.links.new(ad.outputs[0], o_.inputs[0])
cr_ = rejilla(2, 2, CRI, PU); pon(cr_, [(.18, 0, -1.9), (3.78, 0, -1.9), (.18, 0, 4.75), (3.78, 0, 4.75)]); cr_.visible_shadow = False
CA = vac(1.98, -.16, 4.47, PU); CE = mat('cer', (1, 1, 1), .35, coat=.3); imagen(CE, TX + '/cerrado.png'); cs = losa(2.36, .96, .06, .14, CE, CA, .012); cs.location = (0, 0, -1.22)
HI = mat('hilo', lin('C9B08A'), .7)
def hilo(p, a, b, r=.014):
    a, b = Vector(a), Vector(b); o = cil(0, 0, 0, r, (b - a).length, HI, p, v=10); o.location = (a + b) / 2; o.rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler(); return o
hilo(CA, (0, 0, 0), (-.95, 0, -.80)); hilo(CA, (0, 0, 0), (.95, 0, -.80)); bpy.ops.mesh.primitive_uv_sphere_add(radius=.06); q = bpy.context.object; q.parent = CA; q.data.materials.append(LAT); bpy.ops.object.shade_smooth()
HO = vac(0, 0, -1.70, CA); HM = mat('horam', (1, 1, 1), .35, coat=.3); imagen(HM, TX + '/hora.png'); hs = losa(2.02, .55, .05, .12, HM, HO, .012); hs.location = (0, 0, -.45); hh = [hilo(HO, (x, 0, .0), (x, 0, -.19)) for x in (-.7, .7)]
# ---------------- billete, móvil y taza
TI = vac(); TIM = mat('bil', (1, 1, 1), .45, coat=.15); imagen(TIM, TX + '/billete.png'); TI.scale = (.80,) * 3; ti = losa(3.6, 2.2, .03, .14, TIM, TI, .006)
MO = vac(); MO.scale = (.80,) * 3; AL = mat('alu', lin('1B2250'), .28, .85, coat=.3); losa(2.16, 4.40, .22, .34, AL, MO, .035); PA = mat('pant', (0, 0, 0), .12, coat=0, spec=.35); ipa = nodo(PA, 'ShaderNodeTexImage'); ipa.image = D.images.load(TX + '/tel/%04d.jpg' % sorted(int(f[:4]) for f in os.listdir(TX + '/tel'))[0]); ipa.extension = 'EXTEND'; enl(PA, ipa.outputs[0], P(PA)['Emission Color']); P(PA)['Emission Strength'].default_value = .92
pa = losa(1.99, 4.23, .004, .27, PA, MO, 0); pa.location = (0, -.1135, 0)
TA = vac(); CER = mat('ceram', lin('F2EADB'), .16, coat=.7); TAM = mat('tazam', (1, 1, 1), .22, coat=.6); imagen(TAM, TX + '/taza.png')
def torno(perf, M, par, seg=72, uv=False):
    me = D.meshes.new('t'); vs = []; fs = []; n = len(perf)
    for k in range(seg + 1):
        a = 2 * math.pi * k / seg
        vs += [(r * math.cos(a), r * math.sin(a), z) for r, z in perf]
    for k in range(seg): fs += [(k * n + i, (k + 1) * n + i, (k + 1) * n + i + 1, k * n + i + 1) for i in range(n - 1)]
    me.from_pydata(vs, [], fs); U = me.uv_layers.new(); z0, z1 = perf[0][1], perf[-1][1]
    for l in me.loops: i = l.vertex_index; U.data[l.index].uv = ((i // n) / seg * 1.0, (perf[i % n][1] - z0) / max(1e-6, z1 - z0))
    for p in me.polygons: p.use_smooth = True
    return obj(me, M, par)
torno([(.0, .02), (.58, .02), (.64, .05), (.66, .12)], CER, TA); torno([(.66, .12), (.68, .3), (.69, .7), (.69, 1.22)], TAM, TA); torno([(.69, 1.22), (.695, 1.31), (.67, 1.335), (.64, 1.31), (.63, 1.0), (.62, .3), (.5, .16), (0, .15)], CER, TA)
bpy.ops.mesh.primitive_torus_add(major_radius=.36, minor_radius=.085, major_segments=48, minor_segments=18, rotation=(math.pi / 2, 0, 0)); as_ = bpy.context.object; as_.scale = (.92, 1.1, 1); as_.location = (.80, 0, .70); as_.data.materials.append(CER); as_.parent = TA; bpy.ops.object.shade_smooth()
# ---------------- tela
tela = None
if os.path.exists(WK + '/tela.npy'):
    TN = np.load(WK + '/tela.npy'); tela = rejilla(TELA_N, TELA_N, TELA_M, None, .012, None, 1)
def pon_tela(t):
    t0 = A['tela']; on = tela is not None and t0 <= t < A['tiron'] + .95; 
    if tela: tela.hide_render = not on
    if not on: return
    f = (t - t0) * 60 / 1.0; i = min(len(TN) - 1.001, max(0, f)); a = int(i); X = TN[a] * (1 - (i - a)) + TN[min(a + 1, len(TN) - 1)] * (i - a)
    if t > A['tiron']:                                   # tirón hacia arriba: primero el pico, después los bajos
        k = t - A['tiron']; alt = np.clip(X[:, 2] / 2.6, 0, 1); dl = .30 * (1 - alt) ** 1.1; kk = np.clip(k - dl, 0, 9); up = 34 * kk ** 2.1; g = np.clip(kk / .22, 0, 1); X = X.copy()
        X[:, 0] = X[:, 0] * (1 - .62 * g) + .35 * np.sin(X[:, 2] * 3 + k * 14) * g * .5 + 1.3 * kk * 2; X[:, 1] *= (1 - .5 * g); X[:, 2] += up
    pon(tela, X)

# ================================================================ cámara
CK = [  # t, posición, mira
    (-.4, (1.0, -13.7, 2.4), (.06, 0, 1.16)), (1.6, (.25, -14.9, 2.3), (.02, 0, 1.14)), (A['apaga'], (.15, -15.0, 2.25), (0, 0, 1.14)),
    (A['puerta'] + 1.0, (-.35, -18.6, 1.25), (0, 0, 1.46)), (A['domingo'], (0, -17.6, 1.15), (0, 0, 1.55)), (A['billete'] + .45, (.15, -17.0, 1.15), (0, 0, 1.55)), (A['tela'] - .02, (.25, -16.6, 1.15), (0, 0, 1.55)),
    (A['tela'], (-1.9, -15.0, 3.0), (0, 0, 1.05)), (A['movil'], (-.6, -14.4, 2.6), (0, 0, 1.15)), (A['movil'] + .9, (.4, -14.6, 2.3), (0, 0, 1.62)), (A['fuera'], (.5, -14.3, 2.2), (0, 0, 1.60)),
    (A['otra'] + .10, (.2, -10.9, 2.3), (.05, 0, .70)), (A['movil2'] - .22, (-.1, -10.3, 2.2), (.05, 0, .68)),
    (A['movil2'] + .62, (-.5, -14.4, 2.2), (0, 0, 1.62)), (A['elige'], (-.3, -13.6, 2.15), (0, 0, 1.64)), (A['paga'] + .5, (.5, -13.9, 2.1), (0, 0, 1.60)),
    (A['llega'] + .9, (.2, -15.0, 2.3), (0, 0, 1.25)), (A['cinta'], (-.4, -13.6, 2.2), (0, 0, 1.06)), (A['lazo'] + .5, (.35, -12.8, 2.1), (0, 0, 1.02)), (A['reenv'] + .25, (.4, -13.0, 2.1), (0, 0, 1.08)),
    (A['hora'] + .35, (-.2, -18.5, 1.10), (0, 0, 1.50)), (A['fin'], (-.1, -18.0, 1.10), (0, 0, 1.52)), (A['cta'] + .45, (.35, -13.4, 2.9), (0, 0, 3.44)), (40, (.35, -13.4, 2.9), (0, 0, 3.44))]
def cam_en(t):
    for i in range(len(CK) - 1):
        a, b = CK[i], CK[i + 1]
        if a[0] <= t < b[0]:
            # Hermite con tangentes: la cámara no se para en cada punto
            k = (t - a[0]) / (b[0] - a[0]); h = b[0] - a[0]
            def tan(j):
                if j <= 0 or j >= len(CK) - 1: return np.zeros(6)
                p, q = CK[j - 1], CK[j + 1]; w = q[0] - p[0]
                if CK[j][0] - p[0] < .05 or q[0] - CK[j][0] < .05: return np.zeros(6)
                va = (np.array(CK[j][1] + CK[j][2]) - np.array(p[1] + p[2])) / (CK[j][0] - p[0]); vb = (np.array(q[1] + q[2]) - np.array(CK[j][1] + CK[j][2])) / (q[0] - CK[j][0])
                return np.where(va * vb <= 0, 0, 2 * va * vb / np.where(va + vb == 0, 1, va + vb))        # sin pasarse
            pa_, pb = np.array(a[1] + a[2]), np.array(b[1] + b[2]); m0, m1 = tan(i) * h, tan(i + 1) * h
            r = (2 * k ** 3 - 3 * k ** 2 + 1) * pa_ + (k ** 3 - 2 * k ** 2 + k) * m0 + (-2 * k ** 3 + 3 * k ** 2) * pb + (k ** 3 - k ** 2) * m1
            return tuple(r[:3]), tuple(r[3:])
    return CK[-1][1], CK[-1][2]
COCHE = area((-9, -13, 2.4), (0, 0, 1.2), .7, .5, (.85, .92, 1), 0, False)
def ver(o, v):
    o.hide_render = not v
    for c in o.children: ver(c, v)
pant = None
def paso(t):
    global pant
    c, g = cam_en(t); v = 1 - io(sg(t, A['cta'] - .3, .7)); c = (c[0] + .035 * v * math.sin(t * .9), c[1], c[2] + .025 * v * math.sin(t * 1.3 + 1)); camara(c, g, v * math.radians(.5) * math.sin(t * .55))     # quieta en el cierre
    # --- luz del local: se apaga cuando la voz dice «sin estar detrás del mostrador»
    q = sg(t, A['apaga'], .12); par = 1 if t < A['apaga'] else (.25 + .5 * (int((t - A['apaga']) * 30) in (3, 4)) if q < 1 else (.35 if t < A['apaga'] + .2 else 0)); par = max(par, 0)
    cal = io(sg(t, A['movil2'], 1.1)); frio = io(sg(t, A['movil'], .6)) * (1 - io(sg(t, A['movil2'], .6)))
    LAMP.data.energy = 520 * par; P(FO)['Emission Strength'].default_value = .34 + .95 * par + .10 * cal
    KEY.data.energy = 400 + 190 * par + 330 * cal - 40 * frio; FRON.data.energy = 260 + 220 * cal; KEY.data.color = (1, lerp(.90, .86, cal), lerp(.80, .70, cal)); RIM2.data.energy = 330 + 150 * cal; RIM.data.energy = 620
    for k, (s, f, w) in enumerate(BOK): s.default_value = (.62 + .20 * math.sin(t * w * 1.7 + f) + .22 * max(0, math.sin(t * w * .9 + f * 2)) ** 3) * (1.15 + .5 * cal)
    k = sg(t, A['puerta'] + 1.15, 1.9) if t < A['tela'] else sg(t, A['tela'] + .75, 1.9); COCHE.data.energy = (820 if t < A['tela'] else 1150) * math.sin(math.pi * k) ** 2; COCHE.hide_render = k in (0., 1.); x = lerp(-10, 10, k); COCHE.location = (x, -13, 2.2); COCHE.rotation_euler = (Vector((x * .12, 0, 1.2)) - COCHE.location).to_track_quat('-Z', 'Y').to_euler()
    mm.inputs[1].default_value = .06 + .10 * math.sin(math.pi * k) ** 2
    # --- sobre, solapa y bono
    ent = A['llega'] - .10; oculto = A['sorpresa'] + .25 < t < ent; ver(SOB, not oculto); ver(BO, True)
    ab = max(1 - io(sg(t, A['apaga'] + .55, .62)), .93 * io(sg(t, A['asoma'], .55)) * (1 - io(sg(t, A['domingo'] + .12, .50)))) if t < ent else 1 - io(sg(t, A['cierra'], .50)); pon_solapa(ab)
    SOB.location = (0, 0, .008); SOB.rotation_euler = (math.radians(-3), 0, math.radians(lerp(-17, 3, io(sg(t, -.5, 4.0)))))
    if t > ent:
        k = mu(sg(t, ent, .62), 1.1); salto = math.sin(math.pi * sg(t, A['reenv'] - .05, .5)); SOB.location = (0, 0, .008 - 5.2 * (1 - k) + .34 * salto); gi = osc(t, A['correo'] + .22, .05, 16, 5)
        SOB.rotation_euler = (math.radians(-3) + gi, math.radians(3.0) * salto, math.radians(lerp(16, -10, io(sg(t, ent, 2.6))) + lerp(0, 12, io(sg(t, A['lazo'], 2.2)))))
    BO.parent = SOB; BO.rotation_euler = (0, 0, 0); BO.scale = (1, 1, 1); bono.rotation_euler = (0, 0, 0)
    if t < ent:
        z = 2.12 + .34 * ex(sg(t, -.35, 1.5)) + .03 * math.sin(t * 2.2); z = lerp(z, 1.10, io(sg(t, A['apaga'] + .12, .62))); z = z if t < A['asoma'] else 1.10 + .74 * mu(sg(t, A['asoma'] + .30, .60), 1.2) * (1 - io(sg(t, A['domingo'] - .24, .40))); BO.location = (0, -.012, z); BO.rotation_euler = (0, math.radians(osc(t, -.2, 3.0, 5, 1.6)), 0)
    if t >= A['elige'] - .02:           # sale de la pantalla, flota y entra en el sobre
        ver(BO, True); BO.parent = None; e = ex(sg(t, A['elige'], .75)); m0 = Vector((0, -.14, .93)); s0 = .55
        ml = MO.matrix_world if False else None
        px, py_, pz = mov_pos(t); R0 = Euler(mov_rot(t)).to_matrix(); base = Vector((px, py_, pz)) + R0 @ Vector((0, -.11, .294))
        fl = Vector((.04, -2.95, 2.76)); p = base.lerp(fl, e); sc = lerp(s0, .87, e); rot = [lerp(a, b, e) for a, b in zip(mov_rot(t), (math.radians(-5), math.radians(-4), math.radians(13)))]
        p.z += .05 * math.sin((t - A['elige']) * 2.4) * e; rot[2] += .05 * math.sin((t - A['elige']) * 1.7) * e
        k1 = io(sg(t, A['llega'] - .12, .62)); sob = SOB.location.copy(); k2 = sg(t, A['correo'] - .02, .34); k2 = k2 * k2 * (3 - 2 * k2); RS = SOB.rotation_euler.to_matrix(); ar = sob + RS @ Vector((0, -.012, lerp(3.62, 1.10, k2))); p0 = p.copy(); p = p.lerp(ar, k1); ky = io(sg(t, A['llega'] + .16, .42)); p.y = lerp(p0.y, ar.y, ky); p.z = lerp(p0.z, ar.z, ky); sc = lerp(sc, 1, k1); rz = SOB.rotation_euler.z
        rot = [lerp(a, b, k1) for a, b in zip(rot, (math.radians(-3), 0, rz))]
        BO.location = p; BO.scale = (sc,) * 3; BO.rotation_euler = rot
        if t > A['correo'] + .36: BO.parent = SOB; BO.location = (0, -.012, 1.10); BO.rotation_euler = (0, 0, 0); BO.scale = (1, 1, 1)
    elif oculto: ver(BO, False)
    CAE.hide_render = t > A['tela'] - .02
    if not CAE.hide_render: pon_cae(t)
    for o, a0, vv in ((bandaV, 0, True), (bandaH, .24, False)): pon_banda(o, io(sg(t, A['cinta'] + a0, .50)), vv)
    LAZO.location = (0, float(yF(0, ZL)) - .06, ZL); 
    if t < A['movil2'] + .7:                              # el lazo barato de la taza
        az = -TA_rz(t) - .12; LAZO.parent = TA; LAZO.rotation_euler = (0, 0, az); LAZO.location = (.74 * math.sin(az), -.74 * math.cos(az), .74); LAZO.scale = (.52,) * 3; pon_lazo(mu(sg(t, Wd(3, 'cosa') - .06, .42), 2.1) if t > A['tiron'] else 0, ex(sg(t, Wd(3, 'cosa') + .02, .5)), t)
    else:
        LAZO.parent = SOB; LAZO.rotation_euler = (0, 0, 0); LAZO.scale = (1, 1, 1); pon_lazo(mu(sg(t, A['lazo'], .50), 1.9), ex(sg(t, A['lazo'] + .12, .7)), t)
    # --- puerta
    v1 = A['puerta'] - .35 < t < A['tela'] - .02; v2 = t > A['hora'] - .45; ver(PU, v1 or v2)
    if v1: k = sg(t, A['puerta'] - .3, .85); ang = lerp(-108, 0, 1 - (1 - k) ** 2.2 if k < 1 else 1) + osc(t, A['puerta'] + .55, 2.2, 15, 5); tc_ = A['puerta'] + .45
    else: k = sg(t, A['hora'] - .40, .75); ang = lerp(-108, 0, 1 - (1 - k) ** 2.2) + osc(t, A['hora'] + .35, 2.2, 15, 5); tc_ = A['hora'] + .25; ang = lerp(ang, -112, io(sg(t, A['fin'] + .02, .8)))
    PU.rotation_euler = (0, 0, math.radians(ang)); CA.rotation_euler = (math.radians(osc(t, tc_, 16, 5.2, .9)), math.radians(osc(t, tc_, 5, 4.3, .8)) + (osc(t, A['domingo'] + .2, .05, 8, 2.2) if v1 else 0), 0)
    off.inputs[1].default_value = .22 * t + 1.6 * io(sg(t, A['puerta'] + 1.0, 2.2))
    kd = 1 if v2 else mu(sg(t, A['domingo'], .42), 1.6); ver(HO, (v1 or v2) and kd > .01); HO.location = (0, .02 * (1 - kd), -1.70 + .50 * (1 - min(1.2, kd))); HO.rotation_euler = (math.radians(osc(t, A['domingo'] + .15, 14, 9, 2.2)) if v1 else 0, 0, 0)
    # --- billete: entra, se lee y barre el encuadre (el cambio de escena va escondido detrás)
    b0 = A['billete']; b1 = A['tela'] - .02; ver(TI, b0 <= t < b1 + .75)
    if b0 <= t < b1 + .75:
        k = ex(sg(t, b0, .62)); s = io(sg(t, b1 - .42, .42)); s2 = ex(sg(t, b1, .72)) if t >= b1 else 0
        if t < b1:
            TI.location = (lerp(6.5, lerp(-.03, .22, s), k) + .05 * (t - b0), lerp(-5.2, lerp(-5.4, -13.9, s), k), lerp(1.2, lerp(1.72, 1.23, s), k)); TI.rotation_euler = (0, math.radians(lerp(16, lerp(-5, -8, s), k)), math.radians(lerp(50, lerp(-8, 0, s), k)))
        else:
            cx, cy, cz = c; d = (Vector(g) - Vector(c)).normalized(); p = Vector(c) + d * 2.2; r = CO.rotation_euler.to_matrix(); p += r @ Vector((-4.6 * s2, 0, 0)); TI.location = p; TI.rotation_euler = (math.radians(0), math.radians(-8 - 10 * s2), math.atan2(d.y, d.x) - math.pi / 2)
    # --- móvil
    a1, a2 = A['movil'], A['movil2']; m1 = a1 <= t < A['fuera'] + .7; m2 = a2 <= t < A['llega'] + .75; ver(MO, m1 or m2)
    if m1 or m2:
        MO.location = mov_pos(t); MO.rotation_euler = mov_rot(t); f = TX + '/tel/%04d.jpg' % int(round(t * 30))
        if os.path.exists(f) and f != pant: ipa.image.filepath = f; ipa.image.reload(); pant = f
        P(PA)['Emission Strength'].default_value = (.62 if m1 else .95)
    # --- taza
    ver(TA, A['tiron'] < t < A['movil2'] + .62)
    TA.location = (-.06, 1.0, .004); TA.rotation_euler = (math.radians(osc(t, A['tiron'] + .30, 9, 13, 4.2)), math.radians(osc(t, A['tiron'] + .30, 6, 11, 4.0)), TA_rz(t)); TA.scale = (1.12,) * 3
    for o in lz + colas + [nudo]:
        if t < A['movil2'] + .7 and not Wd(3, 'cosa') - .03 < t < A['movil2'] + .62: o.hide_render = True
    pon_tela(t)
def TA_rz(t): return math.radians(-38 + 16 * ex(sg(t, A['tiron'] + .20, 1.8)))
def mov_pos(t):
    if t < A['fuera'] + .75:
        k = mu(sg(t, A['movil'], .70), .9); o = sg(t, A['fuera'] - .10, .48) ** 2; return (.0 + .9 * o, -2.6, 2.40 - 7.2 * (1 - k) - 7.5 * o + .03 * math.sin(t * 1.8))
    k = mu(sg(t, A['movil2'], .80), .8); o = sg(t, A['llega'] - .16, .52) ** 2; return (0, -1.9 - .12 * math.sin(math.pi * sg(t, A['paga'] - .08, .3)) * -1, 2.40 - 7.0 * (1 - k) - 7.5 * o + .03 * math.sin(t * 1.8))
def mov_rot(t):
    if t < A['fuera'] + .75:
        k = ex(sg(t, A['movil'], 1.0)); o = sg(t, A['fuera'] - .10, .48) ** 2; return (math.radians(lerp(22, -3, k)), math.radians(lerp(-9, 2, k) + 26 * o + osc(t, A['no'] + .02, 2.2, 38, 6)), math.radians(lerp(34, 9, k)))
    k = ex(sg(t, A['movil2'], 1.1)); o = sg(t, A['llega'] - .16, .52) ** 2; return (math.radians(lerp(20, -3, k) + 14 * o - 1.6 * math.sin(math.pi * sg(t, A['paga'] - .08, .3))), math.radians(lerp(8, -1.5, k)), math.radians(lerp(-36, -8, k) + 1.6 * math.sin(t * .9)))

if __name__ == '__main__':
    E_, SPP, OUT = float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; os.makedirs(OUT, exist_ok=True); render_cfg(round(1080 * E_ / 2) * 2, round(1920 * E_ / 2) * 2, SPP)
    if MODO == 'foto': L = [(f'{OUT}/t_{float(x):05.2f}.jpg', float(x)) for x in sys.argv[5].split(',')]
    else: st = int(sys.argv[7]) if len(sys.argv) > 7 else 1; L = [(f'{OUT}/{i:04d}.jpg', i / 30) for i in range(int(sys.argv[5]), int(sys.argv[6]), st)]
    for f, t in L:
        if MODO == 'rango' and os.path.exists(f): continue
        a = time.time(); paso(t); tmp = f.replace('.jpg', '.tmp.jpg'); S.render.filepath = tmp; bpy.ops.render.render(write_still=True); os.replace(tmp, f); print('T', os.path.basename(f), round(time.time() - a, 1), flush=True)
