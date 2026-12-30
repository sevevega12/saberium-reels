"""Historias del 30-12-2026: «Mañana. Otra vez mañana». No quedan fotos sin usar, así que la 1 es una captura
inventada de una app de recordatorios (sin marca, modo oscuro): la lista «Llamar» de un agente a medianoche,
todo vencido y pospuesto. La 2, la oferta con el papel de la calle pegado en una persiana metálica de noche.
python3 2026-12-30.py"""
import base64, os
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
D = R + '../2026-12-30-otra-vez-manana/'; os.makedirs(D, exist_ok=True)
b64 = lambda b: base64.b64encode(b).decode()
logo = 'data:image/png;base64,' + b64(open(R + '../../assets/logo-blanco.png', 'rb').read())
N = '#FF9F0A'  # naranja de la lista

items = [
    ('Marta, la del 3º B de Ferraz', 'Mañana, 10:00', 'Pospuesto 4 veces'),
    ('Luis, el piso de su madre', 'Mañana, 10:30', 'Pospuesto 3 veces'),
    ('Los del ático de la calle Toledo', 'Mañana', 'Pospuesto 6 veces'),
    ('Señora del bajo con patio', 'Mañana', 'Pospuesto 2 veces'),
    ('El que dijo «en enero lo hablamos»', 'Mañana', 'Pospuesto 9 veces'),
]
def item(t, f, p):
    return f'''<div class=i><div class=k></div><div style="flex:1;border-bottom:2px solid #2c2c2e;padding-bottom:22px">
<div>{t}</div><div class=f><span style="color:{N}">{f}</span> · <span>↻ {p}</span></div></div></div>'''

lista = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;font-family:Inter;background:#000;color:#f2f2f7;position:relative}}
.st{{position:absolute;top:0;left:0;right:0;height:120px;display:flex;justify-content:space-between;align-items:center;padding:30px 64px 0;font-weight:600;font-size:38px}}
.nv{{position:absolute;top:130px;left:40px;right:48px;display:flex;justify-content:space-between;align-items:center;color:{N};font-size:40px;font-weight:500}}
.bd{{position:absolute;top:470px;left:64px;right:64px}}
h1{{font-size:78px;font-weight:800;color:{N};letter-spacing:-.02em;display:flex;justify-content:space-between;align-items:baseline;margin-bottom:26px}}
.i{{display:flex;gap:30px;align-items:flex-start;font-size:41px;line-height:1.28;padding:22px 0 0}}
.k{{flex:none;width:56px;height:56px;border-radius:50%;border:3.5px solid #48484a;margin-top:0}}
.f{{font-size:30px;color:#8e8e93;margin-top:8px}}
.nu{{position:absolute;top:1640px;left:64px;color:{N};font-size:40px;font-weight:600;display:flex;gap:22px;align-items:center}}
.t{{position:absolute;left:60px;right:60px;text-align:center;font-weight:600;line-height:1.5;letter-spacing:-.02em;z-index:5}}.t span{{background:#fff;color:#111;padding:.14em .4em .18em;border-radius:.28em;-webkit-box-decoration-break:clone;box-decoration-break:clone;box-shadow:0 6px 30px #0006}}
</style>
<div class=st><span>23:48</span><span style="font-size:32px">5G · 11 %</span></div>
<div class=nv><span>‹ Listas</span><span>···</span></div>
<div class=bd><h1><span>Llamar</span><span style="font-size:70px">5</span></h1>
{''.join(item(*x) for x in items)}
</div>
<div class=nu><span style="width:58px;height:58px;border-radius:50%;background:{N};color:#000;display:flex;align-items:center;justify-content:center;font-size:50px;font-weight:700">+</span>Nuevo recordatorio</div>
<div class=t style="top:262px;font-size:54px"><span>La lista de un agente<br>a medianoche.</span></div>
<div class=t style="top:1430px;font-size:66px"><span>Mañana. Otra vez mañana.</span></div>'''

# 2 · la oferta: el papel de la calle, pegado en una persiana metálica de noche, con luz de farola
tir = ''.join(f'<div style="flex:1;border-left:{"0" if i==0 else "3px dashed #b9b4a6"};height:140px;{"visibility:hidden" if i in (1,4) else "background:#fffdf6"};{"transform:rotate(5deg);transform-origin:top" if i==5 else ""};display:flex;align-items:center;justify-content:center"><b style="writing-mode:vertical-rl;font-size:34px;color:#0A22F1">PISOS</b></div>' for i in range(7))
persiana = 'repeating-linear-gradient(180deg,#5d646b 0,#7b838a 10px,#8f979e 22px,#6c737a 34px,#3c4247 40px,#5d646b 42px)'
oferta = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Poppins;letter-spacing:-.02em;background:{persiana}}}.a{{position:absolute}}
.n{{display:inline-block;font-weight:700;font-size:44px;padding:6px 26px;border-radius:12px;letter-spacing:0}}.h{{font-weight:700;line-height:1.08}}</style>
<div class=a style="inset:0;background:radial-gradient(ellipse 900px 1100px at 70% 20%,#ffb34a55 0,#0000 55%),radial-gradient(circle at 50% 40%,#0000 30%,#000c 100%)"></div>
<div class=a style="top:240px;left:96px;width:888px;transform:rotate(-1.5deg);filter:drop-shadow(0 26px 26px #000a)"><div style="background:#fffdf6;padding:52px 60px 38px;color:#151515">
<div style="display:flex;justify-content:space-between;align-items:center"><span class=n style="background:#0A22F1;color:#fff">NUEVO</span><span style="font-size:30px;font-weight:600;color:#555">Para inmobiliarias</span></div>
<div class=h style="font-size:56px;margin-top:30px;line-height:1.15">¿Y si fuera el dueño el que te escribe a ti?</div>
<div class=h style="font-size:46px;margin-top:26px;color:#333">Te diseñamos</div><div class=h style="font-size:150px;line-height:1;color:#0A22F1;letter-spacing:-.05em">GRATIS</div>
<div class=h style="font-size:52px;margin-top:6px">la página para captar pisos en tu barrio</div>
<div style="background:#FFD84D;border-radius:16px;padding:20px 26px;font-size:30px;line-height:1.32;margin-top:28px;transform:rotate(1deg)"><b>🎁 Regalo de Reyes, hasta el 6 de enero:</b> te decimos también cómo sale tu agencia en Google y en ChatGPT.</div>
</div><div style="display:flex;border-top:3px dashed #b9b4a6">{tir}</div></div>
<div class=a style="top:214px;left:150px;width:200px;height:66px;background:#e9dfae;opacity:.88;transform:rotate(-8deg)"></div>
<div class=a style="top:220px;right:140px;width:200px;height:66px;background:#e9dfae;opacity:.88;transform:rotate(6deg)"></div>
<div class=a style="top:1405px;left:90px;right:90px;background:#0A22F1;color:#fff;border-radius:26px;padding:28px 36px;box-shadow:0 18px 50px #0009;display:flex;align-items:center;justify-content:space-between;gap:20px">
<div><img src="{logo}" style="height:38px;display:block;margin-bottom:10px"><span style="font-size:30px;font-weight:500;line-height:1.25;display:block">Hacemos webs para inmobiliarias</span></div>
<b style="font-size:44px;background:#fff;color:#0A22F1;border-radius:60px;padding:12px 28px;white-space:nowrap">Responde PISOS</b></div>'''

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1920})
    for n, h in (('1', lista), ('2', oferta)):
        g.set_content(h); g.wait_for_timeout(500); g.screenshot(path=D + n + '.jpg', type='jpeg', quality=93)
    b.close()
