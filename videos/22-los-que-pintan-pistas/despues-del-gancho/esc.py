import bpy,math,sys,random
from mathutils import Vector
import addon_utils; addon_utils.enable('cycles')
SC=float(sys.argv[1]); SPP=int(sys.argv[2]); what=sys.argv[3].split(',')
bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
S=bpy.context.scene; random.seed(4)
def mat(n,col,r=.5,m=0,noise=None,bump=0,emit=None,es=0,trans=0):
    M=bpy.data.materials.new(n); M.use_nodes=True; N=M.node_tree; b=N.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m
    if trans: b.inputs['Transmission Weight'].default_value=trans
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=es
    if noise:
        tc=N.nodes.new('ShaderNodeTexCoord'); mp=N.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=noise[0]
        nz=N.nodes.new('ShaderNodeTexNoise'); nz.inputs['Detail'].default_value=10; nz.inputs['Scale'].default_value=noise[1]; nz.inputs['Distortion'].default_value=noise[2]
        cr=N.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[1].position=.72
        cr.color_ramp.elements[0].color=(*[c*.45 for c in col],1); cr.color_ramp.elements[1].color=(*[min(1,c*1.35) for c in col],1)
        N.links.new(tc.outputs['Object'],mp.inputs[0]); N.links.new(mp.outputs[0],nz.inputs['Vector']); N.links.new(nz.outputs[0],cr.inputs[0]); N.links.new(cr.outputs[0],b.inputs['Base Color'])
        if bump:
            bp=N.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.004; N.links.new(nz.outputs[0],bp.inputs['Height']); N.links.new(bp.outputs[0],b.inputs['Normal'])
    return M
def box(x,y,z,sx,sy,sz,M,bev=.004,rz=0,rx=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=(rx,0,rz)); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=3
    o.data.materials.append(M); return o
def lathe(x,y,z,pts,M,seg=48):
    vs=[];fs=[]
    for r,h in pts:
        for k in range(seg): a=2*math.pi*k/seg; vs.append((r*math.cos(a),r*math.sin(a),h))
    for i in range(len(pts)-1):
        for k in range(seg): fs.append((i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k))
    me=bpy.data.meshes.new('l'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('l',me); S.collection.objects.link(o); o.location=(x,y,z); me.materials.append(M)
    for p in me.polygons:p.use_smooth=True
    return o
wood=mat('wood',(.16,.075,.035),.33,0,((1,9,9),3.2,1.2),.25); wood2=mat('wood2',(.10,.05,.028),.45,0,((1,8,8),3,1),.25)
wall=mat('wall',(.24,.235,.24),.9,0,((1,1,1),60,.2),.25); dark=mat('dark',(.02,.02,.024),.4); alu=mat('alu',(.42,.43,.46),.3,1)
keys=mat('k',(.015,.015,.018),.55); paper=mat('pap',(.75,.72,.66),.8); cer=mat('cer',(.6,.6,.62),.18); coffee=mat('cof',(.02,.008,.004),.08)
craft=mat('craft',(.36,.22,.12),.85,0,((1,1,1),30,0),.1); glass=mat('gl',(.5,.75,.6),.04,0,trans=1.0); blue=mat('bl',(.02,.05,.45),.35); navy=mat('nv',(.02,.025,.10),.6); leaf=mat('leaf',(.03,.09,.03),.5); pot=mat('pot',(.32,.13,.07),.8)
# pared, mostrador
box(0,1.02,1.6,6,.04,4,wall,0); box(0,.55,.98,4,.94,.06,wood,.008); box(0,.14,.46,4,.04,.95,wood2,.004)
# estantes
for z in (1.98,):
    box(.25,.88,z,2.6,.26,.04,wood2,.004)
    for x in (-.55,.95): box(x,.93,z-.09,.02,.14,.14,dark,.002)
x=-1.0
while x<1.4:
    w=random.choice([.035,.045,.055,.07]); h=random.uniform(.2,.3); M=random.choice([navy,craft,paper,blue,dark,craft,navy])
    if random.random()<.13: x+=.1; continue
    box(x+w/2,.88+random.uniform(-.01,.02),2.0+h/2,w*.94,.17,h,M,.003,0); x+=w+.002
# portatil
def grp(objs,loc,rz):
    e=bpy.data.objects.new('e',None); S.collection.objects.link(e); e.location=loc; e.rotation_euler=(0,0,rz)
    for o in objs:o.parent=e
    return e
sc=mat('screen',(0,0,0),.2,emit=(.86,.92,1),es=0)
b=[box(0,0,.009,.36,.25,.016,alu,.006),box(0,.02,.0178,.31,.115,.002,dark,0),box(0,-.08,.0178,.11,.07,.001,mat('tp',(.32,.33,.36),.35,1),0)]
for r in range(5):
    for c in range(13): b.append(box(-.144+c*.024,.066-r*.023,.0195,.0205,.0195,.003,keys,.0012))
lid=[box(0,0,.12,.36,.008,.24,alu,.005),box(0,-.0046,.122,.342,.001,.218,sc,0)]
L=grp(lid,(0,.125,.017),0); L.rotation_euler=(math.radians(-17),0,0)
lap=grp(b+[L],(.10,.60,1.01),math.radians(-13))
# taza, libreta, boli, datafono, movil
lathe(-.27,.50,1.01,[(0,.0),(.030,.0),(.036,.006),(.041,.05),(.042,.092),(.039,.092),(.038,.05),(.034,.012),(0,.010)],cer)
lathe(-.27,.50,1.01,[(0,.078),(.0385,.078)],coffee)
bpy.ops.mesh.primitive_torus_add(location=(-.316,.50,1.058),rotation=(math.pi/2,0,0),major_radius=.024,minor_radius=.005); bpy.context.object.data.materials.append(cer); bpy.ops.object.shade_smooth()
box(-.12,.27,1.018,.15,.21,.014,navy,.003,.35); box(-.115,.27,1.0265,.14,.20,.003,paper,.001,.37)
box(-.03,.24,1.033,.008,.14,.008,blue,.003,-.5)
box(.47,.52,1.03,.085,.17,.035,dark,.01,-.35,.06); box(.46,.56,1.05,.062,.06,.004,mat('ds',(.05,.08,.08),.15),.001,-.35,.06)
ph=mat('phs',(.004,.004,.006),.05,emit=(.45,.62,1),es=0)
box(.26,.30,1.016,.074,.15,.009,dark,.006,-.42); TEL=box(.26,.30,1.0212,.069,.144,.001,ph,.0,-.42)
for q in range(4): box(.62+random.uniform(-.01,.01),.80,1.04+q*.05,.22,.16,.046,craft,.003,random.uniform(-.06,.06))
# planta
lathe(-.62,.72,1.01,[(0,0),(.055,0),(.075,.13),(.08,.13),(.08,.145),(.07,.145),(.066,.12),(0,.12)],pot)
for q in range(46):
    a=random.uniform(0,6.28); t=random.uniform(.2,1.25); l=random.uniform(.16,.34); vs=[];fs=[]
    for i in range(9):
        s=i/8; r=l*s*math.sin(t)*(.6+.4*s); h=.12+l*s*math.cos(t)*1.5-.28*(s**2)*math.sin(t)*l*2; w=.017*math.sin(math.pi*min(1,s*.93+.06))
        for sg in(-1,1): vs.append((r*math.cos(a)-sg*w*math.sin(a),r*math.sin(a)+sg*w*math.cos(a),h))
        if i: fs.append((2*i-2,2*i-1,2*i+1,2*i))
    me=bpy.data.meshes.new('h'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('h',me); S.collection.objects.link(o); o.location=(-.62,.72,1.01); me.materials.append(leaf)
    for p in me.polygons:p.use_smooth=True
# lampara colgante apagada
box(-.3,.45,2.6,.006,.006,1.0,dark,0); lathe(-.3,.45,1.98,[(.025,.17),(.04,.16),(.15,.02),(.155,0),(.15,.0),(.036,.15)],navy)
# camara
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); co.location=(.30,-1.12,1.83); S.camera=co
d=Vector((.04,.62,1.30))-co.location; co.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); cam.sensor_fit='VERTICAL'; cam.lens=24; cam.sensor_height=24
cam.dof.use_dof=True; cam.dof.focus_distance=(Vector((.1,.62,1.1))-co.location).length; cam.dof.aperture_fstop=2.8
# luces
def area(n,loc,tgt,sx,sy,col,e):
    l=bpy.data.lights.new(n,'AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.color=col; l.energy=e; o=bpy.data.objects.new(n,l); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
calle=area('calle',(-3.4,-1.9,3.3),(.1,1,1.75),.02,.02,(1,.50,.2),120)
cielo=area('cielo',(-1.0,-2.4,3.0),(0,.8,1.2),2.2,2.2,(.22,.36,1),9)
# persiana: lamas que cortan la luz de la calle
dirv=(Vector((.1,1,1.75))-Vector((-3.4,-1.9,3.3))).normalized(); c0=Vector((-3.4,-1.9,3.3))+dirv*1.5
lam=[]
for i in range(-7,8):
    o=box(c0.x,c0.y,c0.z+i*.07,1.3,.004,.042,dark,0,math.atan2(dirv.y,dirv.x)-math.pi/2); o.visible_camera=False; lam.append(o)
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[1].default_value=0
R=S.render
from bpy_extras.object_utils import world_to_camera_view as wv
R.resolution_x=1080;R.resolution_y=1920;bpy.context.view_layer.update()
import json
def cs(o,ax):
    return [[(lambda q:[q.x*1080,(1-q.y)*1920])(wv(S,co,o.matrix_world@Vector(v)))][0] for v in ax]
json.dump({'lap':cs(lid[1],[(-.171,-.0005,.109),(.171,-.0005,.109),(.171,-.0005,-.109),(-.171,-.0005,-.109)]),'tel':cs(TEL,[(-.0345,.072,.0005),(.0345,.072,.0005),(.0345,-.072,.0005),(-.0345,-.072,.0005)])},open('esq.json','w'))
R.engine='CYCLES'; R.resolution_x=int(1080*SC); R.resolution_y=int(1920*SC); R.image_settings.file_format='PNG'; R.image_settings.color_depth='16'
S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.denoiser='OPENIMAGEDENOISE'; S.cycles.max_bounces=6; S.cycles.sample_clamp_indirect=3; S.cycles.caustics_reflective=False; S.cycles.caustics_refractive=False; R.use_persistent_data=True
S.display_settings.display_device='sRGB'; S.view_settings.view_transform='Raw'
def es(m,v): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
for w in what:
    es(sc,0);es(ph,0);calle.hide_render=True;cielo.hide_render=True
    if w=='lap': es(sc,9)
    if w=='tel': es(ph,9)
    if w=='calle': calle.hide_render=False; cielo.hide_render=False
    if w=='z':
        M=bpy.data.materials.new('z');M.use_nodes=True;N=M.node_tree;N.nodes.clear();cd=N.nodes.new('ShaderNodeCameraData');mr=N.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.8;mr.inputs[2].default_value=2.8;e=N.nodes.new('ShaderNodeEmission');o=N.nodes.new('ShaderNodeOutputMaterial')
        N.links.new(cd.outputs['View Z Depth'],mr.inputs[0]);N.links.new(mr.outputs[0],e.inputs[0]);N.links.new(e.outputs[0],o.inputs[0]); S.view_layers[0].material_override=M; cam.dof.use_dof=False; S.cycles.samples=4; S.cycles.use_denoising=False
        for l in lam:l.hide_render=True
    R.filepath=f'/home/claude/w/p/{w}.png'; bpy.ops.render.render(write_still=True)
