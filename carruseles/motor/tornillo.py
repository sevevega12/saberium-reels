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
# Tornillo de acero con tuerca (historias y carrusel del 22 de diciembre de 2026: talleres). oxido=1 lo pone oxidado.
def metal(name,oxido):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    if not oxido:
        b.inputs['Base Color'].default_value=(*lin('d4d7dd'),1); b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=.17
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=300; n.inputs['Detail'].default_value=4
        u=nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.04; u.inputs['Distance'].default_value=.01; nt.links.new(n.outputs['Fac'],u.inputs['Height']); nt.links.new(u.outputs['Normal'],b.inputs['Normal'])
        return m
    tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5; n.inputs['Detail'].default_value=12; n.inputs['Roughness'].default_value=.65
    nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.38; e[0].color=(*lin('3a1a0c'),1); e[1].position=.62; e[1].color=(*lin('b2541c'),1)
    q=e.new(.5); q.color=(*lin('7a3412'),1); nt.links.new(n.outputs['Fac'],r.inputs['Fac'])
    ao=nt.nodes.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value=.08; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.85
    nt.links.new(r.outputs['Color'],mx.inputs[6]); nt.links.new(ao.outputs['AO'],mx.inputs[7]); nt.links.new(mx.outputs[2],b.inputs['Base Color'])
    k=nt.nodes.new('ShaderNodeValToRGB'); k.color_ramp.elements[0].position=.3; k.color_ramp.elements[0].color=(.55,.55,.55,1); k.color_ramp.elements[1].position=.34; k.color_ramp.elements[1].color=(0,0,0,1)
    nt.links.new(n.outputs['Fac'],k.inputs['Fac']); nt.links.new(k.outputs['Color'],b.inputs['Metallic'])
    b.inputs['Roughness'].default_value=.78
    n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=60; n2.inputs['Detail'].default_value=10; nt.links.new(tc.outputs['Object'],n2.inputs['Vector'])
    u=nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.18; u.inputs['Distance'].default_value=.01; nt.links.new(n2.outputs['Fac'],u.inputs['Height']); nt.links.new(u.outputs['Normal'],b.inputs['Normal'])
    return m
def hexa(r,h,z,m,parent,hole=0):
    bpy.ops.mesh.primitive_cylinder_add(vertices=6,radius=r,depth=h,location=(0,0,z)); o=bpy.context.object
    if hole:
        bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=hole,depth=h*3,location=(0,0,z)); hc=bpy.context.object
        bo=o.modifiers.new('h','BOOLEAN'); bo.object=hc; bo.operation='DIFFERENCE'; bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='h'); bpy.data.objects.remove(hc)
    d=o.modifiers.new('b','BEVEL'); d.width=.035; d.segments=4; d.limit_method='ANGLE'; o.data.materials.clear(); o.data.materials.append(m); o.parent=parent
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40)); return o
def tornillo(rot,loc,sc,oxido=0,tuerca=-1.25,L=2.2):
    root=bpy.data.objects.new('tor',None); S.collection.objects.link(root); m=metal('acero',oxido)
    hexa(.56,.4,.2,m,root)
    w=cyl((0,0,-.03),.66,.06,m,root,bev=.015)
    core=cyl((0,0,-L/2-.03),.255,L-.04,m,root,bev=.04)
    # rosca: perfil triangular girado en hélice
    P=.12; me=bpy.data.meshes.new('ro'); me.from_pydata([(.25,0,0),(.335,0,P*.45),(.25,0,P*.9)],[(0,1),(1,2)],[]); o=bpy.data.objects.new('ro',me); S.collection.objects.link(o)
    s=o.modifiers.new('s','SCREW'); s.axis='Z'; s.screw_offset=P; s.steps=48; s.render_steps=48; s.iterations=int((L-.25)/P); s.use_smooth_shade=True; s.use_merge_vertices=True
    o.location=(0,0,-L+.08); o.data.materials.append(m); o.parent=root
    k=cyl((0,0,-L+.11),.342,.22,m,root,bev=.012)
    bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=.22,radius2=.342,depth=.1,location=(0,0,-L-.05)); k=bpy.context.object; bpy.ops.object.shade_smooth(); k.data.materials.append(m); k.parent=root
    if tuerca is not None: hexa(.5,.34,tuerca,m,root,hole=.27)
    root.rotation_euler=[math.radians(x) for x in rot]; root.location=loc; root.scale=(sc,sc,sc); return root
P={
 # historias (1080x1920)
 't1':dict(bg='2a2624',H=1920,lens=100,ph=[('pantallas/taller-mala.png',(-3,0,8),(.36,0,-.42),.95)],tor=[((10,-118,-20),(-.5,-.9,-1.02),.5,1)]),
 't2':dict(bg='d9d5cc',H=1920,lens=100,ph=[('pantallas/biela.png',(-3,0,-8),(.34,0,-.42),.95)],tor=[((8,-62,30),(-.52,-.8,-1.02),.46,0)]),
 't3':dict(bg='e2622b',H=1920,lens=80,ph=[],tor=[((14,-55,24),(.1,0,-.8),.75,0)]),
 # carrusel (1080x1350)
 'c-portada':dict(bg='e2622b',H=1350,lens=50,ph=[],tor=[((22,-42,36),(.42,-.4,.42),1.75,0)]),
 'c-tornillo':dict(bg='3a434c',H=1350,lens=70,ph=[],tor=[((10,-118,-20),(.15,-.2,.05),.95,1)]),
 'c-foto':dict(bg='d9d5cc',H=1350,lens=90,ph=[('pantallas/biela-foto.png',(-3,0,-8),(.44,0,-.56),1.15)],tor=[((10,-118,-20),(-.74,-.6,-1.0),.36,1)]),
 'c-itv':dict(bg='e2622b',H=1350,lens=90,ph=[('pantallas/biela-itv.png',(-3,0,8),(.42,0,-.56),1.15)],tor=[]),
 'c-estado':dict(bg='2a2624',H=1350,lens=90,ph=[('pantallas/biela-estado.png',(-3,0,-8),(.44,0,-.56),1.15)],tor=[]),
 'c-frase':dict(bg='d9d5cc',H=1350,lens=70,ph=[],tor=[((10,-118,-20),(-.55,0,-.45),.62,1),((12,-58,28),(.62,-.45,-.5),.58,0)]),
 'c-cierre':dict(bg='0A22F1',H=1350,lens=90,ph=[('pantallas/biela.png',(-3,0,-8),(.56,0,-.7),1.12)],tor=[((8,-62,30),(-.62,-.6,-.9),.4,0)]),
 'img-cromo':dict(bg='c9c6c0',H=1080,lens=50,ph=[],tor=[((12,-58,28),(.15,0,.15),1.05,0)]),
 'img-oxido':dict(bg='e9e4dc',H=1080,lens=50,ph=[],tor=[((12,-58,28),(.15,0,.15),1.05,1)]),
 'img-nuevo':dict(bg='e9e4dc',H=1080,lens=50,ph=[],tor=[((12,-58,28),(.15,0,.15),1.05,0)]),
}
p=P[which]; S.render.resolution_y=p['H']
C=lin(p['bg']); world(C,.55); box((0,4.2,0),(30,.1,30),mat('bg',C,.6))
S.view_settings.view_transform='Standard'; S.view_settings.look='None'
for a in p['ph']: phone(*a)
for t in p['tor']: tornillo(*t)
area((-2.8,-3.2,3.2),(48,0,-40),1.8,95,(1,1,1)); area((3,-1.5,.8),(82,0,64),1.5,70,(.75,.85,1)); area((0,2.4,2.8),(-50,0,0),1.6,80,(1,1,1)); area((0,-4,-1.6),(112,0,0),2,16)
area((-1.5,-3.5,4.5),(35,0,-15),5,140,(1,.97,.93)); area((4.5,-2.5,-.5),(95,0,70),3,60,(1,.6,.35))
cam((0,-6.2,0),(0,0,0),p['lens'])
os.makedirs('work',exist_ok=True); S.render.filepath=os.path.abspath(f'work/{which}_{pct}.png')
bpy.ops.render.render(write_still=True)
