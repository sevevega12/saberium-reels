# Carrusel del 20 de diciembre de 2026: si abriera un centro de uñas (bote «Nácar» y web «Nácar»). Se ejecuta desde carruseles/motor.
import base64,io,sys,os
from playwright.sync_api import sync_playwright
from PIL import Image
R=os.path.dirname(os.path.abspath(__file__))+'/../../'
def b64(f,png=False):
    if png: return base64.b64encode(open(f,'rb').read()).decode()
    b=io.BytesIO(); Image.open(f).convert('RGB').save(b,'JPEG',quality=95); return base64.b64encode(b.getvalue()).decode()
LOGO=b64(R+'assets/logo-blanco.png',True); LINEA='Hacemos webs para negocios locales'; PL='#2a1720'
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Poppins;color:var(--c);background:var(--bgc,#000)}.bg{position:absolute;inset:0;background:var(--i) center/cover no-repeat;transform:var(--t,none)}
i{font-family:Lora;font-style:italic;font-weight:500;letter-spacing:-.02em}h1{font-weight:700;line-height:1.05;letter-spacing:-.035em}b{font-weight:700}
.m{position:absolute;left:84px;bottom:56px;display:flex;align-items:center;gap:22px;font-size:29px;font-weight:500;color:#fff}.m img{height:34px}.m span{border-left:2px solid currentColor;padding-left:22px;opacity:.92}
.f{position:absolute;inset:auto 0 0 0;height:150px;background:#2a1720}p{line-height:1.36;margin-top:22px}
.n{position:absolute;right:76px;top:70px;font-weight:700;font-size:120px;line-height:1;color:#ffc34d}'''
FOOT="<div class=f></div><div class=m><img src='data:image/png;base64,"+LOGO+"'><span>"+LINEA+"</span></div>"
def page(g,out,img,body,c='#fff',png=False,**v):
    im=f"data:image/png;base64,{b64(img,True)}" if png else f"data:image/jpeg;base64,{b64(img)}"
    st=f"--c:{c};--i:url({im});"+''.join(f'--{k}:{x};' for k,x in v.items())
    g.set_content(f"<style>{CSS}</style><body style='{st}'><div class=bg></div>{body}{FOOT}</body>"); g.wait_for_timeout(350); g.screenshot(path=out,type='jpeg',quality=93)
T=lambda h,p='',fs=96,pc='': f"<div style='position:absolute;left:84px;right:170px;top:76px'><h1 style='font-size:{fs}px'>{h}</h1>"+(f"<p style='font-size:40px;{pc}'>{p}</p>" if p else '')+"</div>"
N=lambda x,c='#ffc34d': f"<div class=n style='color:{c}'>{x}</div>"
pct=sys.argv[1] if len(sys.argv)>1 else '100'; W='work/'; O=R+'carruseles/2026-12-20-centro-de-unas/'; os.makedirs(O,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':1080,'height':1350})
    page(g,O+'1-portada.jpg',W+f'v-bote_{pct}.png',"<div style='position:absolute;left:430px;top:96px;background:#e8283c;color:#fff;font-weight:700;font-size:96px;line-height:1;padding:22px 34px;border-radius:80px;box-shadow:0 18px 40px #0005;transform:rotate(8deg);border:8px solid #fff'>99+</div><div style='position:absolute;inset:auto 0 150px 0;height:520px;background:linear-gradient(#5c3a5800,#2a1720f2 70%)'></div><div style='position:absolute;left:84px;right:60px;bottom:200px'><h1 style='font-size:112px'>Si abriera un<br><i style='color:#ffc34d'>centro de uñas…</i></h1></div>",png=True,bgc='radial-gradient(circle at 50% 40%,#7a4a72,#4a2a44)')
    page(g,O+'2-precio.jpg',W+f'k2_{pct}.png',T("no contestaría<br><i>ni un «¿precio?» más.</i>","Y tendría la agenda llena.",86,'color:#2a1720;font-weight:500'),c=PL)
    page(g,O+'3-catalogo.jpg',W+f'k3_{pct}.png',N(1)+T("Cada diseño,<br><i>con su precio</i>","Que lleguen ya decididas.",92),t='translateY(70px)',bgc='#721b23')
    page(g,O+'4-senal.jpg',W+f'k4_{pct}.png',N(2)+T("Una señal<br><i>al reservar</i>","La que deja señal, viene.",96),t='translateY(70px)',bgc='#2c2027')
    page(g,O+'5-aviso.jpg',W+f'k5_{pct}.png',N(3,'#b3203a')+T("Un aviso a las<br><i>tres semanas</i>","",96),c=PL)
    page(g,O+'6-manos.jpg',W+f'v-web_{pct}.png',T("Tú tienes las<br>manos ocupadas.<br><i>Que conteste la web.</i>","",84),png=True,t='translateY(110px) scale(.8)',bgc='radial-gradient(circle at 50% 70%,#c42a40,#8a1226)')
    page(g,O+'7-cierre.jpg',W+f'k7_{pct}.png',T("¿Tienes un<br><i>centro de uñas?</i>","Comenta <b>WEB</b> y te enseñamos gratis<br>cómo quedaría la tuya.",92),t='translateY(150px)',bgc='#362636')
    b.close()
