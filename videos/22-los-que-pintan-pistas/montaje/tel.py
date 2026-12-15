# pantalla del movil: resultados que van saliendo
from PIL import Image,ImageDraw
import os; os.makedirs('tel',exist_ok=True); e=lambda a,b,t:(lambda k:1-(1-k)**4)(min(1,max(0,(t-a)/(b-a))))
for i in range(42):
    t=i/30; m=Image.new('RGB',(648,1356),(246,248,252)); d=ImageDraw.Draw(m); d.rectangle((0,0,648,470),fill=(10,34,241)); d.rounded_rectangle((250,26,398,58),16,fill=(0,0,0))
    for k in range(4):
        q=e(.55+k*.1,.9+k*.1,t)
        if q<=0: continue
        y=510+k*205+int((1-q)*260); d.rounded_rectangle((36,y,612,y+180),26,fill=(255,255,255),outline=(220,226,238),width=3); d.rounded_rectangle((56,y+20,196,y+160),18,fill=((156,200,255),(40,60,150),(120,140,180),(190,210,240))[k]); d.rounded_rectangle((220,y+32,220+(300,250,330,270)[k],y+60),12,fill=(20,26,70)); d.rounded_rectangle((220,y+80,470,y+98),8,fill=(200,208,222)); d.rounded_rectangle((220,y+118,350,y+152),16,fill=(10,34,241))
    m.save(f'tel/{i:03d}.png')
