"""Tiempos del guion. Sin voz: inventados a 3 palabras por segundo. Con voz: 24_t.json"""
import json,os,re
T="Así es una web de Saberium para una inmobiliaria. Y no es solo una página web. Mira todo lo que hace. Primero, la web. Un diseño propio que enseña tus pisos, tus zonas y tu equipo, y que se ve perfecto en el móvil. Segundo, las visitas. El comprador elige el piso, el día y la hora. Deja sus datos, y listo. Sin llamadas, y sin esperar a que alguien conteste el WhatsApp. Tercero, conectada a tu programa. Subes el piso una vez, y aparece solo en la web. ¿Hay que cambiar algo? Te lo cambiamos nosotros, gratis. Y cuarto, contesta a cualquier hora. Responde dudas, enseña pisos parecidos y apunta la visita. Mientras tu oficina duerme, tu web sigue trabajando. Si quieres algo así para tu negocio, sea una inmobiliaria, una clínica o un restaurante, comenta web, y te enseñamos gratis cómo quedaría la tuya."
if os.path.exists('24_t.json'): j=json.load(open('24_t.json')); P=j['pal']; D=j['dur']
else:
    P=[];t=.1
    for w in T.split():
        P.append([w,round(t,3)]); n=len(re.findall('[aeiouáéíóúü]+',w.lower())); t+=.09+.115*n+(.34 if w[-1] in '.?' else .16 if w[-1]==',' else 0)
    D=round(t+1.7,2)
json.dump({'pal':P,'dur':D},open('tiempos.json','w'),ensure_ascii=False); open('tiempos.js','w').write('window.TI='+json.dumps({'pal':P,'dur':D},ensure_ascii=False)); print(D)
