"""Historias del 02-01-2027: «Le da las llaves a alguien a quien ha buscado antes». No quedan fotos sin usar, así que
la 1 es una captura inventada del historial de un navegador sin marca, en modo claro y verde azulado, de noche: un propietario de Prosperidad busca la agencia a la que va a dar las llaves (reseñas, equipo, vendidos).
La 2, la oferta con la página en el móvil («¿Vendes tu piso en Prosperidad?», con quién irá a tu casa) sobre el
historial desenfocado en azul noche, con el regalo de Reyes. python3 2027-01-02.py"""
import base64, os, math
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
D = R + '../2027-01-02-las-llaves/'; os.makedirs(D, exist_ok=True)
b64 = lambda b: base64.b64encode(b).decode()
logo = 'data:image/png;base64,' + b64(open(R + '../../assets/logo-blanco.png', 'rb').read())
TE = '#0F7C78'  # verde azulado del navegador inventado

def fila(hora, titulo, sub, tipo):
    ic = ('<svg width=40 height=40 viewBox="0 0 24 24"><circle cx=10 cy=10 r=6.5 fill=none stroke="#6b7280" stroke-width=2.4 /><path d="M15 15l6 6" stroke="#6b7280" stroke-width=2.6 stroke-linecap=round /></svg>'
          if tipo == 'b' else f'<span style="width:54px;height:54px;border-radius:14px;background:{tipo};color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:28px">{titulo[0]}</span>')
    return f'''<div class=f><div class=ic>{ic}</div><div class=tx><b>{titulo}</b><span>{sub}</span></div><i>{hora}</i></div>'''

H = [('Hoy', [
        ('23:14', 'aldana inmobiliaria opiniones', 'Búsqueda', 'b'),
        ('23:11', 'Aldana Inmobiliaria · Quiénes somos', 'aldanainmo.es/equipo', '#b4552d'),
        ('23:08', 'pisos vendidos en Prosperidad', 'Búsqueda', 'b'),
        ('23:05', 'Aldana Inmobiliaria · Reseñas', 'Mapas', '#3b82f6'),
        ('23:01', 'cuánto cobra una inmobiliaria por vender', 'Búsqueda', 'b')]),
     ('Ayer', [
        ('22:47', 'inmobiliaria Prosperidad Madrid', 'Búsqueda', 'b'),
        ('22:40', 'cuánto vale mi piso en Prosperidad', 'Búsqueda', 'b')])]
lista = ''.join(f'<div class=g>{g}</div>' + ''.join(fila(*f) for f in fs) for g, fs in H)

hist = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;font-family:Inter;background:#f6f7f7;color:#17191c;position:relative}}
.st{{position:absolute;top:0;left:0;right:0;height:110px;display:flex;justify-content:space-between;align-items:center;padding:28px 64px 0;font-weight:600;font-size:36px}}
.top{{position:absolute;top:120px;left:0;right:0;padding:0 44px}}.top .r{{display:flex;align-items:center;gap:26px}}
.top h1{{font-size:64px;font-weight:700;letter-spacing:-.02em}}.top .bx{{margin-top:26px;background:#e9ecec;border-radius:40px;padding:24px 34px;font-size:32px;color:#7b8285;display:flex;gap:18px;align-items:center}}
.tabs{{display:flex;gap:14px;margin-top:26px}}.tabs span{{font-size:28px;font-weight:600;padding:12px 26px;border-radius:30px;border:2px solid #d5dadb;color:#4b5256}}.tabs span.on{{background:{TE};border-color:{TE};color:#fff}}
.li{{position:absolute;top:440px;left:28px;right:28px}}
.g{{font-size:28px;font-weight:700;color:{TE};padding:30px 18px 12px;letter-spacing:.01em}}
.f{{display:flex;align-items:center;gap:26px;background:#fff;padding:24px 26px;border-bottom:2px solid #eef0f0}}
.f .ic{{width:60px;display:flex;justify-content:center}}.tx{{flex:1;min-width:0}}.tx b{{display:block;font-size:35px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.tx span{{font-size:26px;color:#7b8285}}
.f i{{font-style:normal;font-size:27px;color:#7b8285}}
.t{{position:absolute;left:60px;right:60px;text-align:center;font-weight:600;line-height:1.5;letter-spacing:-.02em;z-index:5}}.t span{{background:#fff;color:#111;padding:.14em .4em .18em;border-radius:.28em;-webkit-box-decoration-break:clone;box-decoration-break:clone;box-shadow:0 6px 34px #0003}}
.nav{{position:absolute;left:0;right:0;bottom:0;height:150px;background:#fff;border-top:2px solid #e3e6e6;display:flex;justify-content:space-around;align-items:center;color:#7b8285;font-size:44px}}
</style>
<div class=st><span>23:15</span><span style="font-size:30px">5G · 22 %</span></div>
<div class=top><div class=r><span style="font-size:52px;color:{TE}">‹</span><h1>Historial</h1></div>
<div class=bx><svg width=34 height=34 viewBox="0 0 24 24"><circle cx=10 cy=10 r=6.5 fill=none stroke="#8a9093" stroke-width=2.4 /><path d="M15 15l6 6" stroke="#8a9093" stroke-width=2.6 stroke-linecap=round /></svg>Buscar en el historial</div>
</div>
<div class=li>{lista}</div>
<div class=nav><span>⌂</span><span>⧉</span><span style="color:{TE}">◷</span><span>⋯</span></div>
<div class=t style="top:__T1__px;font-size:60px"><span>Antes de darte las llaves,<br>te ha buscado.</span></div>
<div class=t style="top:__T2__px;font-size:60px"><span>¿Qué encontró?</span></div>'''

def oferta(fondo):
    pagina = f'''<div class=a style="top:640px;left:250px;width:580px;height:900px;background:#fff;border:14px solid #111;border-radius:72px;overflow:hidden;transform:rotate(-3deg) scale(.84);transform-origin:50% 0;box-shadow:0 50px 90px #000b;color:#151515">
<div style="padding:30px 40px 0;display:flex;justify-content:space-between;font-weight:600;font-size:24px;font-family:Inter"><span>23:16</span><span>▮▮▮</span></div>
<div style="padding:18px 40px 14px;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:28px"><span>Tu Inmobiliaria</span><span style="font-size:34px">≡</span></div>
<div style="padding:10px 40px 0"><div class=h style="font-size:42px">¿Vendes tu piso en Prosperidad?</div>
<div style="font-family:Inter;font-size:23px;font-weight:700;color:#0A22F1;letter-spacing:.06em;margin:24px 0 12px">QUIÉN IRÁ A TU CASA</div>
<div style="display:flex;gap:18px;align-items:center;border:2px solid #e1e4ea;border-radius:18px;padding:16px 18px">
<span style="width:84px;height:84px;border-radius:50%;background:#e8ecff;color:#0A22F1;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:38px;flex:none">L</span>
<div style="font-family:Inter"><b style="font-size:27px;display:block">Lucía</b><span style="font-size:22px;color:#666;line-height:1.3;display:block">Vive en el barrio. Te enseña cómo trabaja antes de firmar nada.</span></div></div>
<div style="font-family:Inter;font-size:23px;font-weight:700;color:#0A22F1;letter-spacing:.06em;margin:22px 0 10px">VENDIDOS CERCA DE TI</div>
<div style="font-family:Inter;font-size:23px;color:#333;line-height:1.75">▪ Calle López de Hoyos<br>▪ Calle Cartagena</div>
<div style="background:#0A22F1;color:#fff;border-radius:14px;padding:18px;text-align:center;font-weight:600;font-size:27px;margin-top:20px">Hablar con Lucía</div>
<div style="font-family:Inter;font-size:19px;color:#999;margin-top:10px;text-align:center">Ejemplo de diseño</div></div></div>'''
    estrella = 'M' + ' L'.join(f'{(150 if i%2 else 130)*math.cos(i*math.pi/16):.1f} {(150 if i%2 else 130)*math.sin(i*math.pi/16):.1f}' for i in range(32)) + 'Z'
    return f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Poppins;letter-spacing:-.02em;background:#0b1446}}.a{{position:absolute}}
.n{{display:inline-block;font-weight:700;font-size:42px;padding:6px 26px;border-radius:12px;letter-spacing:0}}.h{{font-weight:700;line-height:1.1}}</style>
<img class=a src="data:image/jpeg;base64,{fondo}" style="inset:-40px;width:1160px;height:2000px;filter:blur(9px) brightness(.55) saturate(.5)">
<div class=a style="inset:0;background:linear-gradient(#0b1446f0,#0b1446a0 40%,#0b1446cc 75%,#0b1446f4)"></div>
<div class=a style="top:250px;left:80px;right:80px;color:#fff;text-align:center"><span class=n style="background:#FFD84D;color:#111">NUEVO</span>
<div class=h style="font-size:58px;margin-top:22px">Te diseñamos la página para captar pisos en tu barrio</div>
<div style="font-size:34px;font-weight:500;color:#dfe4ff;margin-top:18px;line-height:1.3">Para que, cuando te busquen, encuentren esto.</div></div>
{pagina}
<svg class=a style="top:600px;left:740px;transform:rotate(12deg)" width=300 height=300 viewBox="-155 -155 310 310"><path d="{estrella}" fill="#FFD84D"/><text text-anchor=middle y=20 font-family=Poppins font-weight=700 font-size=58 fill=#111>GRATIS</text></svg>
<div class=a style="top:1300px;left:90px;right:90px;background:#0A22F1;color:#fff;border-radius:26px;padding:28px 36px;box-shadow:0 18px 50px #0009">
<div style="display:flex;align-items:center;justify-content:space-between;gap:20px"><div><img src="{logo}" style="height:38px;display:block;margin-bottom:10px"><span style="font-size:30px;font-weight:500;line-height:1.25;display:block">Hacemos webs para inmobiliarias</span></div>
<b style="font-size:44px;background:#fff;color:#0A22F1;border-radius:60px;padding:12px 28px;white-space:nowrap">Responde PISOS</b></div>
<div style="font-size:25px;line-height:1.3;margin-top:16px;color:#dfe4ff">🎁 <b style="color:#FFD84D">Regalo de Reyes, hasta el 6 de enero:</b> te decimos también cómo sale tu agencia en Google y en ChatGPT.</div></div>'''

T1, T2 = int(os.environ.get('T1', 250)), int(os.environ.get('T2', 1450))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1920})
    g.set_content(hist.replace('__T1__', str(T1)).replace('__T2__', str(T2))); g.wait_for_timeout(500)
    print('fin de la lista:', g.evaluate("document.querySelector('.li').getBoundingClientRect().bottom"))
    g.screenshot(path=D + '1.jpg', type='jpeg', quality=93)
    g.set_content(oferta(b64(open(D + '1.jpg', 'rb').read()))); g.wait_for_timeout(500); g.screenshot(path=D + '2.jpg', type='jpeg', quality=93)
    b.close()
