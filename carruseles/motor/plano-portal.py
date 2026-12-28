"""Carrusel «el portal y tu web, con honestidad» (28-12-2026). Lavanda claro, tinta morada muy oscura y violeta
para la web; el portal siempre en gris. Cada lámina compara una cosa en dos columnas: EN EL PORTAL a la izquierda,
EN TU WEB a la derecha. Portada y cierre en morado oscuro; la lámina 7 es la tabla para guardar.
python3 plano-portal.py CARPETA"""
import sys, base64, os
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
logo = b64(R + '../../assets/logo-blanco.png')
VIO, TINTA, FONDO, OSC, GRIS, CLARO = '#6A3FD8', '#1E1433', '#EFECF6', '#21163B', '#8E8A99', '#C9B8FF'
CSS = f'''*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:{FONDO};color:{TINTA};font-family:Poppins;overflow:hidden;position:relative}}
.p{{position:absolute;inset:84px 84px 150px}}h1{{font-weight:700;letter-spacing:-.035em;line-height:1.06;font-size:74px}}
em{{font-family:Lora;font-style:italic;font-weight:500;color:{VIO}}}
.k{{display:flex;align-items:center;gap:18px;font-size:28px;font-weight:700;letter-spacing:.1em;color:{VIO};margin-bottom:18px}}
.k b{{width:58px;height:58px;border-radius:50%;background:{VIO};color:#fff;display:flex;align-items:center;justify-content:center;font-size:30px;letter-spacing:0}}
.sub{{font-size:33px;line-height:1.36;margin-top:18px;max-width:900px;color:#463d5a}}
.dos,.blk{{position:absolute;left:0;right:0;bottom:0}}.dos{{display:flex;gap:26px;align-items:stretch}}.c>*:not(.tag):not(.pie){{zoom:1.22}}.blk{{display:flex;flex-direction:column;justify-content:space-between}}
.c{{flex:1;border-radius:20px;padding:26px 26px 24px;display:flex;flex-direction:column;font-family:Inter}}
.c.po{{background:#E2DFE8;color:#5c5868}}.c.we{{background:#fff;box-shadow:0 22px 60px #21163b26;border:3px solid {VIO}}}
.tag{{align-self:flex-start;font:700 21px Poppins;letter-spacing:.12em;padding:6px 14px;border-radius:6px;margin-bottom:18px}}
.po .tag{{background:#cbc7d3;color:#5c5868}}.we .tag{{background:{VIO};color:#fff}}
.pie{{font-size:26px;line-height:1.35;margin-top:auto;padding-top:18px}}.we .pie{{color:{TINTA}}}
.f{{position:absolute;left:84px;right:84px;bottom:56px;display:flex;justify-content:space-between;font-size:28px;font-weight:500}}'''

def casa(w, h, c1='#C9BFAE', c2='#A99C86', cielo='#DCD6CC'):  # foto de fachada, dibujo plano
    return f'''<svg width={w} height={h} viewBox="0 0 300 200" preserveAspectRatio="xMidYMid slice" style="display:block"><rect width=300 height=200 fill="{cielo}"/>
<rect x=50 y=40 width=200 height=170 fill="{c1}"/>{''.join(f'<rect x={68+c*46} y={56+r*44} width=28 height=32 fill="{c2}"/>' for r in range(3) for c in range(4))}<rect y=180 width=300 height=20 fill="{c2}"/></svg>'''

def ficha(nombre, precio, mia=False, w=240):
    borde = f'border:4px solid {VIO};box-shadow:0 10px 30px #6a3fd855' if mia else 'border:2px solid #d0ccd8'
    return f'''<div style="width:{w}px;background:#fff;border-radius:10px;overflow:hidden;{borde};flex:none">{casa(w, w*0.5, *(('#D9CCF5','#B9A3F0','#EDE7FB') if mia else ()))}
<div style="padding:8px 12px 10px;font-family:Inter"><div style="font-weight:700;font-size:20px;color:#333">{precio}</div><div style="font-size:15px;color:{VIO if mia else '#888'};font-weight:{700 if mia else 400}">{nombre}</div></div></div>'''

def navegador(url, cuerpo, alto):
    return f'''<div style="background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 20px 50px #0003">
<div style="height:40px;background:#e7e3ef;display:flex;align-items:center;gap:8px;padding:0 14px"><i style="width:12px;height:12px;border-radius:50%;background:#e06c5a"></i><i style="width:12px;height:12px;border-radius:50%;background:#e8c04a"></i><i style="width:12px;height:12px;border-radius:50%;background:#5cb85c"></i><span style="margin-left:12px;background:#fff;border-radius:7px;padding:3px 14px;font:400 16px Inter;color:#667">{url}</span></div>
<div style="height:{alto}px;position:relative;overflow:hidden">{cuerpo}</div></div>'''

pagina_web = lambda t, b, alto, f=52: navegador('tuinmobiliaria.es/vender/gracia', f'''<div style="padding:26px 30px;font-family:Inter"><div style="font:700 {f}px/1.08 Poppins;letter-spacing:-.03em;color:{TINTA}">{t}</div>
<div style="font-size:20px;color:#5a5168;margin:12px 0 16px;line-height:1.35">{b}</div><div style="background:{VIO};color:#fff;border-radius:10px;padding:14px;text-align:center;font:600 21px Poppins">Valorar mi piso</div></div>''', alto)

rejilla = ''.join(ficha(n, p, n == 'Tu agencia', 196) for n, p in [('Fincas Mar', '310.000 €'), ('Casa Nova', '289.000 €'), ('Tu agencia', '298.000 €'), ('Inmo Plaza', '295.000 €')])

S = [
 ('1-portada', f'''<div class=k style="color:{CLARO}">PARA INMOBILIARIAS · CON HONESTIDAD</div>
  <h1 style="font-size:96px;color:#fff">El portal te trae compradores.</h1><h1 style="font-size:96px;color:{CLARO};margin-top:18px">¿Quién te trae al que vende?</h1>
  <div style="position:absolute;left:0;right:0;bottom:0;display:flex;gap:24px;align-items:flex-end">
   <div style="flex:1;background:#3a2f55;border-radius:18px;padding:20px 20px 24px"><div style="font:700 20px Poppins;letter-spacing:.12em;color:#b3abc4;margin-bottom:14px">EL PORTAL</div><div style="display:flex;flex-wrap:wrap;gap:12px;opacity:.9">{''.join(ficha(n, p, False, 190) for n, p in [('Fincas Mar', '310.000 €'), ('Inmo Plaza', '295.000 €'), ('Casa Nova', '289.000 €'), ('Pisos Sol', '301.000 €')])}</div></div>
   <div style="flex:1.05"><div style="font:700 20px Poppins;letter-spacing:.12em;color:{CLARO};margin-bottom:14px">TU WEB</div>{pagina_web('¿Vendes tu piso en Gràcia?', 'Te decimos cuánto vale y quién irá a verlo.', 330, 46)}</div></div>'''),
 ('2-lo-mejor', f'''<div class=k>PRIMERO, LO JUSTO</div><h1>En esto el portal <em>gana siempre</em></h1><p class=sub>Ahí están los compradores, buscando. Tu web no va a competir con eso, ni falta que hace.</p>
  <div class=blk style="background:#fff;border-radius:20px;padding:34px 34px;box-shadow:0 22px 60px #21163b1f;font-family:Inter">
   <div style="display:flex;gap:16px;align-items:center;border:2px solid #d6d2de;border-radius:40px;padding:12px 24px;font-size:30px;color:#555"><span>⌕</span>Pisos en venta en Gràcia</div>
   <div style="font-size:22px;color:#888;margin:16px 4px 16px">Ejemplo de búsqueda en un portal · cientos de resultados</div>
   <div style="display:flex;gap:16px;overflow:hidden">{rejilla.replace(f'border:4px solid {VIO};box-shadow:0 10px 30px #6a3fd855', 'border:2px solid #d0ccd8').replace(f'color:{VIO};font-weight:700', 'color:#888;font-weight:400').replace('#D9CCF5', '#C9BFAE').replace('#B9A3F0', '#A99C86').replace('#EDE7FB', '#DCD6CC')}</div>
   <div style="display:flex;gap:22px;margin-top:26px">{''.join(f'<div style="flex:1;background:#F3F1F7;border-radius:14px;padding:24px 24px;font-size:30px;line-height:1.3"><b style="color:{VIO};font-size:36px">✓</b> {t}</div>' for t in ['Tiene a la gente que ya busca piso.', 'Les deja comparar muchos a la vez.'])}</div>
   <div style="margin-top:4px;font:600 34px Poppins;color:{TINTA}">Sigue subiendo ahí tus pisos.</div></div>'''),
 ('3-el-que-vende', f'''<div class=k><b>1</b>EL QUE VENDE</div><h1>Tu web le habla <em>al dueño</em></h1><p class=sub>El portal está hecho para el que compra. Y al que vende le ofrece anunciarse él solo.</p>
  <div class=dos><div class="c po"><span class=tag>EN EL PORTAL</span>
   <div style="background:#fff;border-radius:12px;padding:22px;text-align:center"><div style="font-size:24px;color:#666;margin-bottom:14px">¿Quieres vender tu casa?</div><div style="background:#9a95a5;color:#fff;border-radius:10px;padding:16px;font:600 24px Poppins">Publica tu anuncio gratis</div><div style="font-size:19px;color:#999;margin-top:10px">Particulares</div></div>
   <div class=pie>Le invitan a vender sin agencia.</div></div>
   <div class="c we"><span class=tag>EN TU WEB</span>{pagina_web('¿Vendes tu piso en Gràcia?', 'Te decimos cuánto vale y quién irá a verlo.', 300, 36)}<div class=pie><b>Una página solo para él</b>, con el nombre de su barrio.</div></div></div>'''),
 ('4-sin-vecinos', f'''<div class=k><b>2</b>SIN VECINOS</div><h1>Tus pisos, <em>sin la competencia al lado</em></h1><p class=sub>En el portal tu anuncio sale entre los de las agencias de tu calle. En tu web solo salen los tuyos.</p>
  <div class=dos><div class="c po"><span class=tag>EN EL PORTAL</span>
   <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">{''.join(ficha(n, p, n == 'Tu agencia', 150) for n, p in [('Fincas Mar', '310.000 €'), ('Tu agencia', '298.000 €'), ('Casa Nova', '289.000 €'), ('Inmo Plaza', '295.000 €')])}</div>
   <div class=pie>Uno entre muchos.</div></div>
   <div class="c we"><span class=tag>EN TU WEB</span>
   <div style="display:flex;flex-direction:column;gap:12px">{''.join(f'<div style="display:flex;gap:14px;align-items:center;background:#F6F3FD;border-radius:12px;padding:10px">{casa(120, 74, "#D9CCF5", "#B9A3F0", "#EDE7FB")}<div style="font-size:20px;line-height:1.3"><b style="font-size:23px">{p}</b><br>{d}</div></div>' for p, d in [('298.000 €', 'Calle Verdi · 3 hab.'), ('342.000 €', 'Travessera · ático'), ('265.000 €', 'Plaça del Sol · 2 hab.')])}</div>
   <div class=pie><b>Solo los tuyos</b>, con tu nombre.</div></div></div>'''),
 ('5-tu-cara', f'''<div class=k><b>3</b>QUIÉN ERES</div><h1>En el portal <em>todos parecéis iguales</em></h1><p class=sub>Misma ficha, misma letra, mismo botón. El dueño no ve quién irá a su casa ni cómo trabajáis.</p>
  <div class=dos><div class="c po"><span class=tag>EN EL PORTAL</span>
   <div style="background:#fff;border-radius:12px;padding:20px;display:flex;gap:16px;align-items:center"><div style="width:70px;height:70px;border-radius:12px;background:#d6d2de;flex:none"></div><div style="font-size:21px;line-height:1.35">Profesional<br><span style="color:#999">Ref. 4471 · Ver teléfono</span></div></div>
   <div style="background:#fff;border-radius:12px;padding:20px;margin-top:12px;font-size:21px;color:#999;line-height:1.4">Logo pequeño en la esquina. Nada más.</div>
   <div class=pie>Una referencia y un teléfono.</div></div>
   <div class="c we"><span class=tag>EN TU WEB</span>
   <div style="display:flex;gap:16px;align-items:center"><div style="width:110px;height:110px;border-radius:50%;background:linear-gradient(#C9B8FF,#8f6ef0);flex:none;display:flex;align-items:center;justify-content:center;color:#fff;font:700 40px Poppins">L</div><div style="font-size:21px;line-height:1.35"><b style="font-size:26px">Laura</b><br>Lleva los pisos de Gràcia</div></div>
   <div style="margin-top:16px;font-size:21px;line-height:1.45;color:#3a3248">✓ Cómo hacemos la valoración<br>✓ Cuándo hacemos las fotos<br>✓ Qué pasa la primera semana</div>
   <div style="background:#25D366;color:#fff;border-radius:10px;padding:13px;text-align:center;font:600 21px Poppins;margin-top:16px">Escribir a Laura</div>
   <div class=pie><b>Tu cara y tu forma de trabajar.</b></div></div></div>'''),
 ('6-es-tuya', f'''<div class=k><b>4</b>ES TUYA</div><h1>Si dejas de pagar, <em>tu web sigue ahí</em></h1><p class=sub>En el portal estás mientras pagas. Tu web es tuya: Google y ChatGPT la siguen encontrando cuando alguien busca tu barrio.</p>
  <div class=dos><div class="c po"><span class=tag>EN EL PORTAL</span>
   <div style="background:#fff;border-radius:12px;padding:22px;font-size:22px"><div style="display:flex;justify-content:space-between;align-items:center"><span>Plan profesional</span><span style="width:70px;height:38px;border-radius:20px;background:#ccc;position:relative"><i style="position:absolute;left:4px;top:4px;width:30px;height:30px;border-radius:50%;background:#fff"></i></span></div>
   <div style="font:700 58px Poppins;color:#9a95a5;margin-top:22px">0</div><div style="color:#999">anuncios activos</div></div>
   <div class=pie>Desapareces al día siguiente.</div></div>
   <div class="c we"><span class=tag>EN TU WEB</span>
   <div style="border:2px solid #d6d2de;border-radius:30px;padding:10px 18px;font-size:20px;color:#555">⌕ vender piso en Gràcia</div>
   <div style="margin-top:14px;font-size:16px;color:#1a7f37">tuinmobiliaria.es › vender › gracia</div><div style="font:600 23px Poppins;color:#3b2bb0;margin-top:2px">¿Vendes tu piso en Gràcia? Así vendemos en tu barrio</div><div style="font-size:17px;color:#666;margin-top:4px;line-height:1.35">Las ventas de tu calle y cuánto vale tu piso...</div>
   <div class=pie><b>Sigue saliendo</b>, pagues o no a nadie.</div></div></div>'''),
 ('7-tabla', f'''<div class=k>GUÁRDALA</div><h1>Lo justo: <em>los dos</em></h1><p class=sub>El portal para el que compra. Tu web para el que vende.</p>
  <div class=blk style="background:#fff;border-radius:20px;box-shadow:0 22px 60px #21163b1f;overflow:hidden;font-family:Inter;justify-content:stretch">
   <div style="display:grid;grid-template-columns:2.3fr 1fr 1fr;font:700 24px Poppins;letter-spacing:.06em;background:#F3F1F7"><div style="padding:22px 28px"></div><div style="padding:22px;text-align:center;color:{GRIS}">PORTAL</div><div style="padding:22px;text-align:center;background:{VIO};color:#fff">TU WEB</div></div>
   ''' + ''.join(f'''<div style="flex:1;display:grid;grid-template-columns:2.3fr 1fr 1fr;border-top:2px solid #ece9f2;font-size:31px;align-items:center"><div style="padding:18px 30px;line-height:1.25">{t}</div><div style="text-align:center;font-size:40px;font-weight:700;color:{'#2f9e5b' if a else '#c6c2ce'}">{'✓' if a else '—'}</div><div style="text-align:center;font-size:40px;font-weight:700;color:{'#2f9e5b' if b else '#c6c2ce'};background:#F7F4FF;align-self:stretch;display:flex;align-items:center;justify-content:center">{'✓' if b else '—'}</div></div>''' for t, a, b in [
    ('Gente que ya busca piso', True, False), ('Comparar muchos pisos', True, False), ('Una página para el que vende', False, True),
    ('Sin la competencia al lado', False, True), ('Tu cara y tu forma de trabajar', False, True), ('Sigue si dejas de pagar', False, True)]) + '''</div>'''),
 ('8-cierre', f'''<h1 style="font-size:64px;color:#fff;max-width:900px">Al que compra ya lo tienes. <span style="color:{CLARO}">Ahora, al que vende.</span></h1>
  <div style="margin-top:30px;display:flex;align-items:center;gap:20px"><span style="background:#FFD84D;color:#111;font-weight:700;font-size:36px;padding:6px 22px;border-radius:8px">NUEVO</span><span style="color:#fff;font-size:36px;font-weight:600;line-height:1.25">Te diseñamos <span style="color:#FFD84D">GRATIS</span> la página para captar pisos en tu barrio.</span></div>
  <div style="position:absolute;left:40px;right:40px;top:370px">{navegador('tuinmobiliaria.es/vender/gracia', f"""<div style="display:flex;height:100%"><div style="flex:1.2;padding:30px 34px;font-family:Inter"><div style="font:700 46px/1.08 Poppins;letter-spacing:-.03em;color:{TINTA}">¿Vendes tu piso en Gràcia?</div><div style="font-size:21px;color:#5a5168;margin:14px 0 20px;line-height:1.35">Te decimos cuánto vale y quién irá a verlo. Sin compromiso.</div>
   <div style="display:flex;flex-direction:column;gap:12px"><div style="background:{VIO};color:#fff;border-radius:10px;padding:16px;text-align:center;font:600 22px Poppins">Valorar mi piso</div><div style="background:#25D366;color:#fff;border-radius:10px;padding:16px;text-align:center;font:600 22px Poppins">WhatsApp</div></div></div>
   <div style="flex:1">{casa(420, 440, '#D9CCF5', '#B9A3F0', '#EDE7FB')}</div></div>""", 420)}</div>
  <div style="position:absolute;left:0;right:0;bottom:0;background:{VIO};border-radius:16px;padding:26px 34px;color:#fff;font-size:36px;font-weight:600;line-height:1.3">Comenta <span style="color:#FFD84D">PISOS</span> y te enseñamos gratis cómo quedaría en tu web.</div>'''),
]
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, (n, h) in enumerate(S):
        osc = n in ('1-portada', '8-cierre')
        g.set_content(f'''<style>{CSS}{"body{background:"+OSC+"}" if osc else ""}</style><div class=p>{h}</div><div class=f style="color:{"#e6e0f5" if osc else TINTA}"><span style="display:flex;gap:18px;align-items:center"><img src="data:image/png;base64,{logo}" style="height:32px;filter:invert({0 if osc else 1})">Webs para inmobiliarias</span><span>{"Desliza →" if i == 0 else "Ejemplo inventado" if 0 < i < 6 else ""}</span></div>''')
        g.wait_for_timeout(300)
        g.evaluate("(()=>{const s=document.querySelector('.sub'),d=document.querySelector('.dos,.blk'),P=document.querySelector('.p');if(!s||!d)return;d.style.top=(s.getBoundingClientRect().bottom-P.getBoundingClientRect().top+48)+'px'})()")
        print(n, g.evaluate("(()=>{const s=document.querySelector('.sub'),d=document.querySelector('.dos,.blk');if(!s||!d)return'';return 'hueco '+Math.round(d.getBoundingClientRect().top-s.getBoundingClientRect().bottom)})()"))
        g.screenshot(path=f'{out}/{n}.jpg', type='jpeg', quality=93)
    b.close()
