"""Vídeo 23: dos restaurantes pegados, de noche. python calle.py plano escala muestras"""
import bpy,math,sys,random,os
from mathutils import Vector
import addon_utils
PL=sys.argv[1]; SC=float(sys.argv[2]); SPP=int(sys.argv[3]); AQ=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles'); S=bpy.context.scene; D=bpy.data; random.seed(3)
def mat(n,c,r=.6,m=0,e=0,ec=None,tr=0,coat=0,ns=None,bump=0,sss=0):
    if n in D.materials: return D.materials[n]
    M=D.materials.new(n); M.use_nodes=True; N=M.node_tree; b=N.nodes['Principled BSDF']; I=b.inputs; I['Base Color'].default_value=(*c,1); I['Roughness'].default_value=r; I['Metallic'].default_value=m; I['Transmission Weight'].default_value=tr; I['Coat Weight'].default_value=coat
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.1,.04,.02)
    if e: I['Emission Color'].default_value=(*(ec or c),1); I['Emission Strength'].default_value=e
    if ns:
        tc=N.nodes.new('ShaderNodeTexCoord'); mp=N.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=ns[0]; nz=N.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=ns[1]; nz.inputs['Detail'].default_value=6; mx=N.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*[x*ns[2] for x in c],1); mx.inputs[7].default_value=(*[min(1,x*1.2) for x in c],1); L=N.links.new
        L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],nz.inputs['Vector']); L(nz.outputs[0],mx.inputs[0]); L(mx.outputs[2],I['Base Color'])
        if bump: bp=N.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.02; L(nz.outputs[0],bp.inputs['Height']); L(bp.outputs[0],I['Normal'])
    return M
def piedra(n,a,b,junta,ex,ey,r=.5,mojado=False):   # losas/ladrillo
    M=mat(n,a,r); N=M.node_tree; bs=N.nodes['Principled BSDF']; tc=N.nodes.new('ShaderNodeTexCoord'); mp=N.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=ex[2] if len(ex)>2 else (0,0,0); br=N.nodes.new('ShaderNodeTexBrick'); br.inputs['Color1'].default_value=(*a,1); br.inputs['Color2'].default_value=(*b,1); br.inputs['Mortar'].default_value=(*junta,1); br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=ex[0]; br.inputs['Row Height'].default_value=ex[1]; br.inputs['Mortar Size'].default_value=ey; L=N.links.new
    L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],br.inputs['Vector']); L(br.outputs['Color'],bs.inputs['Base Color']); bp=N.nodes.new('ShaderNodeBump'); bp.invert=True; bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.015; L(br.outputs['Fac'],bp.inputs['Height']); L(bp.outputs[0],bs.inputs['Normal'])
    if mojado: nz=N.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=.9; nz.inputs['Detail'].default_value=4; mr=N.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.35; mr.inputs[2].default_value=.65; mr.inputs[3].default_value=.07; mr.inputs[4].default_value=.42; L(tc.outputs['Object'],nz.inputs['Vector']); L(nz.outputs[0],mr.inputs[0]); L(mr.outputs[0],bs.inputs['Roughness'])
    return M
def pon(o,M,p=None):
    o.data.materials.append(M)
    if p:o.parent=p
    return o
def box(x,y,z,sx,sy,sz,M,p=None,bev=.015,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object
    for v in o.data.vertices: v.co=(v.co.x*sx,v.co.y*sy,v.co.z*sz)
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=min(bev,min(sx,sy,sz)*.45); d.segments=3; d.harden_normals=True; [setattr(q,'use_smooth',True) for q in o.data.polygons]
    o.location=(x,y,z); o.rotation_euler=rot; return pon(o,M,p)
def cil(x,y,z,r,h,M,p=None,r2=None,rot=(0,0,0),v=32):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h); o=bpy.context.object; [setattr(q,'use_smooth',len(q.vertices)<5) for q in o.data.polygons]; o.location=(x,y,z); o.rotation_euler=rot; return pon(o,M,p)
def esf(x,y,z,r,M,p=None,s=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=40,ring_count=20); bpy.ops.object.shade_smooth(); o=bpy.context.object; o.location=(x,y,z); o.scale=s; return pon(o,M,p)
def vac(x=0,y=0,z=0,p=None): o=D.objects.new('v',None); S.collection.objects.link(o); o.location=(x,y,z); o.parent=p; return o
FO={}
def txt(s,x,y,z,sz,M,p=None,g=.02,f='archivo.ttf'):
    FO.setdefault(f,D.fonts.load(f if f[0]=='/' else AQ+'/'+f)); c=D.curves.new('t','FONT'); c.body=s; c.font=FO[f]; c.size=sz; c.extrude=g; c.bevel_depth=min(.004,g*.3); c.align_x='CENTER'; c.align_y='CENTER'; o=D.objects.new('t',c); S.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(math.pi/2,0,0); return pon(o,M,p)
def tubo(P,r,M,p=None,r2=None):      # miembro curvo con grosor
    c=D.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=8; c.use_fill_caps=True; s=c.splines.new('NURBS'); s.points.add(len(P)-1)
    for i,(q,a) in enumerate(zip(s.points,P)): q.co=(*a,1); q.radius=r+(0 if r2 is None else (r2-r)*i/(len(P)-1))
    s.use_endpoint_u=True; s.order_u=3; c.resolution_u=10; o=D.objects.new('c',c); S.collection.objects.link(o); return pon(o,M,p)
def area(l,t,sx,sy,c,e): a=D.lights.new('a','AREA'); a.shape='RECTANGLE'; a.size=sx; a.size_y=sy; a.color=c; a.energy=e; o=D.objects.new('a',a); S.collection.objects.link(o); o.location=l; o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler(); return o
def punto(x,y,z,e,c=(1,.6,.28),r=.06): a=D.lights.new('p','POINT'); a.energy=e; a.color=c; a.shadow_soft_size=r; o=D.objects.new('p',a); S.collection.objects.link(o); o.location=(x,y,z); return o
def hojas(x,y,z,r,n,M,t=.07):
    vs=[];fs=[]
    for i in range(n):
        d=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized()*r*random.random()**.4; q=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized(); w=q.cross(Vector((random.random(),random.random(),1))).normalized(); k=len(vs); c=Vector((x,y,z))+d; vs+=[c-q*t,c+w*t*.35,c+q*t,c-w*t*.35]; fs.append((k,k+1,k+2,k+3))
    me=D.meshes.new('h'); me.from_pydata(vs,[],fs); o=D.objects.new('h',me); S.collection.objects.link(o); me.materials.append(M)
# ---- personaje propio: cabeza ovalada, pelo con volumen, jersey, sin cara de dibujo infantil
PIEL=[(.62,.36,.24),(.78,.50,.36),(.42,.23,.14),(.70,.44,.30)]
def persona(x,y,gi,ropa,pelo=(.05,.03,.02),piel=1,tipo='corto',paso=0.,braz=None,pant=(.03,.035,.06),e=1,mira=0,emo=0,falda=None):
    T=vac(x,y,0); T.rotation_euler=(0,0,gi); T.scale=(e,)*3; k='%s%s'%(ropa,piel); R=mat('ropa'+str(ropa),ropa,.85,ns=((1,1,1),26,.85),bump=.25); P=mat('piel%d'%piel,PIEL[piel],.5,sss=.12); Z=mat('zap',(.75,.74,.72),.5); Q=mat('pant'+str(pant),pant,.8); H=mat('pelo'+str(pelo),pelo,.45)
    s=math.sin(paso); s2=abs(math.cos(paso))*.02; B=vac(0,0,s2,T)
    for l,a in((-1,s),(1,-s)):
        kx=.13*l; f=.34*a; ro=max(0,-a)*.22; tubo([(kx*.62,0,.92),(kx,-.05-.22*f-.0,.70),(kx,-.06*abs(a)-f*.62,.48+ro*.15),(kx,-f*.9+ro*.35,.28+ro*.3),(kx,-f+ro*.5,.10+ro*.5)],.102,Q,B,.066); esf(kx,-f-.055+ro*.5,.055+ro*.45,.085,Z,B,(.85,1.6,.72))
    tubo([(0,0,.80),(0,0,.95),(0,-.01,1.15),(0,0,1.33),(0,0,1.42)],.205,R,B,.172); cil(0,0,.815,.212,.05,R,B); esf(0,0,1.40,.186,R,B,(1.13,.86,.42)); tubo([(0,0,1.42),(0,-.01,1.60)],.058,P,B); cil(0,0,1.475,.083,.05,R,B)
    br=braz or {}
    for l,a in((-1,-s),(1,s)):
        q=br.get(l); x0=.165*l
        pts=q if q else [(x0,0,1.40),(x0+.095*l,.03+.02*a,1.18),(x0+.115*l,-.02-.16*a,1.02),(x0+.06*l,-.08-.26*a,.86)]
        tubo(pts,.070,R,B,.054); esf(*pts[0],.074,R,B); u=Vector(pts[-1]); v=(u-Vector(pts[-2])).normalized(); h=u+v*.06; esf(*h,.056,P,B,(.8,.95,1.15)); cil(*u,.056,.03,R,B,rot=v.to_track_quat('Z','Y').to_euler())
    C=vac(0,-.015,1.72,B); C.rotation_euler=(0,0,mira); esf(0,0,0,.148,P,C,(.9,.95,1.13)); O=mat('ojo',(.012,.01,.01),.12)
    for l in(-1,1): esf(.052*l,-.128,.018,.0155,O,C,(1,.6,1.25)); ce=max(0,emo); al=max(0,-emo)*.005; tubo([(.030*l,-.139,.060+ce*.009+al),(.052*l,-.142,.068+al*1.3),(.076*l,-.131,.058-ce*.008+al)],.0062,H,C); esf(.134*l,.0,-.005,.028,P,C,(.5,.9,1.2))
    esf(0,-.147,-.018,.019,P,C,(.85,1,1.15)); tubo([(-.032,-.134,-.068-emo*.004),(0,-.142,-.074+emo*.011),(.032,-.134,-.068-emo*.004)],.0056,mat('boca',(.28,.07,.06),.5),C)
    if tipo=='corto': esf(0,.026,.045,.155,H,C,(.94,.95,.98)).rotation_euler=(-.28,0,0); esf(.02,-.05,.145,.09,H,C,(1.15,.9,.5))
    if tipo=='melena':
        esf(0,.03,.05,.160,H,C,(.97,.96,1.0)).rotation_euler=(-.24,0,0); [tubo([(.085*l,-.055,.125),(.142*l,-.035,.03),(.150*l,.005,-.10),(.118*l,-.005,-.215)],.040,H,C,.026) for l in(-1,1)]; [tubo([(.06*l,.06,.10),(.105*l,.07,-.04),(.085*l,.075,-.22)],.085,H,C,.06) for l in(-1,1)]; [tubo([(.015,-.085,.140),(.07*l,-.118,.098),(.125*l,-.085,.035)],.030,H,C,.018) for l in(-1,1)]
    if tipo=='mono': esf(0,.026,.045,.155,H,C,(.94,.95,.98)).rotation_euler=(-.28,0,0); esf(0,.10,.17,.066,H,C)
    if tipo=='calvo': [esf(.12*l,.04,.0,.06,H,C,(.5,1.2,1.0)) for l in(-1,1)]; esf(0,.11,-.01,.08,H,C,(1.2,.6,.9))
    return T
# ---- calle
noche=mat('cielo',(.01,.015,.05)); lad=piedra('lad',(.16,.055,.035),(.11,.038,.026),(.05,.035,.03),(.26,.085,(math.pi/2,0,0)),.008,.8); los=piedra('los',(.11,.10,.095),(.075,.07,.07),(.02,.02,.02),(.9,.55),.012,.3,True); neg=mat('neg',(.018,.02,.026),.4); lat=mat('laton',(.75,.50,.20),.25,1); cr=mat('crema',(.72,.64,.50),.7)
box(0,-6,-.1,40,16,.2,los,None,0)
box(0,3.2,7.1,12.4,.5,7.8,lad,None,0); box(0,2.88,3.38,12.5,.26,.15,cr,None,.03)
for x in(-4.6,-1.7,1.7,4.6):
    box(x,2.93,5.1,1.16,.1,1.9,cr,None,.03); en=x>0 and x<3; V=mat('ven%d'%en,(.02,.03,.06) if not en else (.5,.3,.12),.1,e=1.4 if en else 0,ec=(1,.55,.22)); box(x,2.88,5.1,.94,.06,1.68,V,None,0); box(x,2.85,5.1,.05,.06,1.68,cr,None,.01); box(x,2.85,5.3,.94,.06,.05,cr,None,.01); box(x,2.78,4.1,1.3,.3,.09,cr,None,.02)
def interior(cx,an,pared,suelo,luz):
    box(cx,7.2,1.6,an,.1,3.4,pared,None,0); box(cx,5.0,.01,an,4.6,.05,suelo,None,0); box(cx,5.0,3.22,an,4.6,.05,pared,None,0); [box(cx+l*an/2,5.0,1.6,.08,4.6,3.4,pared,None,0) for l in(-1,1)]
def mesa(x,y,mantel,vela):
    cil(x,y,.38,.05,.74,neg); cil(x,y,.04,.24,.04,neg); cil(x,y,.765,.46,.045,mantel,v=48); cil(x-.18,y-.12,.795,.13,.012,mat('pla',(.85,.83,.8),.3)); cil(x+.18,y+.1,.795,.13,.012,mat('pla',(.85,.83,.8),.3))
    if vela: cil(x,y,.84,.035,.1,mat('vel',(1,.8,.5),.4,e=3,ec=(1,.5,.18))); punto(x,y,1.0,5)
def silla(x,y,g,M): T=vac(x,y,0); T.rotation_euler=(0,0,g); box(0,0,.46,.42,.42,.05,M,T); tubo([(-.19,.2,.46),(-.19,.24,.9),(0,.25,.97),(.19,.24,.9),(.19,.2,.46)],.02,M,T); [cil(a,b,.23,.018,.46,M,T) for a in(-.18,.18) for b in(-.18,.18)]
# izquierda: Casa Emilio, luz fria, vacio
mI=mat('mI',(.42,.46,.44),.8); interior(-3.05,5.7,mI,mat('sI',(.32,.31,.28),.5),0); cart=mat('cartI',(.62,.66,.62),.6); box(-3.05,2.82,2.92,5.5,.16,.66,cart,None,.02); txt('CASA EMILIO',-2.55,2.72,2.98,.335,mat('tI',(.05,.10,.26),.6)); txt('restaurante · comidas caseras',-2.55,2.72,2.73,.118,mat('tI',(.05,.10,.26),.6),g=.005); box(-.78,2.74,2.92,.74,.04,.40,mat('tlf',(.7,.12,.08),.6),None,.01); txt('RESERVAS\npor teléfono',-.78,2.70,2.93,.098,mat('tb',(.9,.9,.88),.6),g=.004)
for x in(-5.75,-4.1,-2.05,-.31): box(x,2.96,1.27,.1,.13,2.58,mat('alI',(.50,.52,.52),.45,.6),None,.01)
box(-4.92,2.95,.32,1.6,.1,.64,mat('zI',(.30,.33,.33),.7),None,.01); box(-3.08,2.95,.32,2.0,.1,.64,mat('zI',(.30,.33,.33),.7),None,.01)
[box(-3.05+q,4.8,3.16,1.4,.16,.06,mat('fluo',(.8,.95,1),.4,e=7,ec=(.75,.92,1)),None,.01) for q in(-1.3,1.3)]; area((-3.05,4.6,3.1),(-3.05,4.3,0),4,1.6,(.75,.92,1),95)
for x,y in((-4.8,4.2),(-3.0,4.5),(-1.5,4.2),(-4.0,5.8)): mesa(x,y,mat('man',(.60,.58,.52),.9),0); silla(x-.62,y,math.pi/2,mat('siI',(.22,.13,.08),.5)); silla(x+.62,y,-math.pi/2,mat('siI',(.22,.13,.08),.5))
# derecha: Lumbre, calido y lleno
mD=mat('mD',(.20,.055,.035),.8,ns=((1,1,1),5,.7)); interior(3.05,5.7,mD,mat('sD',(.16,.08,.04),.35),1); box(3.05,2.80,2.94,5.7,.2,.72,mat('carD',(.022,.03,.028),.45,coat=.3),None,.02); lz=mat('lz',(1,.78,.45),.4,e=5.5,ec=(1,.62,.24)); txt('Lumbre',2.2,2.66,2.98,.66,lz,g=.03,f='serif.ttf')
for x in(.33,2.0,3.55,5.8): box(x,2.96,1.27,.12,.15,2.58,neg,None,.01)
box(4.68,2.95,.36,2.2,.12,.72,neg,None,.01); box(1.14,2.95,.36,1.65,.12,.72,neg,None,.01); box(3.05,2.93,2.5,5.6,.12,.08,neg,None,.01)
box(5.0,6.9,1.75,2.6,.25,1.8,mat('bal',(.10,.05,.03),.5),None,.01); [cil(3.95+q*.16,6.72,1.25+.62*r,.04,.28,mat('bo%d'%(q%4),[(.05,.2,.08),(.35,.14,.04),(.5,.35,.1),(.2,.03,.04)][q%4],.15,coat=.6)) for q in range(13) for r in range(3)]; [box(5.0,6.76,1.08+.62*r,2.5,.3,.03,lat,None,0) for r in range(3)]
for x,y in((1.25,4.0),(4.75,4.1),(3.0,5.1),(5.0,5.6),(1.4,5.8)):
    mesa(x,y,mat('mD2',(.17,.085,.045),.35,ns=((1,6,1),4,.6)),1); silla(x-.66,y,math.pi/2,neg); silla(x+.66,y,-math.pi/2,neg); cil(x,y,2.75,.005,.9,neg); cil(x,y,2.26,.20,.16,lat,r2=.05); esf(x,y,2.2,.05,mat('bom',(1,.8,.5),.4,e=22,ec=(1,.6,.25))); punto(x,y,2.1,34)
area((3.05,3.4,3.0),(3.05,1.0,0),5,.6,(1,.58,.25),120); area((3.05,2.4,3.4),(3.05,2.9,2.9),4.6,.2,(1,.62,.3),22)
for x in(.0,):
    box(x,2.87,1.64,.46,.34,3.28,lad,None,0); cil(x,2.62,2.2,.07,.3,lat); esf(x,2.62,2.42,.10,mat('far',(1,.85,.6),.3,e=9,ec=(1,.62,.28))); punto(x,2.3,2.45,32)
for x in(5.75,.62): cil(x,2.35,.28,.26,.56,mat('mac',(.10,.10,.10),.7),r2=.32); hojas(x,2.35,.95,.48,1500,mat('hj',(.05,.12,.04),.55),.085)
area((-2,-9,9),(0,2,1.5),8,6,(.28,.42,1),520); area((0,-4,7.5),(0,1,0),9,2,(.55,.65,1),150)
W=D.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.012,.02,.06,1); W.node_tree.nodes['Background'].inputs[1].default_value=1
# emilio aburrido y clientela
persona(-2.95,3.75,0,(.62,.64,.60),(.45,.44,.42),3,'calvo',braz={-1:[(-.20,0,1.40),(-.36,.02,1.22),(-.36,-.06,1.08),(-.22,-.12,1.0)],1:[(.20,0,1.40),(.36,.02,1.22),(.36,-.06,1.08),(.22,-.12,1.0)]},emo=-1)
for x,y,g,r,p,t in((.62,4.0,math.pi/2,(.55,.30,.08),0,'corto'),(1.9,4.0,-math.pi/2,(.10,.22,.16),1,'melena'),(4.1,4.1,math.pi/2,(.40,.07,.06),2,'mono'),(5.4,4.1,-math.pi/2,(.65,.60,.50),3,'corto'),(2.36,5.1,math.pi/2,(.08,.12,.30),1,'corto'),(3.64,5.1,-math.pi/2,(.50,.18,.10),0,'melena')): T=persona(x,y,g,r,(.06,.035,.02) if p!=3 else (.25,.12,.05),p,t); T.location.z=-.40
CO=D.objects.new('c',D.cameras.new('c')); S.collection.objects.link(CO); S.camera=CO; c=CO.data; c.sensor_fit='VERTICAL'; c.sensor_height=24
def camara(l,t,f,foco=None,ap=None): CO.location=l; CO.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler(); c.lens=f; c.dof.use_dof=bool(ap); c.dof.focus_distance=(Vector(foco or t)-Vector(l)).length; c.dof.aperture_fstop=ap or 8
MAR=(.04,.10,.55)
if PL=='vacio':
    camara((0,-11.4,2.0),(0,2.8,2.95),25)
if PL=='gancho':
    for x,y,g,r,p,t,q in((-2.2,.9,math.pi/2,MAR,1,'melena',1.1),(-.5,.5,math.pi/2,(.62,.34,.05),0,'corto',-1.0),(1.0,1.0,math.pi/2,(.45,.08,.07),2,'mono',.9),(2.55,1.9,math.pi*.82,(.60,.58,.52),3,'corto',-.8)): persona(x,y,g,r,(.06,.03,.02),p,t,q)
    camara((0,-11.4,2.0),(0,2.8,2.95),25)
if PL=='marta':
    persona(-.0,.2,0,MAR,(.055,.028,.016),1,'melena',braz={1:[(.165,0,1.40),(.33,-.03,1.20),(.30,-.20,1.24),(.13,-.185,1.50)]},mira=.22,emo=.3); area((-1.6,-2.6,2.6),(0,.2,1.5),1.2,1.2,(1,.86,.7),55); camara((.25,-2.9,1.56),(0,.3,1.60),33,(0,.1,1.6),2.0)
R=S.render; R.engine='CYCLES'; R.resolution_x=int(1080*SC); R.resolution_y=int(1920*SC); R.image_settings.file_format='JPEG'; R.image_settings.quality=95; C=S.cycles; C.samples=SPP; C.use_denoising=True; C.denoiser='OPENIMAGEDENOISE'; C.denoising_prefilter='FAST'; C.max_bounces=5; C.sample_clamp_indirect=3; C.caustics_reflective=False; C.caustics_refractive=False; C.use_adaptive_sampling=True; C.adaptive_threshold=.02; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.35
R.filepath=f'{AQ}/{PL}.jpg'; bpy.ops.render.render(write_still=True)
