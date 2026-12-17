import bpy, sys, math, os
from mathutils import Vector
which=sys.argv[1]; pct=int(sys.argv[2]); smp=int(sys.argv[3])
F='/usr/share/fonts/truetype/google-fonts/'
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=smp; S.cycles.use_denoising=True
S.cycles.max_bounces=5; S.cycles_curves.shape='RIBBONS'; S.cycles_curves.subdivisions=2; S.cycles.sample_clamp_indirect=4
S.render.resolution_x=1080; S.render.resolution_y=int(sys.argv[4]) if len(sys.argv)>4 else 1350; S.render.resolution_percentage=pct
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


from mathutils import Euler
CREAM=lin('f3dfc0'); 
def fondo(c,s=.75):
    world(c,s); box((0,4.2,0),(24,.1,24),mat('bg',c,.6))
def pelo(o,n,largo,col,caida=(0,0,0),azar=.02,hijos=6,clump=.35,rad=.9,rug=.03,root=.011):
    m=bpy.data.materials.new('p'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    hb=nt.nodes.new('ShaderNodeBsdfPrincipled'); hb.inputs['Base Color'].default_value=(*col,1); hb.inputs['Roughness'].default_value=.6; hb.inputs['Sheen Weight'].default_value=.3
    ou=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(hb.outputs[0],ou.inputs[0])
    o.data.materials.append(m); md=o.modifiers.new('h','PARTICLE_SYSTEM'); st=md.particle_system.settings
    st.type='HAIR'; st.count=int(n*NF); st.hair_length=largo; st.hair_step=5; st.material=len(o.data.materials)
    st.use_advanced_hair=True; st.normal_factor=.02*1; st.object_align_factor=caida; st.brownian_factor=azar; st.factor_random=.004
    st.child_type='INTERPOLATED'; st.rendered_child_count=hijos; st.child_percent=2; st.clump_factor=clump; st.child_length=1; st.roughness_1=rug; st.roughness_1_size=.6; st.roughness_endpoint=rug*.8; st.roughness_2=rug; st.kink='CURL'; st.kink_amplitude=.018; st.kink_frequency=3
    if largo_g:
        q=largo/.45; st.normal_factor=.062*q; st.object_align_factor=(0,-.02,-.105*q); st.brownian_factor=.035; st.hair_step=6
        st.clump_factor=.12; st.clump_shape=.2; st.kink='WAVE'; st.kink_amplitude=.03; st.kink_frequency=1.6; st.rendered_child_count=int(hijos*1.8); root=.0062; st.roughness_1=.05; st.roughness_endpoint=.06
    st.root_radius=root; st.tip_radius=.15; st.radius_scale=1; st.render_step=3; st.display_step=3
    return st
def bola(loc,esc,m,parent,rot=(0,0,0),r=1):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=r,location=loc); o=bpy.context.object; o.scale=esc; o.rotation_euler=[math.radians(a) for a in rot]; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); bpy.ops.object.shade_smooth(); o.data.materials.append(m); o.parent=parent; return o
largo_g=False
def perro(x=0,z=0,k=1,giro=0,largo=False,incl=0):
    global largo_g; largo_g=largo
    R=bpy.data.objects.new('perro',None); S.collection.objects.link(R)
    piel=mat('piel',lin('e2c49a'),.8); negro=mat('neg',(.008,.007,.01),.12,coat=1); rosa=mat('rosa',lin('ee7f8e'),.35,coat=.4)
    L=1.75 if largo else 1
    cab=bola((0,0,.62),(.74,.70,.70),piel,R); pelo(cab,5200,.30*(1.5 if largo else .8),CREAM,(0,0,-.012*(2.4 if largo else .2)),.018*L)
    top=bola((0,.02,1.22),(.50,.46,.34),piel,R); pelo(top,3200,.30*(1.9 if largo else .9),CREAM,(0,-.012 if largo else 0,-.010*(2.6 if largo else 0)),.018*L)
    for sg in (-1,1):
        o=bola((sg*.80,.05,.48),(.25,.22,.52),piel,R,(0,sg*-14,0)); pelo(o,2600,.30*(1.5 if largo else .95),lin('e9c99b'),(0,0,-.014*(2.4 if largo else .6)),.018*L)
    hoc=bola((0,-.62,.40),(.36,.34,.27),piel,R); pelo(hoc,2600,.16*(1.9 if largo else .7),CREAM,(0,-.002,-.010*(2 if largo else .4)),.012*L)
    bola((0,-1.13 if largo else -.985,.53),(.135,.09,.10),negro,R)
    if not largo:
        for sg in (-1,1):
            e=bola((sg*.27,-.80,.80),(.105,.06,.115),negro,R)
        bola((.0,-.97,.14),(.115,.045,.16),rosa,R,(18,0,0))
    cue=bola((0,.25,-.75),(.86,.70,.95),piel,R); pelo(cue,6500,.30*(1.5 if largo else .9),CREAM,(0,0,-.012*(2 if largo else .5)),.018*L)
    if not largo:
        col=mat('collar',BLUE if FONDO!=BLUE else lin('ff5a3c'),.35,coat=.5)
        bpy.ops.mesh.primitive_torus_add(major_radius=.60,minor_radius=.07,location=(0,-.06,-.02)); c=bpy.context.object; c.rotation_euler=(math.radians(14),0,0); bpy.ops.object.shade_smooth(); c.data.materials.append(col); c.parent=R
        bola((0,-.76,-.22),(.10,.03,.10),mat('chapa',lin('ffc34d'),.2,1),R)
    R.location=(x,0,z); R.scale=(k,k,k); R.rotation_euler=(0,math.radians(incl),math.radians(giro)); return R
def luces(k=1,c2=(.6,.75,1)):
    area((-3,-3.6,3.8),(47,0,-40),1.7,430*k,(1,.97,.92)); area((3.6,-1.2,1.4),(82,0,70),1.6,260*k,c2); area((0,2.8,3.4),(-50,0,0),2,260*k,(1,1,1)); area((0,-4.5,-1),(100,0,0),2,40*k)
NF=float(os.environ.get('NF','.35'))
FONDO=BLUE
if which=='perro_largo':
    fondo(BLUE,.7); perro(0,.12,1.12,-14,True); luces(); cam((0,-7.4,.35),(0,0,.28),78)
if which=='perro_guapo':
    FONDO=lin('ffb74a'); fondo(FONDO,.8); perro(0,-.72,1.08,14,False,3); luces(.9,(1,.9,.8)); cam((0,-7.4,.12),(0,0,.05),78)
if which=='perro_oferta':
    FONDO=lin('ffb74a'); fondo(FONDO,.8); perro(0,-1.5,1.22,10,False,3); luces(.9,(1,.9,.8)); cam((0,-7.4,.05),(0,0,.0),78)
if which=='perro_web':
    FONDO=lin('ffb74a'); fondo(FONDO,.9); perro(0,-.35,1.15,-16,False,-3); luces(.9,(1,.9,.8)); cam((0,-7.4,.12),(0,0,.25),78)
os.makedirs('work',exist_ok=True); S.render.filepath=os.path.abspath(f'work/{which}_{pct}.png')
bpy.ops.render.render(write_still=True)
