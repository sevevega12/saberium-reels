"""Sonido de mensaje elegido por Seve (mensaje.mp3) en cada burbuja; soplido suave al abrir cada web."""
import numpy as np,soundfile as sf,re
src=open('sonidos.py').read(); a=src.index("def swoosh"); b=src.index("for a in (.05"); SR=48000; DUR=26.2; buf=np.zeros(int(SR*DUR)); exec(src[a:src.index("FPS" if "FPS = 30" in src else "for a in (.05")])
T=281/30
for t in (2.2,4.4,6.1,7.7,9.0,9.95,10.7,11.45,14.1): swoosh(T+t,.22,.10)
m,_=sf.read('msg.wav'); m=m[int(.028*SR):int(1.9*SR)]; m=m/np.abs(m).max()
M=[0,.52,1.10,1.75,4.8,7.43]+[T+t for t in (1.6,3.9,5.65,7.3,8.65,9.68,10.45,13.2)]
for i,t in enumerate(M):
    n=min(len(m),int(((M[i+1]-t) if i+1<len(M) else 9)*SR),len(buf)-int(t*SR)); s=m[:n].copy(); f=min(int(.06*SR),n); s[-f:]*=np.linspace(1,0,f); k=int(t*SR); buf[k:k+n]+=s*(.62 if i in(5,13) else .5)
sf.write('s3.wav',np.stack([buf,buf],1)/max(1,np.abs(buf).max()/.89),SR); print(len(M),np.abs(buf).max())
