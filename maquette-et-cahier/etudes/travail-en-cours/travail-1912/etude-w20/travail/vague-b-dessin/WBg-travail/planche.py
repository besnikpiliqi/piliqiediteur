import json, sys
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS = None
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
D = W + '/travail/vague-b-dessin/WBg-travail'
E = json.load(open(W + '/lots/WBg.json'))['pages_a_corriger']
var, ids, larg, haut, cols, nom = sys.argv[1], sys.argv[2].split(','), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
vign = []
for x in ids:
    e = E[int(x) - 1]
    im = Image.open(EC + '/' + e['chemin'][:-5] + '-' + var + '.webp').convert('RGB')
    h = int(im.height * larg / im.width)
    im = im.resize((larg, h))
    if h > haut:
        # coupe la bande en tête pour montrer l'écran
        import numpy as np
        a = np.asarray(im)[:, 0:larg]
        y = 0
        ref = a[2, 2].astype(int)
        for k in range(h):
            if abs(a[k, 2].astype(int) - ref).sum() > 6:
                y = k
                break
        im = im.crop((0, y, larg, min(h, y + haut)))
    c = Image.new('RGB', (larg, haut + 18), (255, 0, 255))
    c.paste(im, (0, 18))
    ImageDraw.Draw(c).text((4, 3), 'C%s %s' % (x, e['page'][:70]), fill=(255, 255, 255))
    vign.append(c)
lignes = (len(vign) + cols - 1) // cols
p = Image.new('RGB', (cols * (larg + 8), lignes * (haut + 26)), (120, 120, 120))
for i, c in enumerate(vign):
    p.paste(c, ((i % cols) * (larg + 8), (i // cols) * (haut + 26)))
p.save(D + '/' + nom + '.png')
