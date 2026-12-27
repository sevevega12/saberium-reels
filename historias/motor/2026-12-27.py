"""Historias del 27-12-2026: domingo, 20:40. No quedaban fotos sin usar, así que la 1 es una captura inventada
de una app de mapas (sin marca) buscando inmobiliarias un domingo por la noche: las tres dicen «Cerrado».
La 2, la oferta con la página en el móvil, que contesta también en domingo. python3 2026-12-27.py"""
import base64, os, math, random
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
D = R + '../2026-12-27-domingo-noche/'; os.makedirs(D, exist_ok=True)
b64 = lambda b: base64.b64encode(b).decode()
logo = 'data:image/png;base64,' + b64(open(R + '../../assets/logo-blanco.png', 'rb').read())
random.seed(11)

# mapa dibujado del barrio, modo claro
def mapa(w, h, pines=True):
    bl = ''.join(f'<rect x={-300+c*150+(r%2)*36} y={-200+r*118} width={random.choice([118,132,140])} height={random.choice([90,96])} rx=8 fill="{random.choice(["#eef0f3","#e9ecf0","#f2f3f5"])}"/>' for r in range(16) for c in range(12))
    o = f'<svg width={w} height={h} viewBox="0 0 1080 900" preserveAspectRatio="xMidYMid slice"><rect width=1080 height=900 fill="#dfe3e8"/>' \
        f'<g transform="rotate(-9 540 450)">{bl}<rect x=640 y=430 width=300 height=200 rx=20 fill="#cfe8c4"/>' \
        '<path d="M-300 352H1500" stroke="#fff" stroke-width=34 /><path d="M-300 588H1500" stroke="#fff" stroke-width=20 /><path d="M420-300V1300" stroke="#ffe7a3" stroke-width=40 /><path d="M860-300V1300" stroke="#fff" stroke-width=20 /></g>' \
        '<text x=470 y=330 font-family=Inter font-size=24 fill="#7b8490" transform="rotate(-9 470 330)">Av. del Mercado</text>'
    if pines:
        for x, y, l in ((250, 300, 'A'), (640, 230, 'B'), (790, 560, 'C')):
            o += f'<g transform="translate({x} {y})"><path d="M0 0C-12-22-30-34-30-52a30 30 0 0 1 60 0C30-34 12-22 0 0z" fill="#8a929c"/><circle cy=-52 r=13 fill="#fff"/><text y=-46 text-anchor=middle font-family=Inter font-weight=700 font-size=17 fill="#8a929c">{l}</text></g>'
        o += '<g transform="translate(470 470)"><circle r=46 fill="#0A84FF" opacity=.18 /><circle r=17 fill="#fff"/><circle r=12 fill="#0A84FF"/></g>'
    return o + '</svg>'

def ficha(letra, nombre, nota, dist, extra):
    return f'''<div class=f><div class=fl>{letra}</div><div style="flex:1"><b>{nombre}</b>
<div class=g><span style="color:#5f6670">{nota} ★★★★☆</span> · Agencia inmobiliaria · {dist}</div>
<div class=c><span>Cerrado</span> · Abre lun. 9:30</div><div class=g>{extra}</div>
</div></div>'''

app = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;font-family:Inter;background:#fff;color:#1f2328;position:relative}}
.st{{position:absolute;top:0;left:0;right:0;height:120px;display:flex;justify-content:space-between;align-items:center;padding:30px 64px 0;font-weight:600;font-size:38px;z-index:3}}
.map{{position:absolute;top:0;left:0;right:0;height:820px}}
.sb{{position:absolute;top:150px;left:40px;right:40px;height:118px;background:#fff;border-radius:60px;box-shadow:0 6px 24px #0002;display:flex;align-items:center;padding:0 40px;gap:26px;font-size:38px;z-index:3}}
.ch{{position:absolute;top:296px;left:40px;display:flex;gap:16px;z-index:3}}.ch span{{background:#fff;border-radius:40px;padding:14px 28px;font-size:28px;box-shadow:0 3px 12px #0002}}
.sh{{position:absolute;top:700px;left:0;right:0;bottom:0;background:#fff;border-radius:44px 44px 0 0;box-shadow:0 -6px 30px #0002;padding:22px 44px 0}}
.hd{{width:90px;height:10px;border-radius:6px;background:#d0d4da;margin:0 auto 26px}}
.rs{{font-size:30px;color:#5f6670;margin-bottom:10px}}
.f{{display:flex;gap:28px;padding:22px 0;border-bottom:2px solid #eceef1}}.fl{{width:64px;height:64px;border-radius:50%;background:#eceef1;color:#5f6670;font-weight:700;font-size:30px;display:flex;align-items:center;justify-content:center;flex:none;margin-top:4px}}
.f b{{font-size:38px;font-weight:600}}.g{{font-size:27px;color:#6b7280;margin-top:6px}}.c{{font-size:31px;margin-top:8px;color:#5f6670}}.c span{{color:#d93025;font-weight:700}}
.bt{{display:flex;gap:14px;margin-top:16px}}.bt i{{font-style:normal;border:2px solid #d6dae0;border-radius:40px;padding:10px 22px;font-size:25px;color:#1a5fd0}}
.t{{position:absolute;left:60px;right:60px;text-align:center;font-weight:600;line-height:1.5;letter-spacing:-.02em;z-index:5}}.t span{{background:#fff;color:#111;padding:.14em .4em .18em;border-radius:.28em;-webkit-box-decoration-break:clone;box-decoration-break:clone;box-shadow:0 6px 30px #0003}}
</style>
<div class=map>{mapa(1080, 900)}</div>
<div class=st><span>20:40</span><span style="font-size:32px">5G · 21 %</span></div>
<div class=sb><span style="font-size:40px;color:#5f6670">←</span><span style="flex:1">vender mi piso inmobiliaria</span><span style="color:#5f6670">✕</span></div>
<div class=ch><span>Abierto ahora</span><span>Mejor valoradas</span><span>Cerca de ti</span></div>
<div class=sh><div class=hd></div><div class=rs>Resultados cerca de ti</div>
{ficha('A', 'Fincas Alameda', '4,4', '350 m', '«Valoración gratuita de su vivienda»')}
{ficha('B', 'Inmo Centro Hogar', '4,1', '600 m', '«Tenemos compradores en su zona»')}
{ficha('C', 'Grupo Llave Real', '4,6', '900 m', '«Más de 20 años vendiendo en el barrio»')}
</div>
<div class=t style="top:420px;font-size:58px"><span>Domingo, 20:40.<br>Quiere vender su piso.</span></div>
<div class=t style="top:1440px;font-size:60px"><span>¿Quién le contesta?</span></div>'''

# 2 · la oferta: la página en el móvil, que contesta también en domingo
pagina = f'''<div class=a style="top:620px;left:250px;width:580px;height:900px;background:#fff;border:14px solid #111;border-radius:72px;overflow:hidden;transform:rotate(-3deg) scale(.86);transform-origin:50% 0;box-shadow:0 50px 90px #000b">
<div style="padding:30px 40px 0;display:flex;justify-content:space-between;font-weight:600;font-size:24px;font-family:Inter"><span>20:41</span><span>▮▮▮</span></div>
<div style="padding:18px 40px 18px;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:28px"><span>Tu Inmobiliaria</span><span style="font-size:34px">≡</span></div>
<div style="height:250px;position:relative;overflow:hidden">{mapa(580, 250, False)}<div style="position:absolute;left:50%;top:46%;transform:translate(-50%,-50%);background:#0A22F1;color:#fff;font-weight:700;font-size:26px;padding:10px 22px;border-radius:30px;box-shadow:0 8px 20px #0004">📍 Delicias</div></div>
<div style="padding:26px 40px"><div class=h style="font-size:46px">¿Vendes tu piso en Delicias?</div>
<div style="font-size:25px;color:#555;margin:10px 0 18px;line-height:1.35">Te decimos cuánto vale. Te contestamos ahora, también en domingo.</div>
<div style="background:#eef6ea;border-radius:18px 18px 18px 4px;padding:14px 18px;font-size:24px;font-family:Inter;line-height:1.35;width:86%">Hola 👋 ¿Cuántos metros tiene y en qué planta está?<span style="display:block;text-align:right;font-size:18px;color:#7b8a7b;margin-top:2px">20:41</span></div>
<div style="background:#0A22F1;color:#fff;border-radius:14px;padding:18px;text-align:center;font-weight:600;font-size:27px;margin-top:18px">Valorar mi piso</div></div></div>'''
estrella = 'M' + ' L'.join(f'{(150 if i%2 else 130)*math.cos(i*math.pi/16):.1f} {(150 if i%2 else 130)*math.sin(i*math.pi/16):.1f}' for i in range(32)) + 'Z'
oferta = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Poppins;letter-spacing:-.02em;background:#0b1446}}.a{{position:absolute}}
.n{{display:inline-block;font-weight:700;font-size:42px;padding:6px 26px;border-radius:12px;letter-spacing:0}}.h{{font-weight:700;line-height:1.1}}</style>
<div class=a style="inset:-40px;filter:blur(7px) brightness(.5) saturate(.6)">{mapa(1160, 2000)}</div>
<div class=a style="inset:0;background:linear-gradient(#0b1446ee,#0b144699 40%,#0b1446cc 75%,#0b1446f2)"></div>
<div class=a style="top:250px;left:80px;right:80px;color:#fff;text-align:center"><span class=n style="background:#FFD84D;color:#111">NUEVO</span>
<div class=h style="font-size:60px;margin-top:22px">Te diseñamos la página para captar pisos en tu barrio</div></div>
{pagina}
<svg class=a style="top:620px;left:730px;transform:rotate(12deg)" width=300 height=300 viewBox="-155 -155 310 310"><path d="{estrella}" fill="#FFD84D"/><text text-anchor=middle y=20 font-family=Poppins font-weight=700 font-size=58 fill=#111>GRATIS</text></svg>
<div class=a style="top:492px;left:120px;right:120px;text-align:center;color:#dfe4ff;font-size:29px;line-height:1.35;font-weight:500">🎁 <b style="color:#FFD84D">Regalo de Reyes, hasta el 6 de enero:</b> te decimos cómo sales en Google y en ChatGPT.</div>
<div class=a style="top:1410px;left:90px;right:90px;background:#0A22F1;color:#fff;border-radius:26px;padding:28px 36px;box-shadow:0 18px 50px #0009;display:flex;align-items:center;justify-content:space-between;gap:20px">
<div><img src="{logo}" style="height:38px;display:block;margin-bottom:10px"><span style="font-size:30px;font-weight:500;line-height:1.25;display:block">Hacemos webs para inmobiliarias</span></div>
<b style="font-size:44px;background:#fff;color:#0A22F1;border-radius:60px;padding:12px 28px;white-space:nowrap">Responde PISOS</b></div>'''

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1920})
    for n, h in (('1', app), ('2', oferta)):
        g.set_content(h); g.wait_for_timeout(500); g.screenshot(path=D + n + '.jpg', type='jpeg', quality=93)
    b.close()
