#!/usr/bin/env python3
"""Tomas de C02 v3: planos de 3 golpes a 123 BPM (unos 1,46 s)."""
import subprocess
CUTS = [int(x) for x in open('cuts.txt').read().split(',')]
TOMAS = [("ohm",.3,1.8,0,0),("ocre",.1,1.6,0,0),("caudal",.3,1.8,0,0),("brasa",.3,1.8,0,0),("umbral",.2,1.7,0,0),("pulso",.4,1.9,0,0),
         ("ohm",1.8,3.0,0,900),("ocre",1.6,2.8,0,900),("caudal",1.8,3.0,0,900),("umbral",1.7,2.9,0,900),("pulso",1.9,3.1,0,900),("brasa",.2,3.8,0,0)]
CIERRE = 50
for i,(w,t0,t1,s0,s1) in enumerate(TOMAS):
    n = CUTS[i+1]-CUTS[i] + (CIERRE if i == len(TOMAS)-1 else 0)
    subprocess.run(["python3","captura.py",f"{w}.html",f"tomas3/{i:02d}",str(t0),str(t1),str(s0),str(s1),str(n)],check=True,stderr=subprocess.DEVNULL)
    print(i,w,n)
