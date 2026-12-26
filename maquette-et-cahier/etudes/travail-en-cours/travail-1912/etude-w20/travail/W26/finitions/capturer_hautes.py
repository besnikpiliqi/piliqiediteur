"""Finitions W26 : captures 390 (clair et sombre) des pages plus hautes que 8 190 px à 390 px de large.
cap.js (dessin-26b/outils) fait la capture PNG entière ; le format WebP ne dépasse pas 16 383 px de haut : comme
maquette/outils/en-webp.py (« on réduit l'image entière, sans rien couper »), l'image entière est réduite à 16 383 px de
haut, puis enregistrée en WebP sans perte à côté de la page. Les PNG restent dans scratchpad/retires/finitions-w26/png-hautes.
Usage : python3 -I capturer_hautes.py   (pages : celles de a-capturer.json dont une capture 390 est plus vieille que la page)"""
import json, os, subprocess, collections
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
ICI = os.path.dirname(os.path.abspath(__file__)) + '/'
PNG = R + 'retires/finitions-w26/png-hautes/'
VARS = ('clair-390', 'sombre-390')
a = json.load(open(ICI + 'a-capturer.json'))
par_dossier = collections.OrderedDict()
for l in a.values():
    for rel in l:
        b = EC + rel[:-5]
        t = os.path.getmtime(EC + rel)
        if any(not os.path.isfile(b + '-' + v + '.webp') or os.path.getmtime(b + '-' + v + '.webp') < t for v in VARS):
            d, n = rel[:-5].split('/', 1)
            par_dossier.setdefault(d, []).append(n)
var = {n: list(VARS) for ns in par_dossier.values() for n in ns}
json.dump(var, open(PNG + 'variantes-390.json', 'w'), ensure_ascii=False)
env = dict(os.environ, VARIANTES=PNG + 'variantes-390.json',
           NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
faites = []
for d, ns in par_dossier.items():
    sortie = PNG + d + '/'
    os.makedirs(sortie, exist_ok=True)
    r = subprocess.run(['node', R + 'dessin-26b/outils/cap.js', d, sortie] + ns, cwd=EC, env=env, capture_output=True, text=True, timeout=1800)
    print(d, len(ns), 'pages, code', r.returncode, (r.stdout + r.stderr).strip().replace('\n', ' | ')[:600])
    for n in ns:
        for v in VARS:
            p = sortie + n + '-' + v + '.png'
            if not os.path.isfile(p):
                print('  ABSENTE', d, n, v)
                continue
            im = Image.open(p).convert('RGB')
            taille = im.size
            if im.size[1] > 16383:
                im = im.resize((round(im.size[0] * 16383 / im.size[1]), 16383), Image.LANCZOS)
            im.save(EC + d + '/' + n + '-' + v + '.webp', 'WEBP', lossless=True, quality=100, method=4)
            faites.append((d, n, v, taille, im.size))
print('captures écrites', len(faites))
for f in faites:
    print(' ', f)
