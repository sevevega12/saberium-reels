#!/usr/bin/env python3
"""Efectos de mensaje hechos en código (parecidos a los de una app de mensajes, no los de Apple).
Uso: python3 sonidos.py duracion_s salida.wav"""
import sys, numpy as np, wave
SR = 48000
dur = float(sys.argv[1]); out = sys.argv[2]
buf = np.zeros(int(SR * dur))

def blip(t0, f0=1046, f1=1568, d=0.11, g=0.35):
    """Mensaje recibido: «pop» corto con subida de tono."""
    n = int(SR * d); t = np.arange(n) / SR
    f = f0 + (f1 - f0) * np.minimum(t / 0.045, 1)
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = np.minimum(t / 0.004, 1) * np.exp(-t / 0.035)
    s = (np.sin(ph) + 0.25 * np.sin(2 * ph)) * env * g
    i = int(SR * t0); buf[i:i + n] += s[:len(buf) - i]

def swoosh(t0, d=0.26, g=0.5):
    """Mensaje enviado: soplido que sube de agudo."""
    n = int(SR * d); t = np.arange(n) / SR
    rng = np.random.default_rng(1)
    noise = rng.standard_normal(n)
    # filtro paso banda que barre de 600 a 6000 Hz (biquad variable, muestra a muestra en bloques)
    out = np.zeros(n); y1 = y2 = x1 = x2 = 0.0
    for k in range(n):
        fc = 600 * (10 ** (k / n))
        w = 2 * np.pi * fc / SR; q = 1.2; al = np.sin(w) / (2 * q)
        b0, b2, a0, a1, a2 = al, -al, 1 + al, -2 * np.cos(w), 1 - al
        y = (b0 * noise[k] + b2 * x2 - a1 * y1 - a2 * y2) / a0
        x2, x1, y2, y1 = x1, noise[k], y1, y
        out[k] = y
    env = np.sin(np.pi * np.minimum(t / d, 1)) ** 1.5
    s = out / (np.abs(out).max() + 1e-9) * env * g
    i = int(SR * t0); buf[i:i + n] += s[:len(buf) - i]

for a in (.05,.52,1.10,1.75): swoosh(max(0,a-.05),.2,.32)
blip(3.25,784,988,.07,.10); blip(4.8); blip(5.8,784,988,.07,.10); blip(7.43,1046,1568,.11,.42)
for a in (1.6,3.9,5.65,7.3,8.65,9.68,10.45): blip(9.366666666666667+a)
for a in (2.2,4.4,6.1,7.7,9.0,9.95,10.7,11.45,14.1): swoosh(9.366666666666667+a,.22,.20)
blip(9.366666666666667+12.78,784,988,.07,.10); swoosh(9.366666666666667+13.15,.22,.34)
buf = buf / max(1.0, np.abs(buf).max() / 0.7)
st = np.repeat((buf * 32767).astype(np.int16)[:, None], 2, axis=1)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
print("ok", np.abs(buf).max())
