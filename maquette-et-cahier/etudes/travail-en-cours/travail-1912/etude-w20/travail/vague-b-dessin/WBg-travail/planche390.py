import json, sys, subprocess
from PIL import Image, ImageDraw
import numpy as np
Image.MAX_IMAGE_PIXELS = None
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
E = json.load(open(W + '/lots/WBg.json'))['pages_a_corriger']
ids, nom = sys.argv[1].split(','), sys.argv[2]
larg, haut, cols = 300, 900, 6
p = Image.new('RGB', (cols * (larg + 6), ((len(ids) + cols - 1) // cols) * (haut + 22)), (120, 120, 120))
for i, x in enumerate(ids):
    e = E[int(x) - 1]
    im = Image.open(EC + '/' + e['chemin'][:-5] + '-sombre-390.webp').convert('RGB')
    h = int(im.height * larg / im.width)
    im = im.resize((larg, h))
    a = np.asarray(im).astype(int)
    # la bande est en tête : on coupe au début de l'application (dernière ligne franche de la bande)
    ref = a[2, 2]
    y = next((k for k in range(h) if abs(a[k, 2] - ref).sum() > 6), 0)
    im = im.crop((0, y, larg, min(h, y + haut)))
    xx, yy = (i % cols) * (larg + 6), (i // cols) * (haut + 22)
    p.paste(im, (xx, yy + 18))
    ImageDraw.Draw(p).text((xx + 4, yy + 3), 'C%s %s' % (x, e['page'][:40]), fill=(255, 255, 255))
p.save(nom + '.png')
