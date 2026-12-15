#!/usr/bin/env python3
"""Vídeo 22 · todo lo que va después del gancho. python3 cola.py salida.mp4 [carpeta_capas] [escala] | fotos: cola.py foto t1,t2"""
import sys,os,json,math,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
A=os.path.dirname(os.path.abspath(__file__)); foto=sys.argv[1]=='foto'
CAP=sys.argv[3] if len(sys.argv)>3 else A+'/hq'
W,H,FPS=1080,1920,30
# (texto por lineas con su entrada, salida, tamaño, centro y). Tiempos de la referencia menos 7,5 s
B=[([('IGUAL QUE',0.0),('TU NEGOCIO',0.0)],1.0,104,960,0),
 ([('TE DA PEREZA',1.55),('HACER LA WEB',2.0),('ASÍ QUE SIGUES',2.95),('EN EL MISMO',3.75),('SITIO',3.75)],5.0,74,650,1),
 ([('RECUERDA',6.4)],7.15,104,650,0),
 ([('EL RIESGO',7.25),('NO ES HACERLA',7.25)],8.6,96,650,0),
 ([('ES QUE HOY',8.65),('TE BUSQUEN',8.65)],9.65,96,650,0),
 ([('Y NO',9.7),('ENCUENTREN',9.7),('NADA',9.7)],11.0,96,650,0),
 ([('EMPIEZA',12.35),('HOY',12.35)],99,118,800,0)]
CTA=14.0; DUR=17.0; ESC0,ESC1=2.3,13.4
io=lambda a,b,t:(lambda k:k*k*(3-2*k))(min(1,max(0,(t-a)/(b-a))))
ex=lambda a,b,t:(lambda k:1-2**(-10*k) if k<1 else 1)(min(1,max(0,(t-a)/(b-a))))
def lee(n):
    i=cv2.imread(f'{CAP}/{n}.png',-1)[:,:,:3]
    return cv2.resize(i,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)/65535
def tm(x): x=x*1.45; x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14); return np.clip(x,0,1)**(1/2.2)
L,C,T=[lee(n) for n in('lap','calle','tel')]; Z=lee('z')[:,:,0]
# paralaje por profundidad, suavizada para que los bordes no se rompan
Z=cv2.GaussianBlur(cv2.erode(Z,np.ones((9,9))),(0,0),5); esq=json.load(open(A+'/esq.json'))
gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def pantalla(t):
    """navegador en blanco con el cursor parpadeando"""
    s=Image.new('RGB',(684,436),(236,240,246)); d=ImageDraw.Draw(s)
    d.rectangle((0,0,684,46),fill=(206,212,222))
    for i in range(3): d.ellipse((18+i*22,17,30+i*22,29),fill=(160,168,182))
    d.rounded_rectangle((110,10,640,36),13,fill=(244,246,250))
    if (t*1.1)%1<.55: d.rectangle((60,96,66,140),fill=(30,36,60))
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[684,0],[684,436],[0,436]]),np.float32(esq['lap']))
    im=cv2.cvtColor(np.array(s),cv2.COLOR_RGB2BGR)
    return cv2.warpPerspective(im,M,(W,H),flags=cv2.INTER_AREA),cv2.warpPerspective(np.full((436,684),255,np.uint8),M,(W,H),flags=cv2.INTER_LINEAR)
rng=np.random.default_rng(3); P=rng.random((45,5))
vin=(1-.62*np.clip(((gx-W/2)/(W*.75))**2+((gy-H*.52)/(H*.62))**2,0,1))[:,:,None]
PL={}
def escena(t):
    fl=1+.025*math.sin(t*9.1)*math.sin(t*3.7)
    tel=0.
    for a in(8.65,9.25): tel+=io(a,a+.08,t)*(1-io(a+.42,a+.6,t))     # el movil se enciende cuando te buscan
    tel=min(1,tel)
    k=(round(fl,2),round(tel,2),(t*1.1)%1<.55)
    if k not in PL:
        if len(PL)>3: PL.clear()
        x=tm((L*fl*.80+C*.85+T*tel*.8)*vin); im=(x*255).astype(np.uint8); s,m=pantalla(t)
        m=(m[:,:,None].astype(np.float32)/255)*.96; PL[k]=(im*(1-m)+s*m).astype(np.uint8)
    im=PL[k]; u=(t-ESC0)/(ESC1-ESC0)
    z=1.03+.075*u; dx=(-26+52*u)+3*math.sin(t*.9); dy=10-16*u+2.5*math.sin(t*1.3+1)
    n=.5-Z
    mx=(gx-W/2)/(z+n*.10*u)+W/2+dx*n; my=(gy-H*.52)/(z+n*.10*u)+H*.52+dy*n
    f=cv2.remap(im,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    # polvo en la luz de la persiana
    d=np.zeros((H//2,W//2),np.uint8)
    for a,b,c,e,g in P:
        px=(a*W/2+t*(6+14*c)+8*math.sin(t*.8+e*9))%(W/2); py=(b*H/2*.75-t*(4+9*g))%(H/2*.75)
        cv2.circle(d,(int(px*8),int(py*8)),int((.7+1.0*c)*8),int(40+90*e*(.6+.4*math.sin(t*2+g*9))),-1,cv2.LINE_AA,3)
    d=cv2.resize(cv2.GaussianBlur(d,(0,0),1.3),(W,H)); d=(d*(f.max(2)<150)).astype(np.uint8); return cv2.add(f,cv2.merge([(d*.55).astype(np.uint8),(d*.7).astype(np.uint8),d]))
F={}
def font(s,p=A+'/archivo.ttf'): return F.setdefault((p,s),ImageFont.truetype(p,s))
TX={}
def linea(s,sz):
    if (s,sz) not in TX:
        f=font(sz); w=int(f.getlength(s))+120; h=int(sz*1.2)+120; i=Image.new('L',(w,h)); ImageDraw.Draw(i).text((w/2,h/2),s,font=f,fill=255,anchor='mm'); a=np.array(i)
        TX[s,sz]=(a,np.clip(cv2.GaussianBlur(a,(0,0),16).astype(np.float32)*1.1,0,255))
    return TX[s,sz]
def pon(f,s,sz,cy,op,dy=0):
    if op<=.01:return
    a,sh=linea(s,sz); h,w=a.shape; x=(W-w)//2; y=int(round(cy-h/2+dy)); x0=max(0,x); x1=min(W,x+w); r=f[y:y+h,x0:x1].astype(np.float32); a=a[:,x0-x:x1-x]; sh=sh[:,x0-x:x1-x]
    r*=1-(sh/255*op*.75)[:,:,None]; m=(a/255*op)[:,:,None]; f[y:y+h,x0:x1]=(r*(1-m)+255*m).astype(np.uint8)
def cuadro(t):
    k=io(ESC0,ESC0+.8,t)*(1-io(12.75,ESC1,t))
    f=np.zeros((H,W,3),np.uint8) if k<=0 else cv2.convertScaleAbs(escena(t),alpha=k)
    for ls,sal,sz,cy,acum in B:
        if t<ls[0][1] or t>sal+.22: continue
        o=1-io(sal,sal+.22,t); ih=sz*1.14
        n=sum(ex(a,a+.28,t) for _,a in ls) if acum else len(ls)     # el bloque crece hacia arriba y abajo
        up=io(CTA-.1,CTA+.4,t)*90 if ls[0][0].startswith('EMPIEZA') else 0
        for i,(s,a) in enumerate(ls):
            e=ex(a,a+.28,t) if a>0 else 1; pon(f,s,sz,cy+(i-(n-1)/2)*ih-up,o*min(1,e*1.2),(1-e)*26)
    if t>CTA:
        e=ex(CTA,CTA+.5,t); im=Image.fromarray(cv2.cvtColor(f,cv2.COLOR_BGR2RGB)); ov=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(ov); o=int(255*min(1,e*1.2)); y=985+(1-e)*30
        f1=font(96,POP+'Bold.ttf'); f2=font(54,POP+'Medium.ttf'); a,b=f1.getlength('Comenta '),f1.getlength('WEB'); b+=0; x=(W-a-b-22)/2; a+=22
        d.text((x,y),'Comenta ',font=f1,fill=(255,255,255,o),anchor='ls'); d.rounded_rectangle((x+a-20,y-90,x+a+b+20,y+22),20,fill=(156,200,255,o)); d.text((x+a,y),'WEB',font=f1,fill=(4,5,28,o),anchor='ls')
        e2=ex(CTA+.35,CTA+.85,t); o2=int(255*min(1,e2*1.2))
        for j,s in enumerate(('y te enseñamos gratis','cómo quedaría la tuya')): d.text((W/2,y+108+j*72),s,font=f2,fill=(255,255,255,o2),anchor='ms')
        e3=io(CTA+1.0,CTA+1.5,t); lg=LOGO.copy(); lg.putalpha(lg.getchannel('A').point(lambda v:int(v*e3))); ov.alpha_composite(lg,((W-lg.width)//2,1330))
        im.paste(ov,(0,0),ov); f=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
    return f
POP=subprocess.run("dirname $(fc-list | grep -i 'Poppins-Bold.ttf' | head -1 | cut -d: -f1)",shell=True,capture_output=True,text=True).stdout.strip()+'/Poppins-'
LOGO=Image.open('/home/claude/saberium-reels/assets/logo-blanco.png').convert('RGBA'); LOGO=LOGO.resize((330,int(LOGO.height*330/LOGO.width)),Image.LANCZOS)
if foto:
    cv2.imwrite('f.jpg',np.hstack([cv2.resize(cuadro(float(x)),(432,768),interpolation=cv2.INTER_AREA) for x in sys.argv[2].split(',')]))
else:
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)): p.stdin.write(cuadro(i/FPS).tobytes())
    p.stdin.close();p.wait()
