"""Historias del 25-12-2026: la sobremesa de Navidad. Foto de la cocina (fotos/cocina.png) con el móvil
buscando inmobiliaria, y la oferta con la página en el móvil sobre la misma cocina desenfocada. python3 2026-12-25.py"""
import base64, os, math, cv2
from playwright.sync_api import sync_playwright
from foto import foto, R
D = R + '../2026-12-25-sobremesa/'; os.makedirs(D, exist_ok=True)
F = R + '../fotos/cocina.png'

# 1 · la cocina: en el móvil, la búsqueda que hará esta tarde
pant = '''<style>*{margin:0;box-sizing:border-box}body{width:480px;height:1000px;background:#fff;font-family:Inter;color:#202124;overflow:hidden}
.sb{display:flex;justify-content:space-between;padding:22px 34px 0;font-size:24px;font-weight:600}
.q{margin:40px 22px 0;border:2px solid #dfe1e5;border-radius:60px;padding:22px 26px;font-size:31px;line-height:1.2;display:flex;gap:16px;align-items:center;box-shadow:0 2px 8px #0001}
.tab{display:flex;gap:26px;padding:26px 30px 0;font-size:23px;color:#5f6368;border-bottom:1px solid #e8eaed}.tab span{padding-bottom:14px}.tab b{color:#1a0dab;border-bottom:4px solid #1a0dab;padding-bottom:12px}
.r{padding:26px 30px;border-bottom:1px solid #eee}.r i{font-style:normal;font-size:20px;color:#5f6368}.r b{display:block;font-size:30px;color:#1a0dab;font-weight:500;margin:6px 0 8px;line-height:1.2}.r p{font-size:22px;color:#4d5156;line-height:1.35}
</style><body><div class=sb><span>16:52</span><span>5G ▮</span></div>
<div class=q><svg width=34 height=34 viewBox="0 0 24 24"><circle cx=10 cy=10 r=6.5 stroke="#5f6368" stroke-width=2.4 fill=none /><path d="M15 15l6 6" stroke="#5f6368" stroke-width=2.4 /></svg><span>inmobiliaria para vender piso heredado</span></div>
<div class=tab><b>Todo</b><span>Mapas</span><span>Imágenes</span></div>
<div class=r><i>Anuncio</i><b>Vende tu piso en 30 días. Valoración online</b><p>Rellena el formulario y te llamamos…</p></div>
<div class=r><i>idealista.com</i><b>Pisos en venta en tu zona</b><p>Miles de anuncios de particulares y agencias…</p></div>
<div class=r><i>Inmobiliarias cerca</i><b>Fincas Sol · Gestiones Martín</b><p>★ 4,1 · Cerrado ahora</p></div>'''
foto(F, D + '1.jpg', [('Hoy en la sobremesa<br>alguien ha dicho:', 255, 52),
                      ('«¿Y si vendemos<br>el piso de la abuela?»', 455, 66),
                      ('Esta tarde ya busca<br>quién se lo vende', 1285, 54)],
     pantalla=(pant, [(414, 721), (627, 718), (675, 1180), (455, 1200)]))

# 2 · la oferta: la página en el móvil sobre la misma cocina, desenfocada
b64 = lambda b: base64.b64encode(b).decode()
logo = 'data:image/png;base64,' + b64(open(R + '../../assets/logo-blanco.png', 'rb').read())
im = cv2.imread(F); sm = cv2.GaussianBlur(cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA), (0, 0), 5)
blur = 'data:image/jpeg;base64,' + b64(cv2.imencode('.jpg', cv2.resize(sm, (1080, 1920), interpolation=cv2.INTER_CUBIC), [1, 92])[1])
casa = '''<svg width=468 height=300 viewBox="0 0 468 300"><rect width=468 height=300 fill="#f2e6d3"/><rect y=230 width=468 height=70 fill="#d9c7aa"/>
<rect x=104 y=40 width=260 height=260 fill="#e9a07a"/><rect x=96 y=28 width=276 height=18 fill="#b8694a"/>''' + ''.join(
    f'<rect x={128+c*76} y={64+r*74} width=56 height=56 fill="{"#ffd98a" if (r+c)%3==0 else "#5b6f9e"}"/><rect x={122+c*76} y={120+r*74} width=68 height=8 fill="#fff"/>'
    for r in range(3) for c in range(3)) + '<rect x=330 y=112 width=104 height=40 rx=4 fill="#fff" transform="rotate(-6 382 132)"/><text x=382 y=140 text-anchor=middle font-family=Poppins font-weight=700 font-size=20 fill="#0A22F1" transform="rotate(-6 382 132)">SE VENDE</text></svg>'
est = ' L'.join(f'{(150 if i % 2 else 130)*math.cos(i*math.pi/16):.1f} {(150 if i % 2 else 130)*math.sin(i*math.pi/16):.1f}' for i in range(32))
P2 = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Poppins;letter-spacing:-.02em;background:url({blur})}}.a{{position:absolute}}
.n{{display:inline-block;font-weight:700;font-size:40px;padding:6px 26px;border-radius:12px;letter-spacing:0}}.h{{font-weight:700;line-height:1.12}}</style>
<div class=a style="inset:0;background:linear-gradient(#2a1608d0,#2a160860 45%,#140c06e0)"></div>
<div class=a style="top:250px;left:80px;right:80px;color:#fff;text-align:center"><span class=n style="background:#FFD84D;color:#111">NUEVO</span><div class=h style="font-size:58px;margin-top:20px">Te diseñamos esta página<br>para captar pisos en tu barrio</div></div>
<div class=a style="top:600px;left:270px;width:540px;height:850px;background:#fff;border:14px solid #111;border-radius:70px;overflow:hidden;transform:rotate(-4deg);box-shadow:0 50px 90px #0009">
<div style="padding:34px 36px 20px;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:27px"><span>Tu Inmobiliaria</span><span style="font-size:34px">≡</span></div>
{casa}
<div style="padding:28px 36px"><div class=h style="font-size:44px">¿Heredaste un piso en Chamberí?</div><div style="font-size:25px;color:#555;margin:12px 0 20px;line-height:1.35">Te decimos cuánto vale y te lo explicamos todo.</div>
<div style="border:2px solid #cfd3dd;border-radius:14px;padding:18px 20px;font-size:25px;color:#8a90a0">Calle y número</div><div style="background:#0A22F1;color:#fff;border-radius:14px;padding:18px;text-align:center;font-weight:600;font-size:27px;margin-top:14px">Valorar el piso</div></div></div>
<svg class=a style="top:835px;left:745px;transform:rotate(10deg)" width=310 height=310 viewBox="-155 -155 310 310"><path d="M{est}Z" fill="#FFD84D"/><text text-anchor=middle y=20 font-family=Poppins font-weight=700 font-size=58 fill=#111>GRATIS</text></svg>
<div class=a style="top:1478px;left:0;right:0;text-align:center;color:#f3e6d6;font-weight:500;font-size:36px">Hacemos webs para inmobiliarias</div>
<div class=a style="top:1535px;left:240px;right:240px;background:#0A22F1;color:#fff;border-radius:100px;padding:18px;text-align:center;font-weight:700;font-size:50px;box-shadow:0 14px 40px #0008">Responde PISOS</div>
<img class=a src="{logo}" style="top:1675px;left:50%;transform:translateX(-50%);height:44px">'''
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1920})
    g.set_content(P2); g.wait_for_timeout(500); g.screenshot(path=D + '2.jpg', type='jpeg', quality=93); b.close()
