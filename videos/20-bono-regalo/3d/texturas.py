#!/usr/bin/env python3
"""Vídeo 20 · dibuja en HTML las texturas que usa escena.py: bono, billete, carteles, taza y
las pantallas del móvil fotograma a fotograma (los tiempos salen de out/timing.json).
    python3 texturas.py            -> work/tex/*.png y work/tex/tel/NNNN.jpg"""
import json, os, sys, math
from playwright.sync_api import sync_playwright
AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(AQ); O = V + '/work/tex'; os.makedirs(O + '/tel', exist_ok=True)
TM = json.load(open(V + '/out/timing.json'))
def W(n, w):
    return next(x for x in next(l for l in TM['lines'] if l['id'] == n)['words'] if x['w'].lower().strip('.,').startswith(w))['start']
BASE = """<style>*{margin:0;padding:0;box-sizing:border-box}body{width:%dpx;height:%dpx;overflow:hidden;font-family:Poppins;position:relative}
div,span{position:absolute;white-space:nowrap}</style>"""
def bono(bg, tx, ac, sub, s=1.0):
    """el bono regalo, 1380x1200"""
    return f"""<div style="left:0;top:0;width:1380px;height:1200px;background:{bg};transform:scale({s});transform-origin:0 0;overflow:hidden">
<div style="left:38px;top:38px;right:38px;bottom:38px;border:5px solid {ac};opacity:.55;border-radius:26px"></div>
<div style="left:92px;top:62px;font:800 330px/330px Poppins;letter-spacing:-16px;color:{tx}">Bono</div>
<div style="left:92px;top:340px;font:800 330px/330px Poppins;letter-spacing:-16px;color:{tx}">regalo</div>
<div style="left:104px;top:760px;width:1172px;height:6px;background:{ac};opacity:.8"></div>
<div style="left:104px;top:830px;font:italic 600 130px/150px Lora;color:{tx}">{sub}</div>
<div style="left:104px;top:1030px;font:700 46px/60px 'DejaVu Sans Mono';letter-spacing:8px;color:{tx};opacity:.75">PARA TI · TU CENTRO</div></div>"""
CREMA = ('linear-gradient(140deg,#fffaf0,#f3ebdb)', '#0A22F1', '#0A22F1')
NOCHE = ('linear-gradient(140deg,#16206a,#070a30)', '#f7f1e4', '#9CC8FF')
CIELO = ('linear-gradient(140deg,#c3dcff,#9CC8FF)', '#04051C', '#0A22F1')
E = lambda k: 1 if k >= 1 else (0 if k <= 0 else 1 - 2 ** (-10 * k))
io = lambda k: 0 if k <= 0 else 1 if k >= 1 else k * k * (3 - 2 * k)
# ---- pantallas 970x2070
CH = '<div style="left:345px;top:34px;width:280px;height:78px;border-radius:40px;background:#000"></div>'
def mala(t):
    tap = W(3, 'vende'); k = (t - tap) / .45; on = 0 <= k < 1; sh = math.sin((t - tap) * 42) * 16 * math.exp(-(t - tap) * 7) if t > tap else 0
    g = 1 - .0 * io((t - tap) / .3)
    return f"""<div style="left:0;top:0;width:970px;height:2070px;background:#d9d6cf"></div>
<div style="left:0;top:0;width:970px;height:330px;background:#8d877b"></div>{CH}
<div style="left:70px;top:176px;font:400 84px/110px 'DejaVu Serif';color:#efebe2">Tu centro</div>
<div style="left:70px;top:450px;font:400 138px/160px 'DejaVu Serif';color:#4a463f">Bonos<br>regalo</div>
<div style="left:70px;top:820px;width:830px;height:470px;background:linear-gradient(135deg,#bdb8ac,#a49e91);border-radius:6px"></div>
<div style="left:70px;top:980px;width:830px;text-align:center;font:400 100px/130px 'DejaVu Serif';color:#f3f0e8">sin foto</div>
<div style="left:{70+sh}px;top:1390px;width:830px;height:330px;border:7px dashed #8b8477;border-radius:14px;background:#cbc7bd"></div>
<div style="left:{70+sh}px;top:1425px;width:830px;text-align:center;font:700 108px/125px 'DejaVu Sans';color:#6f695d">Solo en<br>el local</div>
{f'<div style="left:{485-170*E(k)}px;top:{1555-170*E(k)}px;width:{340*E(k)}px;height:{340*E(k)}px;border-radius:50%;background:rgba(60,55,45,{.35*(1-k)})"></div>' if on else ''}"""
def tienda(t, hueco):
    el, pg = W(4, 'elige'), W(4, 'paga')
    # el carrusel pasa dos bonos y se queda en el bueno
    c = io((t - (el - .95)) / .42) + io((t - (el - .42)) / .46)          # 0 -> 2
    cards = [(NOCHE, 'Ritual completo'), (CIELO, 'Dos sesiones'), (CREMA, 'Una sesión')]
    h = ''
    for i, (c3, sub) in enumerate(cards):
        d = i - c; x = 485 + d * 800 - 385; sc = 1 - .10 * min(1, abs(d))
        if abs(d) > 1.6: continue
        vis = 0 if (i == 2 and hueco) else 1
        h += f'<div style="left:{x}px;top:520px;width:770px;height:670px;transform:scale({sc});border-radius:34px;overflow:hidden;opacity:{vis};box-shadow:0 34px 70px rgba(4,5,28,.35)">{bono(*c3, sub, 770/1380)}</div>'
    if hueco: h += '<div style="left:100px;top:520px;width:770px;height:670px;border-radius:34px;border:6px dashed rgba(10,34,241,.35);background:rgba(10,34,241,.05)"></div>'
    dots = ''.join(f'<div style="left:{405+i*64}px;top:1275px;width:{32}px;height:32px;border-radius:50%;background:{"#0A22F1" if round(c)==i else "#c3cbe6"}"></div>' for i in range(3))
    pr = t - pg; dn = .045 * math.sin(min(1, max(0, (pr + .08) / .26)) * math.pi); ok = E((pr - .06) / .32)
    bt = f"""<div style="left:100px;top:1440px;width:770px;height:260px;border-radius:130px;transform:scale({1-dn});background:{'#0A22F1'};box-shadow:0 30px 70px rgba(10,34,241,.5);overflow:hidden">
<div style="left:0;width:770px;top:{-260*ok}px;height:260px;text-align:center;font:700 124px/262px Poppins;color:#fff">Pagar</div>
<div style="left:0;width:770px;top:{260-260*ok}px;height:260px;background:#9CC8FF"></div>
<svg style="position:absolute;left:95px;top:{60+260-260*ok}px" width="150" height="140" viewBox="0 0 150 140"><path d="M20 72 L60 112 L132 28" fill="none" stroke="#04051C" stroke-width="24" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="180" stroke-dashoffset="{180-180*E((pr-.14)/.34)}"/></svg>
<div style="left:265px;top:{260-260*ok}px;font:700 112px/262px Poppins;color:#04051C">Pagado</div></div>"""
    cab = io((t - el - .20) / .28)                                   # el título se aparta cuando el bono sale
    return f"""<div style="left:0;top:0;width:970px;height:2070px;background:linear-gradient(180deg,#ffffff,#e6edff)"></div>{CH}
<div style="left:0;width:970px;text-align:center;opacity:{1-cab};top:{190-60*cab}px;font:800 128px/150px Poppins;letter-spacing:-5px;color:#04051C">Elige tu bono</div>
<div style="left:0;width:970px;text-align:center;opacity:{1-cab};top:{345-60*cab}px;font:italic 600 76px/100px Lora;color:#0A22F1">en tu web</div>{h}{dots}{bt}"""
def main():
    solo = sys.argv[1] if len(sys.argv) > 1 else ''
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--force-color-profile=srgb'])
        pg = b.new_page()
        def foto(n, w, h, html, tr=False):
            pg.set_viewport_size({'width': w, 'height': h}); pg.set_content(BASE % (w, h) + html)
            kw = dict(type='jpeg', quality=93) if n.endswith('jpg') else dict(omit_background=tr)
            pg.screenshot(path=f'{O}/{n}', **kw)
        if solo != 'tel':
            foto('bono.png', 1380, 1200, bono(*CREMA, 'Una sesión'))
            foto('cerrado.png', 1400, 570, '<div style="inset:0;background:linear-gradient(160deg,#f8f2e6,#e9dfcc)"></div><div style="left:34px;top:34px;right:34px;bottom:34px;border:10px solid #10163F;border-radius:40px"></div><div style="left:0;width:1400px;text-align:center;top:0;font:800 250px/590px Poppins;letter-spacing:-4px;color:#10163F">CERRADO</div>')
            foto('hora.png', 1400, 380, '<div style="inset:0;background:linear-gradient(160deg,#1a2fff,#0718b8)"></div><div style="left:0;width:1400px;text-align:center;top:0;font:700 158px/390px Poppins;letter-spacing:-2px;color:#fff">Domingo, 22:04</div>')
            foto('billete.png', 1800, 1100, """<div style="inset:0;background:linear-gradient(140deg,#cfe3ff,#9CC8FF)"></div><div style="left:0;top:0;width:1800px;height:200px;background:#0A22F1"></div>
<div style="left:90px;top:0;font:700 74px/204px 'DejaVu Sans Mono';letter-spacing:12px;color:#fff">BILLETE DE TREN</div><div style="right:90px;top:0;font:700 74px/204px 'DejaVu Sans Mono';color:#fff">IDA</div>
<div style="left:84px;top:232px;font:800 285px/330px Poppins;letter-spacing:-10px;color:#04051C">Valencia</div>
<div style="left:84px;top:640px;font:800 285px/330px Poppins;letter-spacing:-10px;color:#04051C">Bilbao</div>
<div style="left:100px;top:598px;width:1600px;height:0;border-top:14px dotted #0A22F1"></div>
<svg style="position:absolute;left:1290px;top:690px" width="400" height="230" viewBox="0 0 400 230"><path d="M20 115H360M260 25l100 90-100 90" fill="none" stroke="#0A22F1" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div style="left:96px;top:985px;font:700 54px/70px 'DejaVu Sans Mono';letter-spacing:5px;color:#04051C;opacity:.7">COCHE 4 · PLAZA 12B</div>""")
            # taza: jersey de punto navideño (inventado)
            r = 'repeating-linear-gradient(90deg'
            rows = ''
            for y, pat in ((60, 0), (230, 1), (560, 0)):
                for i in range(24):
                    x = i * 100
                    rows += f'<div style="left:{x+30}px;top:{y+20}px;width:44px;height:44px;background:#f4ead8;transform:rotate(45deg)"></div>' if pat == 0 else f'<svg style="position:absolute;left:{i*200}px;top:{y}px" width="200" height="270" viewBox="0 0 200 270"><path d="M100 20L160 110H130L180 190H112V240H88V190H20L70 110H40Z" fill="#f4ead8"/></svg>'
            foto('taza.png', 2400, 720, f'<div style="inset:0;background:#8e1f2b"></div><div style="left:0;top:26px;width:2400px;height:14px;background:#f4ead8"></div><div style="left:0;top:680px;width:2400px;height:14px;background:#f4ead8"></div>{rows}')
        if solo != 'base':
            pg.set_viewport_size({'width': 970, 'height': 2070})
            el = W(4, 'elige')
            for f in list(range(int((W(3, 'si') - .7) * 30), int((W(3, 'acaba') + .8) * 30))):
                foto(f'tel/{f:04d}.jpg', 970, 2070, mala(f / 30))
            for f in list(range(int((W(4, 'con') - .8) * 30), int((W(4, 'y') + .9) * 30))):
                t = f / 30; foto(f'tel/{f:04d}.jpg', 970, 2070, tienda(t, t > el + .26))
        b.close()
main()
