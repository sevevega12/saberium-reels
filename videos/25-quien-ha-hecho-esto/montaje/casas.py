"""Fotos 3D de las casas para la web de muestra. python casas.py escena escala muestras [fotograma]"""
import bpy,math,sys,random
from mathutils import Vector
import addon_utils
ES=sys.argv[1]; SC=float(sys.argv[2]); SPP=int(sys.argv[3]); FR=[int(x) for x in sys.argv[4].split(':')] if len(sys.argv)>4 else None
bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles'); S=bpy.context.scene; D=bpy.data; random.seed(5)
def mat(n,c,r=.6,m=0,tr=0,e=0,ec=None,noise=None,bump=0,alpha=None):
    M=D.materials.new(n); M.use_nodes=True; N=M.node_tree; b=N.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=(*c,1); I['Roughness'].default_value=r; I['Metallic'].default_value=m; I['Transmission Weight'].default_value=tr
    if e: I['Emission Color'].default_value=(*(ec or c),1); I['Emission Strength'].default_value=e
    if noise:
        tc=N.nodes.new('ShaderNodeTexCoord'); mp=N.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=noise[0]; nz=N.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=noise[1]; nz.inputs['Detail'].default_value=8; mx=N.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*[x*noise[2] for x in c],1); mx.inputs[7].default_value=(*[min(1,x*1.15) for x in c],1)
        L=N.links.new; L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],nz.inputs['Vector']); L(nz.outputs[0],mx.inputs[0]); L(mx.outputs[2],I['Base Color'])
        if bump: bp=N.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.02; L(nz.outputs[0],bp.inputs['Height']); L(bp.outputs[0],I['Normal'])
    return M
def box(x,y,z,sx,sy,sz,M,bev=.01,rz=0,rx=0,ry=0):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object
    for v in o.data.vertices: v.co=(v.co.x*sx,v.co.y*sy,v.co.z*sz)
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=min(bev,min(sx,sy,sz)*.45); d.segments=3; d.harden_normals=True; [setattr(p,'use_smooth',True) for p in o.data.polygons]
    o.location=(x,y,z); o.rotation_euler=(rx,ry,rz); o.data.materials.append(M); return o
def cil(x,y,z,r,h,M,r2=None,v=40,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h); o=bpy.context.object; [setattr(p,'use_smooth',len(p.vertices)<5) for p in o.data.polygons]; o.location=(x,y,z); o.rotation_euler=rot; o.data.materials.append(M); return o
def esf(x,y,z,r,M,s=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=32,ring_count=16); bpy.ops.object.shade_smooth(); o=bpy.context.object; o.location=(x,y,z); o.scale=s; o.data.materials.append(M); return o
def agua(sx,sy,x,y,z,c,esc,fue):
    bpy.ops.mesh.primitive_plane_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(sx,sy,1); M=mat('agua',c,.04); N=M.node_tree; b=N.nodes['Principled BSDF']; g=N.nodes.new('ShaderNodeNewGeometry'); n=N.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=esc; n.inputs['Detail'].default_value=5; n.inputs['Distortion'].default_value=.6; bp=N.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=fue; bp.inputs['Distance'].default_value=.12; N.links.new(g.outputs['Position'],n.inputs['Vector']); N.links.new(n.outputs[0],bp.inputs['Height']); N.links.new(bp.outputs[0],b.inputs['Normal']); b.inputs['IOR'].default_value=1.33; o.data.materials.append(M); return o
def hojas(cx,cy,cz,rad,n,M,tam=.07,aplas=1):
    vs=[];fs=[]
    for i in range(n):
        u=random.random()**(1/2.4)*rad; a=random.uniform(0,6.283); h=math.acos(random.uniform(-1,1)); p=Vector((u*math.sin(h)*math.cos(a),u*math.sin(h)*math.sin(a),u*math.cos(h)*aplas)); q=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized(); w=q.cross(Vector((random.gauss(0,1),random.gauss(0,1),1))).normalized(); l=tam*random.uniform(.6,1.3); k=len(vs); c=Vector((cx,cy,cz))+p; vs+=[c-q*l,c+w*l*.28,c+q*l,c-w*l*.28]; fs.append((k,k+1,k+2,k+3))
    me=D.meshes.new('h'); me.from_pydata(vs,[],fs); o=D.objects.new('h',me); S.collection.objects.link(o); me.materials.append(M); return o
def olivo(x,y,z,e=1):
    t=mat('tr',(.16,.12,.09),.9); h=mat('ol',(.16,.20,.10),.6); cil(x,y,z+.6*e,.11*e,1.3*e,t,.07*e); cil(x+.15*e,y,z+1.3*e,.06*e,.7*e,t,.03*e,rot=(0,.5,0)); cil(x-.16*e,y,z+1.3*e,.06*e,.7*e,t,.03*e,rot=(0,-.5,0))
    for k in range(6): hojas(x+random.uniform(-.55,.55)*e,y+random.uniform(-.5,.5)*e,z+(1.75+random.uniform(-.2,.45))*e,.55*e,900,h,.075*e,.75)
def cipres(x,y,z,e=1): M=mat('ci',(.035,.07,.03),.7); [hojas(x,y,z+(.4+k*.38)*e,(.42-.028*k*1.1)*e,700,M,.09*e,1) for k in range(11)]
def area(loc,tgt,sx,sy,c,e):
    l=D.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.color=c; l.energy=e; o=D.objects.new('a',l); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def punto(x,y,z,e,c=(1,.62,.3),r=.08): l=D.lights.new('p','POINT'); l.energy=e; l.color=c; l.shadow_soft_size=r; o=D.objects.new('p',l); S.collection.objects.link(o); o.location=(x,y,z)
def cielo(el,az,f,sol=True):
    W=D.worlds.new('w'); S.world=W; W.use_nodes=True; N=W.node_tree; k=N.nodes.new('ShaderNodeTexSky')
    for t in('MULTIPLE_SCATTERING','NISHITA'):
        try: k.sky_type=t; break
        except Exception: pass
    k.sun_elevation=math.radians(el); k.sun_rotation=math.radians(az); k.sun_disc=sol; k.sun_size=math.radians(1.2); N.links.new(k.outputs[0],N.nodes['Background'].inputs[0]); N.nodes['Background'].inputs[1].default_value=f
cam=D.cameras.new('c'); CO=D.objects.new('c',cam); S.collection.objects.link(CO); S.camera=CO
def camara(l,t,lens,f=None): CO.location=l; CO.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler(); cam.lens=lens; cam.clip_end=5000; cam.dof.use_dof=bool(f); cam.dof.focus_distance=(Vector(t)-Vector(l)).length; cam.dof.aperture_fstop=f or 8
cal=mat('cal',(.80,.77,.71),.9,noise=((1,1,1),9,.93),bump=.12); pie=mat('pie',(.52,.45,.36),.85,noise=((1,1,1),7,.75),bump=.4); mad=mat('mad',(.30,.17,.085),.5,noise=((.6,9,9),3,.6),bump=.15); lin=mat('lin',(.74,.69,.60),.95,noise=((1,1,1),60,.9),bump=.3); tie=mat('tie',(.30,.22,.13),.95,noise=((1,1,1),3,.6),bump=.5); cri=mat('cri',(.55,.65,.68),.02,tr=.85); neg=mat('neg',(.03,.03,.03),.5); ter=mat('ter',(.48,.20,.11),.8); azm=mat('azm',(.05,.17,.24),.8); EXP=0
RX,RY=1600,900
if ES=='casa':          # fachada con piscina, atardecer
    cielo(9,-58,.16); agua(3000,3000,0,1560,-9,(.005,.05,.085),.5,.5); box(0,10,-3.2,60,40,6,tie,0)
    box(0,1.5,-.1,17,15,.22,pie,.02); agua(8.4,3.0,-.8,-2.4,.04,(.01,.17,.20),2.2,.25); [box(*a,pie,.02) for a in((-.8,-.70,.08,9.2,.4,.12),(-.8,-4.10,.08,9.2,.4,.12),(-5.2,-2.4,.08,.4,2.98,.12),(3.6,-2.4,.08,.4,2.98,.12))]
    luz=mat('luz',(.5,.3,.15),.8,e=1.05,ec=(1,.52,.2))
    box(-2.6,5.6,1.55,7.2,4.6,3.1,cal,.06); box(3.4,6.4,2.75,5.2,5.2,5.5,cal,.06); box(-2.6,5.4,3.16,7.5,5.0,.14,cal,.05)
    for x in(-5.0,-3.4,-1.8,-.2): box(x,3.28,1.25,1.5,.06,2.3,luz,0); box(x-.78,3.25,1.25,.06,.12,2.4,mad); 
    box(.6,3.25,1.25,.06,.12,2.4,mad); box(-2.2,3.25,2.45,5.8,.14,.1,mad)
    box(3.3,3.78,1.2,1.5,.06,2.3,luz,0); box(3.3,3.75,4.0,2.2,.06,1.5,luz,0); [box(3.3+q,3.70,4.0,.05,.1,1.6,mad) for q in(-1.12,0,1.12)]
    for k in range(13): box(-5.9+k*.56,2.15,2.82,.09,2.5,.12,mad)
    for x in(-5.9,-2.5,.85): box(x,.98,1.35,.16,.16,2.8,cal,.03)
    box(-2.5,.98,2.72,7.1,.16,.16,mad)
    for x in(-4.4,-2.8): box(x,-.0,.36,.7,1.8,.12,mad); box(x,-.0,.47,.64,1.7,.12,lin,.05); box(x,.72,.72,.64,.12,.6,lin,.05,0,-.5)
    box(1.6,.9,.42,1.5,.7,.06,mad); olivo(6.1,1.2,0,1.5); olivo(-7.2,2.6,0,1.35); [cipres(6.9+q*1.1,7.6+q,0,1.25) for q in range(3)]; [hojas(-6.6+q*.8,-.2+random.uniform(-.2,.2),.3,.42,700,mat('lav%d'%q,(.20,.17,.30),.8),.05,.8) for q in range(3)]
    for x in(4.4,5.2): cil(x,-.6,.28,.24,.55,ter,.32); hojas(x,-.6,.85,.45,800,mat('pl',(.07,.14,.05),.6),.1)
    punto(-2.4,2.4,2.3,60); camara((-5.6,-11.2,2.1),(.1,2.0,1.95),27); EXP=.35
if ES=='salon':         # salon con ventanal al mar
    cielo(24,-35,.20); agua(3000,3000,0,1520,-12,(.005,.07,.11),.4,.5); box(0,8.4,-1.4,14,4,2,tie,0); sue=mat('sue',(.42,.30,.19),.42,noise=((.5,6,6),2.4,.7),bump=.08)
    box(0,0,-.05,9,9,.1,sue,0); box(0,0,3.35,9,9,.1,cal,0); box(-4.4,0,1.65,.1,9,3.4,cal,0); box(4.4,0,1.65,.1,9,3.4,cal,0); [box(-3.6+k*1.2,0,3.2,.16,9,.22,mad) for k in range(7)]
    box(-3.75,4.4,1.65,1.4,.25,3.4,cal,0); box(3.75,4.4,1.65,1.4,.25,3.4,cal,0); box(0,4.4,3.05,6.1,.21,.6,cal,0); [box(x,4.36,1.36,.07,.1,2.72,neg) for x in(-2.98,-1,1.0,2.98)]; box(0,6.0,-.02,8,3,.08,pie,.02); olivo(3.9,6.6,0,1.25)
    box(-1.1,.9,.02,4.6,3.2,.03,lin,.01); box(-2.6,.9,.32,1.0,2.9,.36,lin,.12); box(-3.0,.9,.66,.32,2.9,.62,lin,.12); [box(-2.5,.9+q*.95,.56,.86,.9,.2,lin,.09) for q in(-1,0,1)]; [box(-2.72,.9+a,.82,.17,.46,.42,m_,.08,b,0,-.25) for a,b,m_ in((-1.1,.1,azm),(-.55,-.12,ter),(1.1,.1,azm))]
    cil(-.9,.9,.34,.62,.07,mad); cil(-.9,.9,.17,.22,.3,mad); cil(-.75,1.0,.47,.09,.2,cal,.05); hojas(-.75,1.0,.82,.28,260,mat('r',(.15,.2,.09),.6),.07); box(-1.1,.72,.40,.34,.24,.04,azm,.005,.3); box(-1.1,.72,.43,.3,.21,.03,lin,.005,.15)
    for y,r in((2.2,-.35),(.2,.2)): box(1.5,y,.36,.8,.8,.14,lin,.06,r); box(1.86,y+(.12 if r<0 else -.05),.68,.14,.8,.62,lin,.06,r); [box(1.5+a,y+b,.17,.05,.05,.34,mad) for a in(-.33,.33) for b in(-.33,.33)]
    cil(-.9,.9,2.5,.34,.26,mat('pan',(.6,.45,.28),.8),.18); box(-.9,.9,2.95,.01,.01,.8,neg,0); box(4.2,1.2,1.75,.06,1.9,1.3,mad); box(4.16,1.2,1.75,.03,1.7,1.1,azm,0); box(3.95,1.2,.42,.6,2.4,.5,mad); cil(3.95,.5,.82,.12,.3,ter,.08); area((0,-4.2,2.6),(0,1,1),5,2,(1,.9,.78),95); camara((2.2,-4.0,1.45),(-.55,2.6,1.15),23); EXP=.25
if ES=='noche':         # terraza al anochecer con la mesa puesta
    cielo(-2.2,20,.9,False); agua(3000,3000,0,1515,-9,(.01,.04,.09),.4,.5); box(0,6,-1.1,30,16,2,tie,0); box(0,0,-.05,13,9,.12,pie,.02); box(-5.4,1.4,1.7,2.4,6,3.5,cal,.06); luz=mat('luz',(1,.7,.4),.8,e=1.5,ec=(1,.52,.2)); box(-4.18,1.4,1.2,.05,1.5,2.3,luz,0); [box(-4.15,1.4+q,1.2,.08,.07,2.4,mad) for q in(-.78,.78)]
    box(.4,1.4,.74,3.4,1.05,.07,mad,.015); [box(.4+a,1.4+b,.36,.1,.1,.72,mad) for a in(-1.5,1.5) for b in(-.38,.38)]; box(.4,1.4,.785,2.6,.34,.012,lin,.004)
    for x in(-.75,.4,1.55):
        for s in(-1,1): box(x,1.4+s*.95,.45,.48,.46,.06,mad); box(x,1.4+s*1.17,.78,.46,.05,.5,mad); [box(x+a,1.4+s*.95+b,.22,.045,.045,.44,mad) for a in(-.2,.2) for b in(-.19,.19)]; cil(x,1.4+s*.33,.795,.15,.014,cal); cil(x,1.4+s*.33,.81,.10,.014,lin); cil(x+.23,1.4+s*.2,.88,.035,.16,cri,.042)
    for x in(-.2,.4,1.0): cil(x,1.4,.83,.04,.07,cri); esf(x,1.4,.87,.02,mat('vela',(1,.6,.2),.5,e=90,ec=(1,.5,.15)),(1,1,1.8)); punto(x,1.4,.96,5,r=.02)
    for k in range(17): a=k/16; esf(-4+a*8.6,1.4+.5*math.sin(a*3),2.75-.55*math.sin(a*math.pi),.045,mat('bo%d'%k,(1,.75,.4),.4,e=45,ec=(1,.6,.25)))
    punto(-1.5,1.2,2.1,40,r=.4); punto(2.0,1.2,2.1,40,r=.4); olivo(4.7,2.9,0,1.5); [cil(x,3.9,.3,.28,.6,ter,.36) for x in(-2.6,-1.5)]; [hojas(x,3.9,.95,.5,900,mat('pl',(.07,.14,.05),.6),.1) for x in(-2.6,-1.5)]; box(0,4.4,.25,13,.3,.6,cal,.04); camara((2.9,-3.6,1.95),(-.1,1.9,1.12),27,5.6); EXP=.5
if ES=='dorm':          # dormitorio
    cielo(20,-55,.2); agua(3000,3000,0,1520,-12,(.005,.07,.11),.4,.5); sue=mat('sue',(.42,.30,.19),.45,noise=((6,.5,6),2.4,.7)); box(0,0,-.05,7,7,.1,sue,0); box(0,0,3.05,7,7,.1,cal,0); box(0,3.2,1.5,7,.2,3.2,cal,0); box(3.2,0,1.5,.1,7,3.2,cal,0); box(-3.2,2.6,1.5,.2,1.2,3.2,cal,0); box(-3.2,-2.2,1.5,.2,2.4,3.2,cal,0); box(-3.2,.5,2.85,.16,3.0,.5,cal,0); [box(-3.15,y,1.3,.08,.06,2.6,mad) for y in(-1,.5,2)]
    [box(-2.9+.05*math.sin(k*1.9),-1.25+k*.055,1.35,.05,.06,2.6,lin,.025) for k in range(9)]; [box(-2.9+.05*math.sin(k*1.9),1.85+k*.055,1.35,.05,.06,2.6,lin,.025) for k in range(9)]
    box(.5,2.0,.18,2.1,2.3,.3,mad,.03); box(.5,2.0,.46,1.95,2.2,.3,lin,.1); box(.5,1.55,.60,2.1,1.55,.12,mat('ed',(.82,.79,.73),.95,noise=((1,1,1),5,.9),bump=.8),.06); box(.5,.98,.68,2.12,.6,.06,ter,.03); box(.5,3.05,.95,2.6,.1,1.1,mad,.02)
    for x in(.0,1.0): box(x,2.75,.78,.8,.22,.44,lin,.1,0,-.35); box(x,2.52,.72,.55,.18,.34,azm,.08,0,-.4)
    for x in(-1.15,2.15): cil(x,2.75,.28,.24,.5,mad); cil(x,2.75,.62,.07,.2,ter,.05); cil(x,2.75,.82,.16,.22,mat('pa',(1,.8,.55),.9,e=1.6,ec=(1,.7,.4)),.11); punto(x,2.75,.85,9)
    box(.5,3.08,2.15,1.5,.04,.7,mad); box(.5,3.05,2.15,1.36,.03,.56,azm,0); area((2.8,-3,2.4),(0,1,.8),3,2,(1,.9,.78),50); camara((2.3,-2.7,1.5),(-.35,1.9,.95),24); EXP=.25
if ES=='mar':           # orilla desde el aire, en bucle de 48 fotogramas, solo color (sin luces)
    bpy.ops.mesh.primitive_plane_add(size=40); o=bpy.context.object; M=D.materials.new('m'); M.use_nodes=True; N=M.node_tree; N.nodes.clear(); L=N.links.new; n=lambda k,**a:(lambda x:[setattr(x,q,v) for q,v in a.items()] and x or x)(N.nodes.new(k))
    def mth(op,a,b=None,c=None):
        m=n('ShaderNodeMath',operation=op)
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if isinstance(v,(int,float)): m.inputs[i].default_value=v
            else: L(v,m.inputs[i])
        return m.outputs[0]
    g=n('ShaderNodeNewGeometry'); se=n('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],se.inputs[0]); X,Y=se.outputs[0],se.outputs[1]; FA=n('ShaderNodeValue'); MU=n('ShaderNodeValue')
    def nz(s,d,dist=0,w=None,est=None):
        t=n('ShaderNodeTexNoise',noise_dimensions='4D'); t.inputs['Scale'].default_value=s; t.inputs['Detail'].default_value=d; t.inputs['Distortion'].default_value=dist
        if est: mp=n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=est; L(g.outputs['Position'],mp.inputs[0]); L(mp.outputs[0],t.inputs['Vector'])
        else: L(g.outputs['Position'],t.inputs['Vector'])
        if w: L(w,t.inputs['W'])
        return t.outputs[0]
    base=mth('ADD',mth('MULTIPLY',X,-.55),Y); on=nz(.22,4,.3); d=mth('ADD',base,mth('MULTIPLY',mth('SUBTRACT',on,.5),5.5)); d=mth('ADD',d,FA.outputs[0])   # distancia a la orilla: + mar, - arena
    ram=n('ShaderNodeValToRGB'); e=ram.color_ramp.elements; e[0].position=0; e[0].color=(.62,.47,.31,1); e[1].position=1; e[1].color=(.004,.10,.15,1)
    for p,c in((.28,(.55,.40,.25,1)),(.335,(.36,.27,.17,1)),(.35,(.30,.45,.36,1)),(.45,(.07,.42,.40,1)),(.62,(.015,.27,.30,1))): q=e.new(p); q.color=c
    L(mth('MULTIPLY_ADD',d,.05,.35),ram.inputs[0])
    def espuma(c,an,s,u):  # una linea de espuma rota
        r=nz(s,9,1.6,MU.outputs[0]); b=mth('SUBTRACT',1,mth('MINIMUM',1,mth('ABSOLUTE',mth('DIVIDE',mth('SUBTRACT',d,c),an)))); return mth('SMOOTH_MIN',1,mth('MAXIMUM',0,mth('MULTIPLY',mth('SUBTRACT',mth('MULTIPLY',b,mth('MULTIPLY',r,2)),u),5)),.1)
    es=mth('MINIMUM',1,mth('ADD',mth('ADD',espuma(.25,.8,1.1,.42),espuma(2.6,1.5,.9,.72)),espuma(5.6,1.1,.8,.92)))
    ri=mth('MULTIPLY_ADD',nz(2.2,8,.8,MU.outputs[0],(1,1.9,1)),.5,.75); gr=mth('MULTIPLY_ADD',nz(14,6),.35,.82); mx=n('ShaderNodeMix',data_type='RGBA'); L(es,mx.inputs[0]); hs=n('ShaderNodeHueSaturation'); L(ram.outputs[0],hs.inputs['Color']); L(mth('MULTIPLY',ri,gr),hs.inputs['Value']); L(hs.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.92,.93,.90,1); em=n('ShaderNodeEmission'); L(mx.outputs[2],em.inputs[0]); ou=n('ShaderNodeOutputMaterial'); L(em.outputs[0],ou.inputs[0]); o.data.materials.append(M); cam.type='ORTHO'; cam.ortho_scale=26; CO.location=(0,0,20)
R=S.render; R.engine='CYCLES'; R.resolution_x=int(RX*SC); R.resolution_y=int(RY*SC); R.image_settings.file_format='JPEG'; R.image_settings.quality=94; C=S.cycles; C.samples=SPP; C.use_denoising=ES!='mar'; C.denoiser='OPENIMAGEDENOISE'; C.max_bounces=7; C.sample_clamp_indirect=4; C.caustics_reflective=False; C.caustics_refractive=False; C.use_adaptive_sampling=True; C.adaptive_threshold=.02
S.view_settings.view_transform='Standard' if ES=='mar' else 'AgX'; S.view_settings.exposure=EXP
if ES!='mar':
    try: S.view_settings.look='AgX - Medium High Contrast'
    except Exception: pass
OUT='/home/claude/w/c/img/'+('p_' if SC<.9 else '')+ES
if ES=='mar':
    for i in range(*FR): f=i/48*2*math.pi; FA.outputs[0].default_value=.75*math.sin(f); MU.outputs[0].default_value=.22*math.sin(f+.6); R.filepath=f'{OUT}_{i:02d}.jpg'; bpy.ops.render.render(write_still=True)
else: R.filepath=OUT+'.jpg'; bpy.ops.render.render(write_still=True)
