import sys,base64
from playwright.sync_api import sync_playwright
W='Comenta <b>WEB</b> y te enseñamos gratis<br>cómo quedaría la tuya.'
S=[('cover','1-portada','cosas que mira<br>tu cliente <i>antes<br>de llamarte</i>','',1),
('lupa','2-que-haces','Qué haces,<br><i>a la primera</i>','Sin buscarlo y sin palabras raras.',0),
('pin','3-donde','Dónde estás<br>y <i>cuándo abres</i>','Dirección y horario a la vista. Y al día.',1),
('estrella','4-fiar','Si eres<br><i>de fiar</i>','Fotos reales de tu trabajo<br>y opiniones de verdad.',0),
('precio','5-precio','Cuánto cuesta,<br><i>más o menos</i>','Con un «desde» ya se anima a preguntarte.',1),
('mensaje','6-escribirte','Cómo<br><i>escribirte</i>','La más importante: un botón<br>grande, a un toque.',0),
('web','7-oferta','¿Tu web tiene<br><i>las cinco?</i>',W,1)]
pct=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':1080,'height':1350})
    for i,(k,n,h,t,d) in enumerate(S):
        im=base64.b64encode(open(f'work/{k}_{pct}.png','rb').read()).decode(); c='#fff' if d else '#04051C'; c2='#e9eeff' if d else '#2b3157'
        pos='left:84px;right:60px;bottom:96px' if k=='cover' else 'left:84px;right:60px;top:92px'
        num='' if k in('cover','web') else f'<span>{i}</span>'
        g.set_content(f'''<style>*{{margin:0}}body{{width:1080px;height:1350px;background:url(data:image/png;base64,{im}) center/cover;color:{c};font-family:Poppins;overflow:hidden}}
        .t{{position:absolute;{pos}}}h1{{font-weight:700;font-size:{92 if k=='cover' else 104}px;line-height:1.05;letter-spacing:-.035em}}i{{font-family:Lora;font-style:italic;font-weight:500;letter-spacing:-.02em}}
        p{{margin-top:26px;font-size:41px;line-height:1.35;color:{c2}}}b{{font-weight:700;color:{c}}}span{{position:absolute;right:24px;top:0;font-weight:700;font-size:88px;line-height:1.05;opacity:.28;letter-spacing:-.04em}}</style><div class=t>{num}<h1>{h}</h1>{f"<p>{t}</p>" if t else ""}</div>''')
        g.wait_for_timeout(400); g.screenshot(path=f'work/out_{n}.jpg',type='jpeg',quality=93)
    b.close()
