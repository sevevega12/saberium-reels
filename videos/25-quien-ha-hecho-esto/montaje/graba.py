import asyncio,sys,os
from playwright.async_api import async_playwright
fo=sys.argv[1]=='foto'; L=[float(x) for x in sys.argv[2].split(',')] if fo else [i/30 for i in range(*map(int,sys.argv[2].split(':')))]
async def m():
    os.makedirs('fr',exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--allow-file-access-from-files","--disable-web-security"]); g=await b.new_page(viewport={"width":1080,"height":1920}); g.on('pageerror',lambda e:print('ERR',e)); await g.goto("file:///home/claude/w/c/escena.html"); print(await g.evaluate("listo()"))
        for i,t in enumerate(L): await g.evaluate(f"cuadro({t})"); await g.screenshot(path=f"s{i:02d}.jpg" if fo else f"fr/{round(t*30):04d}.jpg",type="jpeg",quality=95)
        await b.close()
asyncio.run(m())
