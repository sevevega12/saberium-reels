"""Historias del 31-12-2026: «Propósito de enero». No quedan fotos sin usar, así que la 1 es una captura inventada
de una app de calendario sin marca, en modo claro y rojo: enero de 2027 entero, cada día laborable con «Llamar
particulares», y debajo la agenda del lunes 4. La 2, la oferta con la página en el móvil sobre el calendario
desenfocado en azul noche, con el regalo de Reyes. python3 2026-12-31.py"""
import base64, os, math
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
D = R + '../2026-12-31-proposito-de-enero/'; os.makedirs(D, exist_ok=True)
b64 = lambda b: base64.b64encode(b).decode()
logo = 'data:image/png;base64,' + b64(open(R + '../../assets/logo-blanco.png', 'rb').read())
RO = '#E5484D'  # rojo de la app inventada

# enero de 2027 empieza en viernes; semanas de lunes a domingo
semanas = [[28, 29, 30, 31, 1, 2, 3], [4, 5, 6, 7, 8, 9, 10], [11, 12, 13, 14, 15, 16, 17], [18, 19, 20, 21, 22, 23, 24], [25, 26, 27, 28, 29, 30, 31]]
def celda(w, c, d):
    fuera = w == 0 and c < 4
    chips = ''
    if not fuera:
        if d == 1: chips = '<i class=g>Año Nuevo</i>'
        elif d == 6: chips = '<i class=g>Reyes</i>'
        elif c < 5:
            chips = '<i>Llamar particul…</i><i>Llamar particul…</i>' if d in (4, 11, 18, 25) else '<i>Llamar particul…</i>'
        elif c == 5: chips = '<i class=b>Buzoneo</i>'
    hoy = ' hoy' if d == 4 and w == 1 else ''
    return f'<div class="c{" f" if fuera else ""}"><span class="n{hoy}">{"" if fuera else d}</span>{chips}</div>'
grid = ''.join(celda(w, c, d) for w, s in enumerate(semanas) for c, d in enumerate(s))
agenda = [('9:00', 'Llamar particulares', 'Lista del portal · 40 números', RO),
          ('11:30', 'Llamar a los de ayer', 'Los que no lo cogieron', RO),
          ('13:00', 'Buzoneo C/ Bravo Murillo', 'Del 1 al 120', '#8E8E93'),
          ('17:00', 'Llamar particulares', 'Los anuncios nuevos de hoy', RO)]
lista = ''.join(f'<div class=ev><b class=hr>{h}</b><span class=bar style="background:{c}"></span><div><div class=et>{t}</div><div class=es>{s}' + (f' · <span style="color:{c}">↻ Cada día laborable</span>' if c == RO else '') + '</div></div></div>' for h, t, s, c in agenda)

cal = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;font-family:Inter;background:#fff;color:#1c1c1e;position:relative}}
.st{{height:120px;display:flex;justify-content:space-between;align-items:center;padding:30px 64px 0;font-weight:600;font-size:38px}}
.tp{{display:flex;justify-content:space-between;align-items:center;padding:22px 52px 0;color:{RO};font-size:38px}}
h1{{font-size:96px;font-weight:800;letter-spacing:-.03em;padding:50px 52px 0}}h1 span{{color:{RO}}}
.dw{{display:grid;grid-template-columns:repeat(7,1fr);padding:26px 20px 10px;font-size:26px;color:#8e8e93;text-align:center;font-weight:600}}
.gr{{display:grid;grid-template-columns:repeat(7,1fr);padding:0 20px;border-top:2px solid #eee}}
.c{{height:150px;border-bottom:2px solid #eee;padding:10px 4px 0;text-align:center;overflow:hidden}}.c.f{{opacity:.35}}
.n{{display:inline-flex;width:56px;height:56px;align-items:center;justify-content:center;font-size:32px;font-weight:600;border-radius:50%;margin-bottom:6px}}.n.hoy{{background:{RO};color:#fff}}
.c i{{display:block;font-style:normal;font-size:17.5px;font-weight:600;color:#fff;background:{RO};border-radius:7px;padding:5px 4px;margin:0 2px 5px;white-space:nowrap;overflow:hidden;text-align:left;letter-spacing:-.02em}}
.c i.g{{background:#e9e9ee;color:#555}}.c i.b{{background:#8E8E93}}
.ag{{padding:30px 52px 0}}.ag h2{{font-size:38px;font-weight:700;margin-bottom:14px}}
.ev{{display:flex;gap:22px;align-items:center;padding:18px 0;border-bottom:2px solid #f0f0f2}}.hr{{width:96px;font-size:30px;color:#6b6b70;font-weight:600}}
.bar{{width:9px;height:76px;border-radius:5px}}.et{{font-size:34px;font-weight:600}}.es{{font-size:26px;color:#8e8e93;margin-top:4px}}
.t{{position:absolute;left:60px;right:60px;text-align:center;font-weight:600;line-height:1.5;letter-spacing:-.02em;z-index:5}}.t span{{background:#fff;color:#111;padding:.14em .4em .18em;border-radius:.28em;-webkit-box-decoration-break:clone;box-decoration-break:clone;box-shadow:0 6px 34px #0004}}
</style>
<div class=st><span>10:12</span><span style="font-size:32px">5G · 64 %</span></div>
<div class=tp><span>‹ 2027</span><span style="display:flex;gap:40px"><span>⌕</span><span style="font-size:48px;line-height:30px">+</span></span></div>
<h1>Enero <span>2027</span></h1>
<div class=dw><span>L</span><span>M</span><span>X</span><span>J</span><span>V</span><span>S</span><span>D</span></div>
<div class=gr>{grid}</div>
<div class=ag style="margin-top:220px"><h2>Lunes, 4 de enero</h2>{lista}</div>
<div class=t style="top:448px;left:34px;right:auto;font-size:54px"><span>Enero, ya apuntado.</span></div>
<div class=t style="top:1205px;font-size:56px"><span>Propósito para 2027:<br>que los pisos vengan a mí.</span></div>'''

def oferta(fondo):
    pagina = f'''<div class=a style="top:640px;left:250px;width:580px;height:900px;background:#fff;border:14px solid #111;border-radius:72px;overflow:hidden;transform:rotate(-3deg) scale(.84);transform-origin:50% 0;box-shadow:0 50px 90px #000b;color:#151515">
<div style="padding:30px 40px 0;display:flex;justify-content:space-between;font-weight:600;font-size:24px;font-family:Inter"><span>23:14</span><span>▮▮▮</span></div>
<div style="padding:18px 40px 14px;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:28px"><span>Tu Inmobiliaria</span><span style="font-size:34px">≡</span></div>
<div style="padding:10px 40px 0"><div class=h style="font-size:46px">¿Vendes tu piso en Tetuán?</div>
<div style="font-size:25px;color:#555;margin:12px 0 22px;line-height:1.35">Cuéntanos cuál es y te decimos qué precio pedir.</div>
<div style="font-family:Inter;border:2px solid #cfd3dd;border-radius:14px;padding:18px 20px;font-size:25px;color:#8a90a0">Calle y número</div>
<div style="font-family:Inter;font-size:23px;font-weight:700;color:#0A22F1;letter-spacing:.06em;margin:22px 0 12px">¿CUÁNDO QUIERES VENDER?</div>
<div style="display:flex;flex-wrap:wrap;gap:10px;font-family:Inter;font-size:23px">{''.join(f'<span style="border:2px solid {"#0A22F1" if i == 1 else "#cfd3dd"};background:{"#e8ecff" if i == 1 else "#fff"};color:{"#0A22F1" if i == 1 else "#333"};border-radius:30px;padding:9px 18px;font-weight:600">{t}</span>' for i, t in enumerate(('Ya', 'En primavera', 'Solo miro')))}</div>
<div style="background:#0A22F1;color:#fff;border-radius:14px;padding:18px;text-align:center;font-weight:600;font-size:27px;margin-top:24px">Valorar mi piso</div>
<div style="font-family:Inter;font-size:19px;color:#999;margin-top:10px;text-align:center">Ejemplo de diseño</div></div></div>'''
    estrella = 'M' + ' L'.join(f'{(150 if i%2 else 130)*math.cos(i*math.pi/16):.1f} {(150 if i%2 else 130)*math.sin(i*math.pi/16):.1f}' for i in range(32)) + 'Z'
    return f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Poppins;letter-spacing:-.02em;background:#0b1446}}.a{{position:absolute}}
.n{{display:inline-block;font-weight:700;font-size:42px;padding:6px 26px;border-radius:12px;letter-spacing:0}}.h{{font-weight:700;line-height:1.1}}</style>
<img class=a src="data:image/jpeg;base64,{fondo}" style="inset:-40px;width:1160px;height:2000px;filter:blur(9px) brightness(.55) saturate(.5)">
<div class=a style="inset:0;background:linear-gradient(#0b1446f0,#0b1446a0 40%,#0b1446cc 75%,#0b1446f4)"></div>
<div class=a style="top:250px;left:80px;right:80px;color:#fff;text-align:center"><span class=n style="background:#FFD84D;color:#111">NUEVO</span>
<div class=h style="font-size:58px;margin-top:22px">Te diseñamos la página para captar pisos en tu barrio</div>
<div style="font-size:34px;font-weight:500;color:#dfe4ff;margin-top:18px;line-height:1.3">Para que en enero te escriban ellos.</div></div>
{pagina}
<svg class=a style="top:600px;left:740px;transform:rotate(12deg)" width=300 height=300 viewBox="-155 -155 310 310"><path d="{estrella}" fill="#FFD84D"/><text text-anchor=middle y=20 font-family=Poppins font-weight=700 font-size=58 fill=#111>GRATIS</text></svg>
<div class=a style="top:1300px;left:90px;right:90px;background:#0A22F1;color:#fff;border-radius:26px;padding:28px 36px;box-shadow:0 18px 50px #0009">
<div style="display:flex;align-items:center;justify-content:space-between;gap:20px"><div><img src="{logo}" style="height:38px;display:block;margin-bottom:10px"><span style="font-size:30px;font-weight:500;line-height:1.25;display:block">Hacemos webs para inmobiliarias</span></div>
<b style="font-size:44px;background:#fff;color:#0A22F1;border-radius:60px;padding:12px 28px;white-space:nowrap">Responde PISOS</b></div>
<div style="font-size:25px;line-height:1.3;margin-top:16px;color:#dfe4ff">🎁 <b style="color:#FFD84D">Regalo de Reyes, hasta el 6 de enero:</b> te decimos también cómo sale tu agencia en Google y en ChatGPT.</div></div>'''

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1920})
    g.set_content(cal); g.wait_for_timeout(500); g.screenshot(path=D + '1.jpg', type='jpeg', quality=93)
    g.set_content(oferta(b64(open(D + '1.jpg', 'rb').read()))); g.wait_for_timeout(500); g.screenshot(path=D + '2.jpg', type='jpeg', quality=93)
    b.close()
