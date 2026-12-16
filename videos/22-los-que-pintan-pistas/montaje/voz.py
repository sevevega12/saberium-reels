"""Acorta los silencios de la voz sin tocar la velocidad. python voz.py nombre voz.mp3 nombre.json -> nombre_mezcla.wav y nombre_t.json (tiempo de cada palabra en el video)"""
import sys,json,subprocess,re,numpy as np,soundfile as sf
n,mp3,pal=sys.argv[1:4]; sr=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',mp3,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
o=subprocess.run(['ffmpeg','-hide_banner','-i',mp3,'-af','aresample=16000,silencedetect=n=-38dB:d=0.1','-f','null','-'],capture_output=True,text=True).stderr
S=list(zip(*[[float(v) for v in re.findall(k+r': ([\d.]+)',o)] for k in('silence_start','silence_end')]))
P=json.load(open(pal)); W=[w for w,_ in P]
# silencio maximo que queda antes de cada palabra que abre frase
MAX={W.index('Al'):.30,W.index('Se'):.26,W.index('Igual'):.40,W.index('Te'):.45,W.index('así'):.22,W.index('Recuerda:'):.45,[i for i,w in enumerate(W) if w=='el'][2]:.40,W.index('Es'):.45,W.index('y'):.40,W.index('Empieza'):.65,W.index('Comenta'):.50,len(W)-9+1:.28,W.index('cómo'):.22}
T=[t for _,t in P]; pie=[]; a=S[0][1]-.05 if S[0][0]<.05 else 0; sal=0.; M=[]
def saca(a,b):
    global sal
    M.append((a,b,sal)); sal+=b-a
for s,e in S[1:]:
    if e>len(x)/sr-.05: fin=s; continue
    i=min(range(len(T)),key=lambda k:abs(T[k]-e)+(0 if k in MAX else .25)); m=MAX.get(i,.3)
    if abs(T[i]-e)<.35 and i in MAX: T[i]=e
    if e-s>m: saca(a,s+m*.5); a=e-m*.5
saca(a,fin+.12)
for k in range(1,len(T)): T[k]=max(T[k],T[k-1]+.07)
def mp(t):
    for a,b,o in M:
        if t<=b: return o+max(0,t-a)
    return o+t-a
D=mp(fin)+1.7; y=np.zeros(int(D*sr)+1,np.float32)
for a,b,o in M:
    s=x[int(a*sr):int(b*sr)].copy(); k=int(.015*sr); s[:k]*=np.linspace(0,1,k); s[-k:]*=np.linspace(1,0,k); i=int(o*sr); y[i:i+len(s)]+=s
sf.write(n+'_t.wav',y,sr); json.dump({'dur':round(D*30)/30,'pal':[[w,mp(t)] for w,t in zip(W,T)]},open(n+'_t.json','w'),ensure_ascii=False)
subprocess.run(['ffmpeg','-v','error','-y','-i',n+'_t.wav','-af','highpass=f=60,acompressor=threshold=-24dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=7','-ar','48000','-ac','2',n+'_mezcla.wav'])
print(n,'dura',round(D,2),' '.join('%s %.2f'%(w,mp(t)) for w,t in zip(W,T)))
