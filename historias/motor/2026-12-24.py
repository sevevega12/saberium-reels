"""Historias del 24-12-2026: pantalla bloqueada de un agente en Nochebuena y la oferta con el edificio iluminado.
Sin foto que encaje (la de la cocina queda para el 25), así que la 1 es una captura inventada en HTML. python3 2026-12-24.py"""
import base64, os, random, math
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
D = R + '../2026-12-24-nochebuena/'; os.makedirs(D, exist_ok=True)
logo = 'data:image/png;base64,' + base64.b64encode(open(R + '../../assets/logo-blanco.png', 'rb').read()).decode()
random.seed(24)

# 1 · pantalla bloqueada: fondo con luces desenfocadas, hora, fecha y tres avisos
bokeh = ''.join(f'<div class=k style="left:{random.randint(-80,1080)}px;top:{random.randint(-80,1900)}px;width:{(r:=random.randint(60,220))}px;height:{r}px;background:{random.choice(["#ffcf7a","#ffb45c","#ffe2a6","#ff8f5a","#f7d27e"])};opacity:{random.uniform(.18,.55):.2f};filter:blur({random.randint(4,18)}px)"></div>' for _ in range(46))
def aviso(icono, color, app, cuando, titulo, texto):
    return f'''<div class=n><div class=i style="background:{color}">{icono}</div><div style="flex:1;min-width:0">
<div class=r><b>{titulo}</b><span>{cuando}</span></div><div class=x>{texto}</div></div></div>'''
burbuja = '<svg width=44 height=44 viewBox="0 0 24 24"><path d="M12 3C6.9 3 3 6.6 3 11c0 2.4 1.2 4.5 3 6l-1 4 4.3-2.2c.9.2 1.8.3 2.7.3 5.1 0 9-3.6 9-8s-3.9-8-9-8z" fill="#fff"/></svg>'
cal = '<div style="width:52px;height:52px;background:#fff;border-radius:9px;overflow:hidden;text-align:center;line-height:1"><div style="background:#ff3b30;color:#fff;font-size:12px;font-weight:700;padding:4px 0 3px">JUE</div><div style="color:#111;font-size:28px;font-weight:600;padding-top:3px">24</div></div>'
tel = '<svg width=40 height=40 viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z" fill="#fff"/></svg>'
avisos = (aviso(burbuja, '#25c35a', 'Mensajes', 'ahora', 'Pareja del ático', '¿Podemos verlo hoy a las seis? Mañana nos vamos al pueblo 🙏')
          + aviso(cal, '#fff', 'Calendario', 'en 20 min', 'Visita · ático c/ del Olmo', '18:00 · llevar llaves y planos')
          + aviso(tel, '#34c759', 'Teléfono', 'hace 1 h', 'Llamadas perdidas (2)', 'Propietaria bajo B'))
P1 = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter;color:#fff;
background:radial-gradient(ellipse at 50% 30%,#3a2416,#1a120d 55%,#0b0806)}}.k{{position:absolute;border-radius:50%}}
.sb{{position:absolute;top:44px;left:90px;right:80px;display:flex;justify-content:space-between;font-size:38px;font-weight:600}}
.d{{position:absolute;top:210px;width:100%;text-align:center;font-size:44px;font-weight:600;opacity:.92}}
.h{{position:absolute;top:250px;width:100%;text-align:center;font-family:"Inter Display";font-size:250px;font-weight:600;letter-spacing:-.02em;line-height:1.05;color:#fff8ec}}
.ns{{position:absolute;top:880px;left:40px;right:40px;display:flex;flex-direction:column;gap:16px}}
.n{{display:flex;gap:26px;align-items:center;background:rgba(245,238,228,.22);backdrop-filter:blur(30px);border-radius:44px;padding:28px 32px}}
.i{{width:76px;height:76px;flex:none;border-radius:18px;display:flex;align-items:center;justify-content:center}}
.r{{display:flex;justify-content:space-between;font-size:34px}}.r span{{opacity:.7;font-size:30px;flex:none;margin-left:14px}}.x{{font-size:33px;line-height:1.3;margin-top:4px;opacity:.95}}
.t{{position:absolute;left:70px;right:70px;text-align:center;font-weight:600;line-height:1.5;letter-spacing:-.02em}}.t span{{background:#fff;color:#111;padding:.14em .4em .18em;border-radius:.28em;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
</style><body>{bokeh}<div style="position:absolute;inset:0;background:linear-gradient(#0005,#0000 30%,#0003 60%,#000a)"></div>
<div class=sb><span>17:40</span><span style="display:flex;gap:14px;align-items:center"><svg width=52 height=34 viewBox="0 0 52 34"><rect x=0 y=22 width=9 height=12 rx=2 fill=#fff /><rect x=14 y=15 width=9 height=19 rx=2 fill=#fff /><rect x=28 y=8 width=9 height=26 rx=2 fill=#fff /><rect x=42 y=0 width=9 height=34 rx=2 fill=#fff /></svg>5G<svg width=70 height=34 viewBox="0 0 70 34"><rect x=1.5 y=1.5 width=60 height=31 rx=9 fill=none stroke=#fffa stroke-width=3 /><rect x=6 y=6 width=38 height=22 rx=5 fill=#fff /><rect x=64 y=11 width=4 height=12 rx=2 fill=#fffa /></svg></span></div>
<div class=d>jueves, 24 de diciembre</div><div class=h>17:40</div>
<div class=t style="top:640px;font-size:56px"><span>Hoy también se enseñan pisos</span></div>
<div class=ns>{avisos}</div>
<div class=t style="top:1415px;font-size:52px"><span>Feliz Nochebuena a todos los agentes que siguen en la calle 🎄</span></div>'''

# 2 · la oferta: el edificio al anochecer, ahora con guirnalda de luces y un mensaje encendido
def win(x, y, k):
    l = k == 1; f = '#FFD98A' if l else '#1b2a78'
    o = f'<rect x={x} y={y} width=120 height=150 rx=6 fill="{f}"/><path d="M{x+60} {y}v150" stroke="#0e1850" stroke-width=7 />'
    if l: o += f'<path d="M{x} {y}h34q-4 80-34 120zM{x+120} {y}h-34q4 80 34 120z" fill="#f3b95c"/>'
    return o + f'<path d="M{x-22} {y+150}h164M{x-22} {y+96}h164' + ''.join(f'M{x-18+i*20} {y+96}v54' for i in range(9)) + '" stroke="#0a1240" stroke-width=6 />'
W = ''.join(win(165+c*210, 790+r*225, 1 if (r, c) in ((0, 2), (1, 0), (2, 3), (2, 1), (0, 0)) else 0) for r in range(3) for c in range(4) if (r, c) not in ((1, 1), (1, 2)))
W += win(375, 1015, 1) + win(585, 1015, 1) + '<g transform="rotate(-1.5 540 1130)"><rect x=370 y=1080 width=340 height=118 rx=4 fill="#fff"/><text x=540 y=1160 text-anchor=middle font-family=Poppins font-weight=700 font-size=62 fill="#0A22F1">SE VENDE</text></g>'
def guirnalda(y0, caida):
    pts = [(100 + i*22, y0 + caida*math.sin(math.pi*((100+i*22-100) % 293)/293)) for i in range(41)]
    o = '<path d="M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in pts) + '" stroke="#0a1240" stroke-width=4 fill=none />'
    for j, (x, y) in enumerate(pts[1:-1:2]):
        c = ['#ffd36b', '#ff9a5c', '#fff1c2', '#ffc04d'][j % 4]
        o += f'<circle cx={x:.0f} cy={y+9:.0f} r=22 fill="{c}" opacity=.35 /><circle cx={x:.0f} cy={y+9:.0f} r=9 fill="{c}"/>'
    return o
G = guirnalda(735, 46)
P2 = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Poppins;letter-spacing:-.02em}}.a{{position:absolute}}
.n{{display:inline-block;font-weight:700;font-size:40px;padding:6px 26px;border-radius:12px;letter-spacing:0}}.h{{font-weight:700;line-height:1.12}}</style>
<body style="background:linear-gradient(#0d1240,#2b2a7c 30%,#4b3a8e 50%,#7a4f8f 66%)"><svg class=a width=1080 height=1920 viewBox="0 0 1080 1920">
{''.join(f'<circle cx={random.randint(20,1060)} cy={random.choice([random.randint(30,220),random.randint(580,660)])} r={random.choice([2,2,3,4])} fill="#fff" opacity={random.uniform(.4,.9):.2f} />' for _ in range(60))}
<path d="M0 1000h90v-120h60v1040H0zM1080 940h-110v-90h-40v1070h150z" fill="#2e2470"/><path d="M100 720h880v1200H100z" fill="#2a3ba8"/><path d="M76 696h928v34H76z" fill="#1c2a86"/><path d="M230 696v-60h70v60M780 696v-90M750 620h60M760 645h40" fill="#1c2a86" stroke="#1c2a86" stroke-width=7 />{W}{G}<rect y=1465 width=1080 height=455 fill="#0e1645"/></svg>
<div class=a style="top:250px;left:70px;right:70px;color:#fff;text-align:center"><span class=n style="background:#fff;color:#0A22F1">NUEVO</span><div class=h style="font-size:66px;margin-top:20px">Te diseñamos <span style="color:#FFD84D">GRATIS</span> la página para captar pisos en tu barrio</div></div>
<div class=a style="top:1478px;left:0;right:0;text-align:center;color:#c9d0ff;font-weight:500;font-size:36px">Hacemos webs para inmobiliarias</div>
<div class=a style="top:1535px;left:240px;right:240px;background:#fff;color:#0A22F1;border-radius:100px;padding:18px;text-align:center;font-weight:700;font-size:50px;box-shadow:0 14px 40px #0008">Responde PISOS</div>
<img class=a src="{logo}" style="top:1675px;left:50%;transform:translateX(-50%);height:44px">'''

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1920})
    for n, h in (('1.jpg', P1), ('2.jpg', P2)):
        g.set_content(h); g.wait_for_timeout(500); g.screenshot(path=D + n, type='jpeg', quality=93)
    b.close()
