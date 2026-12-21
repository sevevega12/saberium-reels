import bpy, sys, math, os
from mathutils import Vector
which=sys.argv[1]; pct=int(sys.argv[2]); smp=int(sys.argv[3])
F='/usr/share/fonts/truetype/google-fonts/'
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=smp; S.cycles.use_denoising=True
S.cycles.max_bounces=6; S.cycles.sample_clamp_indirect=4
S.render.resolution_x=1080; S.render.resolution_y=int(sys.argv[4]); S.render.resolution_percentage=pct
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
def phone(img,rot,loc,sc=1):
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
    root.rotation_euler=[math.radians(x) for x in rot]; root.location=loc; root.scale=(sc,sc,sc); return root
def cyl(loc,r,h,m,parent,v=64,bev=.0):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=h,location=loc); o=bpy.context.object; bpy.ops.object.shade_smooth()
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=6; d.limit_method='ANGLE'
    o.data.materials.append(m); o.parent=parent; return o
# Llave de latón con etiqueta de cartón (historias y carrusel del 21 de diciembre de 2026: inmobiliarias).
def llave(rot,loc,sc,tag='3º B',tagrot=-28):
    root=bpy.data.objects.new('ll',None); S.collection.objects.link(root)
    brass=mat('brass',lin('d2a656'),.22,metal=1)
    # cabeza: anillo grueso con cuello
    bpy.ops.mesh.primitive_torus_add(major_radius=.5,minor_radius=.14,major_segments=96,minor_segments=32,location=(-1.45,0,0),rotation=(math.radians(90),0,0))
    t=bpy.context.object; t.scale=(1,1,1); bpy.ops.object.shade_smooth(); t.data.materials.append(brass); t.parent=root
    # cuello y anillos del tallo
    c=cyl((-.82,0,0),.13,.22,brass,root,bev=.03); c.rotation_euler=(0,math.radians(90),0)
    for x in (-.62,-.52):
        r=cyl((x,0,0),.15,.05,brass,root,bev=.015); r.rotation_euler=(0,math.radians(90),0)
    s=cyl((.35,0,0),.085,1.75,brass,root,bev=.02); s.rotation_euler=(0,math.radians(90),0)
    # paletón con dientes
    box((.95,0,-.28),(.5,.08,.42),brass,.02,root)
    for x,h in ((.78,.16),(.95,.1),(1.12,.2)):
        box((x,0,-.49-h/2+.02),(.11,.08,h),brass,.015,root)
    box((1.22,0,-.05),(.08,.08,.18),brass,.02,root)
    # etiqueta de cartón colgando del anillo
    tg=bpy.data.objects.new('tg',None); S.collection.objects.link(tg); tg.parent=root; tg.location=(-1.45,0,-.5)
    card=mat('card',lin('efe3c8'),.8,bump=.05,bscale=40)
    k=box((0,0,0),(.62,.02,1.0),card,.03,tg); k.location=(0,.05,-.82)
    bpy.ops.mesh.primitive_torus_add(major_radius=.07,minor_radius=.022,major_segments=48,minor_segments=12,location=(0,.03,-.42),rotation=(math.radians(90),0,0))
    e=bpy.context.object; bpy.ops.object.shade_smooth(); e.data.materials.append(brass); e.parent=tg
    # cordel rojo del anillo a la etiqueta
    cu=bpy.data.curves.new('cu','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.014; cu.bevel_resolution=4
    sp=cu.splines.new('BEZIER'); sp.bezier_points.add(2)
    for i,(p) in enumerate(((0,-.02,.36),(-.06,-.05,.05),(0,0,-.38))):
        bp=sp.bezier_points[i]; bp.co=p; bp.handle_left_type=bp.handle_right_type='AUTO'
    o=bpy.data.objects.new('cord',cu); S.collection.objects.link(o); cu.materials.append(mat('cord',lin('b8322a'),.7)); o.parent=tg
    if tag:
        ink=mat('ink',lin('1d2a6b'),.5)
        tx=text(tag,'Lora-Italic-Variable.ttf',min(.3,1.05/len(tag)),.0,.005,ink,(0,.035,-.86),rot=(90,0,0)); tx.parent=tg
    tg.rotation_euler=(0,math.radians(tagrot),0)
    root.rotation_euler=[math.radians(x) for x in rot]; root.location=loc; root.scale=(sc,sc,sc); return root
P={
 # historias (1080x1920)
 'k1':dict(bg='2b3140',H=1920,lens=70,ph=[('pantallas/clon-a.png',(4,0,7),(-1.02,.3,-.8),1.0),('pantallas/clon-b.png',(2,0,0),(0,0,-.7),1.0),('pantallas/clon-c.png',(4,0,-7),(1.02,.3,-.8),1.0)],ll=None),
 'k2':dict(bg='efe6d6',H=1920,lens=100,ph=[('pantallas/albar.png',(-3,0,7),(.34,0,-.33),.93)],ll=((0,55,4),(-.3,-.5,-.32),.4,'Albar',-50)),
 'k3':dict(bg='1f4a3a',H=1920,lens=70,ph=[],ll=((0,20,-12),(.1,0,-.95),.8,'Tu web',-14)),
 # carrusel (1080x1350)
 'c-portada':dict(bg='0A22F1',H=1350,lens=62,ph=[],ll=((0,-21,-12),(.2,0,.12),.9,'3º B',17)),
 'c-clones':dict(bg='2b3140',H=1350,lens=80,ph=[('pantallas/clon-a.png',(4,0,7),(-.92,.3,-.42),.85),('pantallas/clon-b.png',(2,0,0),(0,0,-.35),.85),('pantallas/clon-c.png',(4,0,-7),(.92,.3,-.42),.85)],ll=None),
 'c-albar':dict(bg='e7dcc6',H=1350,lens=90,ph=[('pantallas/albar.png',(-3,0,-9),(.62,0,-.22),.85)],ll=None),
 'c-portal':dict(bg='f2cdb8',H=1350,lens=90,ph=[('pantallas/portal.png',(-3,0,-9),(.62,0,-.22),.85)],ll=None),
 'c-cielo':dict(bg='2a211b',H=1350,lens=90,ph=[('pantallas/cielo.png',(-3,0,-9),(.62,0,-.22),.85)],ll=None),
 'c-nido':dict(bg='cfee4a',H=1350,lens=90,ph=[('pantallas/nido.png',(-3,0,-9),(.62,0,-.22),.85)],ll=None),
 'c-cuatro':dict(bg='04051C',H=1350,lens=70,ph=[('pantallas/albar.png',(3,0,9),(-1.17,.2,-.22),.78),('pantallas/portal.png',(2,0,3),(-.39,0,-.17),.78),('pantallas/cielo.png',(2,0,-3),(.39,0,-.17),.78),('pantallas/nido.png',(3,0,-9),(1.17,.2,-.22),.78)],ll=None),
 'c-cierre':dict(bg='1f4a3a',H=1350,lens=95,ph=[('pantallas/albar.png',(-3,0,7),(.66,0,-.32),.8)],ll=((0,55,4),(-.26,-.5,-.25),.42,'Tu web',-50)),
}
p=P[which]; S.render.resolution_y=p['H']
C=lin(p['bg']); world(C,.55); box((0,4.2,0),(30,.1,30),mat('bg',C,.6))
S.view_settings.view_transform='Standard'; S.view_settings.look='None'
for a in p['ph']: phone(*a)
if p['ll']: llave(*p['ll'])
area((-2.8,-3.2,3.2),(48,0,-40),1.8,95,(1,1,1)); area((3,-1.5,.8),(82,0,64),1.5,70,(.75,.85,1)); area((0,2.4,2.8),(-50,0,0),1.6,80,(1,1,1)); area((0,-4,-1.6),(112,0,0),2,16)
cam((0,-6.2,0),(0,0,0),p['lens'])
os.makedirs('work',exist_ok=True); S.render.filepath=os.path.abspath(f'work/{which}_{pct}.png')
bpy.ops.render.render(write_still=True)
