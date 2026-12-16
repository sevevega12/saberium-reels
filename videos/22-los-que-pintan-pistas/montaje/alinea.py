"""Alinea el guion con la voz: voz sintetica con tiempos conocidos (espeak) + DTW sobre MFCC."""
import sys,ctypes as C,numpy as np,librosa,json,espeakng_loader as L
T="¿Por qué los que pintan pistas nunca se quedan atrapados en el medio? Al verlos parece imposible. Se quedan en un solo sitio. Igual que tu negocio. Te da pereza hacer la web, así que sigues en el mismo sitio. Recuerda: el riesgo no es hacerla. Es que hoy te busquen, y no encuentren nada. Empieza hoy. Comenta web, y te enseñamos gratis cómo quedaría la tuya."
W=T.split(); e=C.CDLL(L.get_library_path())
class EV(C.Structure): _fields_=[('type',C.c_int),('uid',C.c_uint),('text_position',C.c_int),('length',C.c_int),('audio_position',C.c_int),('sample',C.c_int),('user',C.c_void_p),('id',C.c_char*8)]
pcm=[];wd=[]
@C.CFUNCTYPE(C.c_int,C.POINTER(C.c_short),C.c_int,C.POINTER(EV))
def cb(w,n,ev):
    if n>0 and w: pcm.append(np.ctypeslib.as_array(w,(n,)).copy())
    i=0
    while ev[i].type!=0:
        if ev[i].type==1: wd.append((ev[i].text_position,ev[i].audio_position/1000))
        i+=1
    return 0
def corre(v,r):
    pcm.clear();wd.clear(); sr=e.espeak_Initialize(2,0,L.get_data_path().encode(),0); e.espeak_SetSynthCallback(cb); print(sr,e.espeak_SetVoiceByName(v)); e.espeak_SetParameter(1,r,0); b=T.encode(); e.espeak_Synth(b,len(b)+1,0,1,0,1,None,None); e.espeak_Synchronize(); return np.concatenate(pcm).astype(np.float32)/32768,sr,list(wd)
y,_=librosa.load(sys.argv[1]+'.wav',sr=16000); H=160
def feat(x):
    m=librosa.feature.mfcc(y=librosa.effects.preemphasis(x),sr=16000,n_mfcc=13,hop_length=H,n_fft=400,n_mels=40,fmax=7000); s=librosa.feature.rms(y=x,frame_length=400,hop_length=H)[0]; s=np.maximum(20*np.log10(s+1e-6)-20*np.log10(s.max()),-50); m=m[1:]; on=s>-38; m=(m-m[:,on].mean(1,keepdims=True))/(m[:,on].std(1,keepdims=True)+1e-6); m=m*np.where(on,1,.15); return np.vstack([m,librosa.feature.delta(m)*1.5,s/50*6])
R=[]
for v,r in((b'es',185),(b'es-419',170),(b'es',205)):
    a,sr,w=corre(v,r); a=librosa.resample(a,orig_sr=sr,target_sr=16000); 
    D,p=librosa.sequence.dtw(feat(a),feat(y),metric='euclidean',step_sizes_sigma=np.array([[1,1],[1,2],[2,1],[0,1],[1,0]]),weights_add=np.array([0,0,0,3,3]),weights_mul=np.array([1.,1.4,1.4,1,1])); p=p[::-1]
    pos=[]; k=0
    cs=[0]
    for q in W: cs.append(cs[-1]+len(q)+1)
    d={}
    for tp,t in w:
        i=next(i for i in range(len(W)) if tp-1<cs[i+1]-0) ; d.setdefault(i,t)
    R.append([np.interp(d[i]*100,p[:,0],p[:,1])/100 if i in d else np.nan for i in range(len(W))])
R=np.array(R); 
for i,q in enumerate(W): print(q,*['%.2f'%v for v in R[:,i]],end=' | ')
json.dump([[q,float(np.nanmedian(R[:,i]))] for i,q in enumerate(W)],open(sys.argv[1]+'.json','w'),ensure_ascii=False)
