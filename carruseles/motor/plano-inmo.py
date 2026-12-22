"""Carrusel plano para inmobiliarias, sin 3D. python3 plano-inmo.py CARPETA"""
import sys, base64, os
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
logo = base64.b64encode(open(R + '../../assets/logo-blanco.png', 'rb').read()).decode()
CSS = '''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#fff;color:#04051C;font-family:Poppins;overflow:hidden;position:relative}
.p{position:absolute;inset:84px 84px 150px}h1{font-weight:700;letter-spacing:-.035em;line-height:1.06;font-size:92px}
mark{background:none;color:#0A22F1}
p{font-size:42px;line-height:1.4;margin-top:32px}.n{font-weight:700;font-size:42px;margin-bottom:22px}
.v{position:absolute;left:0;right:0;bottom:0;background:#EEF2FF;border-radius:14px;padding:44px}
.f{position:absolute;left:84px;right:84px;bottom:56px;display:flex;justify-content:space-between;font-size:28px;font-weight:500}
.menu{display:flex;justify-content:space-between;font-size:38px;font-weight:500}.btn{background:#04051C;color:#fff;font-weight:600;font-size:36px;padding:26px 36px;border-radius:10px;text-align:center}
.in{background:#fff;border:2px solid #9aa1bd;border-radius:10px;padding:24px 28px;font-size:34px;color:#4a5070;margin-bottom:20px}small{font-size:30px;color:#4a5070}'''
AZ = 'body{background:#0A22F1;color:#fff}mark{color:#9CC8FF}'
S = [
 ('1-portada', '''<h1 style="font-size:124px">Tu web le habla al que compra.</h1><h1 style="font-size:124px;margin-top:44px"><mark>¿Y al que vende?</mark></h1><p style="position:absolute;bottom:0">Para inmobiliarias que necesitan captar pisos.</p>'''),
 ('2-el-menu', '''<h1>¿Tu menú <mark>es este?</mark></h1><p>Hay sitio para quien busca piso. El dueño que quiere vender el suyo no tiene dónde pulsar.</p>
  <div class=v style="bottom:150px;padding:56px 44px"><div class=menu><span>Comprar</span><span>Alquilar</span><span>Obra nueva</span><span>Contacto</span></div></div>
  <p style="position:absolute;bottom:0;font-weight:600">Y es quien te trae el piso.</p>'''),
 ('3-su-pagina', '''<div class=n>1</div><h1>Una página <mark>solo para él</mark></h1><p>Con el nombre de su barrio. «Vender piso» lo dicen todas.</p>
  <div class=v><small>tuinmobiliaria.es/vender-en-chamberi</small><h1 style="font-size:68px;margin:26px 0 34px">¿Vendes tu piso en Chamberí?</h1><div class=btn>Quiero saber cuánto vale</div></div>'''),
 ('4-vendidos', '''<div class=n>2</div><h1>Lo que ya has <mark>vendido cerca</mark></h1><p>No borres los pisos vendidos. Son tu mejor argumento.</p>
  <div class=v style="padding:20px 44px">''' + ''.join(f'<div style="display:flex;justify-content:space-between;align-items:center;padding:30px 0;{b}"><div style="font-size:38px;font-weight:600">{c}<br><small style="font-weight:400">{d}</small></div><b style="font-size:32px;border:3px solid #C22F1D;color:#C22F1D;padding:8px 18px;border-radius:6px">VENDIDO</b></div>' for c, d, b in [('Piso en Calle Ponzano', '3 habitaciones · con terraza', ''), ('Ático en Santa Engracia', '2 habitaciones · reformado', 'border-top:2px solid #dfe3f0'), ('Piso en Calle Viriato', '4 habitaciones · exterior', 'border-top:2px solid #dfe3f0')]) + '''</div>'''),
 ('5-quien', '''<div class=n>3</div><h1>Quién va a <mark>entrar en su casa</mark></h1><p>Le va a dar las llaves a alguien. Que vea tu cara, tu nombre y tu móvil antes de llamar.</p>
  <div class=v style="display:flex;gap:40px;align-items:center"><div style="width:230px;flex:none;height:230px;border-radius:10px;background:#E3E9FA;display:flex;align-items:center;justify-content:center;font-size:30px;text-align:center;color:#4a5070">Tu foto,<br>la de verdad</div><div><div style="font-size:46px;font-weight:700">Tu nombre</div><small style="display:block;margin:8px 0 22px">Llevo los pisos de este barrio</small><div class=btn style="padding:18px 30px;display:inline-block">Escríbeme por WhatsApp</div></div></div>'''),
 ('6-formulario', '''<div class=n>4</div><h1>Un formulario de <mark>tres datos</mark></h1><p>Calle, metros y teléfono. El resto se lo preguntas tú.</p>
  <div class=v><div class=in>Calle y número</div><div class=in>Metros, más o menos</div><div class=in style="margin-bottom:30px">Tu teléfono</div><div class=btn>Valorar mi piso</div></div>'''),
 ('7-cierre', '''<div style="display:inline-block;background:#FFD84D;color:#111;font-weight:700;font-size:38px;padding:8px 24px;border-radius:8px;margin-bottom:22px">NUEVO</div><h1 style="font-size:72px">Te diseñamos <span style="color:#FFD84D">GRATIS</span> esta página para captar pisos en tu barrio.</h1><div style="font-size:44px;font-weight:600;margin-top:24px">Comenta PISOS y te la enseñamos.</div>
  <img src="data:image/png;base64,'''+__import__('base64').b64encode(open(os.path.dirname(os.path.abspath(__file__))+'/../../historias/motor/pagina-movil.png','rb').read()).decode()+'''" style="position:absolute;width:680px;left:170px;top:425px">'''),
]
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, (n, h) in enumerate(S):
        g.set_content(f'''<style>{CSS}{AZ if i in (0,6) else ''}</style><div class=p>{h}</div><div class=f><span style="display:flex;gap:18px;align-items:center"><img src="data:image/png;base64,{logo}" style="height:32px;filter:invert({0 if i in (0,6) else 1})">Webs para inmobiliarias</span><span>{"Desliza" if i == 0 else "Ejemplo inventado" if 1 < i < 6 else ""}</span></div>''')
        g.wait_for_timeout(300)
        print(n, g.evaluate("(()=>{const v=document.querySelector('.p>.v');if(!v)return'';const t=v.getBoundingClientRect().top;return [...document.querySelectorAll('.p>h1,.p>p')].filter(e=>e.getBoundingClientRect().top<t).map(e=>Math.round(t-e.getBoundingClientRect().bottom))+''})()"))
        g.screenshot(path=f'{out}/{n}.jpg', type='jpeg', quality=93)
    b.close()
