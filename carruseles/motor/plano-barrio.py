"""Carrusel «Una página por barrio» (02-01-2027). Papel arena, tinta marrón oscuro y rojo ladrillo, con ocre para
marcar; portada y cierre en ladrillo oscuro. Lo que se dibuja: cada lámina lleva arriba una placa de calle de
cerámica con su número, y debajo el trozo de la página del barrio que toca (cabecera, calles, vendidos, preguntas del
barrio, mapa de la zona y formulario de una pregunta), con «Lo nota el vecino» al pie. El Palo (Málaga).
python3 plano-barrio.py CARPETA"""
import sys, base64, os
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
logo = b64(R + '../../assets/logo-blanco.png')
TI, LA, OC, FONDO, OSC, GR = '#2B1D16', '#B4462B', '#E9B44C', '#F4ECDF', '#3B1C13', '#7a6a60'
CSS = f'''*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:{FONDO};color:{TI};font-family:Poppins;overflow:hidden;position:relative}}
.p{{position:absolute;inset:84px 84px 150px}}h1{{font-weight:700;letter-spacing:-.035em;line-height:1.08;font-size:66px}}
em{{font-family:Lora;font-style:italic;font-weight:500;color:{LA}}}
.pl{{display:inline-flex;align-items:center;gap:20px;background:#fffaf2;border:5px solid {LA};outline:3px solid {LA};outline-offset:6px;border-radius:12px;padding:10px 28px 10px 14px;margin:10px 0 40px 10px;font:700 27px Poppins;letter-spacing:.1em;color:{LA}}}
.pl b{{width:56px;height:56px;border-radius:50%;background:{LA};color:#fff;display:flex;align-items:center;justify-content:center;font-size:30px;letter-spacing:0}}
.mi{{font:500 33px/1.32 Poppins;color:#4d3b31;margin-top:20px;max-width:860px}}
.si{{position:absolute;left:0;right:0;bottom:0;font:500 28px/1.35 Poppins;color:#4d3b31;background:#fff6e4;border-radius:14px;padding:18px 24px 18px 26px;border-left:10px solid {OC}}}.si b{{color:{LA}}}
.blk{{position:relative;margin-top:44px;font-family:Inter}}
.w{{background:#fff;border-radius:20px;box-shadow:0 22px 60px #3b1c1322;overflow:hidden;border:2px solid #3b1c1314}}
.bar{{height:48px;background:#F1E9DE;display:flex;align-items:center;gap:8px;padding:0 16px;font-size:19px;color:#7a6a60}}
.bar i{{width:13px;height:13px;border-radius:50%;background:#dccfbf}}.bar span{{margin-left:10px;background:#fff;border-radius:7px;padding:4px 14px}}
.hl{{background:{OC}66;padding:0 .12em;border-radius:5px}}
.chip{{display:inline-block;border:2px solid #e0d4c4;border-radius:40px;padding:10px 20px;font:600 24px Inter;color:{TI};margin:0 10px 12px 0;background:#fff}}
.f{{position:absolute;left:84px;right:84px;bottom:56px;display:flex;justify-content:space-between;font-size:28px;font-weight:500}}'''

URL = lambda u='': f'<div class=bar><i></i><i></i><i></i><span>tuinmobiliaria.es/vender/el-palo{u}</span></div>'
def fachada(w, h, tono='#E9C9A4'):  # casas bajas de barrio de pescadores, dibujadas
    casas = ''.join(f'<rect x={x} y={y} width={cw} height={200 - y} fill="{c}"/><rect x={x + cw / 2 - 11} y={170} width=22 height=30 fill="{LA}" opacity=.8 /><rect x={x + 10} y={y + 14} width=18 height=20 fill="#5a7d8c" opacity=.75 /><rect x={x + cw - 28} y={y + 14} width=18 height=20 fill="#5a7d8c" opacity=.75 />'
                   for x, y, cw, c in [(0, 96, 74, '#fff'), (74, 110, 66, tono), (140, 86, 80, '#fffaf0'), (220, 104, 80, '#F2DCC0')])
    return f'''<svg width={w} height={h} viewBox="0 0 300 200" preserveAspectRatio="xMidYMid slice" style="display:block"><rect width=300 height=200 fill="#CFE3EA"/><circle cx=250 cy=40 r=20 fill="#ffe7b0"/>{casas}<rect y=192 width=300 height=8 fill="#cdbfae"/></svg>'''

def lam(n, placa, tit, mi, blk, si):
    return f'''<div class=pl><b>{n}</b>{placa}</div><h1>{tit}</h1><div class=mi>{mi}</div><div class=blk>{blk}</div><div class=si>{si}</div>'''

S = [
 ('1-portada', f'''<div style="font:700 27px Poppins;letter-spacing:.1em;color:{OC}">PARA INMOBILIARIAS · GUÁRDALO</div>
  <h1 style="font-size:112px;color:#fff;margin-top:26px;max-width:900px">Una página por <em style="color:{OC}">barrio</em></h1>
  <div style="font:500 38px/1.3 Poppins;color:#f1d9cc;margin-top:26px;max-width:860px">Qué poner para que un vecino piense: «Esta agencia conoce mi calle».</div>
  <div style="position:absolute;left:50%;bottom:40px;transform:translateX(-50%) rotate(-2deg);background:#fffaf2;border:10px solid {LA};outline:5px solid #fffaf2;outline-offset:8px;border-radius:22px;padding:34px 60px 30px;text-align:center;box-shadow:0 30px 60px #0007;white-space:nowrap">
   <div style="font:600 30px Poppins;letter-spacing:.24em;color:{LA}">BARRIO DE</div><div style="font:700 118px/1 Poppins;letter-spacing:-.02em;color:{LA};margin-top:6px">EL PALO</div>
   <div style="display:flex;justify-content:center;gap:14px;margin-top:20px">{''.join(f'<span style="width:22px;height:22px;border-radius:50%;background:{c}"></span>' for c in (LA, OC, LA))}</div></div>'''),
 ('2-nombre', lam(1, 'EL NOMBRE, ARRIBA', 'El barrio, <em>en el título</em>', 'No «Inmobiliaria en Málaga». El nombre que dicen los vecinos, en la primera línea.',
  f'''<div class=w>{URL()}<div style="display:flex"><div style="flex:1.3;padding:30px 30px 32px 34px"><div style="font:700 50px/1.05 Poppins;letter-spacing:-.03em">¿Vendes tu piso en <span class=hl>El Palo?</span></div>
   <div style="font-size:25px;color:{GR};margin:16px 0 22px;line-height:1.35">Vendemos casas de aquí, del mercado a la playa.</div>
   <div style="background:{LA};color:#fff;border-radius:12px;padding:18px;text-align:center;font:600 27px Poppins">Saber cuánto vale el mío</div></div><div style="flex:1">{fachada(360, 360)}</div></div></div>''',
  '<b>Lo nota el vecino:</b> escribe en Google «vender piso El Palo» y la página dice lo mismo que él.')),
 ('3-calles', lam(2, 'LAS CALLES', 'Las calles, <em>por su nombre</em>', 'El dueño busca su calle, no un código postal. Pon las que trabajas.',
  f'''<div class=w>{URL()}<div style="padding:30px 34px 26px"><div style="font:700 23px Poppins;letter-spacing:.1em;color:{LA};margin-bottom:18px">TRABAJAMOS EN</div>
   {''.join(f'<span class=chip{" style=\"background:"+OC+";border-color:"+OC+"\"" if i == 1 else ""}>{t}</span>' for i, t in enumerate(['Av. Juan Sebastián Elcano', 'Calle Bolivia', 'Paseo marítimo', 'Calle Almería', 'Junto al mercado', 'La zona de la playa']))}
   <div style="font-size:23px;color:{GR};margin-top:8px">¿No ves la tuya? Escríbenos y te decimos si llegamos.</div></div></div>''',
  '<b>Lo nota el vecino:</b> ve su calle escrita. Piensa «esta agencia ha estado aquí».')),
 ('4-vendidos', lam(3, 'LO VENDIDO CERCA', 'Lo vendido cerca, <em>con fecha</em>', 'Calle, tamaño y cuándo. El precio, solo si el dueño te deja ponerlo.',
  f'''<div class=w>{URL('#vendidos')}<div style="display:flex;gap:18px;padding:28px 28px 30px">{''.join(f'<div style="flex:1;border-radius:14px;overflow:hidden;border:2px solid #eadfce"><div style="position:relative">{fachada(260, 150, c)}<span style="position:absolute;left:10px;top:10px;background:{LA};color:#fff;font:700 18px Poppins;padding:5px 11px;border-radius:7px;letter-spacing:.04em">VENDIDO</span></div><div style="padding:14px 16px;font-size:22px;line-height:1.38"><b style="font-size:24px">{t}</b><br>{h}<br><span style="color:{GR}">{f}</span></div></div>' for t, h, f, c in [('Calle Bolivia', '3 hab. · 2.º sin ascensor', 'Noviembre', '#E9C9A4'), ('Av. J. S. Elcano', '2 hab. · vistas al mar', 'Octubre', '#F5E3C9'), ('Calle Almería', 'Casa baja · patio', 'Septiembre', '#EBD0B0')])}</div></div>''',
  '<b>Lo nota el vecino:</b> «Si vendieron el de la calle Bolivia, el mío también». Pon solo lo que hayas vendido de verdad.')),
 ('5-preguntas', lam(4, 'LO QUE SOLO SABES TÚ', 'Lo que se pregunta <em>aquí</em>', 'Contesta lo que te preguntan en las visitas de este barrio. Nadie más lo tiene escrito.',
  f'''<div class=w>{URL('#preguntas')}<div style="padding:24px 34px 18px">{''.join(f'<div style="border-bottom:2px solid #efe6d9;padding:16px 0"><div style="display:flex;justify-content:space-between;font:600 28px Poppins;letter-spacing:-.02em"><span>{q}</span><span style="color:{LA}">{s}</span></div>{f"<div style=\"font-size:23px;color:#5b4a40;margin-top:8px;line-height:1.4\">{a}</div>" if a else ""}</div>' for q, s, a in [('¿Se aparca de noche?', '−', 'Cerca del paseo, difícil en verano. Detrás del mercado, casi siempre.'), ('¿Cuánto se tarda al centro?', '+', ''), ('¿Las casas bajas tienen humedad?', '+', ''), ('¿Qué colegios hay cerca?', '+', '')])}</div></div>''',
  '<b>Lo nota el vecino:</b> la respuesta es la que daría él. Escríbelas con tus palabras, no las copies.')),
 ('6-mapa', lam(5, 'TU ZONA, MARCADA', 'Un mapa con <em>tu zona</em>', 'No el mapa con la chincheta de la oficina. Las calles donde trabajas, coloreadas.',
  f'''<div class=w>{URL('#zona')}<svg viewBox="0 0 900 380" style="display:block;width:100%"><rect width=900 height=380 fill="#F7F1E6"/><path d="M0 300C200 280 380 320 560 300S800 270 900 290V380H0Z" fill="#BFDCE6"/>
   {''.join(f'<rect x={40 + c * 92 + (r % 2) * 30} y={28 + r * 64} width=74 height=48 rx=6 fill="#ebe1d2"/>' for r in range(4) for c in range(9))}
   <path d="M210 40L620 30 700 150 640 262 250 270 180 160Z" fill="{LA}" opacity=.18 stroke="{LA}" stroke-width=6 stroke-dasharray="16 10"/>
   <path d="M0 146H900" stroke="#fff" stroke-width=16 /><path d="M430 0V280" stroke="#fff" stroke-width=12 />
   <text x=24 y=138 font-family=Poppins font-weight=600 font-size=22 fill="#6b5a50">Av. Juan Sebastián Elcano</text>
   <text x=320 y=330 font-family=Poppins font-weight=600 font-size=24 fill="#4f7d8e" font-style=italic>Playa de El Palo</text>
   <g transform="translate(560 210)"><rect x=-124 y=-34 width=248 height=60 rx=30 fill="{LA}"/><text text-anchor=middle y=6 font-family=Poppins font-weight=700 font-size=24 fill="#fff">Aquí trabajamos</text></g></svg></div>''',
  '<b>Lo nota el vecino:</b> ve si su casa está dentro sin tener que llamar a preguntarlo.')),
 ('7-pregunta', lam(6, 'UNA PREGUNTA FÁCIL', 'Una pregunta <em>y ya</em>', 'Al final, lo más fácil de contestar. El resto, en la llamada.',
  f'''<div class=w>{URL('#valorar')}<div style="padding:30px 34px 32px"><div style="font:700 40px/1.1 Poppins;letter-spacing:-.03em;margin-bottom:22px">¿En qué calle de El Palo está tu casa?</div>
   <div style="border:3px solid {LA};border-radius:14px;padding:20px 22px;font-size:27px;color:{TI}">Calle Bolivia, 1<span style="display:inline-block;width:3px;height:30px;background:{LA};vertical-align:-5px;margin-left:2px"></span></div>
   <div style="display:flex;gap:12px;margin-top:20px">{''.join(f'<span class=chip style="margin:0;{"background:"+OC+";border-color:"+OC if i == 0 else ""}">{t}</span>' for i, t in enumerate(['Este año', 'Más adelante', 'Solo curioseo']))}</div>
   <div style="background:{LA};color:#fff;border-radius:12px;padding:20px;text-align:center;font:600 28px Poppins;margin-top:22px">Que me llamen</div></div></div>''',
  '<b>Lo nota el vecino:</b> «Solo curioseo» también vale. Es el dueño que venderá en primavera.')),
 ('8-cierre', f'''<h1 style="font-size:64px;color:#fff;max-width:900px">La prueba: enséñasela a <em style="color:{OC}">alguien del barrio</em></h1>
  <div style="font:500 32px/1.3 Poppins;color:#f1d9cc;margin-top:20px;max-width:860px">Si dice «esto es verdad», está bien hecha.</div>
  <div style="position:absolute;left:20px;right:20px;top:330px;transform:rotate(-1deg)"><div class=w style="border:none">{URL()}
   <div style="display:flex;color:{TI}"><div style="flex:1.2;padding:26px 28px"><div style="display:flex;gap:12px;margin-bottom:14px"><span style="background:#FFD84D;font:700 24px Poppins;padding:4px 14px;border-radius:8px">NUEVO</span><span style="background:#FFD84D;font:700 24px Poppins;padding:4px 14px;border-radius:8px">GRATIS</span></div>
   <div style="font:700 40px/1.08 Poppins;letter-spacing:-.03em">¿Vendes tu piso en El Palo?</div><div style="font-size:27px;font-weight:600;color:{TI};margin:12px 0 18px;line-height:1.35">Te diseñamos la página para captar pisos en tu barrio.</div>
   <div style="background:{LA};color:#fff;border-radius:10px;padding:14px;text-align:center;font:600 22px Poppins">Saber cuánto vale el mío</div><div style="background:#25D366;color:#fff;border-radius:10px;padding:14px;text-align:center;font:600 22px Poppins;margin-top:10px">WhatsApp</div></div>
   <div style="flex:1">{fachada(400, 380)}</div></div></div></div>
  <div style="position:absolute;left:0;right:0;bottom:0;background:#FFD84D;border-radius:16px;padding:24px 32px;color:{TI};font-size:35px;font-weight:600;line-height:1.3">Comenta <b>PISOS</b> y te enseñamos gratis cómo quedaría en tu web.</div>'''),
]
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, (n, h) in enumerate(S):
        osc = n in ('1-portada', '8-cierre')
        g.set_content(f'''<style>{CSS}{"body{background:"+OSC+"}" if osc else ""}</style><div class=p>{h}</div><div class=f style="color:{"#f1d9cc" if osc else TI}"><span style="display:flex;gap:18px;align-items:center"><img src="data:image/png;base64,{logo}" style="height:32px;filter:{"none" if osc else "brightness(0) invert(12%) sepia(25%) saturate(900%) hue-rotate(340deg)"}">Webs para inmobiliarias</span><span>{"Desliza →" if i == 0 else "Ejemplo inventado" if 0 < i < 7 else ""}</span></div>''')
        g.wait_for_timeout(300)
        g.evaluate("""(()=>{const d=document.querySelector('.blk'),s=document.querySelector('.si');if(!d)return;
          for(let k=0;k<8;k++){const z=parseFloat(d.style.zoom||1),r=d.getBoundingClientRect(),h=r.height,t=r.top;
          const nz=Math.min(1.35,z*(s.getBoundingClientRect().top-40-t)/h);d.style.zoom=nz;d.style.width=(912/nz)+'px'}})()""")
        g.wait_for_timeout(100)
        print(n, g.evaluate("(()=>{const d=document.querySelector('.blk'),s=document.querySelector('.si');if(!d)return'';return 'zoom '+d.style.zoom+' · hueco abajo '+Math.round(s.getBoundingClientRect().top-d.getBoundingClientRect().bottom)})()"))
        g.screenshot(path=f'{out}/{n}.jpg', type='jpeg', quality=93)
    b.close()
