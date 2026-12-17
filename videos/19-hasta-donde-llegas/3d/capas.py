#!/usr/bin/env python3
"""Une cada estado de la bombilla (color calculado sobre negro) con su silueta en un PNG con transparencia.  python3 capas.py CARPETA"""
import sys, numpy as np; from PIL import Image
c = sys.argv[1]; A = np.asarray(Image.open(c + '/silueta.png'))[..., 3].astype(np.float32) / 255
for n in ('off', 'fil', 'l1', 'l2', 'l3', 'todo'):
    X = np.asarray(Image.open(f'{c}/{n}.jpg').convert('RGB')).astype(np.float32) / 255; X = np.where(X < .012, 0, X); a = np.maximum(A, X.max(-1))
    o = np.dstack([X / np.maximum(a, 1e-3)[..., None], a]); Image.fromarray((o.clip(0, 1) * 255 + .5).astype(np.uint8)).save(f'{c}/{n}.png', compress_level=2)
