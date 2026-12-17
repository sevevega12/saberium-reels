from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=3); g=c.new_page()
    for n in 'trufa cita aviso mala'.split(): g.goto(f'file://{__import__("os").getcwd()}/{n}.html'); g.wait_for_timeout(500); g.screenshot(path=f'{n}.png')
    b.close()
