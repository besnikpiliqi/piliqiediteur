"""Planches de relecture : clair 1280 et sombre 390 de plusieurs pages côte à côte, coupées en haut (bande ôtée)."""
import json, sys
from PIL import Image, ImageDraw
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
LOT = json.load(open(W + 'lots/W29c.json', encoding='utf-8'))
T = W + 'travail/W29-proprietaire-vend/W29c-travail/planches/'
larg_grand, larg_petit = 800, 260
def une(e):
    base = EC + e['chemin'][:-5]
    a = Image.open(base + '-clair-1280.webp').convert('RGB')
    a = a.resize((larg_grand, round(a.height * larg_grand / a.width)))
    b = Image.open(base + '-sombre-390.webp').convert('RGB')
    b = b.resize((larg_petit, round(b.height * larg_petit / b.width)))
    h = max(a.height, b.height)
    c = Image.new('RGB', (larg_grand + 12 + larg_petit, h + 24), (255, 0, 255))
    d = ImageDraw.Draw(c)
    d.rectangle([0, 0, c.width, 23], fill=(0, 0, 0))
    d.text((6, 6), e['id'] + '  ' + e['page'], fill=(255, 255, 255))
    c.paste(a, (0, 24)); c.paste(b, (larg_grand + 12, 24))
    return c
ids = sys.argv[2:]
pages = [e for e in LOT['pages_a_corriger'] if e['id'].split('-')[1] in ids]
ims = [une(e) for e in pages]
out = Image.new('RGB', (sum(i.width for i in ims) + 24 * (len(ims) - 1), max(i.height for i in ims)), (255, 0, 0))
x = 0
for i in ims:
    out.paste(i, (x, 0)); x += i.width + 24
out.save(T + sys.argv[1] + '.png')
print(out.size)
