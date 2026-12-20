import bpy, sys, math, os
from mathutils import Vector
which=sys.argv[1]; pct=int(sys.argv[2]); smp=int(sys.argv[3])
F='/usr/share/fonts/truetype/google-fonts/'
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=smp; S.cycles.use_denoising=True
S.cycles.max_bounces=6; S.cycles.sample_clamp_indirect=4
S.render.resolution_x=1080; S.render.resolution_y=1920; S.render.resolution_percentage=pct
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


import bmesh
def roundy(o,r,seg=16):
    bm=bmesh.new(); bm.from_mesh(o.data); ed=[e for e in bm.edges if abs((e.verts[0].co-e.verts[1].co).normalized().y)>.9]
    bmesh.ops.bevel(bm,geom=ed,offset=r,segments=seg,profile=.5,affect='EDGES'); bm.to_mesh(o.data); bm.free()
def phone(img,rot,loc):
    ph=2.0; pw=ph*390/844; T=.16
    root=bpy.data.objects.new('r',None); S.collection.objects.link(root)
    side=mat('side',lin('0c0f2c'),.25,coat=.8)
    b=box((0,0,0),(pw+.05,T,ph+.05),side,0,root); roundy(b,.11); d=b.modifiers.new('b','BEVEL'); d.width=.02; d.segments=5; d.limit_method='ANGLE'
    s=box((0,-T/2-.001,0),(pw,.004,ph),side,0,root); roundy(s,.095)
    m=bpy.data.materials.new('scr'); m.use_nodes=True; nt=m.node_tree; bs=nt.nodes['Principled BSDF']
    im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.abspath(img)); im.extension='EXTEND'
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeCombineXYZ'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sp.inputs[0])
    def mth(op,a,v):
        n=nt.nodes.new('ShaderNodeMath'); n.operation=op; nt.links.new(a,n.inputs[0]); n.inputs[1].default_value=v; return n.outputs[0]
    nt.links.new(mth('ADD',mth('DIVIDE',sp.outputs[0],pw),.5),mp.inputs[0]); nt.links.new(mth('ADD',mth('DIVIDE',sp.outputs[2],ph),.5),mp.inputs[1])
    nt.links.new(mp.outputs[0],im.inputs['Vector']); bs.inputs['Base Color'].default_value=(.01,.01,.012,1); nt.links.new(im.outputs[0],bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value=1.0
    bs.inputs['Roughness'].default_value=.2; bs.inputs['Coat Weight'].default_value=.25; s.data.materials.clear(); s.data.materials.append(m)
    root.rotation_euler=[math.radians(x) for x in rot]; root.location=loc; return root
def cyl(loc,r,h,m,parent,v=64,bev=.0):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=h,location=loc); o=bpy.context.object; bpy.ops.object.shade_smooth()
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=6; d.limit_method='ANGLE'
    o.data.materials.append(m); o.parent=parent; return o
# 21 · La luz roja: castillo de cuento inventado (no es el de Disney), al anochecer, con luz roja de obstáculo.
# python3 castillo.py ESTADO PCT MUESTRAS   ·   ESTADO: off | on | mala | buena
import random
random.seed(7)
def cone(loc,r,h,m,parent=None,v=64):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=0,depth=h,location=loc); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(m)
    if parent: o.parent=parent
    return o
def stone():
    m=mat('stone',lin('eadfca'),.75,bump=.25,bscale=40); return m
ROOF=mat('roof',lin('1b2fa8'),.35,coat=.6)
GOLD=mat('gold',lin('d9b46a'),.25,metal=1)
WIN=mat('win',lin('ffb45c'),emit=4)
def tower(x,y,r,h,rh,root,windows=3):
    st=STONE
    cyl((x,y,h/2),r,h,st,root,v=64)
    cyl((x,y,h+.04),r*1.12,.08,st,root,v=64)
    cone((x,y,h+.08+rh/2),r*1.22,rh,ROOF,root)
    cyl((x,y,h+.08+rh+.08),.012,.16,GOLD,root,v=12)
    for k in range(windows):
        z=h*(.35+.5*k/max(1,windows-1)) if windows>1 else h*.6
        box((x,y-r*.98,z),(r*.18,.02,r*.34),WIN,0,root)
def build(beacon):
    root=bpy.data.objects.new('cs',None); S.collection.objects.link(root)
    # main hall
    box((0,.2,.75),(1.7,1.0,1.5),STONE,.01,root)
    for i in range(9): box((-.8+i*.2,-.32,1.55),(.1,.08,.12),STONE,0,root)
    box((0,.2,1.75),(1.2,.8,.5),STONE,.01,root)
    cone((0,.2,2.3),.95,.9,ROOF,root,v=4).rotation_euler=(0,0,math.radians(45))
    # gate
    box((0,-.31,.35),(.36,.04,.6),mat('door',lin('3a2a1e'),.6),0,root)
    for x in (-.5,.5):
        box((x,-.31,.95),(.14,.02,.26),WIN,0,root)
    # towers
    tower(-1.0,-.05,.26,1.9,.7,root); tower(1.0,-.05,.26,1.9,.7,root)
    tower(-.55,.55,.2,2.5,.6,root,2); tower(.6,.5,.2,2.3,.6,root,2)
    tower(-1.45,.5,.18,1.3,.5,root,2); tower(1.45,.45,.18,1.4,.5,root,2)
    # tall central spire tower
    cyl((0,.3,2.6),.24,2.0,STONE,root,v=64); cyl((0,.3,3.62),.28,.08,STONE,root,v=64)
    for k in range(3): box((0,.3-.235,2.3+k*.4),(.06,.02,.14),WIN,0,root)
    cone((0,.3,4.66),.3,2.0,ROOF,root)
    top=5.66
    cyl((0,.3,top+.06),.018,.14,GOLD,root,v=12)
    # obstruction light
    cyl((0,.3,top+.16),.05,.06,mat('hous',lin('202024'),.4),root,v=32)
    if beacon:
        rg=mat('red',lin('ff2a1a'),.1,emit=40)
        l=bpy.data.lights.new('rb','POINT'); l.energy=30; l.color=(1,.1,.06); l.shadow_soft_size=.05; lo=bpy.data.objects.new('rb',l); lo.location=(0,.15,top+.3); S.collection.objects.link(lo)
        l2=bpy.data.lights.new('rb2','POINT'); l2.energy=2200; l2.color=(1,.12,.06); l2.shadow_soft_size=.3; lo2=bpy.data.objects.new('rb2',l2); lo2.location=(0,-.4,top+.6); S.collection.objects.link(lo2)
    else:
        rg=mat('red',lin('5a0c0c'),.1,coat=1)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=.07,location=(0,.3,top+.22)); o=bpy.context.object; o.scale=(1,1,1.2); bpy.ops.object.shade_smooth(); o.data.materials.append(rg); o.parent=root
    return root
def sky():
    nt=W.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); cr=nt.nodes.new('ShaderNodeValToRGB')
    nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],cr.inputs[0]); nt.links.new(cr.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.0
    r=cr.color_ramp; r.elements[0].position=.0; r.elements[0].color=(*lin('f29a6e'),1); r.elements[1].position=.42; r.elements[1].color=(*lin('0d1440'),1)
    e=r.elements.new(.05); e.color=(*lin('c46a8e'),1); e2=r.elements.new(.15); e2.color=(*lin('4a3f8e'),1); e3=r.elements.new(.26); e3.color=(*lin('1f2766'),1)
    # stars
    sm=mat('star',(1,1,1),emit=6)
    for i in range(70):
        x=random.uniform(-8,8); z=random.uniform(6,14); s=random.uniform(.008,.022)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=8,ring_count=4,radius=s,location=(x,13,z)); bpy.context.object.data.materials.append(sm)
def ground():
    g=mat('hill',lin('1d2a2a'),.9,bump=.4,bscale=6)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=1,location=(0,.4,-1.6)); h=bpy.context.object; h.scale=(6,3.2,1.62); bpy.ops.object.shade_smooth(); h.data.materials.append(g)
    far=mat('far',lin('241f45'),.9)
    for x,z,sx in ((-5,-2.2,4),(4.5,-2.4,4.5),(0,-3,6)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=1,location=(x,8,z)); o=bpy.context.object; o.scale=(sx,1,3); bpy.ops.object.shade_smooth(); o.data.materials.append(far)
STONE=stone()
which=sys.argv[1]
S.view_settings.view_transform='AgX'
if which in ('off','on'):
    sky(); ground(); build(which=='on')
    sun=bpy.data.lights.new('s','SUN'); sun.energy=2.2; sun.color=(1,.72,.55); sun.angle=math.radians(3); so=bpy.data.objects.new('s',sun); so.rotation_euler=(math.radians(80),0,math.radians(-58)); S.collection.objects.link(so)
    area((0,-6,2),(80,0,0),6,180,(.55,.6,1))
    cam((0,-6.4,.45),(0,0,2.75),30)
elif which=='avion':
    S.render.film_transparent=True; world(lin('30305a'),.6); S.view_settings.view_transform='Standard'; S.render.resolution_y=540
    body=mat('pl',lin('c9cfe0'),.3,metal=.2,coat=.6); root=bpy.data.objects.new('pl',None); S.collection.objects.link(root)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=.16,depth=2.2,location=(0,0,0),rotation=(0,math.radians(90),0)); f=bpy.context.object; bpy.ops.object.shade_smooth(); f.data.materials.append(body); f.parent=root
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=.16,location=(-1.1,0,0)); n=bpy.context.object; n.scale=(2.2,1,1); bpy.ops.object.shade_smooth(); n.data.materials.append(body); n.parent=root
    bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=.16,radius2=.04,depth=.6,location=(1.4,0,.04),rotation=(0,math.radians(90),0)); c=bpy.context.object; bpy.ops.object.shade_smooth(); c.data.materials.append(body); c.parent=root
    w=box((-.05,0,-.04),(.5,2.6,.04),body,.02,root); w.rotation_euler=(0,0,math.radians(-22))
    box((1.45,0,.3),(.36,.04,.5),body,.02,root).rotation_euler=(0,math.radians(-25),0)
    box((1.5,0,.06),(.25,.9,.03),body,.01,root)
    for y in (-.62,.62):
        bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=.08,depth=.42,location=(-.25,y,-.14),rotation=(0,math.radians(90),0)); e=bpy.context.object; bpy.ops.object.shade_smooth(); e.data.materials.append(mat('eng',lin('8a90a8'),.35,metal=.5)); e.parent=root
    for i in range(10): box((-.7+i*.15,-.158,.05),(.07,.01,.06),mat('wn',lin('ffd9a0'),emit=3),0,root)
    root.rotation_euler=(math.radians(14),math.radians(4),math.radians(-28))
    area((-2,-3,4),(40,0,-30),2,300,(1,.8,.75)); area((2,-2,-1),(110,0,40),2,120,(.6,.7,1))
    cam((0,-7,0),(0,0,0),70)
else:
    S.render.film_transparent=True; world(lin('30305a'),.5); S.view_settings.view_transform='Standard'
    phone('mala.png' if which=='mala' else 'buena.png',(4,0,-6),(0,0,0))
    if which=='mala':
        root=bpy.data.objects.new('bk',None); S.collection.objects.link(root)
        cyl((0,0,1.08),.07,.1,mat('hous',lin('202024'),.4),root,v=32)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=.11,location=(0,0,1.2)); o=bpy.context.object; o.scale=(1,1,1.15); bpy.ops.object.shade_smooth(); o.data.materials.append(mat('red',lin('ff2412'),.1,emit=2.2)); o.parent=root
        root.rotation_euler=(math.radians(4),0,math.radians(-6))
        l=bpy.data.lights.new('rb','POINT'); l.energy=60; l.color=(1,.1,.06); l.shadow_soft_size=.1; lo=bpy.data.objects.new('rb',l); lo.location=(0,-.45,1.15); S.collection.objects.link(lo)
        area((-2.8,-3.2,3.2),(48,0,-40),1.8,45,(1,.85,.85)); area((3,-1.5,.8),(82,0,64),1.5,40,(1,.6,.6))
    else:
        area((-2.8,-3.2,3.2),(48,0,-40),1.8,95,(1,1,1)); area((3,-1.5,.8),(82,0,64),1.5,70,(.75,.85,1)); area((0,2.4,2.8),(-50,0,0),1.6,80,(1,1,1))
    cam((0,-6.2,.12),(0,0,.12),136)
os.makedirs('img',exist_ok=True); S.render.filepath=os.path.abspath(f'img/{which}_{pct}.png')
bpy.ops.render.render(write_still=True)
