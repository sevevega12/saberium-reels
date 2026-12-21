# Carrusel del 21 de diciembre de 2026: cuatro webs de inmobiliaria que no se parecen (llave de latón y webs «Albar», «Portal 7», «Cielo» y «Nido»). Desde carruseles/motor.
import base64,io,sys
from playwright.sync_api import sync_playwright
from PIL import Image
def b64(f,png=False):
    if png: return base64.b64encode(open(f,'rb').read()).decode()
    b=io.BytesIO(); Image.open(f).convert('RGB').save(b,'JPEG',quality=95); return base64.b64encode(b.getvalue()).decode()
LOGO=b64('../../assets/logo-blanco.png',True); LINEA='Hacemos webs para negocios locales'
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Poppins;color:var(--c)}.bg{position:absolute;inset:0;background:var(--i) center/cover no-repeat}
i{font-family:Lora;font-style:italic;font-weight:500;letter-spacing:-.02em}h1{font-weight:700;line-height:1.04;letter-spacing:-.035em}b{font-weight:700}p{line-height:1.36;margin-top:20px;font-size:38px}
.f{position:absolute;inset:auto 0 0 0;height:150px;background:#04051C}.m{position:absolute;left:84px;bottom:56px;display:flex;align-items:center;gap:22px;font-size:29px;font-weight:500;color:#fff}.m img{height:34px}.m span{border-left:2px solid currentColor;padding-left:22px;opacity:.92}
.tag{display:inline-block;font-weight:700;font-size:32px;padding:10px 22px;border-radius:14px;margin-bottom:18px;letter-spacing:.01em}
.T{position:absolute;left:84px;right:84px;top:80px}
.L{position:absolute;left:84px;width:470px;top:520px;display:flex;flex-direction:column;gap:30px}.L div{display:flex;gap:18px;font-size:34px;line-height:1.28;font-weight:500}.L div:before{content:'✓';flex:none;width:46px;height:46px;border-radius:50%;display:grid;place-items:center;font-size:26px;font-weight:700;background:var(--k);color:var(--kc)}
.n{position:absolute;left:84px;top:1110px;font-size:25px;opacity:.7}'''
F=f"<div class=f></div><div class=m><img src='data:image/png;base64,{LOGO}'><span>{LINEA}</span></div>"
def page(g,out,body,img=None,c='#fff',bg='#000',k='#fff',kc='#000'):
    st=f"--c:{c};--k:{k};--kc:{kc};background:{bg};"+(f"--i:url(data:image/jpeg;base64,{b64(img)});" if img else "")
    g.set_content(f"<style>{CSS}</style><body style='{st}'>"+("<div class=bg></div>" if img else "")+body+F+"</body>"); g.wait_for_timeout(400); g.screenshot(path=out,type='jpeg',quality=93)
TAG=lambda t,bg,c: f"<span class=tag style='background:{bg};color:{c}'>{t}</span><br>"
L=lambda *xs: "<div class=L>"+''.join(f"<div>{x}</div>" for x in xs)+"</div><div class=n>Web de ejemplo</div>"
pct=sys.argv[1] if len(sys.argv)>1 else '100'; W='work/'; O=sys.argv[2] if len(sys.argv)>2 else 'work/'
R=lambda n: W+f'{n}_{pct}.png'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':1080,'height':1350})
    page(g,O+'1-portada.jpg',"<div class=T>"+TAG('¿TIENES UNA INMOBILIARIA?','#ffc34d','#04051C')+"<h1 style='font-size:104px'>Cuatro webs de<br>inmobiliaria.<br><i style='color:#ffc34d'>Ninguna igual.</i></h1></div><div style='position:absolute;right:84px;bottom:186px;font-size:36px;font-weight:600'>Desliza →</div>",R('c-portada'))
    page(g,O+'2-iguales.jpg',"<div class=T>"+TAG('LO DE SIEMPRE','#e0483e','#fff')+"<h1 style='font-size:88px'>Casi todas son<br><i>la misma web.</i></h1><p style='margin-top:14px;font-size:34px'>Mismo buscador, mismo gris. Solo cambia el nombre.</p></div>",R('c-clones'))
    page(g,O+'3-albar.jpg',"<div class=T>"+TAG('1 · CASAS EN LA COSTA','#13262f','#fff')+"<h1 style='font-size:96px'>Que se vea<br><i>el mar.</i></h1></div>"+L('Fotos a pantalla completa','Filtros que importan: piscina y vistas','Visita por WhatsApp en un toque'),R('c-albar'),c='#13262f',k='#13262f',kc='#fff')
    page(g,O+'4-portal.jpg',"<div class=T>"+TAG('2 · PISOS DE BARRIO','#2a1a14','#fff')+"<h1 style='font-size:96px'>Tu barrio,<br><i>calle a calle.</i></h1></div>"+L('Se busca por barrio, como habla la gente','Foto grande y precio a la vista','Pedir visita sin llamar'),R('c-portal'),c='#2a1a14',k='#d9472b',kc='#fff')
    page(g,O+'5-cielo.jpg',"<div class=T>"+TAG('3 · ÁTICOS CON VISTAS','#e2b46b','#14110f')+"<h1 style='font-size:96px'>Que lo vean<br><i style='color:#e2b46b'>antes de ir.</i></h1></div>"+L('Visita en vídeo de dos minutos','Terraza, planta y vistas, en grande','Un botón para verlo en persona'),R('c-cielo'),k='#e2b46b',kc='#14110f')
    page(g,O+'6-nido.jpg',"<div class=T>"+TAG('4 · ALQUILER','#3d22e0','#fff')+"<h1 style='font-size:96px'>Primero,<br><i>¿cuánto pagas?</i></h1></div>"+L('Mueve el precio y salen los pisos que encajan','Aviso cuando entra uno nuevo','Hecha para el móvil, que es donde buscan'),R('c-nido'),c='#1b0f6b',k='#3d22e0',kc='#fff')
    page(g,O+'7-cuatro.jpg',"<div class=T><h1 style='font-size:84px'>Cuatro inmobiliarias.<br><i style='color:#ffc34d'>Cuatro webs distintas.</i></h1><p style='margin-top:14px;font-size:34px'>Cada una, hecha para su cliente.</p></div>",R('c-cuatro'))
    page(g,O+'8-cierre.jpg',"<div class=T><h1 style='font-size:84px'>¿Tienes<br><i style='color:#f2cf8f'>inmobiliaria?</i></h1><p style='margin-top:14px;font-size:36px'>Comenta <b>WEB</b> y te enseñamos gratis<br>cómo quedaría la tuya.</p><p style='margin-top:10px;font-size:30px'><b style='color:#f2cf8f'>−20 %</b> si la encargas antes del 31 de diciembre.</p></div>",R('c-cierre'))
    b.close()
