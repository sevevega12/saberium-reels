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
def bottle(col,rot,loc,sc,cap='0b0b10',label=True):
    root=bpy.data.objects.new('bt',None); S.collection.objects.link(root)
    red=mat('pol',lin(col),.06,coat=1); red.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.15
    b=box((0,0,0),(.62,.44,.6),red,.17,root,10)
    glass=mat('gl',(.95,.95,.97),.02,coat=1); g=glass.node_tree.nodes['Principled BSDF']; g.inputs['Transmission Weight'].default_value=1; g.inputs['IOR'].default_value=1.45
    cyl((0,0,.33),.11,.1,glass,root)
    cm=mat('cap',lin(cap),.12,coat=1)
    c=cyl((0,0,.72),.12,.72,cm,root,bev=.03)
    gold=mat('gold',lin('d9b46a'),.22,metal=1)
    cyl((0,0,.39),.135,.05,gold,root,bev=.01)
    if label:
        t=text('Nácar','Lora-Italic-Variable.ttf',.15,.004,0,mat('lab',(1,1,1),.4),(0,-.222,-.02))
        t.parent=root
    root.rotation_euler=[math.radians(x) for x in rot]; root.location=loc; root.scale=(sc,sc,sc); return root

def sphere(loc,r,m,parent,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=r,location=loc); o=bpy.context.object; o.scale=sc; bpy.ops.object.shade_smooth(); o.data.materials.append(m); o.parent=parent; return o
def campana(lift,tilt,ph=None):
    root=bpy.data.objects.new('cl',None); S.collection.objects.link(root)
    cer=mat('cer',lin('f7f3ec'),.18,coat=.6)
    cyl((0,0,-.04),1.55,.08,cer,root,v=128,bev=.03); cyl((0,0,.02),1.15,.05,cer,root,v=128,bev=.02)
    silver=mat('sil',lin('d8dade'),.16,metal=1)
    dome=bpy.data.objects.new('dome',None); S.collection.objects.link(dome); dome.parent=root
    d=sphere((0,0,0),1.12,silver,dome,(1,1,.78))
    import bmesh
    bm=bmesh.new(); bm.from_mesh(d.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z< -0.001],context='VERTS'); bm.to_mesh(d.data); bm.free()
    so=d.modifiers.new('s','SOLIDIFY'); so.thickness=.03
    gold=mat('gk',lin('cfd2d8'),.12,metal=1)
    sphere((0,0,.98),.13,gold,dome); cyl((0,0,.9),.05,.1,gold,dome)
    cyl((0,0,.0),1.14,.04,silver,dome,v=128,bev=.015)
    dome.location=(0,0,.05+lift); dome.rotation_euler=(math.radians(-tilt),0,0)
    if lift>0:
        glow=mat('glow',lin('ffb25a'),emit=6); bpy.ops.mesh.primitive_circle_add(vertices=64,radius=1.05,fill_type='NGON',location=(0,0,.06)); g=bpy.context.object; g.data.materials.append(glow); g.parent=root
        l=bpy.data.lights.new('p','POINT'); l.energy=60; l.color=(1,.7,.4); lo=bpy.data.objects.new('p',l); lo.location=(0,-.3,.35); S.collection.objects.link(lo)
    if ph: phone(ph,(-4,0,0),(0,-.3,1.02)).scale=(1.02,1.02,1.02)
    return root
P={
 'portada':dict(bg='2c5440',H=1350,lens=72,cl=(.16,10,None),cam=((0,-6.2,2.0),(0,0,.5))),
 'abierta':dict(bg='2c5440',H=1350,lens=58,cl=(4.2,30,'pantallas/olmo.png'),cam=((0,-6.2,1.6),(0,0,1.05))),
}
p=P[which]; S.render.resolution_y=p['H']; C=lin(p['bg']); world((.9,.92,.95),.9); box((0,5,0),(40,.1,40),mat('bg',C,.6))
S.view_settings.view_transform='Standard'; S.view_settings.look='None'
campana(*p['cl'])
area((-2.8,-3.2,4.2),(40,0,-40),2.2,160,(1,.95,.9)); area((3.2,-1.5,2.2),(70,0,64),1.8,90,(.8,.9,1)); area((0,2.6,3.4),(-45,0,0),2,90,(1,1,1)); area((0,-4,-1),(100,0,0),2,20)
cam(*p['cam'],p['lens'])
os.makedirs('work',exist_ok=True); S.render.filepath=os.path.abspath(f'work/{which}_{pct}.png')
bpy.ops.render.render(write_still=True)
