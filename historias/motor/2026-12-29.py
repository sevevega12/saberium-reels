"""Historias del 29-12-2026: «ABSTENERSE AGENCIAS». No quedan fotos sin usar, así que la 1 es una captura
inventada de un anuncio de particular en una app de pisos sin marca, con «ABSTENERSE AGENCIAS» en el comentario.
La 2, la oferta con la página en el móvil sobre el mismo anuncio desenfocado. python3 2026-12-29.py"""
import base64, os, math
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
D = R + '../2026-12-29-abstenerse-agencias/'; os.makedirs(D, exist_ok=True)
b64 = lambda b: base64.b64encode(b).decode()
logo = 'data:image/png;base64,' + b64(open(R + '../../assets/logo-blanco.png', 'rb').read())
V = '#0E8A6D'  # verde de la app inventada

anuncio = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;font-family:Inter;background:#fff;color:#1c1c1e;position:relative}}
.st{{position:absolute;top:0;left:0;right:0;height:120px;display:flex;justify-content:space-between;align-items:center;padding:30px 64px 0;font-weight:600;font-size:38px;color:#fff;z-index:3}}
.ft{{position:absolute;top:0;left:0;right:0;height:430px;background:linear-gradient(160deg,#c9b79c 0%,#e8dcc6 30%,#f4efe4 48%,#b7a487 70%,#8c7a62 100%);filter:blur(2px)}}
.ft:after{{content:"";position:absolute;inset:0;background:linear-gradient(#0007,#0000 40%,#0000 75%,#0004)}}
.nv{{position:absolute;top:128px;left:44px;right:44px;display:flex;justify-content:space-between;z-index:3}}
.bt{{width:84px;height:84px;border-radius:50%;background:#fffffff0;display:flex;align-items:center;justify-content:center;font-size:40px;color:#222}}
.cnt{{position:absolute;top:350px;right:44px;background:#000a;color:#fff;font-size:28px;padding:8px 20px;border-radius:30px;z-index:3}}
.bd{{position:absolute;top:400px;left:0;right:0;background:#fff;border-radius:40px 40px 0 0;padding:44px 64px}}
.tag{{display:inline-block;background:#e6f4ef;color:{V};font-weight:700;font-size:28px;padding:8px 22px;border-radius:12px;letter-spacing:.04em}}
.pr{{font-size:76px;font-weight:800;letter-spacing:-.02em;margin:22px 0 4px}}
.di{{font-size:36px;color:#48484a;line-height:1.35}}
.ca{{display:flex;gap:46px;margin:34px 0;padding:30px 0;border-top:2px solid #eee;border-bottom:2px solid #eee;font-size:34px;color:#333}}
.ca b{{display:block;font-size:44px;color:#111}}
h3{{font-size:40px;margin-bottom:18px}}
.tx{{font-size:38px;line-height:1.5;color:#2c2c2e}}
.mk{{background:#FFE58A;padding:0 .12em;font-weight:800;color:#111}}
.cta{{position:absolute;bottom:0;left:0;right:0;height:200px;border-top:2px solid #eee;background:#fff;display:flex;gap:26px;align-items:flex-start;padding:30px 54px}}
.cta div{{flex:1;height:110px;border-radius:24px;display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:700}}
.t{{position:absolute;left:60px;right:60px;text-align:center;font-weight:600;line-height:1.5;letter-spacing:-.02em;z-index:5}}.t span{{background:#fff;color:#111;padding:.14em .4em .18em;border-radius:.28em;-webkit-box-decoration-break:clone;box-decoration-break:clone;box-shadow:0 6px 30px #0003}}
</style>
<div class=ft></div>
<div class=st><span>9:47</span><span style="font-size:32px">5G · 72 %</span></div>
<div class=nv><div class=bt>‹</div><div style="display:flex;gap:22px"><div class=bt>♡</div><div class=bt>⇪</div></div></div>
<div class=cnt>1 / 14</div>
<div class=bd>
<span class=tag>PARTICULAR</span>
<div class=pr>214.000 €</div>
<div class=di>Piso en venta en Moratalaz, Madrid</div>
<div class=ca><span><b>3</b>hab.</span><span><b>82 m²</b>construidos</span><span><b>2ª</b>planta</span><span><b>1</b>baño</span></div>
<h3>Comentario del anunciante</h3>
<div class=tx>Vendo mi piso. Muy luminoso, exterior, reformado en 2019. Cerca del metro y del mercado.<br><br>
<span class=mk>ABSTENERSE AGENCIAS.</span><br>Ya me han llamado once. Gracias.</div>
<div style="margin-top:34px;font-size:30px;color:#8e8e93">Actualizado hace 2 días · 48 contactos</div>
</div>
<div class=cta><div style="border:3px solid {V};color:{V}">Llamar</div><div style="background:{V};color:#fff">Contactar</div></div>
<div class=t style="top:250px;font-size:56px;background:#0000"><span>No odia a las agencias.</span></div>
<div class=t style="top:1350px;font-size:56px"><span>Está cansado de que<br>todas le digan lo mismo.</span></div>'''

def oferta(fondo):
    pagina = f'''<div class=a style="top:640px;left:250px;width:580px;height:900px;background:#fff;border:14px solid #111;border-radius:72px;overflow:hidden;transform:rotate(3deg) scale(.84);transform-origin:50% 0;box-shadow:0 50px 90px #000b;color:#151515">
<div style="padding:30px 40px 0;display:flex;justify-content:space-between;font-weight:600;font-size:24px;font-family:Inter"><span>9:48</span><span>▮▮▮</span></div>
<div style="padding:18px 40px 14px;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:28px"><span>Tu Inmobiliaria</span><span style="font-size:34px">≡</span></div>
<div style="padding:10px 40px 0"><div class=h style="font-size:44px">¿Vendes tu piso en Moratalaz?</div>
<div style="font-size:25px;color:#555;margin:12px 0 20px;line-height:1.35">Antes de llamarnos, mira lo que hemos hecho en tu barrio.</div>
<div style="font-family:Inter;font-size:23px;font-weight:700;color:#0A22F1;letter-spacing:.06em;margin-bottom:10px">VENDIDOS CERCA DE TI</div>
{''.join(f'<div style="display:flex;justify-content:space-between;align-items:center;font-family:Inter;font-size:25px;padding:13px 0;border-bottom:2px solid #eee"><span>{c}</span><b style="font-size:22px;background:#e8ecff;color:#0A22F1;padding:4px 12px;border-radius:8px">{d}</b></div>' for c, d in (('C/ Arroyo Belincoso', '38 días'), ('C/ Hacienda de Pavones', '52 días'), ('C/ Corregidor Diego…', '29 días')))}
<div style="font-family:Inter;font-size:19px;color:#999;margin-top:8px">Ejemplo de diseño, con datos de muestra</div>
<div style="background:#0A22F1;color:#fff;border-radius:14px;padding:18px;text-align:center;font-weight:600;font-size:27px;margin-top:20px">Valorar mi piso</div></div></div>'''
    estrella = 'M' + ' L'.join(f'{(150 if i%2 else 130)*math.cos(i*math.pi/16):.1f} {(150 if i%2 else 130)*math.sin(i*math.pi/16):.1f}' for i in range(32)) + 'Z'
    return f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Poppins;letter-spacing:-.02em;background:#0b1446}}.a{{position:absolute}}
.n{{display:inline-block;font-weight:700;font-size:42px;padding:6px 26px;border-radius:12px;letter-spacing:0}}.h{{font-weight:700;line-height:1.1}}</style>
<img class=a src="data:image/jpeg;base64,{fondo}" style="inset:-40px;width:1160px;height:2000px;filter:blur(9px) brightness(.55) saturate(.5)">
<div class=a style="inset:0;background:linear-gradient(#0b1446f0,#0b1446a0 40%,#0b1446cc 75%,#0b1446f4)"></div>
<div class=a style="top:250px;left:80px;right:80px;color:#fff;text-align:center"><span class=n style="background:#FFD84D;color:#111">NUEVO</span>
<div class=h style="font-size:58px;margin-top:22px">Te diseñamos la página para captar pisos en tu barrio</div>
<div style="font-size:34px;font-weight:500;color:#dfe4ff;margin-top:18px;line-height:1.3">La que no dice lo mismo que las otras once.</div></div>
{pagina}
<svg class=a style="top:590px;left:40px;transform:rotate(-12deg)" width=300 height=300 viewBox="-155 -155 310 310"><path d="{estrella}" fill="#FFD84D"/><text text-anchor=middle y=20 font-family=Poppins font-weight=700 font-size=58 fill=#111>GRATIS</text></svg>
<div class=a style="top:1300px;left:90px;right:90px;background:#0A22F1;color:#fff;border-radius:26px;padding:28px 36px;box-shadow:0 18px 50px #0009">
<div style="display:flex;align-items:center;justify-content:space-between;gap:20px"><div><img src="{logo}" style="height:38px;display:block;margin-bottom:10px"><span style="font-size:30px;font-weight:500;line-height:1.25;display:block">Hacemos webs para inmobiliarias</span></div>
<b style="font-size:44px;background:#fff;color:#0A22F1;border-radius:60px;padding:12px 28px;white-space:nowrap">Responde PISOS</b></div>
<div style="font-size:25px;line-height:1.3;margin-top:16px;color:#dfe4ff">🎁 <b style="color:#FFD84D">Regalo de Reyes, hasta el 6 de enero:</b> te decimos también cómo sale tu agencia en Google y en ChatGPT.</div></div>'''

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1920})
    g.set_content(anuncio); g.wait_for_timeout(500); g.screenshot(path=D + '1.jpg', type='jpeg', quality=93)
    g.set_content(oferta(b64(open(D + '1.jpg', 'rb').read()))); g.wait_for_timeout(500); g.screenshot(path=D + '2.jpg', type='jpeg', quality=93)
    b.close()
