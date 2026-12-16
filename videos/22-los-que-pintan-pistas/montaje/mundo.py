"""Vídeo 22, opción A: ocho escenas 3D, una por frase. python mundo.py escena escala muestras carpeta t1,t2,... | escena a:b (fotogramas, 30 fps)"""
import bpy,math,sys,random,os,colorsys
from mathutils import Vector,Euler
import addon_utils
AQ=os.path.dirname(os.path.abspath(__file__))
ESC=sys.argv[1]; SC=float(sys.argv[2]); SPP=int(sys.argv[3]); OUT=sys.argv[4]; TS=sys.argv[5]
bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
S=bpy.context.scene; random.seed(7); D=bpy.data
lin=lambda h:tuple(((int(h[i:i+2],16)/255)/12.92 if int(h[i:i+2],16)/255<=.04045 else ((int(h[i:i+2],16)/255+.055)/1.055)**2.4) for i in(0,2,4))
AZ=(.004,.05,.80); CL=lin('9CC8FF'); NO=lin('04051C'); BL=(.86,.88,.92); NV=lin('10163F')
io=lambda a,b,t:(lambda k:k*k*(3-2*k))(min(1,max(0,(t-a)/(b-a))))
ex=lambda a,b,t:(lambda k:1-(1-k)**4)(min(1,max(0,(t-a)/(b-a))))
def mu(a,d,t,k=1.7):            # entrada con rebote
    x=min(1,max(0,(t-a)/d)); return 0 if x<=0 else 1+(k+1)*(x-1)**3+k*(x-1)**2
def mat(n,c,r=.45,m=0,e=0,coat=0,ec=None):
    M=D.materials.new(n); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m; b.inputs['Coat Weight'].default_value=coat
    if e: b.inputs['Emission Color'].default_value=(*(ec or c),1); b.inputs['Emission Strength'].default_value=e
    return M
def em(M,v): M.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
def add(o,M,par=None):
    o.data.materials.append(M)
    if par:o.parent=par
    return o
def box(x,y,z,sx,sy,sz,M,par=None,bev=.02,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object
    for v in o.data.vertices: v.co=(v.co.x*sx,v.co.y*sy,v.co.z*sz)
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=min(bev,min(sx,sy,sz)*.45); d.segments=3; d.harden_normals=True; [setattr(p,'use_smooth',True) for p in o.data.polygons]
    o.location=(x,y,z); o.rotation_euler=rot; return add(o,M,par)
def losa(x,y,z,w,h,g,r,M,par=None):        # placa de esquinas redondas en el plano XZ, frente hacia -Y
    cu=D.curves.new('l','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; sp=cu.splines.new('POLY'); P=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for k in range(9): a=math.radians(a0+k*90/8); P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    sp.points.add(len(P)-1)
    for q,(a,b) in zip(sp.points,P): q.co=(a,b,0,1)
    sp.use_cyclic_u=True; cu.extrude=g/2; cu.bevel_depth=min(.012,g*.3); cu.bevel_resolution=2
    o=D.objects.new('l',cu); S.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(math.pi/2,0,0); return add(o,M,par)
def cil(x,y,z,r,h,M,par=None,rot=(0,0,0),v=48,r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h); o=bpy.context.object; d=o.modifiers.new('b','BEVEL'); d.width=min(.02,r*.2,h*.3); d.segments=3; d.limit_method='ANGLE'
    for p in o.data.polygons:p.use_smooth=True
    d.harden_normals=True; o.location=(x,y,z); o.rotation_euler=rot; return add(o,M,par)
def esf(x,y,z,r,M,par=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=40,ring_count=20); bpy.ops.object.shade_smooth(); o=bpy.context.object; o.location=(x,y,z); return add(o,M,par)
F=D.fonts.load(AQ+'/archivo.ttf')
def txt(s,x,y,z,sz,M,par=None,g=.03,rot=(math.pi/2,0,0)):
    c=D.curves.new('t','FONT'); c.body=s; c.font=F; c.size=sz; c.extrude=g; c.bevel_depth=min(.006,g*.3); c.align_x='CENTER'; c.align_y='CENTER'; o=D.objects.new('t',c); S.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=rot; return add(o,M,par)
def vac(x=0,y=0,z=0,par=None): o=D.objects.new('v',None); S.collection.objects.link(o); o.location=(x,y,z); o.parent=par; return o
def area(loc,tgt,sx,sy,c,e,refl=False):
    l=D.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.color=c; l.energy=e; o=D.objects.new('a',l); o.visible_glossy=refl; S.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
W=D.worlds.new('w'); S.world=W; W.use_nodes=True; BG=W.node_tree.nodes['Background']
def mundo(c,f): BG.inputs[0].default_value=(*c,1); BG.inputs[1].default_value=f
cam=D.cameras.new('c'); CO=D.objects.new('c',cam); S.collection.objects.link(CO); S.camera=CO; cam.sensor_fit='VERTICAL'; cam.sensor_height=24
def camara(loc,tgt,lens=35,roll=0,foco=None,f=None):
    CO.location=loc; CO.rotation_euler=((Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_matrix().to_4x4()@Euler((0,0,roll)).to_matrix().to_4x4()).to_euler(); cam.lens=lens
    cam.dof.use_dof=bool(f)
    if f: cam.dof.focus_distance=(Vector(foco or tgt)-Vector(loc)).length; cam.dof.aperture_fstop=f
def ciclo(M,y=7,r=3,w=60):           # suelo que sube por detras sin esquina
    P=[(-30,0)]+[(y+r*math.sin(a),r-r*math.cos(a)) for a in [math.pi/2*k/16 for k in range(17)]]+[(y+r,40)]
    vs=[];fs=[]
    for a,b in P: vs+=[(-w,a,b),(w,a,b)]
    for i in range(len(P)-1): fs.append((2*i,2*i+1,2*i+3,2*i+2))
    me=D.meshes.new('c'); me.from_pydata(vs,[],fs); o=D.objects.new('c',me); S.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=True
    return add(o,M)
def pintura(base,tinta,modo):        # suelo con pintura brillante; devuelve el nodo que fija por donde va
    M=D.materials.new('pint'); M.use_nodes=True; N=M.node_tree; L=N.links; b=N.nodes['Principled BSDF']
    n=lambda k,**a:(lambda x:[setattr(x,q,v) for q,v in a.items()] and x or x)(N.nodes.new(k))
    g=n('ShaderNodeNewGeometry'); sep=n('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],sep.inputs[0])
    nz=n('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.1; nz.inputs['Detail'].default_value=3; L.new(g.outputs['Position'],nz.inputs['Vector'])
    if modo=='radio':
        ln=n('ShaderNodeVectorMath',operation='LENGTH'); L.new(g.outputs['Position'],ln.inputs[0]); d=ln.outputs['Value']
    else: d=sep.outputs['X']
    am=n('ShaderNodeMath',operation='MULTIPLY_ADD'); L.new(nz.outputs[0],am.inputs[0]); am.inputs[1].default_value=1.0 if modo=='radio' else .25; L.new(d,am.inputs[2])
    v=n('ShaderNodeValue'); s=n('ShaderNodeMath',operation='SUBTRACT'); L.new(am.outputs[0],s.inputs[0]); L.new(v.outputs[0],s.inputs[1])
    mr=n('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); L.new(s.outputs[0],mr.inputs[0]); mr.inputs[1].default_value=0; mr.inputs[2].default_value=.035
    if modo!='radio': mr.inputs[3].default_value=1; mr.inputs[4].default_value=0
    bo=n('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); L.new(s.outputs[0],bo.inputs[0]); bo.inputs[1].default_value=0 if modo=='radio' else -.0; bo.inputs[2].default_value=.16 if modo=='radio' else -.16
    n2=n('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=45; n2.inputs['Detail'].default_value=6; L.new(g.outputs['Position'],n2.inputs['Vector'])
    n3=n('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value=.9; L.new(g.outputs['Position'],n3.inputs['Vector'])
    cb=n('ShaderNodeMix',data_type='RGBA'); cb.inputs[6].default_value=(*[c*.8 for c in base],1); cb.inputs[7].default_value=(*base,1); L.new(n2.outputs[0],cb.inputs[0])
    mx=n('ShaderNodeMix',data_type='RGBA'); L.new(mr.outputs[0],mx.inputs[0]); L.new(cb.outputs[2],mx.inputs[6]); mx.inputs[7].default_value=(*tinta,1); L.new(mx.outputs[2],b.inputs['Base Color'])
    ro=n('ShaderNodeMapRange'); L.new(mr.outputs[0],ro.inputs[0]); ro.inputs[3].default_value=.85; ro.inputs[4].default_value=.09; L.new(ro.outputs[0],b.inputs['Roughness'])
    al=n('ShaderNodeMath',operation='MULTIPLY_ADD'); L.new(n3.outputs[0],al.inputs[0]); al.inputs[1].default_value=.35; L.new(bo.outputs[0],al.inputs[2])
    bu=n('ShaderNodeBump'); bu.inputs['Strength'].default_value=.55; bu.inputs['Distance'].default_value=.07; L.new(al.outputs[0],bu.inputs['Height']); L.new(bu.outputs[0],b.inputs['Normal'])
    return M,v.outputs[0]
# ---------- piezas ----------
def tienda(par=None,luz=1.0):
    T=vac(par=par); pa=mat('pared',(.80,.80,.84),.6); ma=mat('marco',NV,.4); az=mat('az',AZ,.35,coat=.3); bl=mat('bl',BL,.5)
    vi=mat('vid',(.9,.62,.32),.12,e=3*luz,ec=(1,.62,.28)); ro=mat('rot',(.9,.93,1),.3,e=2.2*luz,ec=(.75,.87,1)); hi=mat('hi',(.05,.16,.05),.7); ba=mat('ba',(.45,.20,.12),.7)
    box(0,0,.07,2.3,1.75,.14,mat('zoc',(.35,.36,.42),.7),T); box(0,.05,.93,2.0,1.4,1.6,pa,T,.03); box(0,.05,1.78,2.14,1.54,.12,ma,T,.03); box(.5,.3,1.95,.5,.4,.24,mat('ac',(.55,.57,.62),.5),T)
    box(-.36,-.66,.78,1.12,.06,.92,ma,T); box(-.36,-.695,.78,1.0,.02,.80,vi,T,.004); box(-.36,-.71,.78,.03,.02,.8,ma,T,.004)
    box(-.36,-.78,.27,1.2,.16,.1,ma,T)
    box(.6,-.66,.71,.56,.06,1.12,ma,T); box(.6,-.695,.76,.42,.02,.92,vi,T,.004); cil(.75,-.74,.7,.018,.2,mat('lat',(.8,.6,.25),.25,1),T)
    for x,h in((-.66,.16),(-.45,.24),(-.2,.13),(-.05,.2)): box(x,-.715,.38+h/2,.12,.02,h,mat('sil',(.12,.05,.02),.8),T,.004)
    for k in range(12):                       # toldo de rayas
        x=-.96+k*.1745; box(x,-.86,1.36,.172,.56,.03,az if k%2 else bl,T,.004,(math.radians(24),0,0)); cil(x,-1.115,1.21,.086,.03,az if k%2 else bl,T,(math.pi/2,0,0),24)
    losa(0,-.70,1.66,1.5,.26,.07,.06,ma,T); txt('TU NEGOCIO',0,-.75,1.655,.155,ro,T,.008).data.space_character=1.1
    for x in(-1.0,.98): cil(x,-.95,.26,.10,.24,ba,T,r2=.13); [esf(x+random.uniform(-.07,.07),-.95+random.uniform(-.07,.07),.47+random.uniform(-.05,.13),random.uniform(.07,.12),hi,T) for _ in range(9)]
    return T,vi,ro
def navegador(par=None):                      # la web, por piezas: [(objeto, posicion final)]
    N=vac(par=par); bl=mat('nb',(.88,.90,.95),.35,coat=.4); gr=mat('ng',(.55,.60,.72),.5); az=mat('na',AZ,.3,coat=.5); cl=mat('nc',CL,.35,coat=.4); nv=mat('nn',NV,.4)
    losa(0,0,2.1,3.0,4.0,.14,.18,bl,N); P=[]
    def p(o): P.append((o,o.location.copy())); return o
    b=p(losa(0,-.12,3.87,2.8,.28,.08,.1,nv,N))
    for i,c in enumerate(((.9,.2,.18),(.95,.65,.15),(.2,.7,.3))): q=cil(-1.22+i*.15,.0,0,.045,.04,mat('p%d'%i,c,.4),b); q.location=(-1.24+i*.16,.0,.06)
    p(losa(0,-.14,3.02,2.6,1.15,.10,.1,az,N)); h=P[-1][0]
    for i,(w,y) in enumerate(((1.7,.25),(1.2,.0))): q=losa(0,0,0,w,.15,.05,.06,bl,h); q.rotation_euler=(0,0,0); q.location=(-.35 if i==0 else -.6,y,.08)
    q=losa(0,0,0,.8,.22,.05,.1,cl,h); q.rotation_euler=(0,0,0); q.location=(-.8,-.32,.08)
    for i in range(3): p(losa(-.89+i*.89,-.14,1.82,.8,.95,.10,.09,(cl,nv,gr)[i],N))
    p(losa(-.35,-.13,1.10,1.9,.14,.06,.06,gr,N)); p(losa(-.6,-.13,.86,1.4,.14,.06,.06,gr,N)); p(losa(0,-.15,.46,2.6,.36,.10,.15,az,N))
    return N,P
def pin(x,y,z,M,par=None,s=1):
    e=vac(x,y,z,par); cil(0,0,.22,.005,.44,M,e,r2=.17); esf(0,0,.52,.21,M,e); cil(0,-.17,.52,.085,.10,mat('pc',BL,.4,e=.5),e,(math.pi/2,0,0),24); e.scale=(s,)*3; return e
def imagen(M,path):
    N=M.node_tree; b=N.nodes['Principled BSDF']; i=N.nodes.new('ShaderNodeTexImage'); i.image=D.images.load(path); N.links.new(i.outputs[0],b.inputs['Emission Color']); b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Emission Strength'].default_value=.95; return i
VT=('Khronos PBR Neutral','None')
# ---------- escenas: cada una define paso(t) ----------
if ESC=='1':     # un rodillo pasa pintando y deja tu negocio en medio
    mundo((.62,.72,.95),.55); M,v=pintura((.62,.62,.64),AZ,'x'); ciclo(M,9,4)
    T,vi,ro=tienda(); R=vac(); pel=mat('pelo',AZ,.55,coat=.3); mg=mat('mango',(.75,.77,.8),.25,1)
    C=cil(0,0,.42,.42,3.4,pel,R,(math.pi/2,0,0),64); [cil(0,s*1.75,.42,.12,.14,mg,R,(math.pi/2,0,0)) for s in(-1,1)]
    for k in range(10): a=k*math.pi/5; q=box(0,0,0,.05,3.36,.05,pel,C,.02); q.rotation_euler=(math.pi/2,0,0); q.location=(.415*math.cos(a),.415*math.sin(a),0)
    box(-.0,-1.85,.95,.07,.07,1.1,mg,R); box(0,-.9,1.48,.07,1.95,.07,mg,R)
    area((-4,-5,7),(0,0,.5),4,4,(1,.96,.9),900); area((5,-2,4),(0,0,1),3,3,(.6,.75,1),350)
    def paso(t):
        x=-2.6+5.2*(t/1.35); v.default_value=x; R.location=(x,-3.0,0); C.rotation_euler=(math.pi/2,0,0); C.rotation_euler.rotate_axis('Z',-x/.42)
        s=1; T.scale=(s,s,s); T.rotation_euler=(0,0,math.radians(-14+10*t)); camara((1.9-.5*t,-8.6+.5*t,3.1-.25*t),(.1,-.4,2.0),30,foco=(0,-.7,1),f=2.4)
if ESC=='2':     # la web se cae a trozos: pereza
    mundo(AZ,.75); ciclo(mat('s',(.015,.05,.75),.55),5,3); N,P=navegador(); N.location=(0,0,.02)
    area((-5,-6,8),(0,0,2),4,4,(1,1,1),1300); area((5,-3,3),(0,0,2),3,5,(.6,.75,1),450); o0=[o.rotation_euler.copy() for o,_ in P]; ord=[5,8,3,6,1,4,7,2,0]
    rr=[(random.uniform(-1,1),random.uniform(.6,1.5),random.uniform(-1,1),random.uniform(-1,1)) for _ in P]
    def paso(t):
        for i,(o,p) in enumerate(P):
            a=.12+.085*ord.index(i) if i in ord else .5; k=max(0,t-a); r=rr[i]; piso=min(.12+.05*i,p.z-.1); z=p.z+.25*k-9.5*k*k
            y=p.y-1.5*k*r[1]; x=p.x+.7*k*r[0]; g=k
            if z<piso:
                tc=(.25+math.sqrt(.0625+38*(p.z-piso)))/19; d=k-tc; z=piso+max(0,1.1*d-9.5*d*d)*.5; e=1-math.exp(-4*d); y=p.y-1.5*tc*r[1]-.35*e*r[1]; x=p.x+.7*tc*r[0]+.2*e*r[0]
                f=min(1,d*6); ob=(.0+.04*r[2],0,r[3]*.7); o.rotation_euler=[(o0[i][j]+tc*(2.2,.6*r[2],r[3])[j])*(1-f)+ob[j]*f for j in range(3)]
            else: o.rotation_euler=(o0[i].x+2.2*k,o0[i].y+.6*r[2]*k,o0[i].z+r[3]*k)
            o.location=(x,y,z)
        N.rotation_euler=(math.radians(-3-2*math.sin(t*5)*math.exp(-t*2)),0,math.radians(-18+9*t)); camara((2.2-.7*t,-12.6+.9*t,3.2),(0,0,3.0),33)
if ESC=='3':     # desde arriba: la pintura se cierra alrededor
    mundo((.62,.72,.95),.6); M,v=pintura((.62,.62,.64),AZ,'radio'); ciclo(M,40,4); T,vi,ro=tienda()
    area((-5,-4,8),(0,0,0),3,3,(1,.95,.88),1100); area((5,3,5),(0,0,1),4,4,(.6,.75,1),350)
    def paso(t):
        v.default_value=5.4-3.05*ex(-.3,2.5,t)+.04*math.sin(t*7); a=math.radians(-112+20*t); r=7.4-.7*t; camara((r*math.cos(a),r*math.sin(a),8.6-.9*t),(0,.75,.55),32,roll=math.radians(5-4*t)); T.rotation_euler=(0,0,math.radians(2.2*math.sin(t*9)*math.exp(-((t-1.7)/.5)**2)))
if ESC=='4':     # RECUERDA en letras de verdad
    mundo(NO,.6); ciclo(mat('s',(.006,.008,.035),.5),5,3); L=[]; M=mat('le',(.85,.88,.95),.25,coat=.6); Ma=mat('la',AZ,.25,e=2.2,ec=(.05,.16,1))
    for i,(s,z) in enumerate((('RE',3.12),('CUER',1.9),('DA',.66))): o=txt(s,0,0,z,(1.5,1.17,1.5)[i],M,None,.30); L.append((o,z))
    area((-4,-5,6),(0,0,2),1.5,5,(1,.97,.92),1150); Lz=area((0,-4,4),(0,0,2),.25,5,(.35,.5,1),1500,True); area((0,4.2,3),(0,0,2.2),7,4,(.04,.14,1),900)
    def paso(t):
        for i,(o,z) in enumerate(L): k=mu(-.06+.09*(2-i),.40,t,1.4); o.location=(0,0,z+(1-k)*4.5); o.rotation_euler=(math.pi/2-(1-k)*.8,0,0)
        Lz.location=(-6+13*t,-4,4); camara((1.6-1.6*t,-10.2+1.1*t,1.9+.3*t),(0,0,2.2),34)
if ESC=='5':     # las piezas vuelan y la web se monta sola
    mundo((.55,.72,1),.75); ciclo(mat('s',(.42,.62,.95),.5),5,3); N,P=navegador(); T,vi,ro=tienda(); T.location=(1.0,-2.0,0); T.scale=(.62,)*3; o0=[o.rotation_euler.copy() for o,_ in P]
    area((-5,-6,8),(0,0,2),4,4,(1,.97,.92),1200); area((5,-3,3),(0,0,2),3,5,(.7,.82,1),350); rr=[(random.uniform(-3.5,3.5),random.uniform(-5,-3),random.uniform(-1,3),random.uniform(-2,2)) for _ in P]
    def paso(t):
        for i,(o,p) in enumerate(P): k=mu(.02+.075*i,.45,t,1.1); q=1-k; r=rr[i]; o.location=(p.x+r[0]*q,p.y+r[1]*q,p.z+r[2]*q); o.rotation_euler=(o0[i].x+r[3]*q,o0[i].y+r[0]*.4*q,o0[i].z+r[3]*q)
        k=mu(.55,.4,t,1.6); T.scale=(.62*max(.001,k),)*3; T.rotation_euler=(0,0,math.radians(-22)); N.rotation_euler=(0,0,math.radians(14-7*t)); N.location=(-.25,0,.02); camara((-1.4+.8*t,-13.0+.9*t,3.0),(.2,0,2.95),33)
if ESC=='6':     # alguien te busca en el movil
    mundo((.9,.93,1),.75); ciclo(mat('s',(.72,.78,.90),.5),5,3); G=vac(0,0,2.5); al=mat('al',(.05,.06,.09),.25,.8); losa(0,0,0,2.35,4.75,.24,.34,al,G)
    sc=mat('sc',(0,0,0),.15); IM=imagen(sc,AQ+'/tel/000.png'); me=D.meshes.new('p'); me.from_pydata([(-1.08,0,-2.26),(1.08,0,-2.26),(1.08,0,2.26),(-1.08,0,2.26)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); [setattr(uv.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]; o=D.objects.new('p',me); S.collection.objects.link(o); o.location=(0,-.137,0); add(o,sc,G)
    B=losa(0,-.5,1.05,2.5,.5,.12,.24,mat('bb',(.92,.94,.98),.3,coat=.5),G); bt=mat('bt',NV,.5); X=txt('',-1.02,-.60,1.04,.21,bt,G,.004); X.data.align_x='LEFT'
    lu=vac(1.0,-.62,1.05,G); bpy.ops.mesh.primitive_torus_add(major_radius=.085,minor_radius=.02,rotation=(math.pi/2,0,0)); q=add(bpy.context.object,mat('lu',AZ,.3),lu); q.location=(-.0,0,.02); z=box(.085,0,-.07,.035,.035,.12,q.data.materials[0],lu,.01,(0,math.radians(-45),0))
    area((-5,-6,8),(0,0,2),4,4,(1,.97,.92),1000); area((5,-3,3),(0,0,2),3,5,(.6,.72,1),450); FR='cerca de mí'
    def paso(t):
        k=mu(-.12,.55,t,1.2); G.location=(0,(1-k)*-2,2.5-(1-k)*4.5); G.rotation_euler=(math.radians(-6),math.radians(4-3*t),math.radians(-30+20*k+7*t)); e=mu(.12,.35,t,1.6); B.location=(0,-.16-.36*e,1.05); B.scale=(.8+.2*e,)*3
        n=int(max(0,min(len(FR),(t-.22)/.055))); X.data.body=FR[:n]+('|' if int(t*5)%2==0 or n<len(FR) else ''); X.location=(-1.02,-.24-.36*e,1.04); lu.location=(1.0,-.26-.36*e,1.05); IM.image.filepath=AQ+'/tel/%03d.png'%min(41,int(t*30)); IM.image.reload(); camara((.9-.5*t,-11.0+1.3*t,3.4),(0,0,3.5),35)
if ESC in '78':  # la ciudad de noche: todos tienen su marca menos tu
    noche=ESC=='7'; mundo((.02,.04,.16),1.0); su=mat('s',(.012,.018,.07),.35,coat=.3); ciclo(su,60,4); Cs=[mat('c%d'%i,c,.6) for i,c in enumerate(((.05,.07,.2),(.035,.05,.15),(.075,.10,.26)))]; ve=mat('ve',(1,.7,.35),.4,e=2.2,ec=(1,.62,.28)); T,vi,ro=tienda(); ac=mat('cal',(.03,.045,.14),.5); PI=[]; Mp=mat('pin',(.12,.30,1),.25,coat=.6,e=1.3,ec=(.04,.14,1))
    for i in range(-5,6):
        for j in range(-3,8):
            if abs(i)<=0 and j in(0,): continue
            if i==0 and j<0 : continue
            x,y=i*3.1,j*3.1; h=random.choice((1.2,1.7,2.4,3.2,1.5))*(1 if j>0 else .62)*(.75 if abs(i)<2 and j<1 else 1); b=box(x,y,h/2,2.1,2.0,h,random.choice(Cs),None,.04); box(x+random.uniform(-.4,.4),y,h+.1,.6,.5,.2,Cs[1],None,.02)
            for a in range(3):
                for c in range(int(h/.6)):
                    if random.random()<.36: box(x-.62+a*.62,y-1.005,.42+c*.58,.3,.03,.32,ve,None,0)
            if random.random()<.62 and i!=0: PI.append((pin(x,y-.2,h+.15,Mp,None,1.5),h+.15,math.hypot(x,y)))
    PI.sort(key=lambda q:q[2]); area((-9,-9,14),(0,2,0),8,8,(.45,.6,1),2600); LT=area((0,-6,6),(0,0,.8),2,2,(.7,.8,1),180)
    if not noche:
        Mg=mat('ping',(.12,.30,1),.2,coat=.8,e=2.5,ec=(.04,.16,1)); GP=pin(0,-.1,2.3,Mg,None,2.6); AN=[]
        for k in range(3):
            bpy.ops.mesh.primitive_torus_add(major_radius=1,minor_radius=.02,major_segments=96); o=bpy.context.object; A=mat('an%d'%k,CL,.4,e=4); add(o,A); o.location=(0,0,.05); AN.append((o,A))
        PL=D.lights.new('p','POINT'); PL.color=(1,.65,.32); PLo=D.objects.new('p',PL); S.collection.objects.link(PLo); PLo.location=(0,-1.7,.9)
    def paso(t):
        if noche:
            em(vi,0);em(ro,.0)
            for i,(e,z,_) in enumerate(PI): k=mu(.02+i*.021,.30,t,2.2); e.scale=(1.5*max(.001,k),)*3; e.location.z=z+(1-k)*1.2
            u=io(-.1,1.5,t); camara((2.5-2.3*u,-13.5+4.6*u,10.5-6.6*u),(0,1.6-1.4*u,.9+1.9*u),33)
        else:
            f=1 if t>.5 else (.0 if t<.16 else (1 if int(t*24)%2 else .25)); em(vi,3.6*f);em(ro,3.2*f); PL.energy=170*f
            k=mu(.28,.5,t,1.9); GP.location=(0,-.1,2.25+(1-k)*5+.06*math.sin(t*3)); GP.scale=(2.0*max(.001,min(1,(t-.2)*8)),)*3; GP.rotation_euler=(0,0,math.radians(20*math.sin(t*1.3)))
            for i,(o,A) in enumerate(AN): q=((t-.62)/1.7-i/3)%1 if t>.62+i*.56 else 0; o.scale=(1.2+5*q,)*2+(1,); em(A,5*(1-q)**2 if q else 0); o.hide_render=q==0
            u=ex(0,1.6,t); camara((.9-.9*u+.5*math.sin(t*.5),-11.5+1.2*u-.1*t,3.9-.5*u),(0,0,3.55),31)
RR=S.render; RR.engine='CYCLES'; RR.resolution_x=int(1080*SC); RR.resolution_y=int(1920*SC); RR.image_settings.file_format='JPEG'; RR.image_settings.quality=96
C_=S.cycles; C_.samples=SPP; C_.use_denoising=True; C_.denoiser='OPENIMAGEDENOISE'; C_.denoising_prefilter='FAST'; C_.denoising_quality='FAST'; C_.max_bounces=3; C_.diffuse_bounces=1; C_.glossy_bounces=2; C_.use_light_tree=False; C_.sample_clamp_indirect=3; C_.caustics_reflective=False; C_.caustics_refractive=False; C_.seed=1; RR.use_persistent_data=True; C_.use_adaptive_sampling=True; C_.adaptive_threshold=.03
S.view_settings.view_transform=VT[0]
try: S.view_settings.look=VT[1]
except Exception as e: print(e)
os.makedirs(OUT,exist_ok=True); import time
if ':' in TS: a,b=map(int,TS.split(':')); L_=[(i,i/30) for i in range(a,b)]
else: L_=[(int(float(x)*30),float(x)) for x in TS.split(',')]
for i,t in L_:
    f=f'{OUT}/{ESC}_{i:03d}.jpg'
    if ':' in TS and os.path.exists(f): continue
    a=time.time(); paso(t); RR.filepath=f; bpy.ops.render.render(write_still=True); print('T',ESC,i,round(time.time()-a,1),flush=True)
