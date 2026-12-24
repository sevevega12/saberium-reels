"""Carrusel plano del 24-12-2026: las cinco búsquedas de un propietario antes de llamar a una agencia.
Fondo papel claro, barras de búsqueda dibujadas en HTML y, en cada lámina, lo que debería encontrar. Sin 3D.
python3 plano-busquedas.py CARPETA"""
import sys, base64, os
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
logo = b64(R + '../../assets/logo-blanco.png')
import cv2, numpy as np
_m = cv2.imread(R + '../../historias/motor/pagina-movil.png', cv2.IMREAD_UNCHANGED).astype(np.float32)
_h, _w = _m.shape[:2]; _yy, _xx = np.mgrid[0:_h, 0:_w]
_d = np.minimum(np.minimum(_xx, _w - 1 - _xx), np.minimum(_yy, _h - 1 - _yy)).astype(np.float32)
_sombra = _m[..., 3] < 235  # solo la sombra se apaga hacia los bordes; móvil y sello quedan opacos
_m[..., 3] = np.where(_sombra, _m[..., 3] * np.clip(_d / 120, 0, 1) * .6, _m[..., 3])
movil = base64.b64encode(cv2.imencode('.png', _m.astype(np.uint8))[1]).decode()
CSS = '''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#F4F1EA;color:#111;font-family:Poppins;overflow:hidden;position:relative}
.p{position:absolute;inset:84px 84px 150px}h1{font-weight:700;letter-spacing:-.035em;line-height:1.06;font-size:84px}
mark{background:none;color:#0A22F1}p{font-size:38px;line-height:1.4;margin-top:26px}
.q{display:flex;align-items:center;gap:26px;background:#fff;border-radius:60px;padding:30px 40px;font-size:40px;font-family:Inter;box-shadow:0 10px 30px #0001,0 0 0 2px #e2ddd2}
.q i{font-style:normal;width:3px;height:46px;background:#0A22F1;display:inline-block;margin-left:4px;vertical-align:middle}
.lab{font-size:28px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#7a7466;margin:0 0 18px 10px}
.num{position:absolute;right:0;top:-14px;font-size:150px;font-weight:700;color:#e3ddcf;letter-spacing:-.05em;line-height:1}
.w{position:absolute;left:0;right:0;bottom:0;background:#fff;border-radius:22px;padding:40px 44px;box-shadow:0 18px 40px #0000000d,0 0 0 2px #e2ddd2;font-family:Inter}
.url{font-size:26px;color:#5b6173;margin-bottom:12px}.wt{font-family:Poppins;font-weight:700;font-size:48px;line-height:1.12;letter-spacing:-.02em}
.btn{background:#0A22F1;color:#fff;font-family:Poppins;font-weight:600;font-size:32px;padding:20px 30px;border-radius:10px;display:inline-block}
.f{position:absolute;left:84px;right:84px;bottom:56px;display:flex;justify-content:space-between;font-size:28px;font-weight:500;color:#111}
.f img{filter:invert(1)}small{font-size:28px;color:#5b6173}'''
lupa = '<svg width=46 height=46 viewBox="0 0 24 24" style="flex:none"><circle cx=10 cy=10 r=7 fill=none stroke="#5b6173" stroke-width=2.4 /><path d="M15 15l6 6" stroke="#5b6173" stroke-width=2.4 stroke-linecap=round /></svg>'
def q(t): return f'<div class=q>{lupa}<span>{t}<i></i></span></div>'
def lam(n, busca, titulo, frase, web):
    return (f'<div class=lab>Búsqueda <b style="color:#0A22F1">{n}</b> de 5 · el propietario escribe</div>{q(busca)}<h1 style="margin-top:54px;font-size:72px">{titulo}</h1><p>{frase}</p>{web}')
fila = lambda a, b, c='': f'<div style="display:flex;justify-content:space-between;align-items:center;padding:20px 0;{c}"><span style="font-size:32px;font-weight:600">{a}</span><small>{b}</small></div>'
linea = lambda w: f'<div style="height:16px;border-radius:8px;background:#e9e6df;width:{w}%;margin-top:14px"></div>'
S = [
 ('1-portada', f'''<div style="position:absolute;top:0;left:0;right:0">{q('vender mi piso en')}
  <div style="background:#fff;border-radius:0 0 30px 30px;margin:-30px 22px 0;padding:46px 40px 18px;font-family:Inter;font-size:33px;color:#3b3f4c;box-shadow:0 0 0 2px #e2ddd2">'''
  + ''.join(f'<div style="display:flex;gap:22px;align-items:center;padding:13px 0">{lupa.replace("46","30")}<span>vender mi piso en <b style="color:#111">{x}</b></span></div>' for x in ('Ruzafa', 'Ruzafa cuánto vale', 'Ruzafa inmobiliaria', 'Ruzafa sin agencia')) +
  '''</div></div><h1 style="position:absolute;top:540px;font-size:128px">Antes de<br>llamarte,<br><mark>te busca.</mark></h1><p style="position:absolute;bottom:0;font-size:40px;font-weight:500">Las cinco búsquedas de un propietario y qué debería encontrar de tu agencia.</p>'''),
 ('2-cuanto-vale', lam(1, 'cuánto vale mi piso en Ruzafa', 'Una página de <mark>su barrio</mark>', 'No una calculadora de toda España. Su barrio, con lo que tú ya has vendido allí.',
  f'<div class=w><div class=url>tuagencia.es/vender-en-ruzafa</div><div class=wt>¿Cuánto vale tu piso en Ruzafa?</div>'
  + fila('Vendido · calle Sueca', '3 hab. · hace 2 meses', 'margin-top:14px;border-top:2px solid #eee') + fila('Vendido · calle Cádiz', '2 hab. · hace 5 meses', 'border-top:2px solid #eee')
  + '<div class=btn style="margin-top:18px">Quiero saber cuánto vale el mío</div></div>')),
 ('3-opiniones', lam(2, 'inmobiliaria Ruzafa opiniones', 'Lo que dicen <mark>los que vendieron</mark>', 'No los que compraron. Pide la reseña al propietario el día de la firma y ponla en tu web.',
  '<div class=w style="display:flex;flex-direction:column;gap:22px">' + ''.join(f'<div style="display:flex;gap:26px;align-items:flex-start"><div style="width:84px;height:84px;border-radius:50%;background:#e9e6df;flex:none"></div><div style="flex:1"><div style="font-size:30px;font-weight:600">{t}</div>{linea(92)}{linea(70)}</div></div>' for t in ('Reseña de un propietario que vendió contigo', 'Con su nombre y su calle, si te deja')) + '</div>')),
 ('4-comision', lam(3, 'comisión inmobiliaria por vender piso', 'Qué haces tú <mark>por esa comisión</mark>', 'Si no lo explicas, solo compara el número. Cuéntale cada paso, sin letra pequeña.',
  '<div class=w><div class=wt style="font-size:42px;margin-bottom:10px">Qué hacemos por tu piso</div>' + ''.join(f'<div style="display:flex;gap:20px;align-items:center;padding:11px 0;font-size:32px"><b style="color:#0A22F1;font-family:Poppins;width:28px;flex:none">{i}</b>{t}</div>' for i, t in ((1, 'Te decimos el precio con ventas reales'), (2, 'Fotos, plano y vídeo del piso'), (3, 'Solo visitas con la financiación mirada'), (4, 'Te acompañamos hasta la notaría'))) + '</div>')),
 ('5-tu-nombre', lam(4, 'Inmobiliaria Tu Nombre', 'Tu web, <mark>antes que el portal</mark>', 'Busca tu nombre. Si sale antes el portal, verá tus pisos al lado de los de otras diez agencias.',
  '<div class=w>' + ''.join(f'<div style="padding:16px 0;{b}"><div class=url style="margin:0">{u}</div><div style="font-size:36px;font-weight:600;color:{c};margin-top:4px">{t}</div></div>' for u, t, c, b in (('tuagencia.es', 'Inmobiliaria Tu Nombre · Vende tu piso en Ruzafa', '#0A22F1', ''), ('portal de pisos', 'Tu Nombre · 46 anuncios · ver todos', '#8a8f9c', 'border-top:2px solid #eee'), ('directorio de empresas', 'Tu Nombre · dirección y horario', '#8a8f9c', 'border-top:2px solid #eee'))) + '</div>')),
 ('6-su-caso', lam(5, 'vender piso heredado entre hermanos', 'Una respuesta <mark>a su caso</mark>', 'Herencia, divorcio, inquilino dentro. Una página por cada lío que resuelves cada semana.',
  '<div class=w><div class=url>tuagencia.es/vender-piso-heredado</div><div class=wt>Vender un piso heredado: lo que hay que tener antes de ponerlo en venta</div>'
  + ''.join(f'<div style="display:flex;gap:16px;align-items:center;font-size:30px;margin-top:16px"><span style="width:30px;height:30px;border-radius:7px;border:3px solid #0A22F1;flex:none"></span>{t}</div>' for t in ('Aceptación de la herencia', 'Acuerdo entre los herederos', 'Impuestos que paga cada uno')) + '</div>')),
 ('7-cierre', f'''<div style="display:inline-block;background:#FFD84D;color:#111;font-weight:700;font-size:38px;padding:8px 24px;border-radius:8px;margin-bottom:22px">NUEVO</div><h1 style="font-size:68px">Te diseñamos <span style="background:#FFD84D;padding:0 12px;border-radius:8px">GRATIS</span> la página que encuentra cuando busca su barrio.</h1><div style="font-size:42px;font-weight:600;margin-top:24px;color:#0A22F1">Comenta PISOS y te la enseñamos.</div>
  <img src="data:image/png;base64,{movil}" style="position:absolute;width:600px;left:210px;top:470px">'''),
]
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, (n, h) in enumerate(S):
        g.set_content(f'''<style>{CSS}</style><div class=p>{h}</div><div class=f><span style="display:flex;gap:18px;align-items:center"><img src="data:image/png;base64,{logo}" style="height:32px">Webs para inmobiliarias</span><span>{"Desliza" if i == 0 else "Ejemplo inventado" if 0 < i < 6 else ""}</span></div>''')
        g.wait_for_timeout(300)
        print(n, g.evaluate("(()=>{const v=document.querySelector('.p>.w');if(!v)return'';const t=v.getBoundingClientRect().top;return [...document.querySelectorAll('.p>h1,.p>p')].map(e=>Math.round(t-e.getBoundingClientRect().bottom))+''})()"))
        g.screenshot(path=f'{out}/{n}.jpg', type='jpeg', quality=93)
    b.close()
