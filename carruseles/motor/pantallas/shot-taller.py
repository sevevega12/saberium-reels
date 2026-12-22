# Capturas de las webs de taller del 22 de diciembre de 2026 (desde pantallas/).
import os
from playwright.sync_api import sync_playwright
L=['biela','biela-foto','biela-itv','biela-estado','taller-mala']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=3); g=c.new_page()
    for n in L: g.goto(f'file://{os.getcwd()}/{n}.html'); g.wait_for_timeout(600); g.screenshot(path=f'{n}.png')
    b.close()
