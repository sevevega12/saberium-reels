#!/usr/bin/env python3
"""Captura fotogramas deterministas de una web inventada.
Uso: python3 captura.py web.html salida_dir t0 t1 scroll0 scroll1 nfotogramas
Cada fotograma: frame(t) y scrollToY(y) con t y y interpolados (y con suavizado).
"""
import sys, os, asyncio
from playwright.async_api import async_playwright

async def main(html, out, t0, t1, s0, s1, n):
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
        await pg.goto("file://" + os.path.abspath(html))
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(300)
        for i in range(n):
            k = i / max(1, n - 1)
            e = k * k * (3 - 2 * k)
            t = t0 + (t1 - t0) * k
            y = s0 + (s1 - s0) * e
            await pg.evaluate(f"window.frame({t});window.scrollToY({y})")
            await pg.screenshot(path=f"{out}/{i:03d}.jpg", type="jpeg", quality=92)
        await b.close()

a = sys.argv
asyncio.run(main(a[1], a[2], float(a[3]), float(a[4]), float(a[5]), float(a[6]), int(a[7])))
