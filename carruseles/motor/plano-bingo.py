"""Carrusel «El bingo de las webs de inmobiliaria» (30-12-2026). Amarillo bingo claro, tinta negra y fucsia de
rotulador de bingo; portada y cierre en negro. Lo que se dibuja: un cartón de bingo con las frases que se repiten
y, lámina a lámina, la frase tachada con un círculo de rotulador y un trozo de web distinto con la frase que la
cambia (cabecera, ficha del agente, semana de trabajo, lista, botón). Los huecos [entre corchetes] los rellena
cada agencia con sus datos. python3 plano-bingo.py CARPETA"""
import sys, base64, os
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
logo = b64(R + '../../assets/logo-blanco.png')
FU, TINTA, FONDO, OSC, GRIS = '#D81B72', '#141414', '#FBF1C7', '#121212', '#7d7461'
CSS = f'''*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:{FONDO};color:{TINTA};font-family:Poppins;overflow:hidden;position:relative}}
.p{{position:absolute;inset:84px 84px 150px}}h1{{font-weight:700;letter-spacing:-.035em;line-height:1.06;font-size:72px}}
em{{font-family:Lora;font-style:italic;font-weight:500;color:{FU}}}
.k{{display:flex;align-items:center;gap:18px;font-size:27px;font-weight:700;letter-spacing:.1em;color:{FU};margin-bottom:22px}}
.k b{{min-width:58px;height:58px;border-radius:29px;background:{FU};color:#fff;display:flex;align-items:center;justify-content:center;font-size:28px;letter-spacing:0;padding:0 16px}}
.q{{position:relative;display:block;font:700 58px/1.12 Poppins;letter-spacing:-.03em;color:{TINTA};background:#fff;border:12px solid #FFE27A;border-radius:24px;padding:40px 44px;transform:rotate(-1.2deg);box-shadow:0 18px 40px #3a30101a;overflow:hidden}}
.dab{{position:absolute;border-radius:50%;background:radial-gradient(circle at 40% 38%,#e8338acc 0,#d81b72bb 55%,#b8125f99 72%,#0000 74%);mix-blend-mode:multiply;z-index:0}}
.por{{font-size:31px;line-height:1.36;margin-top:26px;max-width:900px;color:#4a4436}}.por b{{color:{TINTA}}}
.cam{{font:700 24px Poppins;letter-spacing:.12em;color:{TINTA};margin-bottom:14px;display:flex;align-items:center;gap:14px}}
.cam:before{{content:"";width:40px;height:6px;background:{FU};border-radius:3px}}
.blk{{position:absolute;left:0;right:0;bottom:0;font-family:Inter}}
.w{{background:#fff;border-radius:18px;box-shadow:0 22px 60px #3a30101f;overflow:hidden}}
.bar{{height:46px;background:#EEE9DA;display:flex;align-items:center;gap:8px;padding:0 16px;font-size:19px;color:#6b665f}}
.bar i{{width:13px;height:13px;border-radius:50%;background:#d4cdb8}}.bar span{{margin-left:10px;background:#fff;border-radius:7px;padding:4px 14px}}
.h{{background:#FFE27A;padding:0 .14em;border-radius:6px;color:{TINTA};font-weight:700;white-space:nowrap}}
.f{{position:absolute;left:84px;right:84px;bottom:56px;display:flex;justify-content:space-between;font-size:28px;font-weight:500}}'''

def frase(t, dx=0, dy=0, d=190):  # la frase vieja, en su casilla del cartón y marcada con el rotulador
    return f'<div class=q><span style="position:relative;z-index:1">«{t}»</span><div class=dab style="width:{d}px;height:{d}px;left:{dx}px;top:{dy}px"></div></div>'

def calle(w, h):  # fachada plana para las fotos de las webs
    return f'''<svg width={w} height={h} viewBox="0 0 300 200" preserveAspectRatio="xMidYMid slice" style="display:block"><rect width=300 height=200 fill="#F3E2C4"/>
<rect x=30 y=30 width=240 height=190 fill="#E7B98A"/>{''.join(f'<rect x={48+c*56} y={46+r*48} width=32 height=36 fill="#B9784C"/><rect x={44+c*56} y={82+r*48} width=40 height=4 fill="#fff9"/>' for r in range(3) for c in range(4))}<rect y=184 width=300 height=16 fill="#B9784C"/></svg>'''

URL = lambda u: f'<div class=bar><i></i><i></i><i></i><span>tuinmobiliaria.es{u}</span></div>'
celdas = ['Líderes del sector', 'Tu hogar ideal te espera', 'Trato cercano y personalizado', 'Más de 20 años de experiencia', 'LIBRE',
          'Gestión integral', 'Contacte sin compromiso', 'Tu inmobiliaria de confianza', 'Profesionales a tu servicio']
marcas = {0: (-6, -10), 2: (60, 30), 3: (20, 40), 5: (40, -4), 6: (-10, 30)}
carton = ''.join(f'''<div style="position:relative;background:{"#FFE27A" if t == "LIBRE" else "#fff"};border-radius:12px;display:flex;align-items:center;justify-content:center;text-align:center;padding:14px;font:{"700 34px" if t == "LIBRE" else "600 27px"}/1.2 Poppins;color:{TINTA}">{t}{f'<div class=dab style="width:130px;height:130px;left:{marcas[i][0]}px;top:{marcas[i][1]}px"></div>' if i in marcas else ""}</div>''' for i, t in enumerate(celdas))

S = [
 ('1-portada', f'''<div class=k style="color:#FFE27A">PARA INMOBILIARIAS · GUÁRDALO</div>
  <h1 style="font-size:96px;color:#fff">El bingo de las webs <em style="color:#ff5fa8">de inmobiliaria</em></h1>
  <div style="font:500 36px/1.3 Poppins;color:#cfc8b4;margin-top:20px">Seis frases que se repiten y con qué cambiarlas.</div>
  <div style="position:absolute;left:0;right:0;bottom:0;background:#FFE27A;border-radius:22px;padding:22px;transform:rotate(-1.5deg)">
   <div style="display:flex;justify-content:space-between;font:800 40px Poppins;letter-spacing:.32em;color:{TINTA};padding:0 18px 14px"><span>B</span><span>I</span><span>N</span><span>G</span><span>O</span></div>
   <div style="display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:172px;gap:12px">{carton}</div></div>'''),
 ('2-lideres', f'''<div class=k><b>1</b>FRASE DEL CARTÓN</div>{frase('Líderes en el sector inmobiliario', 540, 50)}
  <p class=por><b>Lo dicen todas,</b> así que el dueño no se lo cree. Lo que sí se cree es un número suyo, de su barrio.</p>
  <div class=blk style="zoom:1.13"><div class=cam>CÁMBIALA POR</div><div class=w>{URL('')}
   <div style="display:flex"><div style="flex:1.2;padding:34px 34px 30px"><div style="font:700 46px/1.12 Poppins;letter-spacing:-.03em">En 2026 vendimos <span class=h>[__]</span> pisos en Nervión.</div>
   <div style="font-size:26px;color:#5e584a;margin:16px 0 22px;line-height:1.35">Estas son las calles. <span class=h>[Lista de calles]</span></div>
   <div style="display:inline-block;background:{TINTA};color:#fff;border-radius:10px;padding:16px 28px;font:600 24px Poppins">Ver los vendidos</div></div>
   <div style="flex:1">{calle(400, 330)}</div></div></div></div>'''),
 ('3-hogar', f'''<div class=k><b>2</b>FRASE DEL CARTÓN</div>{frase('Tu hogar ideal te está esperando', -30, 40)}
  <p class=por><b>Le habla al que compra.</b> El que vende entra, no se ve en la web y se va. Dale su propia frase arriba del todo.</p>
  <div class=blk style="zoom:1.13"><div class=cam>CÁMBIALA POR</div><div class=w>{URL('/vender')}
   <div style="padding:36px 36px 34px;background:linear-gradient(#fff,#FFF8DE)"><div style="font:700 26px Poppins;letter-spacing:.1em;color:{FU}">¿VENDES?</div>
   <div style="font:700 58px/1.08 Poppins;letter-spacing:-.035em;margin-top:8px">¿Vendes tu piso en Nervión? Te decimos qué precio pedir.</div>
   <div style="font-size:27px;color:#5e584a;margin-top:16px;line-height:1.35">Con pisos vendidos en tu calle, no con «la zona».</div>
   <div style="display:flex;gap:16px;margin-top:26px"><span style="background:{FU};color:#fff;border-radius:10px;padding:16px 28px;font:600 25px Poppins">Valorar mi piso</span><span style="border:3px solid {TINTA};border-radius:10px;padding:13px 26px;font:600 25px Poppins">Llamar</span></div></div></div></div>'''),
 ('4-cercano', f'''<div class=k><b>3</b>FRASE DEL CARTÓN</div>{frase('Un trato cercano y personalizado', 330, 10)}
  <p class=por><b>Cercano es una cara y un nombre.</b> Antes de dejarte su casa, el dueño quiere saber quién va a ir.</p>
  <div class=blk style="zoom:1.13"><div class=cam>CÁMBIALA POR</div><div class=w>{URL('/equipo')}
   <div style="display:flex;gap:34px;align-items:center;padding:36px">
    <div style="flex:none;width:230px;height:230px;border-radius:50%;background:#F3E2C4;position:relative;overflow:hidden;border:6px solid #FFE27A"><svg viewBox="0 0 100 100" width=230 height=230 style="position:absolute;inset:-6px"><circle cx=50 cy=40 r=17 fill="#c9a27e"/><path d="M18 100c2-24 16-34 32-34s30 10 32 34z" fill="#3b4a6b"/></svg></div>
    <div style="flex:1"><div style="font:700 44px/1.12 Poppins;letter-spacing:-.03em">Soy <span class=h>[nombre]</span>. Vendo pisos en Nervión desde <span class=h>[año]</span>.</div>
    <div style="font-size:26px;color:#5e584a;margin:14px 0 20px;line-height:1.35">Seré yo quien vaya a tu casa y quien te llame cada semana.</div>
    <span style="background:#25D366;color:#fff;border-radius:10px;padding:14px 26px;font:600 24px Poppins">Escribirme por WhatsApp</span></div></div></div></div>'''),
 ('5-experiencia', f'''<div class=k><b>4</b>FRASE DEL CARTÓN</div>{frase('Más de 20 años de experiencia', 330, 20)}
  <p class=por><b>Los años no le dicen qué vas a hacer.</b> Cuéntale su primera semana contigo, día a día.</p>
  <div class=blk style="zoom:1.13"><div class=cam>CÁMBIALA POR</div><div class=w>{URL('/vender#como')}
   <div style="padding:32px 36px"><div style="font:700 42px Poppins;letter-spacing:-.03em;margin-bottom:22px">Tu primera semana con nosotros</div>
   <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:14px">{''.join(f'<div style="background:#FFF6D6;border-radius:14px;padding:20px 18px;min-height:220px"><div style="font:700 22px Poppins;color:{FU};letter-spacing:.08em">{d}</div><div style="font:600 27px/1.25 Poppins;margin-top:10px">{t}</div><div style="font-size:21px;color:#6b6553;margin-top:8px;line-height:1.3">{s}</div></div>' for d, t, s in [('LUNES', 'Visita y precio', 'Con vendidos de tu calle'), ('MARTES', 'Fotos y plano', 'Hechos por nosotros'), ('JUEVES', 'Anuncio publicado', 'En la web y en portales'), ('SÁBADO', 'Primeras visitas', 'Y te contamos cómo fueron')])}</div></div></div></div>'''),
 ('6-integral', f'''<div class=k><b>5</b>FRASE DEL CARTÓN</div>{frase('Gestión integral de su inmueble', 520, 40)}
  <p class=por><b>Nadie sabe qué entra en «integral».</b> Ponlo en una lista. Al dueño le preocupan los papeles más de lo que te dice.</p>
  <div class=blk><div class=cam>CÁMBIALA POR</div><div class=w>{URL('/vender#papeles')}
   <div style="padding:30px 36px"><div style="font:700 40px Poppins;letter-spacing:-.03em;margin-bottom:10px">De esto nos encargamos nosotros:</div>
   {''.join(f'<div style="display:flex;gap:20px;align-items:center;padding:15px 0;border-top:2px solid #f1ecdd;font-size:29px"><span style="flex:none;width:42px;height:42px;border-radius:50%;background:{FU};color:#fff;display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:700">✓</span>{t}</div>' for t in ['El certificado energético', 'La nota simple del Registro', 'Fotos, plano y anuncio', 'Las visitas, también los sábados', 'La cita y los papeles del notario'])}</div></div></div>'''),
 ('7-compromiso', f'''<div class=k><b>6</b>FRASE DEL CARTÓN</div>{frase('Contacte con nosotros sin compromiso', 200, 40)}
  <p class=por><b>Suena a formulario que nadie contesta.</b> Di por dónde, quién y cuándo contesta. Y que sea un botón.</p>
  <div class=blk style="zoom:1.13"><div class=cam>CÁMBIALA POR</div><div class=w>{URL('')}
   <div style="padding:34px 36px;display:flex;gap:30px;align-items:center"><div style="flex:1"><div style="font:700 46px/1.12 Poppins;letter-spacing:-.03em">Escríbenos por WhatsApp. Te contesta <span class=h>[nombre]</span>, hoy.</div>
   <div style="font-size:26px;color:#5e584a;margin-top:14px;line-height:1.35">También fines de semana, con respuesta automática y llamada al día siguiente.</div></div></div>
   <div style="margin:0 36px 34px;background:#25D366;color:#fff;border-radius:16px;padding:24px;display:flex;align-items:center;justify-content:center;gap:18px;font:700 34px Poppins"><svg width=44 height=44 viewBox="0 0 24 24"><path fill="#fff" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 2a8 8 0 1 1-4.1 14.9l-.3-.2-3 .8.8-2.9-.2-.3A8 8 0 0 1 12 4z"/></svg>Quiero vender mi piso</div></div></div>'''),
 ('8-cierre', f'''<h1 style="font-size:70px;color:#fff;max-width:920px">¿Cuántas has marcado en <em style="color:#ff5fa8">tu web?</em></h1>
  <div style="margin-top:30px;display:flex;align-items:center;gap:20px"><span style="background:#FFE27A;color:#111;font-weight:700;font-size:36px;padding:6px 22px;border-radius:8px">NUEVO</span><span style="color:#fff;font-size:36px;font-weight:600;line-height:1.25">Te diseñamos <span style="color:#FFE27A">GRATIS</span> la página para captar pisos en tu barrio.</span></div>
  <div style="position:absolute;left:30px;right:30px;top:390px;transform:rotate(1.2deg)"><div class=w>{URL('/vender/nervion')}
   <div style="display:flex;font-family:Inter;color:{TINTA}"><div style="flex:1.15;padding:30px 32px"><div style="font:700 44px/1.08 Poppins;letter-spacing:-.03em">¿Vendes tu piso en Nervión?</div><div style="font-size:22px;color:#6b665f;margin:12px 0 18px;line-height:1.35">Tus vendidos en su calle, quién va a ir y WhatsApp que contesta. Sin frases del cartón.</div>
   <div style="background:{FU};color:#fff;border-radius:10px;padding:15px;text-align:center;font:600 22px Poppins">Valorar mi piso</div><div style="background:#25D366;color:#fff;border-radius:10px;padding:15px;text-align:center;font:600 22px Poppins;margin-top:12px">WhatsApp</div></div>
   <div style="flex:1">{calle(420, 380)}</div></div></div></div>
  <div style="position:absolute;left:0;right:0;bottom:0;background:{FU};border-radius:16px;padding:26px 34px;color:#fff;font-size:36px;font-weight:600;line-height:1.3">Comenta <span style="color:#FFE27A">PISOS</span> y te enseñamos gratis cómo quedaría en tu web.</div>'''),
]
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, (n, h) in enumerate(S):
        osc = n in ('1-portada', '8-cierre')
        g.set_content(f'''<style>{CSS}{"body{background:"+OSC+"}" if osc else ""}</style><div class=p>{h}</div><div class=f style="color:{"#e3ded6" if osc else TINTA}"><span style="display:flex;gap:18px;align-items:center"><img src="data:image/png;base64,{logo}" style="height:32px;filter:invert({0 if osc else 1})">Webs para inmobiliarias</span><span>{"Desliza →" if i == 0 else "Ejemplo inventado" if 0 < i < 7 else ""}</span></div>''')
        g.wait_for_timeout(300)
        print(n, g.evaluate("(()=>{const s=document.querySelector('.por'),d=document.querySelector('.blk');if(!s||!d)return'';return 'hueco '+Math.round(d.getBoundingClientRect().top-s.getBoundingClientRect().bottom)})()"))
        g.screenshot(path=f'{out}/{n}.jpg', type='jpeg', quality=93)
    b.close()
