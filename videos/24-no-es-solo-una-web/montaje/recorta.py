"""Recorta silencios sin acelerar la voz y recoloca los tiempos. voz.mp3 + voz_palabras.json -> 24_mezcla.wav + 24_t.json"""
import json,re,subprocess,numpy as np,soundfile as sf
SR=48000; P=json.load(open('voz_palabras.json'))['pal']; W=[w for w,_ in P]; T=[t for _,t in P]
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voz.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
o=subprocess.run(['ffmpeg','-hide_banner','-i','voz.mp3','-af','aresample=16000,silencedetect=n=-38dB:d=0.1','-f','null','-'],capture_output=True,text=True).stderr
S=list(zip(*[[float(v) for v in re.findall(k+r': ([\d.]+)',o)] for k in('silence_start','silence_end')]))
ESP={'Primero,':.62,'Segundo,':.36,'Tercero,':.36,'Sin':.40,'¿Hay':.34,'¿Quieres':.36,'Mientras':.34,'Comenta':.34}
M=[];sal=0.;a=0.
for s,e in S:
    if e>len(x)/SR-.06: fin=s; break
    i=min((k for k in range(len(T)) if T[k]>s-.12),key=lambda k:abs(T[k]-e)); pr=W[i-1][-1]
    m=ESP.get(W[i],.27 if pr in '.?' else .15 if pr==',' else .12)
    if abs(T[i]-e)<.3 and T[i]<e: T[i]=e
    if e-s>m: M.append((a,s+m*.45,sal)); sal+=s+m*.45-a; a=e-m*.55
else: fin=len(x)/SR
M.append((a,min(len(x)/SR,fin+.15),sal))
for k in range(1,len(T)): T[k]=max(T[k],T[k-1]+.06)
def mp(t):
    for a,b,o in M:
        if t<=b: return o+max(0,t-a)
    return o+t-a
D=round((mp(fin)+1.5)*30)/30; y=np.zeros(int(D*SR)+9,np.float32)
for a,b,o in M:
    s=x[int(a*SR):int(b*SR)].copy(); k=int(.012*SR); s[:k]*=np.linspace(0,1,k); s[-k:]*=np.linspace(1,0,k); i=int(o*SR); y[i:i+len(s)]+=s[:len(y)-i]
sf.write('24_t.wav',y,SR); json.dump({'dur':D,'pal':[[w,round(mp(t),3)] for w,t in zip(W,T)]},open('24_t.json','w'),ensure_ascii=False)
subprocess.run(['ffmpeg','-v','error','-y','-i','24_t.wav','-af','highpass=f=60,acompressor=threshold=-24dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=7','-ar','48000','-ac','2','24_mezcla.wav'])
print('dura',D,'voz acaba',round(mp(fin),2)); print(' '.join('%s %.2f'%(w,mp(t)) for w,t in zip(W,T)))
