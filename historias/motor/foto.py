"""Historias con foto real de móvil y texto como el de Instagram. Sin 3D.
foto(entrada, salida, [(texto, y, tamaño)], firma=None, pantalla=(html, 4 esquinas en px de 1080x1920))"""
import base64, os, cv2, numpy as np
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)) + '/'
def foto(ent, sal, textos, firma=None, pantalla=None):
    im = cv2.resize(cv2.imread(ent), (1080, 1920), interpolation=cv2.INTER_AREA)
    logo = base64.b64encode(open(R + '../../assets/logo-blanco.png', 'rb').read()).decode()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        if pantalla:
            g = b.new_page(viewport={'width': 480, 'height': 1000}); g.set_content(pantalla[0]); g.wait_for_timeout(200)
            s = cv2.imdecode(np.frombuffer(g.screenshot(), np.uint8), 1)
            M = cv2.getPerspectiveTransform(np.float32([[0, 0], [480, 0], [480, 1000], [0, 1000]]), np.float32(pantalla[1]))
            w = cv2.warpPerspective(s, M, (1080, 1920), flags=cv2.INTER_AREA)
            z = np.zeros((1920, 1080), np.uint8); cv2.fillConvexPoly(z, np.int32(pantalla[1]), 255, cv2.LINE_AA)
            gr = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); z[gr < 120] = 0
            z = cv2.GaussianBlur(z, (3, 3), 0)[..., None] / 255.
            im = (im * (1 - z) + w * .97 * z).astype(np.uint8)
        f = base64.b64encode(cv2.imencode('.jpg', im, [1, 95])[1]).decode()
        t = ''.join(f'<div class=t style="top:{y}px;font-size:{n}px"><span>{x}</span></div>' for x, y, n in textos)
        if firma: t += f'<div class=s><img src="data:image/png;base64,{logo}"><span>{firma}</span></div>'
        g = b.new_page(viewport={'width': 1080, 'height': 1920})
        g.set_content(f'''<style>*{{margin:0}}body{{width:1080px;height:1920px;background:url(data:image/jpeg;base64,{f});font-family:Inter,Poppins;overflow:hidden}}
        .t{{position:absolute;left:70px;right:70px;text-align:center;font-weight:600;line-height:1.5;letter-spacing:-.02em}}.t span{{background:#fff;color:#111;padding:.14em .4em .18em;border-radius:.28em;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
        .s{{position:absolute;left:70px;right:70px;bottom:360px;background:#0A22F1;color:#fff;border-radius:22px;padding:34px 40px;font-size:38px;line-height:1.35;font-weight:500}}.s img{{height:36px;display:block;margin-bottom:16px}}</style>{t}''')
        g.wait_for_timeout(400); g.screenshot(path=sal, type='jpeg', quality=93); b.close()
