# Capturas de las webs de inmobiliaria del 21 de diciembre de 2026 (desde pantallas/).
import os
from playwright.sync_api import sync_playwright
L=[('clon-a','clon.html?n=Inmobiliaria García'),('clon-b','clon.html?n=Inmobiliaria Sol'),('clon-c','clon.html?n=Inmobiliaria Centro'),('albar','albar.html'),('portal','portal.html'),('cielo','cielo.html'),('nido','nido.html')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=3); g=c.new_page()
    for n,u in L: g.goto(f'file://{os.getcwd()}/{u}'); g.wait_for_timeout(600); g.screenshot(path=f'{n}.png')
    b.close()
