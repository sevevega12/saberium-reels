# Carrusel del 22 de diciembre de 2026: «Si abriera un taller» (tornillo de acero y oxidado, web «Biela»). Desde carruseles/motor.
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
.n{position:absolute;left:84px;top:1140px;font-size:25px;opacity:.7}.num{position:absolute;right:84px;top:66px;font-weight:700;font-size:150px;line-height:1;letter-spacing:-.04em}.bot{position:absolute;left:84px;right:84px;bottom:196px}'''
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
    EJ="<div class=n>Web de ejemplo</div>"
    page(g,O+'1-portada.jpg',"<div class=bot><h1 style='font-size:118px'>Si abriera<br>un <i>taller…</i></h1></div><div style='position:absolute;right:84px;top:84px;font-size:34px;font-weight:600'>Desliza →</div>",R('c-portada'))
    page(g,O+'2-ni-un-tornillo.jpg',"<div class=bot style='bottom:172px'><h1 style='font-size:100px'>no escondería<br><i style='color:#ffb48a'>ni un tornillo.</i></h1><p style='font-size:40px'>Ni el oxidado. Y tendría cola de coches en la puerta. Haría <b style='color:#ffb48a'>tres cosas.</b></p></div>",R('c-tornillo'))
    page(g,O+'3-foto.jpg',"<div class=num style='color:#c2410c'>1</div><div class=T><h1 style='font-size:84px'>Una foto<br><i style='color:#c2410c'>antes de cambiar nada</i></h1><p style='font-size:36px;width:560px'>La pieza vieja al lado de la nueva. Nadie discute lo que ve.</p></div>"+EJ.replace('class=n','class=n style="top:400px"'),R('c-foto'),c='#17191c')
    page(g,O+'4-itv.jpg',"<div class=num style='color:#1a0d06'>2</div><div class=T><h1 style='font-size:84px'>Un mes antes<br><i>de la ITV, un aviso</i></h1><p style='font-size:36px;width:520px'>Y vuelve a tu taller antes de que algo falle.</p></div>"+EJ,R('c-itv'))
    page(g,O+'5-estado.jpg',"<div class=num style='color:#ff7a3d'>3</div><div class=T><h1 style='font-size:84px'>En la web,<br><i style='color:#ffb48a'>cómo va su coche</i></h1><p style='font-size:36px;width:520px'>Ni una llamada más de «¿está ya?».</p></div>"+EJ,R('c-estado'))
    page(g,O+'6-se-fia.jpg',"<div class=T><h1 style='font-size:80px'>Al mecánico no se le elige por precio.<br><i style='color:#c2410c'>Se le elige porque se fía.</i></h1></div>",R('c-frase'),c='#17191c')
    page(g,O+'7-cierre.jpg',"<div class=T><h1 style='font-size:96px'>¿Tienes<br><i>un taller?</i></h1><p style='font-size:36px;width:450px'>Comenta <b>WEB</b> y te enseñamos gratis cómo quedaría la tuya.</p><p style='font-size:29px;width:450px'><b style='color:#ffc34d'>−20 %</b> si la encargas antes del 31 de diciembre.</p></div>"+EJ.replace('class=n','class=n style="top:572px"'),R('c-cierre'))
    b.close()
