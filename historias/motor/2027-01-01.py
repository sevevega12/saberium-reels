"""Historias del 01-01-2027: «En enero se deciden muchas mudanzas». No quedan fotos sin usar, así que la 1 es una
captura inventada de un chat de pareja en una app de mensajes sin marca, en modo claro y violeta, la mañana de Año
Nuevo: Dani manda una foto de la calle vacía (dibujada en SVG) y quedan en vender el piso y llamar «a la que salga
mejor». La 2, la oferta con la página en el móvil («¿Vendes para mudarte?», Carabanchel) sobre el chat desenfocado
en azul noche, con el regalo de Reyes. python3 2027-01-01.py"""
import base64, os, math
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
D = R + '../2027-01-01-mudanzas-de-enero/'; os.makedirs(D, exist_ok=True)
b64 = lambda b: base64.b64encode(b).decode()
logo = 'data:image/png;base64,' + b64(open(R + '../../assets/logo-blanco.png', 'rb').read())
VI = '#6E56CF'  # violeta de la app inventada

# «foto» de la calle vacía a primera hora, dibujada: cielo pálido, fachadas, sol bajo y serpentinas en la acera
def calle(w, h):
    o = f'''<svg width={w} height={h} viewBox="0 0 640 380" preserveAspectRatio="xMidYMid slice"><defs>
<linearGradient id=c x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#cfd9ea"/><stop offset=.7 stop-color="#f6dcc2"/><stop offset=1 stop-color="#ffd9a8"/></linearGradient>
<linearGradient id=s x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#9a958f"/><stop offset=1 stop-color="#6f6a66"/></linearGradient>
<linearGradient id=f x1=0 y1=0 x2=1 y2=0><stop offset=0 stop-color="#0000"/><stop offset=.5 stop-color="#ffe6b855"/><stop offset=1 stop-color="#0000"/></linearGradient></defs>
<rect width=640 height=380 fill="url(#c)"/><circle cx=330 cy=205 r=34 fill="#fff3d6"/>'''
    # fachadas a los dos lados, en perspectiva hacia el fondo
    o += '<path d="M0 0H150L260 160V250L0 330Z" fill="#c9a98f"/><path d="M640 0H490L390 160V250L640 330Z" fill="#b89a86"/>'
    o += '<path d="M260 160L300 180V238L260 250Z" fill="#d8bfa8"/><path d="M390 160L352 180V238L390 250Z" fill="#c8ae9a"/>'
    for i in range(4):  # balcones y ventanas izquierda
        y = 30 + i * 70; k = 1 - i * .12
        o += f'<path d="M{18+i*4} {y}h{70*k:.0f}v{44*k:.0f}h-{70*k:.0f}z" fill="#5d5550" opacity=.8 /><path d="M{100+i*30} {y+20+i*8}h{38*k:.0f}v{30*k:.0f}h-{38*k:.0f}z" fill="#5d5550" opacity=.7 />'
        o += f'<path d="M{10+i*4} {y+44*k+4:.0f}h{86*k:.0f}" stroke="#3b3532" stroke-width=3 />'
        o += f'<path d="M{622-i*4} {y}h-{70*k:.0f}v{44*k:.0f}h{70*k:.0f}z" fill="#574f4b" opacity=.8 /><path d="M{540-i*30} {y+20+i*8}h-{38*k:.0f}v{30*k:.0f}h{38*k:.0f}z" fill="#574f4b" opacity=.7 />'
    o += '<path d="M0 330L260 250H390L640 330V380H0Z" fill="url(#s)"/><path d="M300 252H350L420 380H230Z" fill="#8a847e"/>'
    o += '<path d="M323 262h4v10h-4zM321 290h8v16h-8zM318 330h14v26h-14z" fill="#e8e2d8"/>'
    # serpentinas y confeti de la noche anterior
    for x, y, c, a in [(120, 350, '#e85d75', 20), (470, 345, '#f2c14e', -30), (200, 366, '#5fb3a1', 60), (540, 362, '#e85d75', -10), (80, 372, '#f2c14e', 40), (400, 370, '#7b8cde', 15)]:
        o += f'<path d="M{x} {y}q10 -8 20 0t20 0t20 0" stroke="{c}" stroke-width=3 fill=none transform="rotate({a} {x} {y})"/>'
    for i in range(26):
        x = (i * 97) % 600 + 20; y = 335 + (i * 37) % 42
        o += f'<rect x={x} y={y} width=5 height=3 fill="{["#e85d75","#f2c14e","#5fb3a1","#7b8cde"][i%4]}" transform="rotate({i*23} {x} {y})"/>'
    o += '<rect width=640 height=380 fill="url(#f)"/></svg>'
    return o

def el(txt, hora, extra=''):
    return f'<div class="b l">{extra}<div class=x>{txt}<span class=h>{hora}</span></div></div>'
def yo(txt, hora):
    return f'<div class="b r"><div class=x>{txt}<span class=h>{hora} ✓✓</span></div></div>'

chat = f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;font-family:Inter;background:#f4f2f8;color:#1b1a1f;position:relative}}
.st{{position:absolute;top:0;left:0;right:0;height:110px;display:flex;justify-content:space-between;align-items:center;padding:28px 64px 0;font-weight:600;font-size:36px;z-index:3}}
.top{{position:absolute;top:0;left:0;right:0;height:300px;background:#fff;padding:150px 40px 0;display:flex;align-items:center;gap:24px;border-bottom:2px solid #e8e5ee;z-index:2}}
.av{{width:96px;height:96px;border-radius:50%;background:#e6a23c;color:#fff;display:flex;align-items:center;justify-content:center;font-size:46px;font-weight:700}}
.top b{{font-size:42px;font-weight:700;display:block}}.top i{{font-style:normal;font-size:28px;color:{VI}}}
.msgs{{position:absolute;left:36px;right:36px;top:330px;display:flex;flex-direction:column;gap:12px}}
.b{{border-radius:30px;padding:16px 24px 14px;max-width:800px;position:relative}}
.b.l{{background:#fff;align-self:flex-start;border-bottom-left-radius:8px;box-shadow:0 2px 0 #e4e0ec}}.b.r{{background:{VI};color:#fff;align-self:flex-end;border-bottom-right-radius:8px}}
.x{{font-size:36px;line-height:1.32}}.h{{display:inline-block;font-size:22px;opacity:.55;margin-left:18px;vertical-align:-2px;white-space:nowrap}}
.day{{align-self:center;background:#e7e3ef;color:#6b6676;font-size:25px;font-weight:600;padding:9px 24px;border-radius:20px;margin-bottom:4px}}
.ph{{border-radius:22px;overflow:hidden;margin:0 -12px 12px;width:660px;height:320px}}
.t{{position:absolute;left:60px;right:60px;text-align:center;font-weight:600;line-height:1.5;letter-spacing:-.02em;z-index:5}}.t span{{background:#fff;color:#111;padding:.14em .4em .18em;border-radius:.28em;-webkit-box-decoration-break:clone;box-decoration-break:clone;box-shadow:0 6px 34px #0003}}
.inp{{position:absolute;left:28px;right:28px;bottom:44px;height:100px;display:flex;gap:16px;align-items:center}}.inp div{{flex:1;background:#fff;border:2px solid #e2deea;border-radius:50px;padding:28px 36px;font-size:32px;color:#9d98a8}}.inp span{{width:100px;height:100px;border-radius:50%;background:{VI};color:#fff;display:flex;align-items:center;justify-content:center;font-size:44px}}
</style>
<div class=st><span>10:51</span><span style="font-size:30px">5G · 41 %</span></div>
<div class=top><span style="font-size:46px;color:{VI}">‹</span><div class=av>D</div><div><b>Dani</b><i>en línea</i></div></div>
<div class=msgs>
<div class=day>1 DE ENERO</div>
{el('Ni un alma en la calle 😴', '10:41', f'<div class=ph>{calle(660, 320)}</div>')}
{el('Lo de las uvas… ¿iba en serio?', '10:42')}
{yo('¿Lo de vender el piso? Sí. Con la niña ya no cabemos', '10:44')}
{el('Vale. Pues a buscar agencia', '10:46')}
{yo('¿Cuál?', '10:47')}
{el('Ni idea. La que salga mejor en Google 🤷', '10:49')}
</div>
<div class=inp><div>Mensaje</div><span>➤</span></div>
<div class=t style="top:__T1__px;font-size:56px"><span>En enero se deciden<br>muchas mudanzas.</span></div>
<div class=t style="top:__T2__px;font-size:56px"><span>Cuando busque,<br>¿saldrá la tuya?</span></div>'''

def oferta(fondo):
    chips = ''.join(f'<span style="border:2px solid {"#0A22F1" if i == 0 else "#cfd3dd"};background:{"#e8ecff" if i == 0 else "#fff"};color:{"#0A22F1" if i == 0 else "#333"};border-radius:30px;padding:9px 18px;font-weight:600">{t}</span>' for i, t in enumerate(('Este invierno', 'En primavera', 'Aún no')))
    pagina = f'''<div class=a style="top:640px;left:250px;width:580px;height:900px;background:#fff;border:14px solid #111;border-radius:72px;overflow:hidden;transform:rotate(3deg) scale(.84);transform-origin:50% 0;box-shadow:0 50px 90px #000b;color:#151515">
<div style="padding:30px 40px 0;display:flex;justify-content:space-between;font-weight:600;font-size:24px;font-family:Inter"><span>10:52</span><span>▮▮▮</span></div>
<div style="padding:18px 40px 14px;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:28px"><span>Tu Inmobiliaria</span><span style="font-size:34px">≡</span></div>
<div style="padding:10px 40px 0"><div class=h style="font-size:41px">¿Vendes para mudarte en Carabanchel?</div>
<div style="font-size:25px;color:#555;margin:10px 0 18px;line-height:1.3">Te decimos cuánto vale tu piso antes de que busques el nuevo.</div>
<div style="font-family:Inter;border:2px solid #cfd3dd;border-radius:14px;padding:18px 20px;font-size:25px;color:#8a90a0">Calle y número</div>
<div style="font-family:Inter;font-size:23px;font-weight:700;color:#0A22F1;letter-spacing:.06em;margin:22px 0 12px">¿CUÁNDO TE MUDAS?</div>
<div style="display:flex;flex-wrap:wrap;gap:10px;font-family:Inter;font-size:23px">{chips}</div>
<div style="background:#0A22F1;color:#fff;border-radius:14px;padding:18px;text-align:center;font-weight:600;font-size:27px;margin-top:24px">Saber cuánto vale</div>
<div style="font-family:Inter;font-size:19px;color:#999;margin-top:10px;text-align:center">Ejemplo de diseño</div></div></div>'''
    estrella = 'M' + ' L'.join(f'{(150 if i%2 else 130)*math.cos(i*math.pi/16):.1f} {(150 if i%2 else 130)*math.sin(i*math.pi/16):.1f}' for i in range(32)) + 'Z'
    return f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Poppins;letter-spacing:-.02em;background:#0b1446}}.a{{position:absolute}}
.n{{display:inline-block;font-weight:700;font-size:42px;padding:6px 26px;border-radius:12px;letter-spacing:0}}.h{{font-weight:700;line-height:1.1}}</style>
<img class=a src="data:image/jpeg;base64,{fondo}" style="inset:-40px;width:1160px;height:2000px;filter:blur(9px) brightness(.55) saturate(.5)">
<div class=a style="inset:0;background:linear-gradient(#0b1446f0,#0b1446a0 40%,#0b1446cc 75%,#0b1446f4)"></div>
<div class=a style="top:250px;left:80px;right:80px;color:#fff;text-align:center"><span class=n style="background:#FFD84D;color:#111">NUEVO</span>
<div class=h style="font-size:58px;margin-top:22px">Te diseñamos la página para captar pisos en tu barrio</div>
<div style="font-size:34px;font-weight:500;color:#dfe4ff;margin-top:18px;line-height:1.3">Para que «la que salga mejor» sea la tuya.</div></div>
{pagina}
<svg class=a style="top:610px;left:40px;transform:rotate(-12deg)" width=300 height=300 viewBox="-155 -155 310 310"><path d="{estrella}" fill="#FFD84D"/><text text-anchor=middle y=20 font-family=Poppins font-weight=700 font-size=58 fill=#111>GRATIS</text></svg>
<div class=a style="top:1300px;left:90px;right:90px;background:#0A22F1;color:#fff;border-radius:26px;padding:28px 36px;box-shadow:0 18px 50px #0009">
<div style="display:flex;align-items:center;justify-content:space-between;gap:20px"><div><img src="{logo}" style="height:38px;display:block;margin-bottom:10px"><span style="font-size:30px;font-weight:500;line-height:1.25;display:block">Hacemos webs para inmobiliarias</span></div>
<b style="font-size:44px;background:#fff;color:#0A22F1;border-radius:60px;padding:12px 28px;white-space:nowrap">Responde PISOS</b></div>
<div style="font-size:25px;line-height:1.3;margin-top:16px;color:#dfe4ff">🎁 <b style="color:#FFD84D">Regalo de Reyes, hasta el 6 de enero:</b> te decimos también cómo sale tu agencia en Google y en ChatGPT.</div></div>'''

T1, T2 = int(os.environ.get('T1', 430)), int(os.environ.get('T2', 1360))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1920})
    g.set_content(chat.replace('__T1__', str(T1)).replace('__T2__', str(T2))); g.wait_for_timeout(500)
    print('fin de los mensajes:', g.evaluate("document.querySelector('.msgs').getBoundingClientRect().bottom"))
    g.screenshot(path=D + '1.jpg', type='jpeg', quality=93)
    g.set_content(oferta(b64(open(D + '1.jpg', 'rb').read()))); g.wait_for_timeout(500); g.screenshot(path=D + '2.jpg', type='jpeg', quality=93)
    b.close()
