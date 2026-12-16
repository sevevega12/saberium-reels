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

if which.startswith('p'):
    st=int(which[1]); world(lin('1a2260'),.5)
    wall=mat('wall',lin('2a3170'),.85,bump=.35,bscale=30); dm=mat('door',lin('3346c8') if st<3 else lin('2a3aa8'),.3,coat=.6,bump=.04,bscale=6)
    fr=mat('frame',lin('12174a'),.35,coat=.3); fl=mat('floor',lin('11142e'),.22,bump=.12,bscale=9)
    w,h=.98,2.1; t=.09; D=.28
    box((-(w/2+t+2),0.5,2),(4,1,6),wall); box(((w/2+t+2),0.5,2),(4,1,6),wall); box((0,0.5,h+t+2),(w+2*t,1,4),wall)
    box((-(w/2+t/2),.02,h/2),(t,.16,h+.0),fr,.012); box((w/2+t/2,.02,h/2),(t,.16,h),fr,.012); box((0,.02,h+t/2),(w+2*t,.16,t),fr,.012)
    box((0,-3,-.05),(12,12,.1),fl); box((0,-.18,.03),(w+.5,.36,.07),fr,.015)
    piv=bpy.data.objects.new('piv',None); piv.location=(-w/2,.06,0.065); S.collection.objects.link(piv)
    def part(x,z,sx,sz,y=0,sy=.06,m=dm,b=.008):
        o=box((x+w/2,y,z),(sx,sy,sz),m,b); o.parent=piv; return o
    part(0,h/2-.03,w,h-.06)
    for zc,hh in ((.50,.66),(1.42,.92)):
        part(0,zc,w*.74,hh,-.030,.03,dm,.014); part(0,zc,w*.62,hh-.12,-.044,.03,dm,.014)
    if st>=2:
        bm=mat('btn',(.9,.93,1),.25,coat=1,emit=.9 if st==2 else .3); 
        b=box((w/2+.0,-.11,1.02),(.66,.085,.2),bm,.0); b.parent=piv
        d=b.modifiers.new('b','BEVEL'); d.width=.0424; d.segments=10
        bpy.context.view_layer.objects.active=b
        # píldora: esquinas redondas en X-Z
        import bmesh
        me=b.data; bmm=bmesh.new(); bmm.from_mesh(me)
        ed=[e for e in bmm.edges if abs((e.verts[0].co-e.verts[1].co).normalized().y)>.9]
        bmesh.ops.bevel(bmm,geom=ed,offset=.0995,segments=20,profile=.5,affect='EDGES'); bmm.to_mesh(me); bmm.free(); d.width=.018; d.segments=5; d.limit_method='ANGLE'
        wt=mat('wt',lin('04051C'),.5)
        tx=text('Pedir cita','Poppins-Bold.ttf',.112,.002,0,wt,(w/2,-.156,1.024)); tx.parent=piv
        l=bpy.data.lights.new('g','POINT'); l.energy=16 if st==2 else 2; l.color=(.75,.83,1); l.shadow_soft_size=.15; lo=bpy.data.objects.new('g',l); lo.location=(w/2,-.42,1.02); lo.parent=piv; S.collection.objects.link(lo); lo.visible_glossy=False
    if st==3:
        piv.rotation_euler[2]=math.radians(68)
        glow=mat('glow',lin('ffd9a0'),.5,emit=7); box((0,2.6,1.4),(5,.05,4),glow)
        inn=mat('in',lin('e9c79a'),.8); box((0,1.8,-.02),(5,2.4,.06),inn); box((-1.6,1.8,1.4),(.05,2.4,4),inn); box((1.6,1.8,1.4),(.05,2.4,4),inn)
        area((0,1.1,1.5),(90,0,180),1.0,420,(1,.76,.48),2.0)
        area((-.4,-2.6,3.6),(38,0,-8),1.2,80,(.6,.7,1))
    else:
        area((-1.3,-2.6,3.6),(44,0,-26),.45,260 if st==1 else 120,(.8,.87,1)); area((2.6,-2.2,1.2),(80,0,55),1.4,14,(1,.62,.35))
    cam((0,-2.99,1.53),(0,0,1.53),45)

if which=='nav':
    world(lin('0b1150'),.9)
    ph=2.0; pw=ph*390/844; T=.16
    root=bpy.data.objects.new('r',None); S.collection.objects.link(root)
    side=mat('side',lin('0c0f2c'),.25,coat=.8)
    b=box((0,0,0),(pw+.05,T,ph+.05),side,0,root)
    import bmesh
    def roundy(o,r,seg=16):
        bm=bmesh.new(); bm.from_mesh(o.data); ed=[e for e in bm.edges if abs((e.verts[0].co-e.verts[1].co).normalized().y)>.9]
        bmesh.ops.bevel(bm,geom=ed,offset=r,segments=seg,profile=.5,affect='EDGES'); bm.to_mesh(o.data); bm.free()
    roundy(b,.11); d=b.modifiers.new('b','BEVEL'); d.width=.02; d.segments=5; d.limit_method='ANGLE'
    # pantalla con la web
    s=box((0,-T/2-.001,0),(pw,.004,ph),side,0,root); roundy(s,.095)
    m=bpy.data.materials.new('scr'); m.use_nodes=True; nt=m.node_tree; bs=nt.nodes['Principled BSDF']
    im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.abspath('web-ejemplo.png')); im.extension='EXTEND'
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeCombineXYZ'); sp=nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Object'],sp.inputs[0])
    def mth(op,a,v):
        n=nt.nodes.new('ShaderNodeMath'); n.operation=op; nt.links.new(a,n.inputs[0]); n.inputs[1].default_value=v; return n.outputs[0]
    nt.links.new(mth('ADD',mth('DIVIDE',sp.outputs[0],pw),.5),mp.inputs[0]); nt.links.new(mth('ADD',mth('DIVIDE',sp.outputs[2],ph),.5),mp.inputs[1])
    nt.links.new(mp.outputs[0],im.inputs['Vector']); nt.links.new(im.outputs[0],bs.inputs['Base Color']); nt.links.new(im.outputs[0],bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value=.9
    bs.inputs['Roughness'].default_value=.2; bs.inputs['Coat Weight'].default_value=.6
    s.data.materials.clear(); s.data.materials.append(m)
    rb=mat('rib',BLUE,.34,coat=.5,sheen=.6)
    R=.2; zc=.12
    def band(sz,loc): o=box(loc,sz,rb,.008,root); return o
    band((R,T+.07,ph+.12),(0,0,0)); band((pw+.12,T+.07,R),(0,0,zc))
    # lazo: tiras de cinta que siguen una curva
    def strip(pts,wd,tw=0):
        me=bpy.data.meshes.new('st'); V=[];Fc=[]
        n=len(pts)
        vs=[]
        for i in range(n):
            p=Vector(pts[i][:3]); a=Vector(pts[max(i-1,0)][:3]); c=Vector(pts[min(i+1,n-1)][:3]); t=(c-a).normalized()
            sd=Vector(pts[i][3]).normalized(); ww=pts[i][4] if len(pts[i])>4 else 1
            vs+=[p-sd*wd*ww/2,p+sd*wd*ww/2]
        fs=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)]
        me.from_pydata([tuple(v) for v in vs],[],fs); o=bpy.data.objects.new('st',me); S.collection.objects.link(o); o.data.materials.append(rb)
        so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.012; so.offset=0; su=o.modifiers.new('u','SUBSURF'); su.levels=2; su.render_levels=2
        for p in me.polygons: p.use_smooth=True
        o.parent=root; return o
    y0=-T/2-.06
    for sg in (-1,1):
        P=[]
        for i in range(25):
            a=i/24*2*math.pi; r=math.sin(a/2)
            x=sg*(.50*r**1.1); z=zc+ .17*math.sin(a)*(r**.5)+.14*r; y=y0-.05-.17*r
            P.append((x,y,z,(sg*.18,-1.0,.25*math.sin(a)),.45+.75*r))
        strip(P,.22)
        P=[]
        for i in range(14):
            k=i/13; P.append((sg*(.04+.34*k+.03*math.sin(k*6)),y0-.05-.05*math.sin(k*5),zc-.04-.58*k,(math.cos(.45),-.25,sg*math.sin(.45)),.6+.5*k))
        strip(P,.2)
    k=box((0,y0-.11,zc+.02),(.17,.15,.17),rb,.055,root,8)
    root.rotation_euler=(math.radians(-6),math.radians(-7),math.radians(17)); root.location=(0,0,0)
    # luces de fondo
    import random; random.seed(4)
    cols=[lin('ffb45e'),lin('ffd08a'),lin('ff9a3c'),lin('4f6bff')]
    ms=[mat(f'e{i}',c,.5,emit=13) for i,c in enumerate(cols)]
    for i in range(34):
        X,Y,Z=random.uniform(-3.6,3.6),random.uniform(3.2,6),random.uniform(-4.4,4.6)
        if .95<Z<3.6: Z=3.9 if i%3==0 else -Z
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=.05,location=(X,Y,Z)); bpy.context.object.data.materials.append(random.choice(ms))
    area((-2.4,-2.6,2.6),(50,0,-42),1.4,120,(1,.9,.8)); area((2.6,-1.6,.4),(85,0,60),1.2,90,(.45,.58,1)); area((0,2,2.6),(-50,0,0),1.2,70,(1,.72,.42)); area((0,-3.4,-1.8),(120,0,0),1.5,14)
    cam((0,-6.2,.42),(0,0,.42),96,.16,6.0); box((0,7.5,0),(30,.1,30),mat('bk',lin('0a1266'),.9,emit=.35))

if which=='desc':
    world(lin('0A22F1'),.75)
    bg=mat('bg',lin('0A22F1'),.55); 
    box((0,3.2,0),(20,.1,20),bg); box((0,0,-2.25),(20,9,.1),mat('fl',lin('0A22F1'),.18,coat=.4))
    wh=mat('wh',(.92,.93,1),.12,coat=1)
    def puff(o,v=.02,it=14):
        bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.convert(target='MESH')
        q=o.modifiers.new('r','REMESH'); q.mode='VOXEL'; q.voxel_size=v; q.use_smooth_shade=True
        z=o.modifiers.new('s','SMOOTH'); z.factor=.5; z.iterations=it
    a=text('20','Poppins-Bold.ttf',3.3,.34,0,wh,(.36,0,.55),(90,0,-9),.9); puff(a)
    b=text('%','Poppins-Bold.ttf',2.7,.34,0,wh,(.42,-.45,-.98),(90,-6,9)); puff(b)
    c=box((-1.13,-.2,.5),(.5,.6,.32),wh,0); c.rotation_euler=(0,0,math.radians(-9)); puff(c)
    area((-3,-3.5,4),(45,0,-40),2.2,420,(1,1,1)); area((3.4,-2,1),(80,0,62),1.6,150,(.6,.75,1)); area((0,-4,-1),(100,0,0),2,40)
    cam((0,-7.4,.35),(0,0,.28),78)
S.render.filepath=os.path.abspath('work')+f'/{which}_{pct}.png'
bpy.ops.render.render(write_still=True)
