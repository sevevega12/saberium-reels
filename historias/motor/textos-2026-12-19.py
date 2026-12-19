# Historias del 19 de diciembre de 2026: centros de uñas. Se ejecuta desde carruseles/motor (usa work/h1_100.png...).
import base64,io,sys,os
from playwright.sync_api import sync_playwright
from PIL import Image
R=os.path.dirname(os.path.abspath(__file__))+'/../../'
def b64(f,png=False):
    if png: return base64.b64encode(open(f,'rb').read()).decode()
    b=io.BytesIO(); Image.open(f).convert('RGB').save(b,'JPEG',quality=95); return base64.b64encode(b.getvalue()).decode()
LOGO=b64(R+'assets/logo-blanco.png',True); LINEA='Hacemos webs para negocios locales'
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Poppins;color:var(--c)}.bg{position:absolute;inset:0;background:var(--i) center/cover no-repeat;transform:var(--tf);transform-origin:50% 0}
i{font-family:Lora;font-style:italic;font-weight:500;letter-spacing:-.02em}h1{font-weight:700;line-height:1.05;letter-spacing:-.035em}b{font-weight:700}
.m{position:absolute;left:84px;top:258px;display:flex;align-items:center;gap:22px;font-size:29px;font-weight:500}.m img{height:34px;filter:var(--f,none)}.m span{border-left:2px solid currentColor;padding-left:22px;opacity:.92}
.tag{display:inline-block;background:#ffc34d;color:#04051C;font-weight:700;font-size:37px;padding:12px 24px;border-radius:14px;margin-bottom:16px;letter-spacing:-.01em}p{line-height:1.36;margin-top:22px}'''
def page(g,out,img,body,c='#fff',inv=False,tf='none'):
    st=f"--c:{c};--tf:{tf};--i:url(data:image/jpeg;base64,{b64(img)});"+("--f:brightness(0);" if inv else "")
    g.set_content(f"<style>{CSS}</style><body style='{st}'><div class=bg></div><div class=m><img src='data:image/png;base64,{LOGO}'><span>{LINEA}</span></div>{body}</body>"); g.wait_for_timeout(400); g.screenshot(path=out,type='jpeg',quality=93)
pct=sys.argv[1] if len(sys.argv)>1 else '100'; W='work/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':1080,'height':1920})
    page(g,W+'s1.jpg',W+f'h1_{pct}.png',"<div style='position:absolute;left:84px;right:60px;top:318px'><span class=tag>¡ATENCIÓN, CENTROS DE UÑAS!</span><h1 style='font-size:82px'>«¿Precio?» todo el día,<br><i>con las manos ocupadas.</i></h1></div>")
    page(g,W+'s2.jpg',W+f'h2_{pct}.png',"<div style='position:absolute;left:84px;right:60px;top:336px'><h1 style='font-size:94px'>Precio a la vista.<br><i>Y reserva sola.</i></h1><div style='font-size:27px;opacity:.75;margin-top:18px'>Web de ejemplo</div></div>",c='#2a1720',inv=True)
    page(g,W+'s3.jpg',W+f'h3_{pct}.png',"<div style='position:absolute;left:84px;right:60px;top:330px'><h1 style='font-size:96px'>¿Y la tuya?<br><i>Te la enseñamos gratis.</i></h1><p style='font-size:40px;font-weight:500'>Tus diseños con su precio y reserva<br>en tres toques. La ves antes de decidir.</p><div style='display:inline-block;margin-top:32px;background:#fff;color:#2a1720;border-radius:26px;padding:22px 34px;font-size:43px'><b>Responde WEB</b> a esta historia</div><p style='font-size:33px;margin-top:20px'><b style='color:#ffc34d'>−20 %</b> si la encargas antes del 31 de diciembre.</p></div>",tf='scale(1.07)')
    b.close()
