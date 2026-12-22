"""Cuatro diseños para la historia de la oferta (NUEVO y GRATIS). python3 opciones.py CARPETA"""
import base64, os, sys, random, cv2
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.abspath(__file__))+'/'; D=sys.argv[1].rstrip('/')+'/'
b64=lambda b:base64.b64encode(b).decode()
logo='data:image/png;base64,'+b64(open(R+'../../assets/logo-blanco.png','rb').read())
im=cv2.imread(R+'../fotos/balcon.png')
jpg=lambda x:'data:image/jpeg;base64,'+b64(cv2.imencode('.jpg',x,[1,92])[1])
full=jpg(cv2.resize(im,(1080,1920),interpolation=cv2.INTER_AREA))
sm=cv2.GaussianBlur(cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA),(0,0),5); blur=jpg(cv2.resize(sm,(1080,1920),interpolation=cv2.INTER_CUBIC))
s=2048/1920; crop=jpg(im[int(480*s):int(1080*s),int(300*s):int(900*s)])
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Poppins;letter-spacing:-.02em}.a{position:absolute}
.n{display:inline-block;font-weight:700;font-size:40px;padding:6px 26px;border-radius:12px;letter-spacing:0}.h{font-weight:700;line-height:1.12}'''
random.seed(4)
# 1 · la página en el móvil
A=f'''<body style="background:url({blur})"><div class=a style="inset:0;background:linear-gradient(#0b1446cc,#0b144655 45%,#0b1446dd)"></div>
<div class=a style="top:250px;left:80px;right:80px;color:#fff;text-align:center"><span class=n style="background:#FFD84D;color:#111">NUEVO</span><div class=h style="font-size:62px;margin-top:20px">Te diseñamos esta página para captar pisos en tu barrio</div></div>
<div class=a style="top:600px;left:270px;width:540px;height:850px;background:#fff;border:14px solid #111;border-radius:70px;overflow:hidden;transform:rotate(-4deg);box-shadow:0 50px 90px #0009">
<div style="padding:34px 36px 20px;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:27px"><span>Tu Inmobiliaria</span><span style="font-size:34px">≡</span></div>
<div style="height:320px;background:url({crop}) center/cover"></div>
<div style="padding:28px 36px"><div class=h style="font-size:46px">¿Vendes tu piso en Chamberí?</div><div style="font-size:25px;color:#555;margin:12px 0 20px;line-height:1.35">Te decimos cuánto vale.</div>
<div style="border:2px solid #cfd3dd;border-radius:14px;padding:18px 20px;font-size:25px;color:#8a90a0">Calle y número</div><div style="background:#0A22F1;color:#fff;border-radius:14px;padding:18px;text-align:center;font-weight:600;font-size:27px;margin-top:14px">Valorar mi piso</div></div></div>
<svg class=a style="top:835px;left:745px;transform:rotate(10deg)" width=310 height=310 viewBox="-155 -155 310 310"><path d="M{' L'.join(f'{(150 if i%2 else 130)*__import__('math').cos(i*3.14159/16):.1f} {(150 if i%2 else 130)*__import__('math').sin(i*3.14159/16):.1f}' for i in range(32))}Z" fill="#FFD84D"/><text text-anchor=middle y=20 font-family=Poppins font-weight=700 font-size=58 fill=#111>GRATIS</text></svg>
<div class=a style="top:1500px;left:0;right:0;text-align:center;color:#fff;font-weight:700;font-size:54px">Responde PISOS</div>'''
# 2 · el papel de la calle
tir=''.join(f'<div style="flex:1;border-left:{"0" if i==0 else "3px dashed #b9b4a6"};height:210px;{"visibility:hidden" if i==4 else "background:#fffdf6"};{"transform:rotate(3deg);transform-origin:top" if i==2 else ""};display:flex;align-items:center;justify-content:center"><b style="writing-mode:vertical-rl;font-size:44px;color:#0A22F1">PISOS</b></div>' for i in range(7))
B=f'''<style>.br{{background-color:#9c5a3c;background-image:url("data:image/svg+xml;utf8,{"".join(["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920'><rect width='1080' height='1920' fill='%23b9a894'/>"]+[f"<rect x='{c*180-(90 if r%2 else 0)+4}' y='{r*64+4}' width='172' height='56' rx='4' fill='%23{random.choice(['a8603f','9d573a','b06a47','94502f','a65c3a','8c4a31'])}'/>" for r in range(30) for c in range(7)]+["</svg>"])}")}}</style>
<body class=br><div class=a style="inset:0;background:radial-gradient(circle at 35% 30%,#fff3 0,#0000 45%,#0007)"></div>
<div class=a style="top:300px;left:110px;width:860px;transform:rotate(-2deg);filter:drop-shadow(0 26px 26px #0008)"><div style="background:#fffdf6;padding:80px 64px 56px;color:#151515">
<span class=n style="background:#0A22F1;color:#fff;font-size:46px">NUEVO</span><div class=h style="font-size:78px;margin-top:34px">Te diseñamos</div><div class=h style="font-size:188px;line-height:1.02;color:#0A22F1;letter-spacing:-.05em">GRATIS</div><div class=h style="font-size:66px;margin-top:10px">la página para captar pisos en tu barrio</div>
<div style="font-size:42px;font-weight:500;margin-top:40px;color:#444">Para inmobiliarias.<br><b style="color:#0A22F1">Responde PISOS</b></div></div><div style="display:flex;border-top:3px dashed #b9b4a6">{tir}</div></div>
<div class=a style="top:262px;left:420px;width:240px;height:74px;background:#e9dfae;opacity:.88;transform:rotate(1deg)"></div>'''
# 3 · el edificio al anochecer
def win(x,y,k):
    l=k==1; f='#FFD98A' if l else '#1b2a78'
    o=f'<rect x={x} y={y} width=120 height=150 rx=6 fill="{f}"/><path d="M{x+60} {y}v150" stroke="#0e1850" stroke-width=7 />'
    if l: o+=f'<path d="M{x} {y}h34q-4 80-34 120zM{x+120} {y}h-34q4 80 34 120z" fill="#f3b95c"/>'
    return o+f'<path d="M{x-22} {y+150}h164M{x-22} {y+96}h164'+''.join(f'M{x-18+i*20} {y+96}v54' for i in range(9))+'" stroke="#0a1240" stroke-width=6 />'
W=''.join(win(165+c*210,790+r*225,1 if (r,c) in((0,2),(1,0),(2,3),(3,1)) else 0) for r in range(3) for c in range(4) if (r,c) not in((1,1),(1,2)))
W+=win(375,1015,1)+win(585,1015,1)+'<g transform="rotate(-1.5 540 1130)"><rect x=370 y=1080 width=340 height=118 rx=4 fill="#fff"/><text x=540 y=1160 text-anchor=middle font-family=Poppins font-weight=700 font-size=62 fill="#0A22F1">SE VENDE</text></g>'
C=f'''<body style="background:linear-gradient(#1a1f6b,#5a3f9e 28%,#f08a6b 52%,#ffc27a 70%)"><svg class=a width=1080 height=1920 viewBox="0 0 1080 1920"><circle cx=880 cy=640 r=90 fill="#ffe3a8"/><path d="M0 1000h90v-120h60v1040H0zM1080 940h-110v-90h-40v1070h150z" fill="#4a3488"/><path d="M100 720h880v1200H100z" fill="#2a3ba8"/><path d="M76 696h928v34H76z" fill="#1c2a86"/><path d="M230 696v-60h70v60M780 696v-90M750 620h60M760 645h40" fill="#1c2a86" stroke="#1c2a86" stroke-width=7 />{W}<rect y=1465 width=1080 height=455 fill="#0e1645"/></svg>
<div class=a style="top:250px;left:70px;right:70px;color:#fff;text-align:center"><span class=n style="background:#fff;color:#0A22F1">NUEVO</span><div class=h style="font-size:68px;margin-top:20px">Te diseñamos <span style="color:#FFD84D">GRATIS</span> la página para captar pisos en tu barrio</div></div>
<div class=a style="top:1510px;left:240px;right:240px;background:#fff;color:#0A22F1;border-radius:100px;padding:24px;text-align:center;font-weight:700;font-size:50px;box-shadow:0 14px 40px #0008">Responde PISOS</div>'''
# 4 · el mapa del barrio
bl=''.join(f'<rect x={-500+c*190+(r%2)*40} y={-300+r*150} width={random.choice([150,168])} height=122 rx=10 fill="{random.choice(["#f7f1e3","#f3ebd8","#efe5cf"])}"/>' for r in range(20) for c in range(12))
pt=''.join(f'<g transform="translate({x} {y})"><circle r=30 fill="#fff" stroke="#0A22F1" stroke-width=7 /><path d="M-13 1L0-12 13 1v12h-26z" fill="#0A22F1"/></g>' for x,y in((170,800),(905,760),(230,1240),(880,1180),(800,1385),(140,1010)))
M=f'''<body style="background:#fff"><svg class=a width=1080 height=1920 viewBox="0 0 1080 1920"><g transform="rotate(-14 540 960)">{bl}<rect x=-60 y=1070 width=330 height=240 rx=24 fill="#bfe0b0"/><path d="M-400 730H1600" stroke="#ffd877" stroke-width=44 /><path d="M690-400V2400" stroke="#fff" stroke-width=40 /></g><path d="M1100 1420Q760 1500 640 1700T300 1960" stroke="#a9d3f5" stroke-width=110 fill=none />{pt}
<circle cx=540 cy=1120 r=250 fill="#0A22F1" opacity=.13 /><circle cx=540 cy=1120 r=160 fill="#0A22F1" opacity=.18 /><ellipse cx=540 cy=1124 rx=60 ry=18 fill="#0005"/><path d="M540 1120C470 990 395 930 395 835a145 145 0 0 1 290 0C685 930 610 990 540 1120z" fill="#0A22F1"/><circle cx=540 cy=835 r=98 fill="#fff"/><path d="M480 838L540 780l60 58v52h-42v-36h-36v36h-42z" fill="#0A22F1"/></svg>
<div class=a style="top:250px;left:70px;right:70px;background:#fff;border-radius:34px;padding:34px 44px 38px;box-shadow:0 20px 60px #0003;color:#111"><span class=n style="background:#0A22F1;color:#fff;font-size:34px">NUEVO</span><div class=h style="font-size:60px;margin-top:16px">Te diseñamos <span style="color:#0A22F1">GRATIS</span> la página para captar pisos en tu barrio</div></div>
<div class=a style="top:1455px;left:240px;right:240px;background:#0A22F1;color:#fff;border-radius:100px;padding:24px;text-align:center;font-weight:700;font-size:50px;box-shadow:0 14px 40px #0004">Responde PISOS</div>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':1080,'height':1920})
    for n,h,y in(('1-la-pagina',A,1610),('2-el-papel',B,1610),('3-el-edificio',C,1650),('4-el-mapa',M,1610)):
        g.set_content(f'<style>{CSS}</style>{h}<img class=a src="{logo}" style="top:{y}px;left:50%;transform:translateX(-50%);height:44px;{"filter:brightness(0)" if h is M else ""}">'); g.wait_for_timeout(400); g.screenshot(path=D+n+'.jpg',type='jpeg',quality=93)
    movil=A[A.index('<div class=a style="top:600px'):A.index('<div class=a style="top:1500px')]
    g.set_content(f'<style>{CSS}</style><body>{movil}'); g.wait_for_timeout(300); g.screenshot(path=R+'pagina-movil.png',omit_background=True,clip=dict(x=200,y=560,width=860,height=950)); b.close()
