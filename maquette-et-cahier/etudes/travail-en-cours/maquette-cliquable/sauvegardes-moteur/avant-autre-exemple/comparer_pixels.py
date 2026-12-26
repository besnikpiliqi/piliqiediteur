"""Compare les captures de controle_pixels.js. Usage : python3 -I comparer_pixels.py <NN>"""
import glob
import os
import sys

from PIL import Image, ImageChops
import numpy as np

nn = sys.argv[1]
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'parties', nn, 'controle')
bad = tot = 0
for o in sorted(glob.glob(os.path.join(d, '*__orig.png'))):
    nw = o.replace('__orig.png', '__new.png')
    if not os.path.exists(nw):
        continue
    a, b = Image.open(o).convert('RGB'), Image.open(nw).convert('RGB')
    tot += 1
    if a.size != b.size:
        bad += 1
        print('TAILLE', os.path.basename(o), a.size, b.size)
        continue
    df = np.asarray(ImageChops.difference(a, b)).sum(axis=2)
    n = int((df > 0).sum())
    if n:
        bad += 1
        ys, xs = np.nonzero(df)
        print('DIFF', os.path.basename(o).replace('__orig.png', ''), n, 'px sur', a.size[0] * a.size[1], ' emprise', xs.min(), ys.min(), xs.max(), ys.max(), ' écart max', int(df.max()))
print('comparés', tot, 'différents', bad)
