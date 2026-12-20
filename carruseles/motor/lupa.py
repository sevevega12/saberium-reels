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
# Lupa de latón y madera (historias del 20 de diciembre de 2026: restaurantes, web «Marea»).
def lupa(rot,loc,sc,ior=1.18,TH=.07,zoom=None,ZR=0):
    root=bpy.data.objects.new('lp',None); S.collection.objects.link(root)
    brass=mat('brass',lin('c9a25a'),.24,metal=1)
    bpy.ops.mesh.primitive_torus_add(major_radius=1,minor_radius=.075,major_segments=128,minor_segments=32,location=(0,0,0),rotation=(math.radians(90),0,0))
    t=bpy.context.object; bpy.ops.object.shade_smooth(); t.data.materials.append(brass); t.parent=root
    g=mat('gl',(.96,.97,1),.0,coat=1); b=g.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=1; b.inputs['IOR'].default_value=ior
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=1,location=(0,0,0)); q=bpy.context.object; q.scale=(.97,TH,.97); bpy.ops.object.shade_smooth(); q.data.materials.append(g); q.parent=root
    if zoom:
        bpy.ops.mesh.primitive_circle_add(vertices=128,radius=.93,fill_type='NGON',location=(0,.0,0),rotation=(math.radians(90),0,0)); d=bpy.context.object
        m=bpy.data.materials.new('zm'); m.use_nodes=True; nt=m.node_tree; bs=nt.nodes['Principled BSDF']
        im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.abspath(zoom)); im.extension='EXTEND'
        tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/1.86,1/1.86,1); mp.inputs['Location'].default_value=(.5,.5,0); mp.inputs['Rotation'].default_value=(0,0,math.radians(ZR))
        nt.links.new(tc.outputs['Object'],mp.inputs['Vector']); nt.links.new(mp.outputs[0],im.inputs['Vector'])
        bs.inputs['Base Color'].default_value=(0,0,0,1); nt.links.new(im.outputs[0],bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value=1.0; bs.inputs['Roughness'].default_value=.4
        d.data.materials.append(m); d.parent=root
    cyl((0,0,-1.16),.07,.2,brass,root,bev=.01)
    cyl((0,0,-1.3),.1,.1,brass,root,bev=.02)
    wood=mat('wood',lin('3a2216'),.32,coat=.7,bump=.15,bscale=12)
    h=cyl((0,0,-1.85),.12,1.0,wood,root,bev=.05); h.scale=(1,1,1)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=.12,location=(0,0,-2.35)); e=bpy.context.object; bpy.ops.object.shade_smooth(); e.data.materials.append(brass); e.parent=root
    root.rotation_euler=[math.radians(x) for x in rot]; root.location=loc; root.scale=(sc,sc,sc); return root
P={
 'm1':dict(bg='173a4f',H=1920,lens=130,ph=('pantallas/marea-pdf.png',(4,0,-10),(.02,0,-.53)),lp=((0,-30,0),(.1,-.3,-.18),.4,1.03,.1,'pantallas/marea-zoom.png',28)),
 'm2':dict(bg='fff3df',H=1920,lens=130,ph=('pantallas/marea.png',(-4,0,9),(.08,0,-.55)),lp=((0,30,0),(-.52,-.6,-1.02),.22)),
 'm3':dict(bg='b8481c',H=1920,lens=80,ph=None,lp=((0,-24,-8),(.2,0,-1.0),.95)),
}
p=P[which]; S.render.resolution_y=p['H']
C=lin(p['bg']); world(C,.55); box((0,4.2,0),(30,.1,30),mat('bg',C,.6))
S.view_settings.view_transform='Standard'; S.view_settings.look='None'
if p['ph']: phone(*p['ph'])
lupa(*p['lp'])
area((-2.8,-3.2,3.2),(48,0,-40),1.8,95,(1,1,1)); area((3,-1.5,.8),(82,0,64),1.5,70,(.75,.85,1)); area((0,2.4,2.8),(-50,0,0),1.6,80,(1,1,1)); area((0,-4,-1.6),(112,0,0),2,16)
cam((0,-6.2,0),(0,0,0),p['lens'])
os.makedirs('work',exist_ok=True); S.render.filepath=os.path.abspath(f'work/{which}_{pct}.png')
bpy.ops.render.render(write_still=True)
