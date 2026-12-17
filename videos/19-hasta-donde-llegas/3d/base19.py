"""Vídeo 19 · piezas comunes de las dos escenas 3D (Blender como módulo: pip install bpy, Cycles en CPU)."""
import bpy, math, random, os, json
import numpy as np
from mathutils import Vector, Euler, Matrix, noise
AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(AQ); WK = V + '/work'
S = bpy.context.scene; D = bpy.data
for o in list(D.objects): D.objects.remove(o)
lin = lambda h: tuple((c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)))
AZ = lin('0A22F1'); CL = lin('9CC8FF'); NO = lin('04051C'); CALIDO = (1, .50, .16)
def mat(n, c, r=.5, m=0, e=0, coat=0, ec=None, sheen=0, sss=0):
    M = D.materials.new(n); M.use_nodes = True; I = M.node_tree.nodes['Principled BSDF'].inputs
    I['Base Color'].default_value = (*c, 1); I['Roughness'].default_value = r; I['Metallic'].default_value = m; I['Coat Weight'].default_value = coat; I['Sheen Weight'].default_value = sheen
    if e or ec: I['Emission Color'].default_value = (*(ec or c), 1); I['Emission Strength'].default_value = e
    return M
P = lambda M: M.node_tree.nodes['Principled BSDF'].inputs
def nodo(M, k, **a):
    n = M.node_tree.nodes.new(k)
    for q, v in a.items(): setattr(n, q, v)
    return n
def enl(M, a, b): M.node_tree.links.new(a, b)
def grano(M, esc=60, f=.15, dist=.01, col=None):
    """relieve fino y, si se pide, dos tonos mezclados por ruido"""
    c = nodo(M, 'ShaderNodeTexCoord'); n = nodo(M, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = esc; n.inputs['Detail'].default_value = 6
    b = nodo(M, 'ShaderNodeBump'); b.inputs['Strength'].default_value = f; b.inputs['Distance'].default_value = dist
    enl(M, c.outputs['Object'], n.inputs['Vector']); enl(M, n.outputs[0], b.inputs['Height']); enl(M, b.outputs[0], P(M)['Normal'])
    if col:
        r = nodo(M, 'ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .65
        r.color_ramp.elements[0].color = (*col[0], 1); r.color_ramp.elements[1].color = (*col[1], 1); enl(M, n.outputs[0], r.inputs[0]); enl(M, r.outputs[0], P(M)['Base Color'])
    return n
def malla(vs, fs, M=None, liso=True, n='m'):
    me = D.meshes.new(n); me.from_pydata(vs, [], fs)
    for p in me.polygons: p.use_smooth = liso
    o = D.objects.new(n, me); S.collection.objects.link(o)
    for q in (M if isinstance(M, (list, tuple)) else [M]):
        if q: me.materials.append(q)
    return o
def giro(perfil, M, seg=96, centro=(0, 0, 0)):
    """superficie de revolución: perfil = [(r, z), ...]"""
    vs = [(r * math.cos(2 * math.pi * k / seg) + centro[0], r * math.sin(2 * math.pi * k / seg) + centro[1], z + centro[2]) for r, z in perfil for k in range(seg)]
    fs = [(i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k) for i in range(len(perfil) - 1) for k in range(seg)]
    return malla(vs, fs, M)
def caja(x, y, z, sx, sy, sz, M, bev=.02, rot=0):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object
    for v in o.data.vertices: v.co = (v.co.x * sx, v.co.y * sy, v.co.z * sz)
    if bev:
        d = o.modifiers.new('b', 'BEVEL'); d.width = min(bev, min(sx, sy, sz) * .45); d.segments = 3; d.harden_normals = True
        for p in o.data.polygons: p.use_smooth = True
    o.location = (x, y, z); o.rotation_euler = (0, 0, rot); o.data.materials.append(M); return o
def cil(a, b, r, M, v=20, r2=None):
    a, b = Vector(a), Vector(b)
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r if r2 is None else r2, depth=(b - a).length); o = bpy.context.object
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4 or (r2 == 0 and len(p.vertices) == 3)
    o.location = (a + b) / 2; o.rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler(); o.data.materials.append(M); return o
def tubo(pts, r, M, res=3):
    c = D.curves.new('t', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = res; s = c.splines.new('POLY'); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    o = D.objects.new('t', c); S.collection.objects.link(o); c.materials.append(M); return o
def area(loc, tgt, sx, sy, c, e, refl=True):
    l = D.lights.new('a', 'AREA'); l.shape = 'RECTANGLE'; l.size = sx; l.size_y = sy; l.color = c; l.energy = e
    o = D.objects.new('a', l); o.visible_glossy = refl; S.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def punto(loc, c, e, r=.02):
    l = D.lights.new('p', 'POINT'); l.color = c; l.energy = e; l.shadow_soft_size = r; o = D.objects.new('p', l); S.collection.objects.link(o); o.location = loc; o.visible_camera = False; o.visible_glossy = False; return o
FU = {}
def texto(t, tam, loc, M, fuente='Poppins-Bold', rot=(math.pi / 2, 0, 0), ancho=None):
    c = D.curves.new('tx', 'FONT'); c.body = t; c.size = tam; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = .004
    if fuente not in FU:
        import subprocess
        FU[fuente] = D.fonts.load(subprocess.run(['fc-match', '-f', '%{file}', 'Poppins:bold'], capture_output=True, text=True).stdout)
    c.font = FU[fuente]; o = D.objects.new('tx', c); S.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; c.materials.append(M); return o
W = D.worlds.new('w'); S.world = W; W.use_nodes = True; BG = W.node_tree.nodes['Background']
cam = D.cameras.new('c'); CO = D.objects.new('c', cam); S.collection.objects.link(CO); S.camera = CO; cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 24; cam.clip_end = 3000; cam.clip_start = .02
def mira(loc, tgt, roll=0):
    CO.location = loc; CO.rotation_euler = ((Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_matrix() @ Euler((0, 0, roll)).to_matrix()).to_euler()
def cfg(x, y, pct, spp, rapido=False):
    R = S.render; R.engine = 'CYCLES'; R.resolution_x = x; R.resolution_y = y; R.resolution_percentage = pct; C = S.cycles; C.device = 'CPU'; C.samples = spp; C.use_denoising = True; C.denoiser = 'OPENIMAGEDENOISE'
    C.denoising_prefilter = 'FAST' if rapido else 'ACCURATE'; C.denoising_quality = 'BALANCED' if rapido else 'HIGH'; C.max_bounces = 4; C.diffuse_bounces = 2; C.glossy_bounces = 2; C.transparent_max_bounces = 12; C.transmission_bounces = 2
    C.sample_clamp_indirect = 3; C.sample_clamp_direct = 14; C.caustics_reflective = C.caustics_refractive = False; C.use_adaptive_sampling = False; C.use_light_tree = not rapido; C.seed = 3
    R.use_persistent_data = True; S.view_settings.view_transform = 'Khronos PBR Neutral'
class Pueblo:
    """casitas con tejado nevado y ventanas que se encienden todas a la vez (self.vent) más sus farolas"""
    def __init__(s, n, paredes, teja, nieve, marco):
        s.vent = mat('vent' + n, (.02, .025, .06), .2, ec=CALIDO, e=0); s.par = paredes; s.teja = teja; s.nieve = nieve; s.marco = marco; s.luces = []
    def casa(s, x, y, z, a, f, h, rot, k=1., vent=(2, 1)):
        c, q = math.cos(rot), math.sin(rot); T = lambda u, v, w: (x + u * c - v * q, y + u * q + v * c, z + w)
        a *= k; f *= k; h *= k; t = a * .46; al = .10 * a; gr = .085 * a
        pa = random.choice(s.par); b = -.3 * h
        malla([T(u, v, w) for w in (b, h) for u, v in ((-a / 2, -f / 2), (a / 2, -f / 2), (a / 2, f / 2), (-a / 2, f / 2))] + [T(0, -f / 2, h + t), T(0, f / 2, h + t)],
              [(0, 1, 5, 8, 4), (1, 2, 6, 5), (2, 3, 7, 9, 6), (3, 0, 4, 7)], pa, False)
        for M, g0, g1, ex in ((s.teja, 0, gr * .5, al), (s.nieve, gr * .5, gr * 1.7, al * .8)):
            for sg in (-1, 1):
                u1 = sg * (a / 2 + ex); w1 = h - ex * t / (a / 2); vs = []
                for v in (-f / 2 - ex, f / 2 + ex):
                    vs += [T(0, v, h + t + g0), T(u1, v, w1 + g0), T(u1, v, w1 + g1), T(0, v, h + t + g1)]
                o = malla(vs, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)], M, False)
                d = o.modifiers.new('b', 'BEVEL'); d.width = gr * .35; d.segments = 2
        e = .004 * k; nx, nz = vent; vw = a * .17; vh = h * (.34 if nz == 1 else .24)
        def v(u, w, lado):
            p = lambda du, dw, g: (T(u + du, -f / 2 - g, w + dw) if lado == 0 else T(a / 2 * lado + g * lado, u + du, w + dw))
            for m, g, r in ((s.marco, e, 1.35), (s.vent, e * 1.8, 1.)):
                malla([p(-vw / 2 * r, -vh / 2 * r, g), p(vw / 2 * r, -vh / 2 * r, g), p(vw / 2 * r, vh / 2 * r, g), p(-vw / 2 * r, vh / 2 * r, g)], [(0, 1, 2, 3)], m, False)
        for j in range(nz):
            for i in range(nx): v((i - (nx - 1) / 2) * a * .42, h * (.55 if nz == 1 else .30 + .42 * j), 0)
            for l in (-1, 1): v(0, h * (.55 if nz == 1 else .30 + .42 * j), l)
        if random.random() < .6: caja(*T(a * .22, f * .15, h + t * .75), a * .13, a * .13, a * .35, pa, a * .01, rot)
    def torre(s, x, y, z, a, h, rot, k=1.):
        a *= k; h *= k; c, q = math.cos(rot), math.sin(rot); T = lambda u, v, w: (x + u * c - v * q, y + u * q + v * c, z + w)
        caja(x, y, z + h / 2, a, a, h * 1.2, s.par[0], a * .03, rot); caja(x, y, z + h * 1.1, a * 1.16, a * 1.16, a * .14, s.par[0], a * .03, rot)
        g = a / 2 + .004 * k
        for p in (lambda u, w: T(u, -g, w), lambda u, w: T(g, u, w), lambda u, w: T(-g, u, w)):
            for m, r, dd in ((s.vent, 1, 0),):
                w0 = h * .84; arco = [(a * .2 * math.cos(t), a * .22 * math.sin(t) + w0 + a * .25) for t in np.linspace(0, math.pi, 9)]
                pts = [(-a * .2, w0 - a * .2), (a * .2, w0 - a * .2)] + arco; malla([p(*q) for q in pts], [tuple(range(len(pts)))], m, False)
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=a * .86, radius2=0, depth=a * 1.5, location=(x, y, z + h * 1.1 + a * .82), rotation=(0, 0, rot + math.pi / 4)); bpy.context.object.data.materials.append(s.nieve)
        tubo([(x, y, z + h * 1.1 + a * 1.5), (x, y, z + h * 1.1 + a * 2.1)], a * .035, s.marco); tubo([T(-a * .16, 0, h * 1.1 + a * 1.85), T(a * .16, 0, h * 1.1 + a * 1.85)], a * .035, s.marco)
    def farola(s, x, y, z, e, r=.01): s.luces.append((punto((x, y, z), CALIDO, 0, r), e))
    def luz(s, k, fuerza=9):
        P(s.vent)['Emission Strength'].default_value = fuerza * k
        for o, e in s.luces: o.data.energy = e * k
def pino(x, y, z, h, Mt, Mn):
    for j in range(3):
        zz = z + h * (.18 + .25 * j); r = h * (.30 - .075 * j)
        cil((x, y, zz), (x, y, zz + h * .36), r, Mt, 9, 0); cil((x, y, zz + h * .13), (x, y, zz + h * .375), r * .72, Mn, 9, 0)
