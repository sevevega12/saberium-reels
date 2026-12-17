import base64,sys
from playwright.sync_api import sync_playwright
import io
from PIL import Image
def b64(f):
    if 'logo' in f: return base64.b64encode(open(f,'rb').read()).decode()
    b=io.BytesIO(); Image.open(f).convert('RGB').save(b,'JPEG',quality=95); return base64.b64encode(b.getvalue()).decode()
LOGO=b64('ui/logo.png'); LINEA='Hacemos webs para negocios locales'
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:%dpx;overflow:hidden;position:relative;font-family:Poppins;color:var(--c)}.bg{position:absolute;inset:0;background:var(--i) var(--p,center)/var(--s,cover) no-repeat;transform:var(--t,none)}
i{font-family:Lora;font-style:italic;font-weight:500;letter-spacing:-.02em}h1{font-weight:700;line-height:1.05;letter-spacing:-.035em}b{font-weight:700}
.m{position:absolute;display:flex;align-items:center;gap:22px;font-size:29px;font-weight:500}.m img{height:34px;filter:var(--f,none)}.m:before{content:none}.m span{border-left:2px solid currentColor;padding-left:22px;opacity:.92}
.tag{display:inline-block;background:#ffc34d;color:#04051C;font-weight:700;font-size:37px;padding:12px 24px;border-radius:14px;margin-bottom:16px;letter-spacing:-.01em}p{line-height:1.36;margin-top:22px}'''
def page(g,out,H,img,body,c='#fff',inv=False,**v):
    st=f"--c:{c};--i:url(data:image/jpeg;base64,{b64(img)});"+("--f:brightness(0);" if inv else "")+''.join(f'--{k}:{x};' for k,x in v.items())
    g.set_viewport_size({'width':1080,'height':H}); g.set_content(f"<style>{CSS%H}</style><body style='{st}'><div class=bg></div>{body}</body>"); g.wait_for_timeout(350); g.screenshot(path=out,type='jpeg',quality=93)
M=lambda y,x=84: f"<div class=m style='left:{x}px;{y}'><img src='data:image/png;base64,{LOGO}'><span>{LINEA}</span></div>"
def hist(g):
    R='work/'
    page(g,R+'h1.jpg',1920,R+'st1_100.png',M('top:258px')+"<div style='position:absolute;left:84px;right:60px;top:318px'><span class=tag>¿TIENES UN NEGOCIO?</span><h1 style='font-size:89px'>Te buscan en Google<br>y encuentran <i>esto.</i></h1></div>")
    page(g,R+'h2.jpg',1920,R+'st2_100.png',M('top:258px')+"<div style='position:absolute;left:84px;right:60px;top:344px'><h1 style='font-size:112px'>Te hacemos<br><i>una web así.</i></h1></div><div style='position:absolute;left:84px;top:598px;font-size:27px;opacity:.8'>Web de ejemplo</div>")
    page(g,R+'h3.jpg',1920,R+'oferta.png',M('top:258px')+"<div style='position:absolute;left:84px;right:60px;top:322px'><h1 style='font-size:230px;line-height:.95;letter-spacing:-.06em'>−20 %</h1><h1 style='font-size:84px;margin-top:8px'>en <i>tu web nueva</i></h1><p style='font-size:41px;font-weight:500;margin-top:20px'>Diseñada para tu negocio, con reservas<br>y WhatsApp. La ves gratis antes de decidir.</p><div style='display:inline-block;margin-top:30px;background:#04051C;color:#fff;border-radius:26px;padding:22px 34px;font-size:43px'><b>Responde WEB</b> a esta historia</div><p style='font-size:33px;margin-top:18px'>Hasta el 31 de diciembre de 2026.</p></div>",c='#04051C',inv=True)
def carr(g):
    R='work/'; F=M('bottom:56px'); n=lambda x: f"<div style='position:absolute;right:76px;top:70px;font-weight:700;font-size:120px;line-height:1;color:#ffc34d'>{x}</div>"
    T=lambda h,p='',fs=100: f"<div style='position:absolute;left:84px;right:150px;top:76px'><h1 style='font-size:{fs}px'>{h}</h1>"+(f"<p style='font-size:40px'>{p}</p>" if p else '')+"</div>"
    page(g,R+'c1.jpg',1350,R+'perro_largo_80.png',"<div style='position:absolute;inset:auto 0 0 0;height:640px;background:linear-gradient(#04051c00,#04051ce6 62%)'></div><div style='position:absolute;left:84px;right:60px;bottom:140px'><h1 style='font-size:112px'>Si abriera una<br><i style='color:#ffc34d;font-size:108px;white-space:nowrap'>peluquería canina…</i></h1></div>"+F)
    page(g,R+'c2.jpg',1350,R+'perro_largo_80.png',"<div style='position:absolute;inset:auto 0 0 0;height:820px;background:linear-gradient(#04051c00,#04051cf0 58%)'></div><div style='position:absolute;left:84px;right:60px;bottom:140px'><h1 style='font-size:120px'>no bajaría<br><i>ni un euro.</i></h1><p style='font-size:46px'>Y tendría lista de espera.<br>Haría <b style='color:#ffc34d'>tres cosas.</b></p></div>"+F,t='scaleX(-1) scale(1.5) translateY(13%)')
    a=b64(R+'perro_largo_80.png'); d=b64(R+'perro_guapo_80.png')
    page(g,R+'c3.jpg',1350,'ui/fondo.png',f"<div style='position:absolute;left:0;top:470px;width:538px;height:880px;background:url(data:image/jpeg;base64,{a}) 50% 12%/1000px'></div><div style='position:absolute;right:0;top:470px;width:538px;height:880px;background:url(data:image/jpeg;base64,{d}) 62% 62%/1000px'></div><div style='position:absolute;left:0;right:0;bottom:0;height:150px;background:#04051C'></div><div class=tag style='position:absolute;left:40px;top:510px;margin:0'>Antes</div><div class=tag style='position:absolute;right:40px;top:510px;margin:0'>Después</div>"+n(1)+T('El antes y el después,<br><i>en la web</i>','Cada perro que sale guapo<br>es tu mejor anuncio.',84)+F)
    page(g,R+'c4.jpg',1350,R+'ca4_100.png',n(2).replace('#ffc34d','#fff')+T('Un mensaje a las<br><i>seis semanas</i>','',96)+"<div style='position:absolute;inset:auto 0 0 0;height:150px;background:#04051C'></div>"+F.replace("class=m style='","class=m style='color:#fff;--f:none;"),c='#04051C')
    page(g,R+'c5.jpg',1350,R+'ca5_100.png',n(3)+T('Reserva en<br><i>tres toques</i>','',104)+"<div style='position:absolute;inset:auto 0 0 0;height:270px;background:linear-gradient(#04051c00,#04051C 46%)'></div><div style='position:absolute;left:84px;bottom:122px;font-size:41px;font-weight:600'>A las once de la noche, mientras duermes.</div>"+F)
    page(g,R+'c6.jpg',1350,R+'perro_guapo_80.png',T('El corte dura<br>seis semanas.<br><i>El cliente, años.</i>','',80)+"<div style='position:absolute;inset:auto 0 0 0;height:150px;background:#04051C'></div>"+F.replace("class=m style='","class=m style='color:#fff;--f:none;"),c='#04051C')
    page(g,R+'c7.jpg',1350,R+'ca7_100.png',T('¿Tienes<br><i>peluquería canina?</i>','Comenta <b>WEB</b> y te enseñamos gratis<br>cómo quedaría la tuya.',92)+"<div style='position:absolute;inset:auto 0 0 0;height:150px;background:#04051C'></div>"+F)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page()
    for k in sys.argv[1:] or ['hist','carr']: globals()[k](g)
    b.close()
