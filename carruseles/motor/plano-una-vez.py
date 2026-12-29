"""Carrusel «Subes el piso una vez» (29-12-2026). Gris cálido claro, tinta grafito y naranja; portada y cierre en
grafito oscuro. Lo que se dibuja es un recorrido: una ficha de alta en el programa (sin marca) y, lámina a lámina,
los sitios a los que llega sola, unidos por una línea naranja de puntos. La 7 es una prueba para hacer hoy.
python3 plano-una-vez.py CARPETA"""
import sys, base64, os
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
logo = b64(R + '../../assets/logo-blanco.png')
NAR, TINTA, FONDO, OSC, GRIS = '#F25C1F', '#1F1D1B', '#EFECE7', '#1E1C1A', '#8C877F'
CSS = f'''*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:{FONDO};color:{TINTA};font-family:Poppins;overflow:hidden;position:relative}}
.p{{position:absolute;inset:84px 84px 150px}}h1{{font-weight:700;letter-spacing:-.035em;line-height:1.06;font-size:74px}}
em{{font-family:Lora;font-style:italic;font-weight:500;color:{NAR}}}
.k{{display:flex;align-items:center;gap:18px;font-size:28px;font-weight:700;letter-spacing:.1em;color:{NAR};margin-bottom:18px}}
.k b{{min-width:58px;height:58px;border-radius:29px;background:{NAR};color:#fff;display:flex;align-items:center;justify-content:center;font-size:28px;letter-spacing:0;padding:0 16px}}
.sub{{font-size:33px;line-height:1.36;margin-top:18px;max-width:900px;color:#4a4641}}
.blk{{position:absolute;left:0;right:0;bottom:0;font-family:Inter}}
.w{{background:#fff;border-radius:18px;box-shadow:0 22px 60px #1f1d1b1f;overflow:hidden}}
.bar{{height:46px;background:#E6E2DB;display:flex;align-items:center;gap:8px;padding:0 16px;font-size:19px;color:#6b665f}}
.bar i{{width:13px;height:13px;border-radius:50%;background:#cfc9bf}}
.lab{{font:700 20px Poppins;letter-spacing:.12em;color:{GRIS};margin-bottom:10px}}
.ok{{color:#2f9e5b;font-weight:700}}
.f{{position:absolute;left:84px;right:84px;bottom:56px;display:flex;justify-content:space-between;font-size:28px;font-weight:500}}'''

def foto(w, h, a='#E9C9A8', b='#C98F62', c='#F6E7D6'):  # fachada dibujada, plano
    return f'''<svg width={w} height={h} viewBox="0 0 300 200" preserveAspectRatio="xMidYMid slice" style="display:block"><rect width=300 height=200 fill="{c}"/>
<rect x=40 y=34 width=220 height=180 fill="{a}"/>{''.join(f'<rect x={58+cc*52} y={50+r*46} width=30 height=34 fill="{b}"/><rect x={54+cc*52} y={84+r*46} width=38 height=4 fill="#fff8"/>' for r in range(3) for cc in range(4))}<rect y=184 width=300 height=16 fill="{b}"/></svg>'''

def programa(precio='298.000 €', estado='En venta'):  # ficha de alta en el programa de gestión, sin marca
    fila = lambda k, v: f'<div style="display:flex;border-bottom:2px solid #eee;padding:13px 0;font-size:24px"><span style="width:200px;color:#8a857d">{k}</span><b>{v}</b></div>'
    return f'''<div class=w><div class=bar style="background:#2B2926;color:#d9d4cc"><i style="background:#555"></i><i style="background:#555"></i><i style="background:#555"></i><span style="margin-left:10px">Tu programa de gestión · Ficha ref. 2231</span></div>
<div style="display:flex;gap:26px;padding:24px 28px"><div style="flex:none;border-radius:10px;overflow:hidden">{foto(230, 200)}</div><div style="flex:1">
{fila('Tipo', 'Piso · 3 hab. · 84 m²')}{fila('Zona', 'Sants, Barcelona')}{fila('Precio', precio)}{fila('Estado', estado)}</div></div>
<div style="display:flex;justify-content:flex-end;padding:0 28px 24px"><span style="background:#2B2926;color:#fff;border-radius:10px;padding:14px 30px;font:600 24px Poppins">Guardar</span></div></div>'''

def anuncio_web(precio='298.000 €', sello=''):
    return f'''<div class=w><div class=bar><i></i><i></i><i></i><span style="margin-left:10px;background:#fff;border-radius:7px;padding:4px 14px">tuinmobiliaria.es/pisos/sants-2231</span></div>
<div style="position:relative">{foto(912, 300)}{sello}</div>
<div style="padding:24px 30px;display:flex;justify-content:space-between;align-items:center"><div><div style="font:700 44px Poppins;letter-spacing:-.02em">{precio}</div><div style="font-size:24px;color:#6b665f">Piso en Sants · 3 hab. · 84 m² · balcón</div></div>
<span style="background:{NAR};color:#fff;border-radius:10px;padding:16px 26px;font:600 24px Poppins">Pedir visita</span></div></div>'''

flecha = f'<div style="height:64px;display:flex;justify-content:center"><svg width=40 height=64><path d="M20 0V50" stroke="{NAR}" stroke-width=5 stroke-dasharray="4 9" stroke-linecap=round /><path d="M8 44L20 60L32 44" stroke="{NAR}" stroke-width=5 fill=none stroke-linecap=round stroke-linejoin=round /></svg></div>'

S = [
 ('1-portada', f'''<div class=k>PARA INMOBILIARIAS · PASO A PASO</div>
  <h1 style="font-size:100px;color:#fff">Subes el piso <span style="color:{NAR}">una vez.</span></h1><h1 style="font-size:66px;color:#d9d4cc;margin-top:22px;font-weight:600">Lo que debería pasar después, sin tocar nada más.</h1>
  <div style="position:absolute;left:0;right:0;bottom:0;display:flex;align-items:center;gap:0">
   <div style="flex:none;width:300px;background:#fff;border-radius:16px;padding:18px;font-family:Inter;color:{TINTA}"><div style="font:700 17px Poppins;letter-spacing:.1em;color:{GRIS};margin-bottom:10px">TU PROGRAMA</div><div style="border-radius:8px;overflow:hidden">{foto(264, 130)}</div><div style="font-size:21px;margin-top:10px"><b>Ref. 2231</b> · Sants</div><div style="font:700 28px Poppins;margin-top:2px">298.000 €</div></div>
   <svg width=130 height=420 style="flex:none"><path d="M0 210 C60 210 60 40 120 40 M0 210H120 M0 210 C60 210 60 380 120 380" stroke="{NAR}" stroke-width=5 fill=none stroke-dasharray="4 10" stroke-linecap=round /></svg>
   <div style="flex:1;display:flex;flex-direction:column;gap:30px">{''.join(f'<div style="background:#2E2B28;border-left:6px solid {NAR};border-radius:12px;padding:20px 24px;color:#fff;font:600 30px Poppins;line-height:1.15">{t}<div style="font:400 21px Inter;color:#b8b2a8;margin-top:6px">{s}</div></div>' for t, s in [('Tu web', 'con tus fotos y tu diseño'), ('La página del barrio', 'la que ve el dueño de al lado'), ('Precio y estado al día', 'sin entrar a cambiar nada')])}</div></div>'''),
 ('2-hoy', f'''<div class=k>LO QUE PASA EN MUCHAS AGENCIAS</div><h1>Dos sitios, <em>dos precios</em></h1><p class=sub>Bajas el precio en el programa y en la web sigue el antiguo. El dueño lo ve antes que tú.</p>
  <div class=blk style="display:flex;gap:24px;align-items:flex-start">
   <div style="flex:1"><div class=lab>TU PROGRAMA</div><div class=w style="padding:26px"><div style="border-radius:10px;overflow:hidden">{foto(380, 330)}</div><div style="font:700 50px Poppins;margin-top:18px">289.000 €</div><div style="font-size:23px;color:#2f9e5b;font-weight:600">Bajado hace 9 días</div></div></div>
   <div style="flex:1"><div class=lab>TU WEB</div><div class=w style="padding:26px;position:relative;overflow:visible"><div style="border-radius:10px;overflow:hidden">{foto(380, 330)}</div><div style="font:700 50px Poppins;margin-top:18px;color:#b3261e">298.000 €</div><div style="font-size:23px;color:#8a857d">Actualizado hace 3 semanas</div>
   <div style="position:absolute;top:-22px;right:-14px;background:#b3261e;color:#fff;font:700 24px Poppins;padding:8px 18px;border-radius:30px;transform:rotate(6deg)">≠ precio</div></div></div></div>'''),
 ('3-alta', f'''<div class=k><b>1</b>LO ÚNICO QUE HACES</div><h1>Lo das de alta <em>en tu programa</em></h1><p class=sub>Inmovilla u otro: el que ya usas. Fotos, precio y descripción, una sola vez. No cambias tu forma de trabajar.</p>
  <div class=blk style="zoom:1.12">{programa()}<div style="margin-top:26px;font:600 32px Poppins;color:{TINTA}">Aquí acaba tu trabajo. <span style="color:{NAR}">Lo demás es de la web.</span></div></div>'''),
 ('4-web', f'''<div class=k><b>2</b>SALE SOLO</div><h1>Aparece en tu web, <em>con tu diseño</em></h1><p class=sub>Las mismas fotos y el mismo precio, sin copiar ni pegar. Y con un botón para pedir visita.</p>
  <div class=blk>{flecha.replace('height:64px', 'height:64px;margin-top:-20px')}{anuncio_web()}</div>'''),
 ('5-barrio', f'''<div class=k><b>3</b>EL QUE VENDE</div><h1>Y en la página <em>de su barrio</em></h1><p class=sub>Es la que mira el dueño del piso de al lado antes de llamar a nadie: lo que tienes y lo que has vendido en su zona.</p>
  <div class=blk><div class=w><div class=bar><i></i><i></i><i></i><span style="margin-left:10px;background:#fff;border-radius:7px;padding:4px 14px">tuinmobiliaria.es/vender/sants</span></div>
   <div style="padding:28px 32px"><div style="font:700 46px Poppins;letter-spacing:-.03em">¿Vendes tu piso en Sants?</div><div style="font-size:24px;color:#6b665f;margin:8px 0 18px">Lo que llevamos ahora mismo en tu barrio:</div>
   {''.join(f'<div style="display:flex;align-items:center;gap:20px;padding:14px 0;border-top:2px solid #eee"><div style="border-radius:8px;overflow:hidden;flex:none">{foto(120, 70, *c)}</div><div style="flex:1;font-size:24px"><b>{d}</b><br><span style="color:#8a857d">{s}</span></div><span style="font:700 20px Poppins;padding:7px 16px;border-radius:8px;{e}">{t}</span></div>' for d, s, t, e, c in [
      ('Piso de 3 hab. · 84 m²', 'Ref. 2231 · recién subido', 'NUEVO', f'background:{NAR};color:#fff', ()), ('Ático con terraza', 'C/ de Sant Antoni', 'EN VENTA', 'background:#eee;color:#555', ('#D7D2C8', '#A9A296', '#ECE9E3')), ('Piso de 2 hab.', 'Plaça de Sants', 'VENDIDO', 'background:#E3F3E8;color:#2f9e5b', ('#D7D2C8', '#A9A296', '#ECE9E3'))])}
   <div style="background:{TINTA};color:#fff;border-radius:10px;padding:16px;text-align:center;font:600 24px Poppins;margin-top:14px">Valorar mi piso</div></div></div></div>'''),
 ('6-al-dia', f'''<div class=k><b>4</b>SIEMPRE AL DÍA</div><h1>Cambias el precio o se vende. <em>La web, también.</em></h1><p class=sub>Bajas el precio, lo reservas o lo vendes en el programa, y la web lo cambia sola. Nada de pisos fantasma.</p>
  <div class=blk>{anuncio_web(f'<s style="color:#b3aca2;font-size:30px;font-weight:500">298.000 €</s> 289.000 €', f'<div style="position:absolute;top:40px;right:40px;border:6px solid {NAR};color:{NAR};background:#fffc;font:700 52px Poppins;letter-spacing:.06em;padding:4px 26px;border-radius:12px;transform:rotate(-8deg)">RESERVADO</div>')}</div>'''),
 ('7-prueba', f'''<div class=k>GUÁRDALA · PRUEBA DE 10 MINUTOS</div><h1>Haz esto hoy <em>con un piso tuyo</em></h1><p class=sub>Cámbiale algo en el programa y abre tu web desde el móvil. Marca lo que pasa.</p>
  <div class=blk style="zoom:1.08"><div class=w style="padding:12px 34px">
  {''.join(f'<div style="display:flex;gap:24px;align-items:flex-start;padding:22px 0;{"border-top:2px solid #eee" if i else ""}"><span style="flex:none;width:46px;height:46px;border:4px solid {NAR};border-radius:10px;margin-top:2px"></span><div style="font-size:31px;line-height:1.3"><b>{t}</b><br><span style="color:#6b665f;font-size:26px">{s}</span></div></div>' for i, (t, s) in enumerate([
    ('¿Sale el precio nuevo?', 'Si sigue el viejo, la web no está conectada.'), ('¿Las fotos son las mismas?', 'Y en el mismo orden.'), ('¿El vendido pasa a «Vendido»?', 'O desaparece, pero no se queda en venta.'), ('¿Sale en la página de su barrio?', 'Si no tienes esa página, ahí está el hueco.')]))}
  </div></div>'''),
 ('8-cierre', f'''<h1 style="font-size:66px;color:#fff;max-width:900px">Tú lo subes una vez. <span style="color:{NAR}">La web hace el resto.</span></h1>
  <div style="margin-top:30px;display:flex;align-items:center;gap:20px"><span style="background:#FFD84D;color:#111;font-weight:700;font-size:36px;padding:6px 22px;border-radius:8px">NUEVO</span><span style="color:#fff;font-size:36px;font-weight:600;line-height:1.25">Te diseñamos <span style="color:#FFD84D">GRATIS</span> la página para captar pisos en tu barrio.</span></div>
  <div style="position:absolute;left:30px;right:30px;top:390px;transform:rotate(-1.5deg)"><div class=w><div class=bar><i></i><i></i><i></i><span style="margin-left:10px;background:#fff;border-radius:7px;padding:4px 14px;font-family:Inter">tuinmobiliaria.es/vender/sants</span></div>
   <div style="display:flex;font-family:Inter;color:{TINTA}"><div style="flex:1.15;padding:30px 32px"><div style="font:700 46px/1.08 Poppins;letter-spacing:-.03em">¿Vendes tu piso en Sants?</div><div style="font-size:22px;color:#6b665f;margin:12px 0 18px;line-height:1.35">Lo que tenemos y lo que hemos vendido en tu barrio, al día.</div>
   <div style="background:{NAR};color:#fff;border-radius:10px;padding:15px;text-align:center;font:600 22px Poppins">Valorar mi piso</div><div style="background:#25D366;color:#fff;border-radius:10px;padding:15px;text-align:center;font:600 22px Poppins;margin-top:12px">WhatsApp</div></div>
   <div style="flex:1">{foto(420, 380)}</div></div></div></div>
  <div style="position:absolute;left:0;right:0;bottom:0;background:{NAR};border-radius:16px;padding:26px 34px;color:#fff;font-size:36px;font-weight:600;line-height:1.3">Comenta <span style="color:#FFD84D">PISOS</span> y te enseñamos gratis cómo quedaría en tu web.</div>'''),
]
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, (n, h) in enumerate(S):
        osc = n in ('1-portada', '8-cierre')
        g.set_content(f'''<style>{CSS}{"body{background:"+OSC+"}" if osc else ""}</style><div class=p>{h}</div><div class=f style="color:{"#e3ded6" if osc else TINTA}"><span style="display:flex;gap:18px;align-items:center"><img src="data:image/png;base64,{logo}" style="height:32px;filter:invert({0 if osc else 1})">Webs para inmobiliarias</span><span>{"Desliza →" if i == 0 else "Ejemplo inventado" if 0 < i < 6 else ""}</span></div>''')
        g.wait_for_timeout(300)
        print(n, g.evaluate("(()=>{const s=document.querySelector('.sub'),d=document.querySelector('.blk');if(!s||!d)return'';return 'hueco '+Math.round(d.getBoundingClientRect().top-s.getBoundingClientRect().bottom)})()"))
        g.screenshot(path=f'{out}/{n}.jpg', type='jpeg', quality=93)
    b.close()
