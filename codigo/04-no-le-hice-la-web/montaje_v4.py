#!/usr/bin/env python3
"""v2: muestrario con webs inventadas (reels/webs-inv/tomas). Réplica de R11 para Saberium: «¿Esta empresa es tuya?» / «No. Le hice la web.» + muestrario de nuestras webs.
Mismos cortes que R11 al fotograma (30 fps). Uso: python3 montaje.py salida.mp4
"""
import sys, subprocess, math
import numpy as np, cv2, cairocffi as cairo

W, H, FPS = 1080, 1920, 30
WEBS = "/home/claude/saberium-reels/assets/webs/escritorio/"
IMG = {k: cv2.imread(WEBS + k + ".jpg") for k in ["amperiza", "atlantis-charters", "the-barber-kingdom"]}
AZUL = (0x0A / 255, 0x22 / 255, 0xF1 / 255)

# cortes de R11 en fotogramas; total 358 (11,93 s) + cierre con la llamada a la acción
CHAT_FIN, ZOOM_FIN = 72, 159
CORTES = [int(x) for x in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "webs", "cuts.txt")).read().split(",")]
CIERRE = 50  # fotogramas extra al final con «Comenta WEB…»
# (web, recorte relativo inicial x,y,ancho) -> la tarjeta enseña esa parte de la web; se acerca un 4 % durante el plano
PLANOS = [
    ("amperiza", (0, 0, 1.0)),
    ("amperiza", (0.17, 0.05, 0.62)),          # titular
    ("atlantis-charters", (0, 0, 1.0)),
    ("atlantis-charters", (0.55, 0.35, 0.42)),  # letras Atlantis del barco
    ("the-barber-kingdom", (0, 0, 1.0)),
    ("the-barber-kingdom", (0.2, 0.15, 0.6)),  # título
    ("amperiza", (0.08, 0.42, 0.7)),            # buscador y destacadas
    ("atlantis-charters", (0.25, 0.0, 0.5)),  # RESERVAR
    ("the-barber-kingdom", (0.32, 0.5, 0.42)),  # botones de reserva
    ("amperiza", (0, 0, 1.0)),
    ("atlantis-charters", (0, 0, 1.0)),
    ("the-barber-kingdom", (0, 0, 1.0)),
]
CARD_W = 980
CARD_H = int(CARD_W * 900 / 1440)


def cairo_layer(draw):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    draw(c)
    return np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()


def over(base, layer):
    a = layer[:, :, 3:4].astype(np.uint16)
    return ((base.astype(np.uint16) * (255 - a)) // 255 + layer[:, :, :3]).clip(0, 255).astype(np.uint8)


def rrect(c, x, y, w, h, r):
    c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


def burbuja(c, texto, size, cx, cy, color, txt_color, align="center"):
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    e = c.text_extents(texto)
    pw, ph = size * 0.85, size * 0.55
    w, h = e[4] + 2 * pw, size * 1.25 + 2 * ph * 0.6
    x = cx - w / 2 if align == "center" else (cx if align == "left" else cx - w)
    y = cy - h / 2
    rrect(c, x, y, w, h, h / 2); c.set_source_rgb(*color); c.fill()
    c.set_source_rgb(*txt_color); c.move_to(x + pw, cy + size * 0.36); c.show_text(texto)
    return x, w


MORADO = (0x5A/255, 0x3C/255, 0xF3/255)
GRIS = (30/255, 29/255, 34/255)

def pop(f, f0, d=9):
    """Escala con rebote (muelle) y opacidad para que la burbuja «se envíe»."""
    k = (f - f0) / d
    if k <= 0.02: return 0.0, 0.0
    if k >= 1.6: return 1.0, 1.0
    sc = 1 - math.exp(-5.5 * k) * math.cos(9 * k)
    return max(0.02, sc), min(1.0, k * 2.5)

def bub(c, texto, size, x, cy, h, color, right=False, sc=1.0, op=1.0, dy=0.0):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); e = c.text_extents(texto)
    w = e[4] + 2 * h * 0.42
    x0 = x - w if right else x
    ax = x0 + w if right else x0          # se escala desde la esquina de abajo, como en las apps de mensajes
    ay = cy + h / 2
    c.save(); c.translate(ax, ay + dy); c.scale(sc, sc); c.translate(-ax, -ay)
    rrect(c, x0, cy - h / 2, w, h, h / 2); c.set_source_rgba(*color, op); c.fill()
    c.set_source_rgba(1, 1, 1, op); c.move_to(x0 + h * 0.42 - e[0], cy - e[1] - e[3] / 2); c.show_text(texto)
    c.restore()

def escribiendo(c, f, x_right, cy, op):
    """Burbuja morada con tres puntos que botan."""
    w, h = 118, 77
    x0 = x_right - w
    rrect(c, x0, cy - h / 2, w, h, h / 2); c.set_source_rgba(*MORADO, op); c.fill()
    for j in range(3):
        b = 0.5 + 0.5 * math.sin((f * 0.45) - j * 0.9)
        c.arc(x0 + 34 + j * 25, cy + 2 - 7 * b, 6.5, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, op * (0.45 + 0.55 * b)); c.fill()

def chat_frame(z, f=999):
    def d(c):
        c.set_source_rgb(0, 0, 0); c.paint()
        if z == 0:
            c.rectangle(0, 819, W, 330); c.set_source_rgb(12/255, 11/255, 16/255); c.fill()
            sq, oq = pop(f, -3)                      # la pregunta ya asoma en el primer fotograma
            g = cairo.LinearGradient(0, 887, 0, 953); g.add_color_stop_rgb(0, 150/255, 153/255, 162/255); g.add_color_stop_rgb(1, 118/255, 121/255, 130/255)
            c.save(); c.translate(84, 953); c.scale(sq, sq); c.translate(-84, -953)
            c.arc(84, 920, 33, 0, 2 * math.pi); c.set_source(g); c.fill_preserve(); c.save(); c.clip()
            c.set_source_rgb(220/255, 223/255, 232/255); c.arc(84, 909, 12.5, 0, 2 * math.pi); c.fill()
            c.arc(84, 951, 24, math.pi, 2 * math.pi); c.fill(); c.restore(); c.restore()
            bub(c, "¿Esta empresa es tuya?", 32, 140, 920, 78, GRIS, sc=sq, op=oq)
            # «escribiendo…» y luego la respuesta
            if 15 <= f < 34:
                st, ot = pop(f, 14, 7)
                c.save(); c.translate(1025, 1072); c.scale(st, st); c.translate(-1025, -1072)
                escribiendo(c, f, 1025, 1034, ot); c.restore()
            sr, orr = pop(f, 34)
            if sr > 0:
                bub(c, "No. Le hice la web.", 32, 1025, 1034, 77, MORADO, right=True, sc=sr, op=orr)
        else:
            c.rectangle(0, 560, W, 469); c.set_source_rgb(12/255, 11/255, 16/255); c.fill()
            c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
            c.set_font_size(62); e = c.text_extents("No. Le hice la web.")
            bub(c, "No. Le hice la web.", 62, W / 2 - (e[4] + 2 * 149 * 0.42) / 2, 794, 149, MORADO)
    return cairo_layer(d)[:, :, :3].copy()


FONDOS = {}
def fondo(web):
    if web not in FONDOS:
        im = IMG[web]
        q = cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        q = cv2.GaussianBlur(q, (0, 0), 28)
        q = cv2.GaussianBlur(q, (0, 0), 28)
        big = cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC)
        # un poco más claro y saturado, como en R11
        hsv = cv2.cvtColor(big, cv2.COLOR_BGR2HSV).astype(np.int16)
        hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.25, 0, 255); hsv[:, :, 2] = np.clip(hsv[:, :, 2] * 1.1 + 15, 0, 255)
        FONDOS[web] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    return FONDOS[web]

MASK = None; SHADOW = None
def tarjeta_mascara():
    global MASK, SHADOW
    if MASK is None:
        def d(c):
            rrect(c, (W - CARD_W) / 2, (H - CARD_H) / 2, CARD_W, CARD_H, 22); c.set_source_rgba(1, 1, 1, 1); c.fill()
        MASK = cairo_layer(d)[:, :, 3].astype(np.float32) / 255
        sh = cv2.GaussianBlur(np.roll(MASK, 24, axis=0), (0, 0), 30)
        SHADOW = (sh * 0.45)[:, :, None]
    return MASK, SHADOW


import glob
TOMAS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "webs", "tomas3")
TOMAS = [sorted(glob.glob(f"{TOMAS_DIR}/{i:02d}/*.jpg")) for i in range(12)]
FONDO_T = {}
def fondo_toma(p, img):
    if p not in FONDO_T:
        q = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        q = cv2.GaussianBlur(q, (0, 0), 28); q = cv2.GaussianBlur(q, (0, 0), 28)
        big = cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC)
        hsv = cv2.cvtColor(big, cv2.COLOR_BGR2HSV).astype(np.int16)
        hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.3, 0, 255); hsv[:, :, 2] = np.clip(hsv[:, :, 2] * 1.05 + 10, 0, 255)
        FONDO_T[p] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    return FONDO_T[p]

def toma_frame(p, j, k):
    fr = TOMAS[p][min(j, len(TOMAS[p]) - 1)]
    im = cv2.imread(fr)
    zoom = 1 + 0.03 * k
    card = cv2.resize(im, (int(CARD_W * zoom), int(CARD_H * zoom)), interpolation=cv2.INTER_AREA)
    y0 = (card.shape[0] - CARD_H) // 2; x0 = (card.shape[1] - CARD_W) // 2
    card = card[y0:y0 + CARD_H, x0:x0 + CARD_W]
    f = fondo_toma(p, cv2.imread(TOMAS[p][0])).astype(np.float32)
    mask, shadow = tarjeta_mascara()
    f = f * (1 - shadow)
    full = np.zeros((H, W, 3), np.float32)
    ox, oy = (W - CARD_W) // 2, (H - CARD_H) // 2
    full[oy:oy + CARD_H, ox:ox + CARD_W] = card
    m = mask[:, :, None]
    return (f * (1 - m) + full * m).clip(0, 255).astype(np.uint8)

def web_frame(web, crop, k):
    """k: avance del plano 0..1."""
    im = IMG[web]; ih, iw = im.shape[:2]
    x, y, cw = crop
    zoom = 1 + 0.04 * k
    cw_px = iw * cw / zoom; ch_px = cw_px * CARD_H / CARD_W
    cx = iw * x + iw * cw / 2; cy = ih * y + (iw * cw * CARD_H / CARD_W) / 2
    x0 = min(max(cx - cw_px / 2, 0), iw - cw_px); y0 = min(max(cy - ch_px / 2, 0), ih - ch_px)
    M = np.float32([[CARD_W / cw_px, 0, -x0 * CARD_W / cw_px], [0, CARD_H / ch_px, -y0 * CARD_H / ch_px]])
    card = cv2.warpAffine(im, M, (CARD_W, CARD_H), flags=cv2.INTER_LANCZOS4 if cw < 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)
    f = fondo(web).astype(np.float32)
    mask, shadow = tarjeta_mascara()
    f = f * (1 - shadow)
    full = np.zeros((H, W, 3), np.float32)
    ox, oy = (W - CARD_W) // 2, (H - CARD_H) // 2
    full[oy:oy + CARD_H, ox:ox + CARD_W] = card
    m = mask[:, :, None]
    return (f * (1 - m) + full * m).clip(0, 255).astype(np.uint8)


CTA = None
def cta_layer(op):
    def d(c):
        c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        y = (H + CARD_H) / 2 + 130
        for i, (t, sz) in enumerate([("Comenta WEB", 64), ("y te enseñamos gratis cómo quedaría la tuya", 38)]):
            c.set_font_size(sz); e = c.text_extents(t)
            if i == 0:
                # «WEB» en pastilla azul claro
                c.set_font_size(sz); e1 = c.text_extents("Comenta "); e2 = c.text_extents("WEB")
                x = W / 2 - (e1[4] + e2[4]) / 2
                c.set_source_rgba(1, 1, 1, op); c.move_to(x, y); c.show_text("Comenta ")
                rrect(c, x + e1[4] - 14, y - sz * 0.82, e2[4] + 28, sz * 1.05, 14)
                c.set_source_rgba(0x9C / 255, 0xC8 / 255, 1, op); c.fill()
                c.set_source_rgba(0x04 / 255, 0x05 / 255, 0x1C / 255, op); c.move_to(x + e1[4], y); c.show_text("WEB")
            else:
                c.set_source_rgba(1, 1, 1, op); c.move_to(W / 2 - e[4] / 2, y + 66); c.show_text(t)
    return cairo_layer(d)


def frames():
    chat1 = chat_frame(1)
    for i in range(CHAT_FIN):
        yield chat_frame(0, i)
    for i in range(CHAT_FIN, ZOOM_FIN):
        yield chat1
    for p, (web, crop) in enumerate(PLANOS):
        a, b = CORTES[p], CORTES[p + 1]
        if p == len(PLANOS) - 1:
            b += CIERRE
        for i in range(a, b):
            f = toma_frame(p, i - a, (i - a) / (b - a))
            if p == len(PLANOS) - 1:
                op = min(1, max(0, (i - a - 6) / 6))
                if op > 0:
                    # oscurece un poco el fondo bajo el texto para que se lea
                    f = over(f, cta_layer(op))
            yield f


if __name__ == "__main__":
    out = sys.argv[1]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", out], stdin=subprocess.PIPE)
    n = 0
    for f in frames():
        p.stdin.write(f.tobytes()); n += 1
    p.stdin.close(); p.wait()
    print("fotogramas", n, "s", n / FPS)
