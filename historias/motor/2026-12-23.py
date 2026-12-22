from foto import foto, R
D=R+'../2026-12-23-el-balcon/'; import os; os.makedirs(D,exist_ok=True)
foto(R+'../fotos/balcon.png', D+'1.jpg', [('Este dueño va a elegir inmobiliaria',300,62),('y todavía no conoce la tuya',1250,54)])
k=1080/576
P='''<body style="margin:0;background:#fff;font-family:Inter,Poppins;padding:90px 30px"><div style="border:3px solid #c9cdd8;border-radius:50px;padding:26px 30px;font-size:33px;color:#111;white-space:nowrap">inmobiliaria de mi barrio</div>'''+'<div style="margin-top:54px"><div style="height:24px;width:62%;background:#3a56d8;border-radius:6px"></div><div style="height:16px;background:#d5d8e0;border-radius:5px;margin-top:20px"></div><div style="height:16px;width:80%;background:#d5d8e0;border-radius:5px;margin-top:14px"></div></div>'*4
foto(R+'../fotos/cocina.png', D+'2.jpg', [('Antes de llamarte, te busca',300,66),('¿qué encuentra?',430,58)], '<b>NUEVO para inmobiliarias:</b> te diseñamos <b>GRATIS</b> la página para captar pisos en tu barrio.<br><b>Responde PISOS.</b>', (P,[[221*k,387*k],[337*k,382*k],[363*k,630*k],[243*k,641*k]]))
