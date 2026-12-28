"""Historias del 28-12-2026: la lista del propietario. No quedan fotos sin usar, así que la 1 es una captura
inventada de una app de notas (sin marca): la lista que se apunta alguien antes de llamar a ninguna agencia.
La 2, la oferta con el papel de la calle pegado en una pared de ladrillo. python3 2026-12-28.py"""
import base64, os, random
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
D = R + '../2026-12-28-la-lista/'; os.makedirs(D, exist_ok=True)
b64 = lambda b: base64.b64encode(b).decode()
logo = 'data:image/png;base64,' + b64(open(R + '../../assets/logo-blanco.png', 'rb').read())
random.seed(28)

items = [
    (True, 'Que no me llamen veinte. Elijo yo a dos o tres.'),
    (False, 'Ver a quién ha vendido en <u>mi calle</u>, no en «la zona».'),
    (False, 'Que me digan cuánto vale de verdad, no lo que quiero oír.'),
    (False, 'Que contesten rápido, aunque sea por WhatsApp.'),
    (False, 'Buscar «vender piso Arganzuela» y ver quién sale.<span class=cur></span>'),
]
def item(hecho, t):
    caja = ('<div class=k style="background:#E8A317;border-color:#E8A317"><svg width=34 height=34 viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="#fff" stroke-width=3 fill=none stroke-linecap=round stroke-linejoin=round /></svg></div>'
            if hecho else '<div class=k></div>')
    return f'<div class=i>{caja}<div style="{"color:#9a9a9a;text-decoration:line-through" if hecho else ""}">{t}</div></div>'

nota = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;font-family:Inter;background:#fff;color:#1c1c1e;position:relative}}
.st{{position:absolute;top:0;left:0;right:0;height:120px;display:flex;justify-content:space-between;align-items:center;padding:30px 64px 0;font-weight:600;font-size:38px}}
.nv{{position:absolute;top:130px;left:40px;right:48px;display:flex;justify-content:space-between;align-items:center;color:#E8A317;font-size:40px;font-weight:500}}
.bd{{position:absolute;top:500px;left:64px;right:64px}}
.fe{{text-align:center;color:#8e8e93;font-size:28px;margin-bottom:26px}}
h1{{font-size:62px;font-weight:700;letter-spacing:-.02em;margin-bottom:14px}}
.sub{{font-size:38px;color:#3a3a3c;margin-bottom:30px}}
.i{{display:flex;gap:30px;align-items:flex-start;font-size:40px;line-height:1.3;padding:13px 0}}
.k{{flex:none;width:54px;height:54px;border-radius:50%;border:3.5px solid #c7c7cc;margin-top:2px;display:flex;align-items:center;justify-content:center}}
.cur{{display:inline-block;width:4px;height:46px;background:#E8A317;vertical-align:middle;margin-left:4px}}
.tb{{position:absolute;bottom:0;left:0;right:0;height:170px;border-top:2px solid #eee;display:flex;justify-content:space-around;align-items:center;color:#E8A317;font-size:44px;padding-bottom:30px;background:#fafafa}}
.t{{position:absolute;left:60px;right:60px;text-align:center;font-weight:600;line-height:1.5;letter-spacing:-.02em;z-index:5}}.t span{{background:#fff;color:#111;padding:.14em .4em .18em;border-radius:.28em;-webkit-box-decoration-break:clone;box-decoration-break:clone;box-shadow:0 6px 30px #0003}}
</style>
<div class=st><span>8:12</span><span style="font-size:32px">5G · 64 %</span></div>
<div class=nv><span>‹ Notas</span><span style="display:flex;gap:44px"><span>⇪</span><span>···</span></span></div>
<div class=bd><div class=fe>28 de diciembre de 2026, 8:12</div>
<h1>Vender el piso 🏠</h1><div class=sub>Antes de llamar a ninguna agencia:</div>
{''.join(item(h, t) for h, t in items)}
</div>
<div class=tb><span>☰</span><span>◎</span><span>✎</span></div>
<div class=t style="top:262px;font-size:54px;background:#0000"><span>Lo que apunta un propietario<br>antes de elegir agencia.</span></div>
<div class=t style="top:1440px;font-size:62px"><span>¿Tu web le contesta?</span></div>'''

# 2 · la oferta: el papel de la calle, pegado en una pared de ladrillo
lad = ''.join(f"<rect x='{c*180-(90 if r%2 else 0)+4}' y='{r*64+4}' width='172' height='56' rx='4' fill='%23{random.choice(['a8603f','9d573a','b06a47','94502f','a65c3a','8c4a31'])}'/>" for r in range(31) for c in range(8))
pared = f"url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1980'><rect width='1080' height='1980' fill='%23b9a894'/>{lad}</svg>\")"
tir = ''.join(f'<div style="flex:1;border-left:{"0" if i==0 else "3px dashed #b9b4a6"};height:140px;{"visibility:hidden" if i in (2,5) else "background:#fffdf6"};{"transform:rotate(-4deg);transform-origin:top" if i==3 else ""};display:flex;align-items:center;justify-content:center"><b style="writing-mode:vertical-rl;font-size:34px;color:#0A22F1">PISOS</b></div>' for i in range(7))
oferta = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Poppins;letter-spacing:-.02em;background:{pared}}}.a{{position:absolute}}
.n{{display:inline-block;font-weight:700;font-size:44px;padding:6px 26px;border-radius:12px;letter-spacing:0}}.h{{font-weight:700;line-height:1.08}}</style>
<div class=a style="inset:0;background:radial-gradient(circle at 60% 35%,#fff2 0,#0000 40%,#0008 100%)"></div>
<div class=a style="top:262px;left:100px;width:880px;transform:rotate(1.5deg);filter:drop-shadow(0 26px 26px #0008)"><div style="background:#fffdf6;padding:56px 60px 40px;color:#151515">
<div style="display:flex;justify-content:space-between;align-items:center"><span class=n style="background:#0A22F1;color:#fff">NUEVO</span><span style="font-size:30px;font-weight:600;color:#555">Para inmobiliarias</span></div>
<div class=h style="font-size:72px;margin-top:34px">Te diseñamos</div><div class=h style="font-size:166px;line-height:1;color:#0A22F1;letter-spacing:-.05em">GRATIS</div>
<div class=h style="font-size:62px;margin-top:8px">la página para captar pisos en tu barrio</div>
<div style="font-size:34px;font-weight:500;line-height:1.35;color:#333;margin-top:30px">La que el dueño encuentra antes de llamar: tus ventas en su calle, cuánto vale su piso y WhatsApp que contesta.</div>
<div style="background:#FFD84D;border-radius:16px;padding:20px 26px;font-size:30px;line-height:1.32;margin-top:30px;transform:rotate(-1deg)"><b>🎁 Regalo de Reyes, hasta el 6 de enero:</b> te decimos también cómo sale tu agencia en Google y en ChatGPT.</div>
</div><div style="display:flex;border-top:3px dashed #b9b4a6">{tir}</div></div>
<div class=a style="top:234px;left:440px;width:240px;height:72px;background:#e9dfae;opacity:.9;transform:rotate(-2deg)"></div>
<div class=a style="top:1395px;left:90px;right:90px;background:#0A22F1;color:#fff;border-radius:26px;padding:28px 36px;box-shadow:0 18px 50px #0009;display:flex;align-items:center;justify-content:space-between;gap:20px">
<div><img src="{logo}" style="height:38px;display:block;margin-bottom:10px"><span style="font-size:30px;font-weight:500;line-height:1.25;display:block">Hacemos webs para inmobiliarias</span></div>
<b style="font-size:44px;background:#fff;color:#0A22F1;border-radius:60px;padding:12px 28px;white-space:nowrap">Responde PISOS</b></div>'''

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1920})
    for n, h in (('1', nota), ('2', oferta)):
        g.set_content(h); g.wait_for_timeout(500); g.screenshot(path=D + n + '.jpg', type='jpeg', quality=93)
    b.close()
