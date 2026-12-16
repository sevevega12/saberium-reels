import sys,base64
from playwright.sync_api import sync_playwright
S={
'p1':('1-fallo','Tu cliente quiere<br>pedirte <i>cita.</i>','Tu web no tiene por dónde.'),
'p2':('2-solucion','Un botón.<br>Y ya puede <i>entrar.</i>','Se lo ponemos donde se ve, a la primera.'),
'p3':('3-oferta','¿Abrimos <i>la tuya?</i>','Te enseñamos gratis cómo quedaría.<br><b>Responde WEB</b> a esta historia.'),
'nav':('navidad','Esta Navidad,<br>regálate <i>una web.</i>','Te enseñamos gratis cómo quedaría.<br><b>Responde WEB</b> a esta historia.'),
'desc':('descuento','Tu web nueva,<br>por <i>Navidad.</i>','Hasta el 31 de diciembre.<br><b>Responde WEB</b> a esta historia.')}
pct=sys.argv[1]; ks=sys.argv[2:] or list(S)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':1080,'height':1920})
    for k in ks:
        n,h,t=S[k]; im=base64.b64encode(open(f'work/{k}_{pct}.png','rb').read()).decode()
        g.set_content(f'''<style>*{{margin:0}}body{{width:1080px;height:1920px;background:url(data:image/png;base64,{im}) center/cover;color:#fff;font-family:Poppins;overflow:hidden}}
        .t{{position:absolute;left:90px;right:90px;top:262px}}h1{{font-weight:700;font-size:94px;line-height:1.06;letter-spacing:-.03em;text-wrap:balance}}i{{font-family:Lora;font-style:italic;font-weight:500;letter-spacing:-.02em}}
        p{{margin-top:26px;font-size:40px;line-height:1.35;font-weight:400;color:#e6edff}}b{{font-weight:700;color:#fff}}</style><div class=t><h1>{h}</h1><p>{t}</p></div>''')
        g.wait_for_timeout(500); g.screenshot(path=f'work/out_{n}.jpg',type='jpeg',quality=93)
    b.close()
