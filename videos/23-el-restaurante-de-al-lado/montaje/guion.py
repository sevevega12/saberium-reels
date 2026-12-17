import json,os,re
T="Así puedes robarle clientes al restaurante de al lado. Legalmente. Esta es Marta. Viernes, nueve de la noche, y duda entre estos dos. En el primero hay que llamar. Y Marta no llama ni a su hermana. En el segundo hay una web. Elige día, elige hora, y mesa reservada. Primer cliente robado. Ahora viene el truco. A la quinta cena, una gratis. Marta ya lleva tres. ¿Se va a ir ahora al de al lado? Y lo mejor: si trae a tres amigos, el postre lo pones tú. Esa misma noche lo manda al grupo. Marta ya no es una clienta. Es tu publicidad. Y te ha costado cuatro postres. Si no lo haces tú, lo hará el de al lado. Comenta web, y te enseñamos gratis cómo quedaría la tuya."
if os.path.exists('23_t.json'): j=json.load(open('23_t.json')); P=j['pal']; D=j['dur']
else:
    P=[];t=.05
    for w in T.split():
        P.append([w,round(t,3)]); n=len(re.findall('[aeiouáéíóúü]+',w.lower())); t+=.07+.115*n+(.32 if w[-1] in '.?:' else .13 if w[-1]==',' else 0)
    D=round(t+1.7,2)
open('tiempos.js','w').write('window.TI='+json.dumps({'pal':P,'dur':D},ensure_ascii=False)); print(D,len(P)); print(' '.join('%s·%.1f'%(a,b) for a,b in P if a[-1] in '.?:'))
