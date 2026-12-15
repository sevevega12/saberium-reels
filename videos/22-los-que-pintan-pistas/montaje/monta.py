#!/usr/bin/env python3
"""Vídeo 22 · une escenas y textos. monta.py A|B salida.mp4 [gancho.mp4] | monta.py A foto t1,t2"""
import sys,os,math,subprocess,glob,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
A=os.path.dirname(os.path.abspath(__file__)); OP=sys.argv[1]; W,H,FPS=1080,1920,30
io=lambda a,b,t:(lambda k:k*k*(3-2*k))(min(1,max(0,(t-a)/(b-a))))
ex=lambda a,b,t:(lambda k:1-(1-k)**4)(min(1,max(0,(t-a)/(b-a))))
BL,NV,CL=(255,255,255),(8,12,60),(156,200,255)
# escena, inicio, lineas (palabra, segundo dentro de la escena; * = palabra en pastilla), tamaño, y centro, color
E=[(1,0.0,1.5,['IGUAL@0 QUE@.12','TU@.28 *NEGOCIO@.38'],100,500,BL),
 (2,1.5,3.0,['TE@0 DA@.1 *PEREZA@.2','HACER@.55 LA@.68 WEB@.76'],92,500,BL),
 (3,3.0,5.4,['ASÍ@0 QUE@.12 SIGUES@.24','EN@.75 EL@.85 MISMO@.95','*SITIO@1.2'],84,478,BL),
 (4,5.4,6.3,[],0,0,BL),
 (5,6.3,7.8,['EL@0 RIESGO@.1','*NO@.4 ES@.52 HACERLA@.62'],90,505,NV),
 (6,7.8,9.2,['ES@0 QUE@.1 HOY@.2','TE@.42 *BUSQUEN@.52'],90,470,NV),
 (7,9.2,11.2,['Y@0 NO@.1','ENCUENTREN@.22 *NADA@.7'],88,480,BL),
 (8,11.2,15.8,['EMPIEZA@.05','*HOY@.3'],124,520,BL)]
EB={1:['IGUAL@0 QUE@.12','TU@.28','*NEGOCIO@.38'],2:['TE@0 DA@.1','*PEREZA@.2','HACER@.55','LA@.68 WEB@.76'],3:['ASÍ@0 QUE@.12','SIGUES@.24','EN@.75 EL@.85','MISMO@.95','*SITIO@1.2'],4:['*RECUERDA@0'],5:['EL@0 RIESGO@.1','*NO@.4 ES@.52','HACERLA@.62'],6:['ES@0 QUE@.1','HOY@.2 TE@.42','*BUSQUEN@.52'],7:['Y@0 NO@.1','ENCUENTREN@.22','*NADA@.7'],8:['EMPIEZA@.05','*HOY@.3']}
CTA=12.9; DUR=15.8
FT={}
def font(p,s): return FT.setdefault((p,s),ImageFont.truetype(p,s))
AR=A+'/archivo.ttf'; PO='/usr/share/fonts/truetype/google-fonts/Poppins-'
def capa(lineas,sz,cy,col,t,fin,negro):
    ov=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(ov); an_=lambda q:max(sum(font(AR,q).getlength(w.split('@')[0].lstrip('*'))+(q*.36 if w[0]=='*' else 0) for w in l.split())+q*.27*(len(l.split())-1) for l in lineas); sz=int(min(sz,sz*940/an_(sz))); f=font(AR,sz); ih=sz*1.16; esp=sz*.27; s0=1-ex(fin-.14,fin,t)
    for i,l in enumerate(lineas):
        ps=[]
        for w in l.split():
            w,a=w.split('@'); k=w[0]=='*'; w=w.lstrip('*'); ps.append((w,float(a),k,f.getlength(w)+(sz*.36 if k else 0)))
        x=(W-sum(p[3] for p in ps)-esp*(len(ps)-1))/2; y=cy+(i-(len(lineas)-1)/2)*ih
        for w,a,k,an in ps:
            e=ex(a-.04,a+.24,t)
            if e>0:
                o=int(255*min(1,e*1.6)*s0); yy=y+(1-e)*sz*.75-(1-s0)*sz*.5; c=col
                if k:
                    g=ex(a+.02,a+.34,t); d.rounded_rectangle((x,yy-sz*.50,x+an*g,yy+sz*.50),sz*.2,fill=(*((10,60,225) if col==NV else CL),o)); c=BL if col==NV else (4,5,28)
                if k:          # la palabra se descubre con la pastilla
                    tt=Image.new('RGBA',(W,H)); ImageDraw.Draw(tt).text((x+an/2,yy),w,font=f,fill=(*c,o),anchor='mm'); q=(0,0,max(1,int(x+an*g)),H); ov.alpha_composite(tt.crop(q),(0,0)); d=ImageDraw.Draw(ov)
                else: d.text((x+an/2,yy),w,font=f,fill=(*c,o),anchor='mm')
            x+=an+esp
    return ov
def pega(f,ov,som=True):
    a=np.array(ov); al=a[:,:,3]
    ys=np.where(al.max(1)>0)[0]
    if not len(ys): return f
    y0,y1=max(0,ys[0]-60),min(H,ys[-1]+60); al=al[y0:y1]; r=f[y0:y1]
    if som:
        s=cv2.resize(cv2.GaussianBlur(cv2.resize(al,None,fx=.25,fy=.25),(0,0),6),(W,y1-y0)).astype(np.float32)/255*.42; r=(r*(1-s[:,:,None])).astype(np.uint8)
    m=al[:,:,None].astype(np.float32)/255; f[y0:y1]=(r*(1-m)+a[y0:y1,:,2::-1]*m).astype(np.uint8); return f
N3={e:len(glob.glob(f'{A}/fr/{e}_*.jpg')) for e in range(1,9)}; CA={}
def tresd(e,t):
    i=min(N3[e]-1,int(round(t*30))); 
    if (e,i) not in CA:
        CA.clear(); im=cv2.resize(cv2.imread(f'{A}/fr/{e}_{i:03d}.jpg'),(W,H),interpolation=cv2.INTER_LANCZOS4); CA[e,i]=cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),1.6),-.35,0)
    im=CA[e,i].copy()
    q=max(0,t-(N3[e]-1)/30)
    if q>0: z=1+.012*q; im=cv2.warpAffine(im,np.float32([[z,0,W/2*(1-z)],[0,z,H*.62*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC)
    return im
LOGO=Image.open('/home/claude/saberium-reels/assets/logo-blanco.png').convert('RGBA'); LOGO=LOGO.resize((250,int(LOGO.height*250/LOGO.width)),Image.LANCZOS)
def cierre(f,t):
    ov=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(ov); e=ex(CTA,CTA+.45,t); o=int(255*min(1,e*1.4)); y=520+(1-e)*50; f1=font(PO+'Bold.ttf',92); f2=font(PO+'Bold.ttf',50); a,b=f1.getlength('Comenta '),f1.getlength('WEB'); x=(W-a-b-24)/2
    d.text((x,y),'Comenta',font=f1,fill=(*BL,o),anchor='ls'); g=ex(CTA+.12,CTA+.5,t); x+=a+24; d.rounded_rectangle((x-20,y-86,x-20+(b+40)*g,y+20),22,fill=(*CL,o)); d.text((x,y),'WEB',font=f1,fill=(4,5,28,o),anchor='ls')
    for j,s in enumerate(('y te enseñamos gratis','cómo quedaría la tuya')):
        q=ex(CTA+.35+.12*j,CTA+.8+.12*j,t); d.text((W/2,y+96+j*66+(1-q)*30),s,font=f2,fill=(*BL,int(255*q)),anchor='ms')
    q=io(CTA+.9,CTA+1.3,t); lg=LOGO.copy(); lg.putalpha(lg.getchannel('A').point(lambda v:int(v*q))); ov.alpha_composite(lg,((W-lg.width)//2,392-lg.height//2)); return pega(f,ov)
def cuadro(t):
    for n,a,b,ls,sz,cy,col in E:
        if a<=t<b: break
    u=t-a
    if OP=='A': f=tresd(n,u)
    else:
        f=np.zeros((H,W,3),np.uint8); col=BL; cy=940
        if n==8: k=io(.85,1.0,u); f=cv2.convertScaleAbs(tresd(8,max(0,u-.85)),alpha=k) if k>0 else f; cy=940-420*io(.8,1.15,u)
        ls=EB[n]; sz=124 if n==8 else 168
    if ls: f=pega(f,capa(ls,sz,cy,col,u,(CTA-a) if n==8 else (b-a),OP=='B'),OP=='A' and col==BL or n==8)
    if t>CTA: f=cierre(f,t)
    return f
if sys.argv[2]=='foto':
    cv2.imwrite('foto.jpg',np.hstack([cv2.resize(cuadro(float(x)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[3].split(',')]))
else:
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE)
    if len(sys.argv)>3:
        g=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[3],'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout; p.stdin.write(g)
    for i in range(int(DUR*FPS)): p.stdin.write(cuadro(i/FPS).tobytes())
    p.stdin.close(); p.wait()
