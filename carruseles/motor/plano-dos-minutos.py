"""Carrusel «La prueba de los dos minutos» (31-12-2026). Papel blanco cuadriculado, tinta azul petróleo y verde
lima de marcador; portada y cierre en petróleo oscuro. Lo que se dibuja: un cronómetro que avanza 20 segundos en
cada lámina, una casilla grande para marcar y un trozo de web que enseña cómo se ve la prueba superada (la barra
de carga, la primera pantalla con dos botones, la búsqueda en la página, el WhatsApp con el mensaje escrito, el
formulario corto y la fecha reciente). Benimaclet. python3 plano-dos-minutos.py CARPETA"""
import sys, base64, os, math
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
logo = b64(R + '../../assets/logo-blanco.png')
PE, LI, TU, FONDO, OSC, GR = '#0B3C49', '#D7F25A', '#00A39A', '#FAFAF6', '#0A2F39', '#6c7a7d'
CSS = f'''*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:{FONDO};color:{PE};font-family:Poppins;overflow:hidden;position:relative;
background-image:linear-gradient(#0b3c490d 2px,transparent 2px),linear-gradient(90deg,#0b3c490d 2px,transparent 2px);background-size:54px 54px}}
.p{{position:absolute;inset:84px 84px 150px}}h1{{font-weight:700;letter-spacing:-.035em;line-height:1.08;font-size:64px}}
em{{font-family:Lora;font-style:italic;font-weight:500;color:{TU}}}
.k{{font-size:27px;font-weight:700;letter-spacing:.1em;color:{TU};margin-bottom:12px}}
.mi{{font:500 33px/1.3 Poppins;color:{PE};margin-bottom:30px;max-width:640px}}
.q{{display:flex;gap:30px;align-items:flex-start;padding-right:150px}}
.box{{flex:none;width:92px;height:92px;border:7px solid {PE};border-radius:18px;margin-top:6px;background:#fff}}
.si{{position:absolute;left:0;right:0;bottom:0;font:500 28px/1.35 Poppins;color:#41555a;border-left:8px solid {LI};padding:4px 0 4px 26px}}.si b{{color:{PE}}}
.blk{{position:relative;margin-top:48px;font-family:Inter}}
.cap{{font:700 23px Poppins;letter-spacing:.12em;color:{PE};margin-bottom:14px;display:flex;align-items:center;gap:14px}}.cap:before{{content:"";width:40px;height:6px;background:{TU};border-radius:3px}}
.w{{background:#fff;border-radius:20px;box-shadow:0 22px 60px #0b3c4924;overflow:hidden;border:2px solid #0b3c4914}}
.bar{{height:48px;background:#EDF2F1;display:flex;align-items:center;gap:8px;padding:0 16px;font-size:19px;color:#5e6b6d}}
.bar i{{width:13px;height:13px;border-radius:50%;background:#c9d4d2}}.bar span{{margin-left:10px;background:#fff;border-radius:7px;padding:4px 14px}}
.hl{{background:{LI};padding:0 .12em;border-radius:5px}}
.f{{position:absolute;left:84px;right:84px;bottom:56px;display:flex;justify-content:space-between;font-size:28px;font-weight:500}}'''

def reloj(s, d=160, osc=False):  # cronómetro con el arco de lo que va gastado
    r = 80; a = 2 * math.pi * r; c = '#fff' if osc else PE
    return f'''<svg width={d} height={d} viewBox="-100 -112 200 212" style="position:absolute;right:0;top:-14px"><rect x=-14 y=-112 width=28 height=18 rx=4 fill="{c}"/><rect x=-6 y=-98 width=12 height=10 fill="{c}"/>
<circle r={r + 12} fill="{OSC if osc else '#fff'}" stroke="{c}" stroke-width=8 /><circle r={r - 4} fill=none stroke="{'#ffffff22' if osc else '#0b3c4915'}" stroke-width=22 />
<circle r={r - 4} fill=none stroke="{LI if osc else TU}" stroke-width=22 stroke-dasharray="{(a - 25) * s / 120:.1f} 999" transform="rotate(-90)"/>
<text text-anchor=middle y=17 font-family=Poppins font-weight=700 font-size=46 fill="{c}">{s // 60}:{s % 60:02d}</text></svg>'''

URL = lambda u: f'<div class=bar><i></i><i></i><i></i><span>tuinmobiliaria.es{u}</span></div>'
def calle(w, h):
    return f'''<svg width={w} height={h} viewBox="0 0 300 200" preserveAspectRatio="xMidYMid slice" style="display:block"><rect width=300 height=200 fill="#CFE7E3"/>
<rect x=40 y=36 width=220 height=190 fill="#F2C9A0"/>{''.join(f'<rect x={58+c*52} y={52+r*46} width=30 height=34 fill="#0B3C49" opacity=.75 /><rect x={54+c*52} y={86+r*46} width=38 height=4 fill="#fff"/>' for r in range(3) for c in range(4))}<rect y=186 width=300 height=14 fill="#9FC9C2"/></svg>'''

def prueba(n, s, mira, preg, blk, si, top=520):
    return f'''{reloj(s + 20)}<div class=k>PRUEBA {n} DE 6 · DEL {s // 60}:{s % 60:02d} AL {(s + 20) // 60}:{(s + 20) % 60:02d}</div>
<div class=mi>{mira}</div><div class=q><div class=box></div><h1>{preg}</h1></div>
<div class=blk><div class=cap>ASÍ SE VE SI LA PASAS</div>{blk}</div><div class=si>{si}</div>'''

S = [
 ('1-portada', f'''<div class=k style="color:{LI}">PARA INMOBILIARIAS · GUÁRDALO</div>
  <h1 style="font-size:100px;color:#fff;max-width:900px">La prueba de los <em style="color:{LI}">dos minutos</em></h1>
  <div style="font:500 36px/1.3 Poppins;color:#c4d6d8;margin-top:24px;max-width:860px">Coge el móvil, abre tu web y marca. Es lo que mira un propietario antes de llamarte.</div>
  <div style="position:absolute;left:0;bottom:10px;display:flex;flex-direction:column;gap:16px">{''.join(f'<div style="display:flex;gap:22px;align-items:center;font:600 31px Poppins;color:#e4eeee"><span style="width:52px;height:52px;border:5px solid {LI};border-radius:12px"></span>{t}</div>' for t in ['¿Carga?', '¿Habla al que vende?', '¿Sale tu barrio?', '¿Se escribe en un toque?', '¿Se valora en tres casillas?', '¿Está al día?'])}</div>
  <div style="position:absolute;right:-20px;bottom:-10px;width:440px;height:470px">{reloj(0, 440, True).replace('position:absolute;right:0;top:-14px', 'position:absolute;inset:0')}</div>'''),
 ('2-carga', prueba(1, 0, 'Abre tu web en el móvil, con datos y sin wifi.', '¿Ves algo útil antes de contar <em>tres?</em>',
  f'''<div class=w>{URL('')}<div style="padding:30px 34px 34px">
   {''.join(f'<div style="display:flex;align-items:center;gap:22px;margin-bottom:18px"><b style="width:96px;font:700 30px Poppins">{t}</b><div style="flex:1;height:30px;border-radius:15px;background:#EDF2F1;overflow:hidden"><div style="width:{w}%;height:100%;background:{c};border-radius:15px"></div></div><span style="width:150px;font:600 24px Inter;color:{c}">{e}</span></div>' for t, w, c, e in [('1 s', 55, TU, 'Se ve el título'), ('2 s', 85, TU, 'Y el botón'), ('3 s', 100, TU, 'Ya se puede usar')])}
   <div style="margin-top:12px;background:{PE};color:#fff;border-radius:14px;padding:22px 26px;display:flex;justify-content:space-between;align-items:center"><span style="font:700 34px Poppins">¿Vendes tu piso?</span><span style="background:{LI};color:{PE};border-radius:10px;padding:10px 20px;font:700 22px Poppins">Valorar</span></div></div></div>''',
  '<b>Si no:</b> fotos de varios megas o un vídeo que arranca solo. Pesa demasiado.'), ),
 ('3-primera', prueba(2, 20, 'No bajes. Mira solo la primera pantalla.', '¿Hay algo para el que <em>vende</em>, no solo para el que compra?',
  f'''<div class=w>{URL('')}<div style="display:flex"><div style="flex:1.25;padding:32px 30px 32px 34px"><div style="font:700 44px/1.1 Poppins;letter-spacing:-.03em">Pisos en Benimaclet, de vecinos a vecinos</div>
   <div style="display:flex;flex-direction:column;gap:14px;margin-top:26px"><span style="border:3px solid {PE};border-radius:12px;padding:16px;text-align:center;font:600 27px Poppins">Quiero comprar</span><span style="background:{TU};color:#fff;border-radius:12px;padding:19px;text-align:center;font:600 27px Poppins;box-shadow:0 0 0 6px {LI}">Quiero vender mi piso</span></div></div>
   <div style="flex:1">{calle(380, 400)}</div></div></div>''',
  '<b>Si no:</b> solo hay un buscador de pisos. El que vende no se ve y se va.'), ),
 ('4-barrio', prueba(3, 40, 'Busca en la página el nombre de tu barrio.', '¿Sale en algo más que en la dirección <em>del pie?</em>',
  f'''<div class=w>{URL('')}<div style="background:#F4F6F6;padding:18px 24px;display:flex;align-items:center;gap:16px;border-bottom:2px solid #e2e8e7;font-size:26px"><span style="flex:1;background:#fff;border:2px solid {TU};border-radius:10px;padding:12px 18px">Benimaclet</span><b style="color:{TU}">1 de 6</b><span style="color:#999">⌃ ⌄ ✕</span></div>
   <div style="padding:26px 34px 30px;font-size:28px;line-height:1.5;color:#34474b"><div style="font:700 40px/1.15 Poppins;color:{PE};letter-spacing:-.03em;margin-bottom:14px">Vendidos este año en <span class=hl>Benimaclet</span></div>
   C/ Emilio Baró, 3 hab. · Vendido<br>C/ Barón de San Petrillo, 2 hab. · Vendido<br><span style="color:{GR}">Qué cuesta vender en <span class=hl>Benimaclet</span> · Los colegios de <span class=hl>Benimaclet</span>…</span></div></div>''',
  '<b>Si no:</b> Google no sabe que trabajas ahí. Y el dueño, tampoco.'), ),
 ('5-whatsapp', prueba(4, 60, 'Pulsa el teléfono y el botón de WhatsApp.', '¿Se abre con un mensaje ya <em>escrito?</em>',
  f'''<div class=w style="background:#ECE5DD"><div style="background:#075E54;color:#fff;padding:22px 30px;display:flex;align-items:center;gap:20px;font:600 30px Inter"><span>‹</span><span style="width:60px;height:60px;border-radius:50%;background:{TU};display:flex;align-items:center;justify-content:center;font:700 26px Poppins">TI</span><span>Tu Inmobiliaria<br><span style="font-weight:400;font-size:22px;opacity:.8">Te contesta hoy</span></span></div>
   <div style="height:150px"></div><div style="display:flex;gap:16px;align-items:flex-end;padding:0 22px 24px"><div style="flex:1;background:#fff;border-radius:30px;padding:22px 28px;font-size:29px;line-height:1.38;color:#222;box-shadow:0 0 0 5px {LI}">Hola, quiero vender mi piso en Benimaclet. ¿Me podéis llamar?</div>
   <span style="flex:none;width:84px;height:84px;border-radius:50%;background:#00A884;color:#fff;display:flex;align-items:center;justify-content:center;font-size:38px">➤</span></div></div>''',
  '<b>Si no:</b> el número es una imagen o se abre una conversación vacía. Muchos no escriben.', 560), ),
 ('6-valorar', prueba(5, 80, 'Pide una valoración en tu propia web.', '¿Te pide tres casillas <em>o menos?</em>',
  f'''<div class=w>{URL('/vender')}<div style="padding:30px 34px 32px"><div style="font:700 40px Poppins;letter-spacing:-.03em;margin-bottom:20px">¿Cuánto vale tu piso?</div>
   {''.join(f'<div style="display:flex;align-items:center;gap:18px;margin-bottom:14px"><b style="flex:none;width:48px;height:48px;border-radius:50%;background:{LI};display:flex;align-items:center;justify-content:center;font:700 24px Poppins">{i}</b><span style="flex:1;border:2px solid #cfd8d7;border-radius:12px;padding:16px 20px;font-size:26px;color:#7d8a8c">{t}</span></div>' for i, t in [(1, 'Calle y número'), (2, 'Tu nombre'), (3, 'Teléfono')])}
   <div style="background:{TU};color:#fff;border-radius:12px;padding:20px;text-align:center;font:600 28px Poppins;margin-top:8px">Quiero saberlo</div>
   <div style="font-size:22px;color:{GR};margin-top:12px;text-align:center">Los metros, la planta y el año, en la llamada.</div></div></div>''',
  '<b>Si no:</b> te pide quince datos. El dueño se cansa a la mitad y no lo envía.', 500), ),
 ('7-al-dia', prueba(6, 100, 'Busca la fecha más reciente que haya en tu web.', '¿Hay algo de los últimos <em>tres meses?</em>',
  f'''<div class=w>{URL('/vendidos')}<div style="display:flex;gap:20px;padding:28px 30px 30px">{''.join(f'<div style="flex:1;border-radius:14px;overflow:hidden;border:2px solid #e2e8e7"><div style="position:relative">{calle(260, 170)}<span style="position:absolute;left:12px;top:12px;background:{c};color:{tc};font:700 19px Poppins;padding:6px 12px;border-radius:8px;letter-spacing:.04em">{e}</span></div><div style="padding:14px 16px;font-size:23px;line-height:1.35"><b style="font-size:25px">{t}</b><br><span style="color:{GR}">{f}</span></div></div>' for e, c, tc, t, f in [('VENDIDO', PE, '#fff', 'C/ Emilio Baró', 'Hace 3 semanas'), ('RESERVADO', LI, PE, 'C/ Dr. Zaragozá', 'Hace 1 semana'), ('NUEVO', TU, '#fff', 'C/ Arq. Arnau', 'Hace 3 días')])}</div></div>''',
  '<b>Si no:</b> lo último es de 2023 o pone © 2019 abajo. Parece que ya no estáis.', 520), ),
 ('8-cierre', f'''<h1 style="font-size:66px;color:#fff;max-width:640px">¿Cuántas casillas has <em style="color:{LI}">marcado?</em></h1>
  <div style="position:absolute;right:-6px;top:-30px;width:250px;height:262px">{reloj(120, 250, True).replace('position:absolute;right:0;top:-14px', 'position:absolute;inset:0')}</div>
  <div style="display:flex;gap:14px;margin-top:56px">{''.join(f'<div style="flex:1;background:#ffffff14;border-radius:14px;padding:16px 18px;color:#e4eeee;font:500 22px/1.3 Poppins"><b style="display:block;font-size:34px;color:{LI}">{a}</b>{b}</div>' for a, b in [('6', 'Guárdala así.'), ('4 o 5', 'Arregla la que falta esta semana.'), ('0 a 3', 'Empieza por la primera pantalla.')])}</div>
  <div style="position:absolute;left:20px;right:20px;top:450px;transform:rotate(-1deg)"><div class=w style="border:none">{URL('/vender/benimaclet')}
   <div style="display:flex;color:{PE}"><div style="flex:1.2;padding:26px 28px"><div style="display:flex;gap:12px;margin-bottom:14px"><span style="background:{LI};font:700 24px Poppins;padding:4px 14px;border-radius:8px">NUEVO</span><span style="background:{LI};font:700 24px Poppins;padding:4px 14px;border-radius:8px">GRATIS</span></div>
   <div style="font:700 40px/1.08 Poppins;letter-spacing:-.03em">¿Vendes tu piso en Benimaclet?</div><div style="font-size:21px;color:{GR};margin:10px 0 16px;line-height:1.35">Te diseñamos esta página para captar pisos en tu barrio. Pasa las seis pruebas.</div>
   <div style="background:{TU};color:#fff;border-radius:10px;padding:14px;text-align:center;font:600 22px Poppins">Valorar mi piso</div><div style="background:#25D366;color:#fff;border-radius:10px;padding:14px;text-align:center;font:600 22px Poppins;margin-top:10px">WhatsApp</div></div>
   <div style="flex:1">{calle(400, 360)}</div></div></div></div>
  <div style="position:absolute;left:0;right:0;bottom:0;background:{LI};border-radius:16px;padding:24px 32px;color:{PE};font-size:35px;font-weight:600;line-height:1.3">Comenta <b>PISOS</b> y te enseñamos gratis cómo quedaría en tu web.</div>'''),
]
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, it in enumerate(S):
        n, h = it[0], it[1]
        osc = n in ('1-portada', '8-cierre')
        g.set_content(f'''<style>{CSS}{"body{background:"+OSC+"}" if osc else ""}</style><div class=p>{h}</div><div class=f style="color:{"#cfdcdd" if osc else PE}"><span style="display:flex;gap:18px;align-items:center"><img src="data:image/png;base64,{logo}" style="height:32px;filter:{"none" if osc else "brightness(0) invert(18%) sepia(30%) saturate(1200%) hue-rotate(155deg)"}">Webs para inmobiliarias</span><span>{"Desliza →" if i == 0 else "Ejemplo inventado" if 0 < i < 7 else ""}</span></div>''')
        g.wait_for_timeout(300)
        g.evaluate("""(()=>{const d=document.querySelector('.blk'),s=document.querySelector('.si');if(!d)return;
          for(let k=0;k<8;k++){const z=parseFloat(d.style.zoom||1),r=d.getBoundingClientRect(),h=r.height,t=r.top;
          const nz=Math.min(1.18,z*(s.getBoundingClientRect().top-50-t)/h);d.style.zoom=nz;d.style.width=(912/nz)+'px'}})()""")
        g.wait_for_timeout(100)
        print(n, g.evaluate("(()=>{const q=document.querySelector('.q'),d=document.querySelector('.blk'),s=document.querySelector('.si');if(!q||!d)return'';const b=d.getBoundingClientRect();return 'hueco arriba '+Math.round(b.top-q.getBoundingClientRect().bottom)+' · abajo '+Math.round(s.getBoundingClientRect().top-b.bottom)})()"))
        g.screenshot(path=f'{out}/{n}.jpg', type='jpeg', quality=93)
    b.close()
