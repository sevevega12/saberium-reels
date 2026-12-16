import bpy, sys, math, os
from mathutils import Vector
which=sys.argv[1]; pct=int(sys.argv[2]); smp=int(sys.argv[3])
F='/usr/share/fonts/truetype/google-fonts/'
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=smp; S.cycles.use_denoising=True
S.cycles.max_bounces=6; S.cycles.sample_clamp_indirect=4
S.render.resolution_x=1080; S.render.resolution_y=1350; S.render.resolution_percentage=pct
S.render.image_settings.file_format='PNG'; S.view_settings.view_transform='AgX'
try: S.view_settings.look='AgX - Medium High Contrast'
except Exception as e: print(e)
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True
def world(c,s): n=W.node_tree.nodes['Background']; n.inputs[0].default_value=(*c,1); n.inputs[1].default_value=s
def lin(h): 
    v=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)
def mat(name,col,rough=.5,metal=0,coat=0,emit=0,sheen=0,bump=0,bscale=80):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.08; b.inputs['Sheen Weight'].default_value=sheen
    if emit: b.inputs['Emission Color'].default_value=(*col,1); b.inputs['Emission Strength'].default_value=emit
    if bump:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bscale; n.inputs['Detail'].default_value=8
        u=nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.02
        t=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(t.outputs['Object'],n.inputs['Vector'])
        nt.links.new(n.outputs['Fac'],u.inputs['Height']); nt.links.new(u.outputs['Normal'],b.inputs['Normal'])
    return m
def box(loc,size,m,bev=.0,parent=None,seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.scale=size; bpy.ops.object.transform_apply(location=False,scale=True)
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=seg; bpy.ops.object.shade_smooth()
    o.data.materials.append(m)
    if parent: o.parent=parent
    return o
def area(loc,rot,size,e,col=(1,1,1),sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.color=col; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=[math.radians(x) for x in rot]; S.collection.objects.link(o); return o
def text(s,font,size,ext,bev,m,loc,rot=(90,0,0),sp=1):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.font=bpy.data.fonts.load(F+font); c.size=size; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=8
    c.align_x='CENTER'; c.align_y='CENTER'; c.resolution_u=24; c.space_character=sp
    o=bpy.data.objects.new('t',c); o.location=loc; o.rotation_euler=[math.radians(x) for x in rot]; c.materials.append(m); S.collection.objects.link(o); return o
def cam(loc,look,lens,fstop=None,focus=None):
    c=bpy.data.cameras.new('c'); c.sensor_fit='HORIZONTAL'; c.sensor_width=36; c.lens=lens; o=bpy.data.objects.new('c',c); o.location=loc
    o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o); S.camera=o
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=focus
    return o
NAVY=lin('04051C'); BLUE=lin('0A22F1'); SKY=lin('9CC8FF')


import math
DARK=which in ('5','2','4','web') or which=='cover'
if which in ('lupa','estrella','mensaje'): DARK=False
else: DARK=True
bgc=BLUE if DARK else lin('e3e9fb'); obc=(.92,.93,1) if DARK else BLUE
world(bgc,.75 if DARK else .62)
if not DARK: S.view_settings.view_transform='Standard'; S.view_settings.look='None'; S.view_settings.exposure=.12
box((0,3.2,0),(20,.1,20),mat('bg',bgc,.55)); box((0,0,-2.3),(20,9,.1),mat('fl',bgc,.2,coat=.4))
M=mat('ob',obc if DARK else lin('1447EA'),.14 if DARK else .3,coat=1 if DARK else .35); INK=mat('ink',lin('04051C'),.4)
def puff(o,v=.02,it=14):
    bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.convert(target='MESH')
    q=o.modifiers.new('r','REMESH'); q.mode='VOXEL'; q.voxel_size=v; q.use_smooth_shade=True
    z=o.modifiers.new('s','SMOOTH'); z.factor=.5; z.iterations=it
def shape(polys,ext,loc,rot,m=M,v=.02,it=16):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=ext
    for P in polys:
        sp=c.splines.new('POLY'); sp.points.add(len(P)-1)
        for i,(x,y) in enumerate(P): sp.points[i].co=(x,y,0,1)
        sp.use_cyclic_u=True
    o=bpy.data.objects.new('s',c); o.location=loc; o.rotation_euler=[math.radians(a) for a in rot]; c.materials.append(m); S.collection.objects.link(o); puff(o,v,it); return o
def pegado(s,size,loc,rot,off,ext):
    from mathutils import Euler
    R=Euler([math.radians(a) for a in rot]).to_matrix(); p=Vector(loc)+R@Vector((off[0],off[1],ext))
    return text(s,'Poppins-Bold.ttf',size,.012,0,INK,p,rot)
def circ(x,y,r,n=64): return [(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def rrect(w,h,r,n=12):
    P=[]
    for cx,cy,a0 in ((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1):
            a=math.radians(a0+90*i/n); P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return P
if which=='cover':
    o=text('5','Poppins-Bold.ttf',4.3,.42,0,M,(0,0,.62),(90,0,-14)); puff(o)
if which=='lupa':
    R=(88,-6,16)
    bpy.ops.object.empty_add(location=(0,0,0)); e=bpy.context.object
    a=shape([circ(0,0,.86),circ(0,0,.60)],.15,(-.2,0,-.3),(90,0,0)); b=shape([rrect(1.15,.36,.17)],.16,(.72,0,-1.22),(90,45,0))
    g=mat('gl',(.8,.88,1),.02); g.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=1; g.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.25
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=.66,location=(-.2,0,-.3)); q=bpy.context.object; q.scale=(1,.16,1); bpy.ops.object.shade_smooth(); q.data.materials.append(g)
    for x in (a,b,q): x.parent=e
    e.rotation_euler=(math.radians(-6),0,math.radians(20)); e.location=(-.05,0,.05)
if which=='pin':
    P=[]; r=.86; d=2.05; al=math.acos(r/d)
    a0=-math.pi/2+al; a1=1.5*math.pi-al
    for i in range(80):
        a=a0+(a1-a0)*i/79; P.append((r*math.cos(a),r*math.sin(a)))
    P.append((0,-d))
    o=shape([P,circ(0,0,.36)],.28,(.05,0,-.28),(86,8,-22)); o.scale=(.8,.8,.8)
if which=='estrella':
    P=[]
    for i in range(10):
        a=math.pi/2+i*math.pi/5; r=1.38 if i%2==0 else .68; P.append((r*math.cos(a),r*math.sin(a)))
    o=shape([P],.32,(0,0,-.78),(88,9,20),it=26); o.scale=(.9,.9,.9)
if which=='precio':
    P=[(-1.25,.0),(-.62,.74),(1.2,.74),(1.2,-.74),(-.62,-.74)]
    shape([P,circ(-.66,0,.19)],.16,(.1,0,-.78),(90,-16,-16),it=18)
    pegado('desde',.56,(.1,0,-.78),(90,-16,-16),(.33,.03),.165)
if which=='mensaje':
    P=rrect(2.5,1.62,.44); k=[i for i,p in enumerate(P) if p[1]<0 and p[0]<0][-1]
    P=P[:k+1]+[(-.72,-.81),(-.95,-1.32),(-.22,-.81)]+P[k+1:]
    shape([P,circ(-.62,0,.17),circ(0,0,.17),circ(.62,0,.17)],.24,(.0,0,-.62),(88,4,17))
if which=='web':
    shape([rrect(2.7,1.12,.55)],.28,(0,0,-.8),(84,5,-12)); pegado('WEB',.86,(0,0,-.8),(84,5,-12),(0,.02),.285)
k=1 if DARK else .62
area((-3,-3.5,4),(45,0,-40),2.2,420*k,(1,1,1)); area((3.4,-2,1),(80,0,62),1.6,170*k,(.6,.75,1) if DARK else (1,1,1)); area((0,-4,-1),(100,0,0),2,40*k)
cam((0,-7.4,.12),(0,0,.05),78)
os.makedirs('work',exist_ok=True); S.render.filepath=os.path.abspath(f'work/{which}_{pct}.png')
bpy.ops.render.render(write_still=True)
