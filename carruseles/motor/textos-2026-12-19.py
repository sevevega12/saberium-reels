# Carrusel del 19 de diciembre de 2026: «Misma cocina, otra web» (restaurante). Desde carruseles/motor.
import base64,io,sys
from playwright.sync_api import sync_playwright
from PIL import Image
def b64(f,png=False):
    if png: return base64.b64encode(open(f,'rb').read()).decode()
    b=io.BytesIO(); Image.open(f).convert('RGB').save(b,'JPEG',quality=95); return base64.b64encode(b.getvalue()).decode()
LOGO=b64('../../assets/logo-blanco.png',True); LINEA='Hacemos webs para negocios locales'
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Poppins;color:var(--c)}.bg{position:absolute;inset:0;background:var(--i) center/cover no-repeat}
i{font-family:Lora;font-style:italic;font-weight:500;letter-spacing:-.02em}h1{font-weight:700;line-height:1.04;letter-spacing:-.035em}b{font-weight:700}p{line-height:1.36;margin-top:20px;font-size:40px}
.f{position:absolute;inset:auto 0 0 0;height:150px;background:#04051C}.m{position:absolute;left:84px;bottom:56px;display:flex;align-items:center;gap:22px;font-size:29px;font-weight:500;color:#fff}.m img{height:34px}.m span{border-left:2px solid currentColor;padding-left:22px;opacity:.92}
.tag{display:inline-block;font-weight:700;font-size:34px;padding:10px 22px;border-radius:14px;margin-bottom:18px;letter-spacing:.01em}
.T{position:absolute;left:84px;right:84px;top:80px}'''
F=f"<div class=f></div><div class=m><img src='data:image/png;base64,{LOGO}'><span>{LINEA}</span></div>"
def page(g,out,body,img=None,c='#fff',bg='#000'):
    st=f"--c:{c};background:{bg};"+(f"--i:url(data:image/jpeg;base64,{b64(img)});" if img else "")
    g.set_content(f"<style>{CSS}</style><body style='{st}'>"+("<div class=bg></div>" if img else "")+body+F+"</body>"); g.wait_for_timeout(400); g.screenshot(path=out,type='jpeg',quality=93)
TAG=lambda t,bg,c: f"<span class=tag style='background:{bg};color:{c}'>{t}</span><br>"
pct=sys.argv[1] if len(sys.argv)>1 else '100'; W='work/'; O=sys.argv[2] if len(sys.argv)>2 else 'work/'
R=lambda n: W+f'{n}_{pct}.png'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':1080,'height':1350})
    page(g,O+'1-portada.jpg',"<div class=T>"+TAG('¿TIENES UN RESTAURANTE?','#ffc34d','#04051C')+"<h1 style='font-size:112px'>Misma cocina.<br><i style='color:#ffc34d'>Otra web.</i></h1></div><div style='position:absolute;right:84px;bottom:186px;font-size:36px;font-weight:600'>Desliza y mira lo que cambia →</div>",R('portada'))
    page(g,O+'2-antes.jpg',"<div class=T>"+TAG('ANTES','#e0483e','#fff')+"<h1 style='font-size:92px'>La carta era<br><i>un PDF.</i></h1><p>Había que ampliar con los dedos.<br>Y para reservar, llamar.</p></div>",R('r-pdf'))
    page(g,O+'3-despues.jpg',"<div class=T>"+TAG('DESPUÉS','#1f3a2c','#fff')+"<h1 style='font-size:92px'>Abre la web y ve<br><i>el plato del día.</i></h1><p>Y dos botones: reservar o ver la carta.</p></div>",R('r-olmo'),c='#1f2a22')
    page(g,O+'4-carta.jpg',"<div class=T><h1 style='font-size:100px'>La carta,<br><i>a la primera.</i></h1><p>Plato a plato, con precio y alérgenos.<br>Sin ampliar nada.</p></div>",R('r-carta'))
    page(g,O+'5-reserva.jpg',"<div class=T><h1 style='font-size:100px'>Mesa en<br><i>tres toques.</i></h1><p>Personas, día y hora. Te llega al<br>momento, también a medianoche.</p></div>",R('r-reserva'),c='#1f2a22')
    a=b64(R('r-pdf')); d=b64(R('r-olmo'))
    page(g,O+'6-misma-cocina.jpg',f"<div style='position:absolute;left:0;top:380px;width:538px;height:970px;background:url(data:image/jpeg;base64,{a}) 50% 100%/auto 1100px'></div><div style='position:absolute;right:0;top:380px;width:538px;height:970px;background:url(data:image/jpeg;base64,{d}) 50% 100%/auto 1100px'></div><div class=tag style='position:absolute;left:40px;top:410px;background:#e0483e;color:#fff'>Antes</div><div class=tag style='position:absolute;right:40px;top:410px;background:#1f3a2c;color:#fff'>Después</div><div class=T><h1 style='font-size:96px'>Misma cocina.<br><i style='color:#ffc34d'>¿Cuál abrirías?</i></h1></div>",bg='#04051C')
    page(g,O+'7-cierre.jpg',"<div class=T><h1 style='font-size:80px'>¿Tienes<br><i style='color:#ffc34d'>restaurante?</i></h1><p style='margin-top:14px;font-size:38px'>Comenta <b>WEB</b> y te enseñamos gratis<br>cómo quedaría la tuya.</p></div>",R('abierta'))
    b.close()
