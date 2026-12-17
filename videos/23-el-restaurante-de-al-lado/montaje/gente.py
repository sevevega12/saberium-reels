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

W=D.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.10,.13,.26,1); W.node_tree.nodes['Background'].inputs[1].default_value=.8
area((-3,-4,4),(0,0,1),2.5,2.5,(1,.86,.70),330); area((3.2,1.5,2.6),(0,0,1.2),1.2,2.5,(1,.55,.22),260); area((-3,2.5,3),(0,0,1.2),1.2,2.5,(.5,.68,1),170)
CO=D.objects.new('c',D.cameras.new('c')); S.collection.objects.link(CO); S.camera=CO; c=CO.data; c.sensor_fit='VERTICAL'; c.sensor_height=24
def camara(l,t,f,foco=None,ap=None): CO.location=l; CO.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler(); c.lens=f; c.dof.use_dof=bool(ap); c.dof.focus_distance=(Vector(foco or t)-Vector(l)).length; c.dof.aperture_fstop=ap or 8

MAR=(.04,.10,.55); CA=[MAR,(.62,.34,.05),(.45,.08,.07),(.60,.58,.52),(.07,.24,.15),(.30,.12,.36)]
TI=[('melena',(.055,.028,.016),1),('corto',(.05,.03,.02),0),('mono',(.04,.02,.015),2),('corto',(.25,.12,.05),3),('melena',(.30,.14,.05),1),('corto',(.03,.02,.02),2)]
R=S.render; R.engine='CYCLES'; R.film_transparent=True; R.image_settings.file_format='PNG'; R.image_settings.color_mode='RGBA'; C=S.cycles; C.samples=SPP; C.use_denoising=True; C.denoiser='OPENIMAGEDENOISE'; C.denoising_prefilter='FAST'; C.denoising_quality='FAST'; C.max_bounces=3; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.2
os.makedirs(AQ+'/sp',exist_ok=True)
def borra(T):
    for o in [T]+list(T.children_recursive): D.objects.remove(o,do_unlink=True)
def foto(n,T,w,h): R.resolution_x=w; R.resolution_y=h; R.filepath=f'{AQ}/sp/{n}.png'; bpy.ops.render.render(write_still=True); borra(T); print(n,flush=True)
c.sensor_fit='VERTICAL'
if 'anda' in PL:
    c.type='ORTHO'; c.ortho_scale=2.1; CO.location=(0,-8,.98); CO.rotation_euler=(math.pi/2,0,0)
    for k,(co,(t,pe,pi)) in enumerate(zip(CA,TI)):
        for f in range(8): foto(f'a{k}_{f}',persona(0,0,math.pi/2,co,pe,pi,t,f/8*2*math.pi),330,580)
        foto(f'q{k}',persona(0,0,0,co,pe,pi,t,0,braz={1:[(.165,0,1.40),(.28,-.03,1.2),(.22,-.20,1.12),(.07,-.28,1.16)],-1:[(-.165,0,1.40),(-.28,-.03,1.2),(-.22,-.20,1.12),(-.07,-.28,1.16)]},emo=-1.8),330,580)
        foto(f'e{k}',persona(0,0,math.pi,co,pe,pi,t,.6),330,580)
if 'busto' in PL:
    c.type='PERSP'; c.lens=40
    t,pe,pi=TI[0]; P1={1:[(.165,0,1.40),(.33,-.03,1.20),(.30,-.20,1.24),(.13,-.185,1.50)]}; MV={1:[(.165,0,1.40),(.31,-.03,1.2),(.27,-.24,1.16),(.06,-.34,1.28)],-1:[(-.165,0,1.40),(-.31,-.03,1.2),(-.27,-.24,1.16),(-.06,-.34,1.26)]}; AR={1:[(.165,0,1.40),(.36,-.02,1.46),(.42,-.06,1.66),(.40,-.08,1.86)],-1:[(-.165,0,1.40),(-.36,-.02,1.46),(-.42,-.06,1.66),(-.40,-.08,1.86)]}
    camara((0,-3.0,1.55),(0,0,1.45),42)
    for n,b,m,e in(('piensa',P1,0,0),('izq',P1,-.62,1.0),('der',P1,.62,-1.6),('movil',MV,0,-1.2),('bien',AR,0,-2.8),('duda',P1,.15,1.5)): foto('m_'+n,persona(0,0,0,MAR,pe,pi,t,0,braz=b,emo=e,mira=m),810,1080)
    for n,b,e in(('solo',{1:[(.165,0,1.40),(.33,-.03,1.20),(.24,-.22,1.18),(.11,-.17,1.50)]},2.6),('brazos',{-1:[(-.165,0,1.40),(-.36,.02,1.22),(-.36,-.06,1.08),(-.22,-.12,1.0)],1:[(.165,0,1.40),(.36,.02,1.22),(.36,-.06,1.08),(.22,-.12,1.0)]},1.6)): foto('em_'+n,persona(0,0,0,(.62,.64,.60),(.45,.44,.42),3,'calvo',0,braz=b,emo=e),810,1080)
