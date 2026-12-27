"""Carrusel «la ficha de un piso, antes y después» (27-12-2026). Fondo salvia claro, tinta verde muy oscura y
verde hoja para lo bueno; lo de antes en gris, tachado. Cada lámina: una pieza de la ficha, ANTES arriba (pequeño)
y DESPUÉS abajo (grande). Portada y cierre en verde oscuro. python3 plano-ficha.py CARPETA"""
import sys, base64, os
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
logo = b64(R + '../../assets/logo-blanco.png')
VERDE, TINTA, FONDO, OSC, GRIS = '#17804F', '#0E2318', '#E7EEE7', '#0F2A1D', '#8B948E'
CSS = f'''*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:{FONDO};color:{TINTA};font-family:Poppins;overflow:hidden;position:relative}}
.p{{position:absolute;inset:84px 84px 150px}}h1{{font-weight:700;letter-spacing:-.035em;line-height:1.06;font-size:76px}}
em{{font-family:Lora;font-style:italic;font-weight:500;color:{VERDE}}}
.k{{display:flex;align-items:center;gap:18px;font-size:28px;font-weight:700;letter-spacing:.1em;color:{VERDE};margin-bottom:18px}}
.k b{{width:58px;height:58px;border-radius:50%;background:{VERDE};color:#fff;display:flex;align-items:center;justify-content:center;font-size:30px;letter-spacing:0}}
.sub{{font-size:34px;line-height:1.35;margin-top:18px;max-width:880px;color:#33473b}}
.tag{{display:inline-block;font:700 22px Poppins;letter-spacing:.12em;padding:6px 14px;border-radius:6px;margin-bottom:16px}}
.an{{position:absolute;left:0;right:0;background:#F4F6F4;border:2px dashed #b9c2bb;border-radius:16px;padding:26px 34px;font-family:Inter;color:#6d756f}}
.an .tag{{background:#d5dbd6;color:#5b635d}}
.de{{position:absolute;left:0;right:0;bottom:0;background:#fff;border-radius:18px;box-shadow:0 22px 60px #0e231822;padding:30px 36px;font-family:Inter}}
.de .tag{{background:{VERDE};color:#fff}}
s{{text-decoration-color:#c4473a;text-decoration-thickness:5px}}
.chip{{display:inline-block;background:#EEF4EF;border-radius:40px;padding:10px 20px;font-size:26px;font-weight:600;margin:0 10px 12px 0;color:{TINTA}}}
.f{{position:absolute;left:84px;right:84px;bottom:56px;display:flex;justify-content:space-between;font-size:28px;font-weight:500}}'''

def sala(w, h, luz=True):  # la foto buena: salón con luz de ventana, dibujo plano
    return f'''<svg width={w} height={h} viewBox="0 0 800 450" preserveAspectRatio="xMidYMid slice"><rect width=800 height=450 fill="#F4EBDD"/>
<rect y=330 width=800 height=120 fill="#D9B98F"/>{''.join(f'<path d="M{x} 330L{x*1.4-160} 450" stroke="#c9a77b" stroke-width=3 />' for x in range(0, 900, 90))}
<rect x=470 y=60 width=250 height=250 fill="#BFE0F2"/><path d="M470 60h250v250H470z M595 60v250 M470 185h250" fill=none stroke="#fff" stroke-width=12 />
<path d="M470 310L380 450h420l-80-140z" fill="#fff5d6" opacity=.55 /><rect x=455 y=40 width=40 height=290 fill="#E9D3B4"/><rect x=695 y=40 width=40 height=290 fill="#E9D3B4"/>
<rect x=60 y=250 width=330 height=90 rx=18 fill="#5B7F6A"/><rect x=60 y=200 width=330 height=70 rx=18 fill="#6B917B"/><rect x=40 y=230 width=50 height=110 rx=16 fill="#5B7F6A"/><rect x=360 y=230 width=50 height=110 rx=16 fill="#5B7F6A"/>
<rect x=150 y=215 width=70 height=50 rx=10 fill="#E8C766"/><rect x=170 y=370 width=200 height=16 rx=8 fill="#8A6A48"/><rect x=190 y=386 width=10 height=40 fill="#8A6A48"/><rect x=340 y=386 width=10 height=40 fill="#8A6A48"/>
<rect x=420 y=250 width=40 height=80 rx=6 fill="#C98B5E"/><ellipse cx=440 cy=230 rx=44 ry=50 fill="#4E8A5C"/><ellipse cx=420 cy=200 rx=26 ry=34 fill="#5FA06C"/>
<rect x=120 y=90 width=150 height=100 fill="#fff" stroke="#8A6A48" stroke-width=6 /><path d="M130 175l40-40 30 25 30-35 30 50z" fill="#9CC3A6"/></svg>'''

def bano(w, h):  # la foto mala: baño oscuro y torcido, con flash
    return f'''<svg width={w} height={h} viewBox="0 0 800 450" preserveAspectRatio="xMidYMid slice"><g transform="rotate(-6 400 225)"><rect x=-60 y=-60 width=920 height=570 fill="#6d6a5c"/>
{''.join(f'<rect x={-60+c*70} y={-60+r*70} width=66 height=66 fill="#8c8a78"/>' for r in range(9) for c in range(14))}
<rect x=300 y=230 width=150 height=200 rx=30 fill="#d8d6cc"/><ellipse cx=375 cy=240 rx=95 ry=40 fill="#e8e6dc"/><rect x=320 y=110 width=110 height=120 rx=10 fill="#d0cec2"/>
<circle cx=560 cy=170 r=70 fill="#fffbe8" opacity=.75 /></g><rect width=800 height=450 fill="#000" opacity=.28 /></svg>'''

def plano_piso(w, h):
    return f'''<svg width={w} height={h} viewBox="0 0 400 300"><rect width=400 height=300 fill="#fff"/><g fill=none stroke="{TINTA}" stroke-width=6>
<rect x=20 y=20 width=360 height=260 /><path d="M200 20v120M20 140h120M180 140h200M260 140v140M140 140v60M140 240v40"/></g>
<g font-family=Inter font-size=17 fill="#33473b" text-anchor=middle><text x=110 y=85>Salón 24 m²</text><text x=290 y=85>Dormitorio 1</text><text x=80 y=215>Cocina</text><text x=200 y=215>Baño</text><text x=320 y=215>Dormitorio 2</text></g>
<path d="M60 20h80" stroke="{VERDE}" stroke-width=10 /><text x=100 y=14 font-family=Inter font-size=14 fill="{VERDE}" text-anchor=middle>balcón</text></svg>'''

ficha_mala = f'''<div style="background:#fff;border-radius:16px;overflow:hidden;font-family:Inter;color:#444;box-shadow:0 20px 50px #0004">
<div style="height:300px;position:relative">{bano(620, 300)}<span style="position:absolute;right:14px;bottom:12px;background:#0008;color:#fff;font-size:20px;padding:4px 12px;border-radius:6px">1/23</span></div>
<div style="padding:24px 28px"><div style="font-size:30px;font-weight:600;color:#222">Piso en venta en zona centro</div><div style="font-size:24px;margin-top:8px">2 hab. · 1 baño · Ref. 00234</div>
<div style="font-size:34px;font-weight:700;margin-top:12px;color:#222">Precio a consultar</div><div style="font-size:22px;margin-top:10px;line-height:1.4">Magnífico piso en zona inmejorable, ideal para entrar a vivir. No deje pasar esta oportunidad...</div>
<div style="margin-top:18px;border:2px solid #bbb;border-radius:8px;padding:14px;text-align:center;font-size:22px">Llame para más información</div></div></div>'''

S = [
 ('1-portada', f'''<div class=k style="color:#9fd8b6">PARA INMOBILIARIAS</div>
  <h1 style="font-size:92px;color:#fff;max-width:560px">Antes de darte su piso, el dueño mira cómo <span style="color:#7ee0a6">anuncias los de otros</span>.</h1>
  <div style="position:absolute;left:570px;top:250px;width:420px;transform:rotate(4deg) scale(.86);transform-origin:0 0">{ficha_mala}</div>
  <div style="position:absolute;left:640px;top:470px;transform:rotate(-8deg);border:7px solid #ff6b5b;color:#ff6b5b;font:700 50px Poppins;padding:4px 24px;border-radius:10px;letter-spacing:.06em">ASÍ NO</div>
  <p class=sub style="position:absolute;bottom:0;color:#cfe3d6;max-width:880px;font-size:36px">La misma ficha, dos veces: la que manda todo el mundo y la que da ganas de llamarte. <b style="color:#fff">Guárdala.</b></p>'''),
 ('2-foto', f'''<div class=k><b>1</b>LA PRIMERA FOTO</div><h1>Que la primera foto <em>sea la mejor</em></h1><p class=sub>Horizontal, de día y de la estancia que vende: casi siempre el salón.</p>
  <div class=an style="top:370px;display:flex;gap:28px;align-items:center"><div style="width:280px;height:158px;border-radius:10px;overflow:hidden;flex:none">{bano(280, 158)}</div><div><span class=tag>ANTES</span><div style="font-size:28px;line-height:1.35">El baño, de noche, con flash y torcido. La primera que salió del móvil.</div></div></div>
  <div class=de style="height:480px;padding:0;overflow:hidden">{sala(912, 480)}<span class=tag style="position:absolute;left:30px;top:26px">DESPUÉS</span><span style="position:absolute;left:30px;bottom:24px;background:#fff;border-radius:40px;padding:10px 22px;font:600 26px Inter">Salón · 24 m² · luz de mañana</span></div>'''),
 ('3-titular', f'''<div class=k><b>2</b>EL TITULAR</div><h1>Un titular que solo sirve <em>para ese piso</em></h1><p class=sub>Si vale para cualquier otro, no dice nada. Calle, planta y lo que lo hace distinto.</p>
  <div class=an style="top:370px"><span class=tag>ANTES</span><div style="font-size:38px;font-weight:600"><s>Piso en venta en zona centro</s></div></div>
  <div class=de><span class=tag>DESPUÉS</span><div style="font:700 58px/1.12 Poppins;letter-spacing:-.03em;color:{TINTA}">Tercero con balcón a la calle Olivar, en el Ensanche</div><div style="font-size:30px;color:#4a5a50;margin-top:20px">84 m² · 2 dormitorios · ascensor · a 4 minutos del metro</div></div>'''),
 ('4-precio', f'''<div class=k><b>3</b>EL PRECIO Y LOS GASTOS</div><h1>El precio, <em>a la vista</em></h1><p class=sub>«Precio a consultar» se lee como «caro». Y quien va a pagar quiere saber qué paga cada mes.</p>
  <div class=an style="top:370px"><span class=tag>ANTES</span><div style="font-size:38px;font-weight:700"><s>Precio a consultar</s></div><div style="font-size:26px;margin-top:6px"><s>Ref. 00234</s></div></div>
  <div class=de><span class=tag>DESPUÉS</span><div style="font:700 80px Poppins;letter-spacing:-.03em;color:{TINTA}">245.000 €</div>
  <div style="margin-top:20px"><span class=chip>Comunidad 45 €/mes</span><span class=chip>IBI 380 €/año</span><span class=chip>Certificado energético D</span><span class=chip>Orientación sur</span></div></div>'''),
 ('5-texto', f'''<div class=k><b>4</b>EL TEXTO</div><h1>Cómo se vive ahí, <em>no adjetivos</em></h1><p class=sub>«Magnífico» e «inmejorable» los usa todo el mundo. Cuenta lo que pasa un martes por la mañana.</p>
  <div class=an style="top:370px"><span class=tag>ANTES</span><div style="font-size:30px;line-height:1.35"><s>Magnífico piso en zona inmejorable, ideal para entrar a vivir. No deje pasar esta oportunidad.</s></div></div>
  <div class=de><span class=tag>DESPUÉS</span><div style="font-size:35px;line-height:1.42;color:{TINTA}">El sol entra en el salón hasta la hora de comer. El colegio está a dos calles y el mercado, en la esquina. La cocina se reformó en 2021.</div></div>'''),
 ('6-plano', f'''<div class=k><b>5</b>EL PLANO</div><h1>Un plano, <em>aunque sea sencillo</em></h1><p class=sub>Sin plano, el comprador se lo imagina mal o no se lo imagina. Con plano, ya sabe dónde pone el sofá.</p>
  <div class=an style="top:370px"><span class=tag>ANTES</span><div style="font-size:30px">23 fotos sueltas y ningún plano.</div></div>
  <div class=de style="height:490px;display:flex;flex-direction:column"><span class=tag style="align-self:flex-start">DESPUÉS</span><div style="flex:1;display:flex;justify-content:center">{plano_piso(500, 375)}</div></div>'''),
 ('7-boton', f'''<div class=k><b>6</b>EL BOTÓN</div><h1>Que pida la visita <em>sin llamar</em></h1><p class=sub>Que elija hora o escriba por WhatsApp desde la misma ficha, sin esperar a que alguien le coja el teléfono.</p>
  <div class=an><span class=tag>ANTES</span><div style="font-size:32px"><s>Llame para más información</s></div></div>
  <div class=de><span class=tag>DESPUÉS</span><div style="font:600 32px Poppins;margin-bottom:18px">Elige cuándo quieres verlo</div>
  <div style="display:flex;gap:14px;margin-bottom:22px">''' + ''.join(f'<div style="flex:1;border:3px solid {VERDE if i == 1 else "#d6ddd8"};background:{"#EAF5EE" if i == 1 else "#fff"};border-radius:12px;padding:14px;text-align:center;font:600 26px Inter">{d}<br><span style="font-size:32px;font-weight:700">{h}</span></div>' for i, (d, h) in enumerate([('Sáb.', '10:00'), ('Sáb.', '11:30'), ('Lun.', '18:30')])) + f'''</div>
  <div style="display:flex;gap:14px"><div style="flex:1.6;background:{TINTA};color:#fff;border-radius:12px;padding:22px;text-align:center;font:600 30px Poppins">Pedir visita</div><div style="flex:1;background:#25D366;color:#fff;border-radius:12px;padding:22px;text-align:center;font:600 30px Poppins">WhatsApp</div></div></div>'''),
 ('8-cierre', f'''<h1 style="font-size:64px;color:#fff;max-width:900px">Cada ficha es una carta para <span style="color:#7ee0a6">el próximo dueño</span>.</h1>
  <div style="margin-top:34px;display:flex;align-items:center;gap:20px"><span style="background:#FFD84D;color:#111;font-weight:700;font-size:36px;padding:6px 22px;border-radius:8px">NUEVO</span><span style="color:#fff;font-size:36px;font-weight:600;line-height:1.25">Te diseñamos <span style="color:#FFD84D">GRATIS</span> la página para captar pisos en tu barrio.</span></div>
  <div style="position:absolute;left:30px;right:30px;top:385px;background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 30px 80px #0008">
   <div style="height:46px;background:#e6ebe7;display:flex;align-items:center;gap:10px;padding:0 18px"><i style="width:14px;height:14px;border-radius:50%;background:#e06c5a"></i><i style="width:14px;height:14px;border-radius:50%;background:#e8c04a"></i><i style="width:14px;height:14px;border-radius:50%;background:#5cb85c"></i><span style="margin-left:20px;background:#fff;border-radius:8px;padding:4px 18px;font:400 18px Inter;color:#667">tuinmobiliaria.es/vender/ensanche</span></div>
   <div style="display:flex;height:450px"><div style="flex:1.15;padding:30px 36px;font-family:Inter"><div style="font:700 44px/1.1 Poppins;letter-spacing:-.03em;color:{TINTA}">¿Vendes tu piso en el Ensanche?</div><div style="font-size:22px;color:#4a5a50;margin:12px 0 18px">Así enseñamos los pisos de tu calle. Te decimos cuánto vale el tuyo.</div>
   <div style="display:flex;flex-direction:column;gap:12px"><div style="background:{VERDE};color:#fff;border-radius:10px;padding:16px;text-align:center;font:600 22px Poppins">Valorar mi piso</div><div style="background:#25D366;color:#fff;border-radius:10px;padding:16px;text-align:center;font:600 22px Poppins">WhatsApp</div></div></div>
   <div style="flex:1;position:relative">{sala(470, 450)}</div></div></div>
  <div style="position:absolute;left:0;right:0;bottom:0;background:{VERDE};border-radius:16px;padding:26px 34px;color:#fff;font-size:36px;font-weight:600;line-height:1.3">Comenta <span style="color:#FFD84D">PISOS</span> y te enseñamos gratis cómo quedaría en tu web.</div>'''),
]
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, (n, h) in enumerate(S):
        osc = n in ('1-portada', '8-cierre')
        g.set_content(f'''<style>{CSS}{"body{background:"+OSC+"}" if osc else ""}</style><div class=p>{h}</div><div class=f style="color:{"#dfeee4" if osc else TINTA}"><span style="display:flex;gap:18px;align-items:center"><img src="data:image/png;base64,{logo}" style="height:32px;filter:invert({0 if osc else 1})">Webs para inmobiliarias</span><span>{"Desliza →" if i == 0 else "Ejemplo inventado" if 0 < i < 7 else ""}</span></div>''')
        g.wait_for_timeout(300)
        g.evaluate("(()=>{const a=document.querySelector('.an'),d=document.querySelector('.de'),s=document.querySelector('.sub'),P=document.querySelector('.p');if(!a||!d)return;const r=x=>x.getBoundingClientRect();const pt=r(P).top,av=r(P).bottom-r(s).bottom,tot=r(a).height+44+r(d).height,st=r(s).bottom-pt+Math.max(30,(av-tot)/2);a.style.top=st+'px';d.style.bottom='auto';d.style.top=(st+r(a).height+44)+'px'})()")
        print(n, g.evaluate("(()=>{const a=document.querySelector('.an'),d=document.querySelector('.de'),s=document.querySelector('.sub');if(!a||!d)return'';const r=x=>x.getBoundingClientRect();return 'sub->an '+Math.round(r(a).top-r(s).bottom)+' an->de '+Math.round(r(d).top-r(a).bottom)})()"))
        g.screenshot(path=f'{out}/{n}.jpg', type='jpeg', quality=93)
    b.close()
