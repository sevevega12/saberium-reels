#!/usr/bin/env python3
"""Captura las 12 tomas del muestrario C02 con los fotogramas exactos de R11."""
import subprocess, os
# (web, fotogramas, t0, t1, scroll0, scroll1)
TOMAS = [
 ("ohm", 9, .9, 1.2, 0, 0),
 ("ocre", 20, .1, .9, 0, 0),
 ("caudal", 12, .6, 1.0, 0, 0),
 ("brasa", 17, .3, .9, 0, 0),
 ("umbral", 12, .5, .9, 0, 0),
 ("pulso", 18, .9, 1.5, 0, 0),
 ("ohm", 28, 1.6, 2.6, 0, 900),
 ("ocre", 13, .2, .6, 650, 900),
 ("caudal", 17, 1.5, 2.1, 0, 900),
 ("umbral", 9, .3, .6, 700, 900),
 ("pulso", 5, .4, .55, 800, 900),
 ("brasa", 89, .2, 3.2, 0, 0),
]
for i, (w, n, t0, t1, s0, s1) in enumerate(TOMAS):
    out = f"tomas/{i:02d}"
    subprocess.run(["python3", "captura.py", f"{w}.html", out, str(t0), str(t1), str(s0), str(s1), str(n)], check=True, stderr=subprocess.DEVNULL)
    print(i, w, n)
