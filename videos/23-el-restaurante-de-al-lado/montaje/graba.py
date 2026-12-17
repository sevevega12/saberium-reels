import asyncio,sys,os
from playwright.async_api import async_playwright
M=sys.argv[1]
async def m():
    os.makedirs('fr',exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--allow-file-access-from-files","--disable-web-security"]); g=await b.new_page(viewport={"width":1080,"height":1920}); g.on('pageerror',lambda e:print('ERR',e)); await g.goto("file:///home/claude/w/r/r.html"); print(await g.evaluate('listo()'))
        if M=='suelta':
            for n in ['mar','res','cli','pin','ele','pel','gim','flo']: await g.evaluate(f"suelta('{n}')"); await g.screenshot(path=f"s_{n}.jpg",type="jpeg",quality=88)
        elif M=='foto':
            for i,t in enumerate(sys.argv[2].split(',')): await g.evaluate(f"cuadro({t})"); await g.screenshot(path=f"q{i:02d}.jpg",type="jpeg",quality=88)
        else:
            a,z=map(int,sys.argv[2].split(':'))
            for i in range(a,z): await g.evaluate(f"cuadro({i/30})"); await g.screenshot(path=f"fr/{i:04d}.jpg",type="jpeg",quality=95)
        await b.close()
asyncio.run(m())
