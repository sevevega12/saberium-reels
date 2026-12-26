"""Carrusel «la página de Vender, trozo a trozo» (26-12-2026). Fondo papel crema, tinta negra y anotaciones en rojo,
como una página corregida a mano. Arriba a la derecha, un plano de la página entera marca el trozo de cada lámina.
python3 plano-pagina.py CARPETA"""
import sys, base64, os
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
logo = b64(R + '../../assets/logo-blanco.png')
movil = b64(R + '../../historias/motor/pagina-movil.png')
ROJO, TINTA, PAPEL = '#D63A2A', '#17140F', '#F3EEE4'
CSS = f'''*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:{PAPEL};color:{TINTA};font-family:Poppins;overflow:hidden;position:relative}}
.p{{position:absolute;inset:84px 84px 150px}}h1{{font-weight:700;letter-spacing:-.035em;line-height:1.06;font-size:84px}}
em{{font-family:Lora;font-style:italic;font-weight:500;color:{ROJO}}}
p{{font-size:38px;line-height:1.38;margin-top:26px;max-width:860px}}
.k{{font-size:30px;font-weight:700;letter-spacing:.12em;color:{ROJO};margin-bottom:20px}}
.w{{position:absolute;left:0;right:0;bottom:0;background:#fff;border-radius:18px;box-shadow:0 18px 50px #4a3a2026,0 2px 0 #0000000d;padding:40px 44px;font-family:Inter}}
.wb{{display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:28px;padding-bottom:24px;border-bottom:2px solid #eee;margin-bottom:30px;font-family:Poppins}}
.btn{{background:{TINTA};color:#fff;font-weight:600;font-size:32px;padding:24px 30px;border-radius:12px;text-align:center;font-family:Poppins}}
.wa{{background:#25D366;color:#fff;font-weight:600;font-size:32px;padding:24px 30px;border-radius:12px;text-align:center;font-family:Poppins}}
.nota{{position:absolute;font-family:Lora;font-style:italic;font-weight:500;color:{ROJO};font-size:38px;line-height:1.15}}
.f{{position:absolute;left:84px;right:84px;bottom:56px;display:flex;justify-content:space-between;font-size:28px;font-weight:500}}
.mapa{{position:absolute;top:0;right:0;width:118px;padding:12px;background:#fff;border-radius:10px;box-shadow:0 6px 20px #4a3a2020;display:flex;flex-direction:column;gap:8px}}
.mapa i{{display:block;border:3px solid #d9d2c4;border-radius:5px}}.mapa i.on{{background:{ROJO};border-color:{ROJO}}}
.in{{border:2px solid #c9ccd6;border-radius:10px;padding:20px 24px;font-size:30px;color:#6a6f80;margin-bottom:16px}}'''
ALTOS = [44, 30, 58, 50, 50, 44]  # alto de cada trozo en el plano de la página
def plano(n):
    return '<div class=mapa>' + ''.join(f'<i class="{"on" if i == n else ""}" style="height:{h}px"></i>' for i, h in enumerate(ALTOS)) + '</div>'
flecha = lambda x, y, w, h, d: f'<svg style="position:absolute;left:{x}px;top:{y}px" width={w} height={h} viewBox="0 0 {w} {h}" fill=none stroke="{ROJO}" stroke-width=6 stroke-linecap=round><path d="{d}"/></svg>'
pin = lambda x, y, t, c=TINTA: f'<div style="position:absolute;left:{x}px;top:{y}px;transform:translate(-50%,-100%);text-align:center"><div style="background:{c};color:#fff;font:600 22px Poppins;padding:6px 14px;border-radius:8px;white-space:nowrap">{t}</div><div style="width:0;height:0;margin:0 auto;border:12px solid transparent;border-top-color:{c}"></div></div>'

# portada: la página entera, de arriba abajo, con los seis trozos numerados en rojo
blk = lambda h, inner='', bg='#fff': f'<div style="height:{h}px;background:{bg};border-radius:10px;margin-bottom:14px;padding:16px 20px;position:relative">{inner}</div>'
num = lambda n, y: f'<div style="position:absolute;left:-44px;top:{y}px;width:64px;height:64px;border-radius:50%;border:5px solid {ROJO};color:{ROJO};background:{PAPEL};font:700 32px Poppins;display:flex;align-items:center;justify-content:center">{n}</div>'
lin = lambda w, h=12, c='#d9d2c4': f'<div style="width:{w}%;height:{h}px;background:{c};border-radius:6px;margin-bottom:10px"></div>'
pagina = f'''<div style="position:absolute;left:600px;top:250px;width:390px;transform:rotate(3deg);background:#e9e2d4;border-radius:18px;padding:22px 22px 8px;box-shadow:0 24px 60px #4a3a2033">
{blk(110, lin(90,18,TINTA)+lin(60,18,TINTA)+lin(40,10)+num(1,22))}
{blk(70, '<div style="display:flex;gap:10px"><div style="flex:2;height:38px;background:'+TINTA+';border-radius:8px"></div><div style="flex:1;height:38px;background:#25D366;border-radius:8px"></div></div>'+num(2,4))}
{blk(150, ''.join(f'<div style="display:flex;gap:10px;align-items:center;margin-bottom:10px"><div style="width:22px;height:22px;border-radius:50%;background:#d9d2c4"></div><div style="flex:1;height:10px;background:#d9d2c4;border-radius:5px"></div></div>' for _ in range(4))+num(3,40))}
{blk(130, '', '#dfe8d8')[:-6]}<div style="position:absolute;left:60px;top:40px;width:18px;height:18px;border-radius:50%;background:{ROJO}"></div><div style="position:absolute;left:190px;top:70px;width:18px;height:18px;border-radius:50%;background:{ROJO}"></div><div style="position:absolute;left:260px;top:30px;width:18px;height:18px;border-radius:50%;background:{ROJO}"></div>{num(4,32)}</div>
{blk(120, lin(85)+lin(70)+lin(78)+lin(60)+num(5,28))}
{blk(130, lin(100,26,'#eee')+lin(100,26,'#eee')+'<div style="height:30px;background:'+TINTA+';border-radius:6px"></div>'+num(6,32))}</div>'''

S = [
 ('1-portada', f'''<div class=k>PARA INMOBILIARIAS</div><h1 style="font-size:104px;max-width:560px">La página que hace que un dueño <span style="color:{ROJO}">te llame</span>.</h1>
  <p style="max-width:470px;font-size:40px;margin-top:40px"><em style="font-size:46px">Trozo a trozo,<br>de arriba abajo.</em></p>{pagina}
  <p style="position:absolute;bottom:0;max-width:520px;font-size:34px">Seis piezas para tu página de «Vender». Guárdalo.</p>'''),
 ('2-titular', f'''{plano(0)}<div class=k>ARRIBA · 1</div><h1 style="max-width:760px">Su barrio, <em>en el titular</em></h1><p style="max-width:760px">Lo primero que lee tiene que ser su calle. No «bienvenido a nuestra web».</p>
  <div class=w style="padding:36px 44px 44px"><div style="font-size:46px;color:#9a9a9a;line-height:1.3;position:relative;padding-bottom:30px;border-bottom:2px dashed #e4ded2">Bienvenidos a Inmobiliaria García, su agencia de confianza desde 1998
  <svg style="position:absolute;left:-10px;top:8px" width=840 height=130 viewBox="0 0 840 130"><path d="M6 34C300 26 560 44 830 30M4 94C310 88 520 102 700 92" stroke="{ROJO}" stroke-width=7 fill=none stroke-linecap=round /></svg></div>
  <div style="font:700 70px/1.1 Poppins;letter-spacing:-.03em;margin-top:34px">¿Vendes tu piso en Triana?</div><div style="font-size:36px;color:#555;margin-top:14px">Te decimos cuánto vale, sin compromiso.</div></div>
  <div class=nota style="right:0;bottom:520px;transform:rotate(-4deg)">esto, fuera</div>'''),
 ('3-un-boton', f'''{plano(1)}<div class=k>ARRIBA · 2</div><h1 style="max-width:760px">Un botón. <em>Uno.</em></h1><p style="max-width:760px">«Valorar mi piso» y un WhatsApp al lado. Con cinco caminos, no elige ninguno.</p>
  <div class=w><div class=wb><span>Tu inmobiliaria</span><span style="font-size:34px">≡</span></div><div style="font:700 64px/1.1 Poppins;letter-spacing:-.03em">¿Vendes tu piso en Triana?</div><div style="font-size:34px;color:#555;margin:14px 0 40px">Te decimos cuánto vale, sin compromiso.</div>
  <div style="display:flex;gap:18px"><div class=btn style="flex:1.6;font-size:36px;padding:30px">Valorar mi piso</div><div class=wa style="flex:1;font-size:36px;padding:30px">WhatsApp</div></div></div>
  <div class=nota style="left:40px;bottom:590px;transform:rotate(-3deg)">se ve sin bajar</div>{flecha(330, 580, 140, 130, "M10 10C60 30 100 60 110 115M110 115l-28-12M110 115l12-26")}'''),
 ('4-que-haces', f'''{plano(2)}<div class=k>EN MEDIO · 3</div><h1 style="max-width:760px">Qué haces tú <em>por la comisión</em></h1><p style="max-width:760px">Se lo pregunta y no te lo dice. Cuéntalo en cuatro pasos.</p>
  <div class=w style="padding:28px 44px">''' + ''.join(f'<div style="display:flex;gap:26px;align-items:center;padding:20px 0;{"border-top:2px solid #f0ece4" if i else ""}"><div style="width:62px;height:62px;flex:none;border-radius:50%;background:{TINTA};color:#fff;font:700 30px Poppins;display:flex;align-items:center;justify-content:center">{i+1}</div><div style="font-size:34px;font-weight:500;line-height:1.25">{t}</div></div>' for i, t in enumerate(['Te digo el precio con lo vendido en tu calle', 'Fotos, plano y vídeo de tu piso', 'Filtro a los compradores antes de cada visita', 'Te acompaño hasta la notaría'])) + '</div>'),
 ('5-vendidos', f'''{plano(3)}<div class=k>EN MEDIO · 4</div><h1 style="max-width:760px">Lo que ya <em>vendiste cerca</em></h1><p style="max-width:760px">Un mapa con tus vendidos en su barrio convence más que cualquier frase.</p>
  <div class=w style="padding:0;overflow:hidden;height:560px"><svg width=912 height=560 viewBox="0 0 912 560"><rect width=912 height=560 fill="#ECE7DC"/>
  <g fill="#F8F5EE">''' + ''.join(f'<rect x={20+c*150+(r%2)*30} y={20+r*110} width=124 height=86 rx=8 />' for r in range(5) for c in range(6)) + f'''</g>
  <path d="M-20 300C200 270 420 330 940 250" stroke="#fff" stroke-width=34 fill=none /><path d="M-20 520C300 470 600 560 940 470" stroke="#A9CDE8" stroke-width=60 fill=none />
  <text x=640 y=520 font-family=Inter font-size=24 fill="#5d84a6" font-style=italic>Guadalquivir</text></svg>
  {pin(180, 140, 'Vendido')}{pin(430, 230, 'Vendido')}{pin(660, 120, 'Vendido')}{pin(300, 400, 'Vendido')}{pin(760, 330, 'Vendido')}{pin(540, 410, '¿El tuyo?', ROJO)}</div>'''),
 ('6-preguntas', f'''{plano(4)}<div class=k>EN MEDIO · 5</div><h1 style="max-width:760px">Lo que le da <em>apuro preguntar</em></h1><p style="max-width:760px">Contéstalo antes de que llame. Llamará más tranquilo.</p>
  <div class=w style="padding:16px 44px">''' + ''.join(f'<div style="padding:24px 0;{"border-top:2px solid #f0ece4" if i else ""}"><div style="display:flex;justify-content:space-between;font-size:34px;font-weight:600"><span>{q}</span><span style="color:{ROJO if i == 0 else "#999"}">{"−" if i == 0 else "+"}</span></div>{f"<div style=\"font-size:29px;color:#555;margin-top:10px;line-height:1.35\">{a}</div>" if a else ""}</div>' for i, (q, a) in enumerate([('¿Tengo que firmar en exclusiva?', 'Te explicamos qué ganas si la firmas y qué pasa si no.'), ('¿Cuánto cobráis y cuándo?', ''), ('¿Puedo vender si tengo hipoteca?', ''), ('¿Y si hay un inquilino dentro?', '')])) + '</div>'),
 ('7-tres-datos', f'''{plano(5)}<div class=k>AL FINAL · 6</div><h1 style="max-width:760px">Tres datos <em>y una cara</em></h1><p style="max-width:760px">Calle, metros y teléfono. Y la foto de quien va a ir a su casa.</p>
  <div class=w style="display:flex;gap:36px;align-items:stretch"><div style="flex:1.35"><div class=in>Calle y número</div><div class=in>Metros, más o menos</div><div class=in style="margin-bottom:22px">Tu teléfono</div><div class=btn>Valorar mi piso</div></div>
  <div style="flex:1;background:#F6F2EA;border-radius:14px;padding:26px;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center"><div style="width:150px;height:150px;border-radius:50%;background:#E3DCCD;display:flex;align-items:center;justify-content:center;font-size:24px;color:#7a7060;line-height:1.2">tu foto,<br>la de<br>verdad</div>
  <div style="font:700 32px Poppins;margin-top:18px">Te llamo yo</div><div style="font-size:24px;color:#666;margin-top:4px">y voy a ver tu piso</div></div></div>'''),
 ('8-cierre', f'''<div style="display:inline-block;background:#FFD84D;color:#111;font-weight:700;font-size:38px;padding:8px 24px;border-radius:8px;margin-bottom:22px">NUEVO</div><h1 style="font-size:70px;color:#fff">Te diseñamos <span style="color:#FFD84D">GRATIS</span> esta página para captar pisos en tu barrio.</h1>
  <div style="color:#F3EEE4;font-size:40px;font-weight:600;line-height:1.3;margin-top:28px">Comenta <span style="color:#FFD84D">PISOS</span> y te enseñamos gratis cómo quedaría en tu web.</div>
  <img src="data:image/png;base64,{movil}" style="position:absolute;width:600px;left:150px;bottom:-50px">'''),
]
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, (n, h) in enumerate(S):
        osc = n == '8-cierre'
        g.set_content(f'''<style>{CSS}{"body{background:"+TINTA+"}" if osc else ""}</style><div class=p>{h}</div><div class=f style="color:{"#F3EEE4" if osc else TINTA}"><span style="display:flex;gap:18px;align-items:center"><img src="data:image/png;base64,{logo}" style="height:32px;filter:invert({0 if osc else 1})">Webs para inmobiliarias</span><span>{"Desliza" if i == 0 else "Ejemplo inventado" if 0 < i < 7 else ""}</span></div>''')
        g.wait_for_timeout(300)
        print(n, g.evaluate("(()=>{const v=document.querySelector('.p>.w');if(!v)return'';const t=v.getBoundingClientRect().top;return [...document.querySelectorAll('.p>h1,.p>p')].map(e=>Math.round(t-e.getBoundingClientRect().bottom))+''})()"))
        g.screenshot(path=f'{out}/{n}.jpg', type='jpeg', quality=93)
    b.close()
