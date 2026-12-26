"""Historias del 26-12-2026: los buzones. No quedaban fotos sin usar, así que la 1 es una captura inventada
del grupo de WhatsApp de un portal (con la «foto» de los buzones dibujada en SVG) y la 2 la oferta con el papel
de la calle pegado en el panel de buzones. python3 2026-12-26.py"""
import base64, os, math, random
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
D = R + '../2026-12-26-los-buzones/'; os.makedirs(D, exist_ok=True)
b64 = lambda b: base64.b64encode(b).decode()
logo = 'data:image/png;base64,' + b64(open(R + '../../assets/logo-blanco.png', 'rb').read())
random.seed(7)

# «foto» de los buzones, dibujada: panel metálico con papeles de agencias asomando
COL = ['#e63946', '#ffd166', '#06d6a0', '#ffffff', '#f4a261', '#8ecae6', '#ffffff', '#ef476f', '#fefae0', '#a7c957']
def buzones(w, h, papeles=True):
    o = f'<svg width={w} height={h} viewBox="0 0 600 460" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id=m x1=0 x2=1><stop offset=0 stop-color="#9aa0a6"/><stop offset=.5 stop-color="#c9ced3"/><stop offset=1 stop-color="#8d939a"/></linearGradient>' \
        '<linearGradient id=l x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#fff6"/><stop offset=1 stop-color="#0003"/></linearGradient></defs>' \
        '<rect width=600 height=460 fill="#6b6258"/><rect x=20 y=10 width=560 height=440 rx=6 fill="#5a554f"/>'
    k = 0
    for r in range(3):
        for c in range(4):
            x, y = 34 + c * 136, 24 + r * 140
            o += f'<rect x={x} y={y} width=124 height=128 rx=4 fill="url(#m)"/><rect x={x+14} y={y+22} width=96 height=12 rx=6 fill="#2b2b2b"/>' \
                 f'<rect x={x+40} y={y+88} width=44 height=18 rx=2 fill="#f3efe4"/><text x={x+62} y={y+101} text-anchor=middle font-family=Inter font-size=11 fill="#555">{r+1}º{"ABCD"[c]}</text>'
            if papeles:
                for j in range(random.choice([2, 3, 3, 4])):
                    cl = COL[k % len(COL)]; k += 1
                    a = random.uniform(-28, 28); dx = random.uniform(-26, 26)
                    o += f'<g transform="translate({x+62+dx} {y+26}) rotate({a:.0f})"><rect x=-34 y=-46 width=68 height=50 fill="{cl}" stroke="#0002"/>' \
                         f'<rect x=-26 y=-38 width=40 height=6 fill="#0004"/><rect x=-26 y=-28 width=30 height=4 fill="#0003"/></g>'
            o += f'<rect x={x} y={y} width=124 height=128 rx=4 fill="url(#l)" opacity=.5 />'
    if papeles:  # papeles caídos al suelo
        for j in range(5):
            o += f'<g transform="translate({90+j*105} 448) rotate({random.uniform(-40,40):.0f})"><rect x=-40 y=-26 width=80 height=52 fill="{COL[(j*3)%len(COL)]}" stroke="#0002"/></g>'
    return o + '<rect width=600 height=460 fill="url(#l)" opacity=.25 /></svg>'

def burbuja(quien, color, txt, hora, extra=''):
    return f'''<div class=b><div class=q style="color:{color}">{quien}</div>{extra}<div class=x>{txt}<span class=h>{hora}</span></div></div>'''

chat = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;font-family:Inter;background:#0b141a;color:#e9edef;position:relative}}
.top{{position:absolute;top:0;left:0;right:0;height:330px;background:#1f2c34;padding:180px 40px 0;display:flex;align-items:center;gap:26px}}
.av{{width:92px;height:92px;border-radius:50%;background:#2a3942;display:flex;align-items:center;justify-content:center;font-size:48px}}
.top b{{font-size:40px;font-weight:600;display:block}}.top i{{font-style:normal;font-size:28px;color:#8696a0}}
.wall{{position:absolute;top:330px;left:0;right:0;bottom:0;background:#0b141a;background-image:radial-gradient(#ffffff08 2px,transparent 2px);background-size:46px 46px}}
.msgs{{position:absolute;left:34px;right:34px;top:356px;display:flex;flex-direction:column;gap:14px}}
.b{{background:#202c33;border-radius:0 22px 22px 22px;padding:16px 22px 14px;max-width:820px;align-self:flex-start;position:relative}}
.q{{font-size:28px;font-weight:600;margin-bottom:6px}}.x{{font-size:35px;line-height:1.34}}
.h{{float:right;font-size:22px;color:#8696a0;margin:18px 0 -6px 22px}}
.day{{align-self:center;background:#182229;color:#8696a0;font-size:26px;padding:10px 24px;border-radius:14px;margin-bottom:6px}}
.ph{{border-radius:14px;overflow:hidden;margin:6px 0 10px;width:700px;height:380px}}
.t{{position:absolute;left:60px;right:60px;text-align:center;font-weight:600;line-height:1.5;letter-spacing:-.02em;z-index:5}}.t span{{background:#fff;color:#111;padding:.14em .4em .18em;border-radius:.28em;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
.inp{{position:absolute;left:24px;right:24px;bottom:40px;height:100px;display:flex;gap:16px}}.inp div{{flex:1;background:#2a3942;border-radius:50px;padding:30px 36px;font-size:32px;color:#8696a0}}.inp span{{width:100px;height:100px;border-radius:50%;background:#00a884;display:flex;align-items:center;justify-content:center;font-size:44px}}
</style>
<div class=wall></div>
<div class=top><span style="font-size:44px;color:#aebac1">←</span><div class=av>🏠</div><div><b>Vecinos portal 14</b><i>Rosa, Julián, Pilar, Andrés, tú</i></div></div>
<div class=msgs>
<div class=day>HOY</div>
{burbuja('Rosa 2ºA', '#ff8a65', 'Esto es lo de hoy. Otra vez 😩', '10:12', f'<div class=ph>{buzones(700, 380)}</div>')}
{burbuja('Julián 4ºC', '#53bdeb', 'Y todos dicen «tenemos compradores en su zona»', '10:14')}
{burbuja('Pilar 1ºB', '#d4a5ff', 'Yo vendo en primavera y no sé a cuál llamar', '10:21')}
{burbuja('Pilar 1ºB', '#d4a5ff', 'Miraré en internet cuál conoce el barrio', '10:22')}
</div>
<div class=inp><div>Mensaje</div><span>🎤</span></div>
<div class=t style="top:1436px;font-size:50px"><span>Tu papel estaba en ese buzón.<br>¿Qué encuentra Pilar al buscarte?</span></div>'''

# 2 · la oferta: el papel de la calle, pegado en el panel de buzones
tir = ''.join(f'<div style="flex:1;border-left:{"0" if i==0 else "3px dashed #b9b4a6"};height:150px;{"visibility:hidden" if i in (1,4) else "background:#fffdf6"};{"transform:rotate(3deg);transform-origin:top" if i==5 else ""};display:flex;align-items:center;justify-content:center"><b style="writing-mode:vertical-rl;font-size:36px;color:#0A22F1">PISOS</b></div>' for i in range(7))
oferta = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Poppins;letter-spacing:-.02em;background:#5a554f}}.a{{position:absolute}}
.n{{display:inline-block;font-weight:700;font-size:44px;padding:6px 26px;border-radius:12px;letter-spacing:0}}.h{{font-weight:700;line-height:1.1}}</style>
<div class=a style="inset:-40px;filter:blur(3px) brightness(.62)">{buzones(1160, 2000)}</div>
<div class=a style="inset:0;background:radial-gradient(circle at 50% 42%,#0000 0,#0000 35%,#000a)"></div>
<div class=a style="top:268px;left:100px;width:880px;transform:rotate(-2deg);filter:drop-shadow(0 26px 26px #000a)"><div style="background:#fffdf6;padding:62px 62px 44px;color:#151515">
<div style="display:flex;justify-content:space-between;align-items:center"><span class=n style="background:#0A22F1;color:#fff">NUEVO</span><span style="font-size:30px;font-weight:600;color:#666">Para inmobiliarias</span></div>
<div class=h style="font-size:54px;margin-top:28px;color:#555">Este papel no va al buzón.</div>
<div class=h style="font-size:72px;margin-top:8px">Te diseñamos</div>
<div class=h style="font-size:176px;line-height:1.02;color:#0A22F1;letter-spacing:-.05em">GRATIS</div>
<div class=h style="font-size:62px;margin-top:6px">la página para captar pisos en tu barrio</div>
<div style="margin-top:34px;background:#FFD84D;border-radius:16px;padding:20px 26px;font-size:32px;line-height:1.32;font-weight:500"><b>Regalo de Reyes, hasta el 6 de enero:</b> te decimos también cómo sale tu agencia en Google y en ChatGPT.</div>
</div><div style="display:flex;border-top:3px dashed #b9b4a6">{tir}</div></div>
<div class=a style="top:232px;left:410px;width:250px;height:74px;background:#e9dfae;opacity:.9;transform:rotate(1.5deg)"></div>
<div class=a style="top:1350px;left:110px;right:110px;background:#0A22F1;color:#fff;border-radius:26px;padding:30px 40px;box-shadow:0 18px 50px #0009;display:flex;align-items:center;justify-content:space-between">
<div><img src="{logo}" style="height:40px;display:block;margin-bottom:12px"><span style="font-size:32px;font-weight:500">Hacemos webs para inmobiliarias</span></div>
<b style="font-size:46px;background:#fff;color:#0A22F1;border-radius:60px;padding:12px 30px;white-space:nowrap">Responde PISOS</b></div>'''

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1920})
    for n, h in (('1', chat), ('2', oferta)):
        g.set_content(h); g.wait_for_timeout(500); g.screenshot(path=D + n + '.jpg', type='jpeg', quality=93)
    b.close()
