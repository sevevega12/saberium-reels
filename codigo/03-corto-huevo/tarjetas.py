#!/usr/bin/env python3
"""Tarjetas de texto al ritmo (formato corto R05/R06) para Saberium.
Uso: python3 tarjetas.py salida.mp4 [fotograma_a_fotograma_png_dir]
1080x1920, 30 fps. Alterna blanco y azul noche, Poppins, palabra clave en pastilla azul claro.
"""
import sys, subprocess, math
import cairocffi as cairo
import numpy as np, cv2

W, H, FPS = 1080, 1920, 30
NOCHE = (0x04/255, 0x05/255, 0x1C/255)
BLANCO = (1, 1, 1)
CLARO = (0x9C/255, 0xC8/255, 0xFF/255)
FONT = "Poppins"
import os
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "logo-blanco.png")

# Tiempos copiados de R06 al fotograma (30 fps): el clip ocupa los fotogramas 0-63 y las tarjetas empiezan en 64, 86, 112, 137 y 163; total 210 (7,0 s).
# (duración s, fondo, líneas [(texto, tamaño, pastilla?)], logo?)
TARJETAS = [
    (22/30, "claro",  [[("¿Necesitas una web?", 76, False)]], False),
    (26/30, "oscuro", [[("Clara.", 120, False)]], False),
    (25/30, "claro",  [[("Rápida.", 120, False)]], False),
    (26/30, "oscuro", [[("Hecha para ti.", 104, False)]], False),
    (47/30, "claro",  [[("Comenta ", 76, False), ("WEB", 76, True)], [("y te enseñamos gratis", 58, False)], [("cómo quedaría la tuya", 58, False)]], False),
]

logo_img = cv2.imread(LOGO, cv2.IMREAD_UNCHANGED)
lw = 220
logo_img = cv2.resize(logo_img, (lw, int(logo_img.shape[0] * lw / logo_img.shape[1])), interpolation=cv2.INTER_AREA)


def fondo(tipo):
    """Fondo con profundidad: degradado radial suave, dibujado una vez por tipo."""
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s)
    g = cairo.RadialGradient(W / 2, H * 0.46, 50, W / 2, H * 0.46, H * 0.75)
    if tipo == "oscuro":
        g.add_color_stop_rgb(0, 0x0b/255, 0x13/255, 0x58/255)
        g.add_color_stop_rgb(0.7, *NOCHE)
        g.add_color_stop_rgb(1, 0x02/255, 0x02/255, 0x0c/255)
    else:
        g.add_color_stop_rgb(0, 1, 1, 1)
        g.add_color_stop_rgb(1, 0xE6/255, 0xEA/255, 0xF4/255)
    c.set_source(g); c.paint()
    buf = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
    return buf[:, :, :3]  # BGR en memoria de cairo (BGRA little endian)

FONDOS = {"oscuro": fondo("oscuro"), "claro": fondo("claro")}


def texto(lineas, tipo, escala):
    """Capa de texto (BGRA) con las líneas centradas, escalada desde el centro."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    color = BLANCO if tipo == "oscuro" else NOCHE
    alto_total = sum(max(t[1] for t in ln) * 1.2 for ln in lineas)
    y = H * 0.47 - alto_total / 2
    c.translate(W / 2, H * 0.47); c.scale(escala, escala); c.translate(-W / 2, -H * 0.47)
    for ln in lineas:
        size = max(t[1] for t in ln)
        anchos = []
        for t, sz, past in ln:
            c.set_font_size(sz); anchos.append(c.text_extents(t)[4])
        x = W / 2 - sum(anchos) / 2
        base = y + size * 0.82
        for (t, sz, past), a in zip(ln, anchos):
            c.set_font_size(sz)
            if past:
                px, py = 18, 6
                ext = c.text_extents(t)
                r = 14
                x0, y0, w0, h0 = x - px, base - sz * 0.80 - py, a + 2 * px, sz * 0.92 + 2 * py
                c.new_path()
                c.arc(x0 + w0 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x0 + w0 - r, y0 + h0 - r, r, 0, math.pi / 2)
                c.arc(x0 + r, y0 + h0 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi)
                c.close_path(); c.set_source_rgb(*CLARO); c.fill()
                c.set_source_rgb(*NOCHE)
            else:
                c.set_source_rgb(*color)
            c.move_to(x, base); c.show_text(t)
            x += a
        y += size * 1.2
    return np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()


def componer(base, capa):
    a = capa[:, :, 3:4].astype(np.uint16)
    # cairo usa alfa premultiplicado: el color ya va multiplicado por alfa
    out = (base.astype(np.uint16) * (255 - a) // 255 + capa[:, :, :3].astype(np.uint16)).clip(0, 255)
    return out.astype(np.uint8)


def frames():
    for dur, tipo, lineas, con_logo in TARJETAS:
        n = round(dur * FPS)
        for i in range(n):
            t = i / FPS
            # entrada: 4 fotogramas de golpe (escala 1,10 -> 1,0 con desenfoque), luego empuje lento
            if i < 4:
                k = i / 4
                escala = 1.10 - 0.08 * (1 - (1 - k) ** 3)
                blur = [9, 5, 2.5, 1][i]
            else:
                escala = 1.02 + 0.025 * (t / dur)
                blur = 0
            capa = texto(lineas, tipo, escala)
            if blur:
                capa = cv2.GaussianBlur(capa, (0, 0), blur)
            f = componer(FONDOS[tipo], capa)
            if con_logo:
                op = min(1.0, max(0.0, (t - 0.25) / 0.2))
                if op > 0:
                    lh = logo_img.shape[0]; x0 = W // 2 - lw // 2; y0 = int(H * 0.60)
                    roi = f[y0:y0 + lh, x0:x0 + lw].astype(np.float32)
                    al = logo_img[:, :, 3:4].astype(np.float32) / 255 * op
                    f[y0:y0 + lh, x0:x0 + lw] = (roi * (1 - al) + logo_img[:, :, :3] * al).astype(np.uint8)
            yield f


if __name__ == "__main__":
    out = sys.argv[1]
    total = sum(round(t[0] * FPS) for t in TARJETAS)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in frames():
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    print("fotogramas", total, "duración", total / FPS)
