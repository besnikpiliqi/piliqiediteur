"""Finitions W26, tour 4 : captures (clair et sombre, 1280 et 390, ou les variantes de dessin-26b/variantes.json) des pages
d'une liste, par cap.js (dessin-26b/outils, Chromium complet lancé avec LANG=fr_FR.UTF-8, LANGUAGE=fr_FR:fr et --lang=fr-FR).
Comme cap-lot.sh, puis towebp.py ; une image plus haute que 16 383 px (limite du WebP) est réduite entière à 16 383 px de
haut, comme capturer_hautes.py et maquette/outils/en-webp.py. Les PNG restent dans /dev/shm/t4/png (disque plein : rien
n'est effacé, rien n'est écrit sur le disque hormis les WebP et le rapport).
Usage : python3 -I capturer_tour4.py <liste de pages « images-module-NN/nom.html »>"""
import collections, json, os, subprocess, sys
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
T = R + 'etude-w20/travail/W26/finitions-tour4/'
PNG = '/dev/shm/t4/png/'
VARIANTES = R + 'dessin-26b/variantes.json'
DEFAUT = ['clair-1280', 'clair-390', 'sombre-1280', 'sombre-390']
liste = [l.strip() for l in open(sys.argv[1]) if l.strip()]
var = json.load(open(VARIANTES))
par = collections.OrderedDict()
for rel in liste:
    d, n = rel[:-5].split('/', 1)
    par.setdefault(d, []).append(n)
env = dict(os.environ, VARIANTES=VARIANTES, PLAYWRIGHT_BROWSERS_PATH='/opt/pw-browsers',
           NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
rapport, faites, manques = {}, [], []
for d, ns in par.items():
    for i in range(0, len(ns), 12):
        lot = ns[i:i + 12]
        sortie = PNG + d + '/'
        os.makedirs(sortie, exist_ok=True)
        r = subprocess.run(['node', R + 'dessin-26b/outils/cap.js', d, sortie] + lot, cwd=EC, env=env, capture_output=True,
                           text=True, timeout=3600)
        print(d, len(lot), 'pages, code', r.returncode, (r.stdout + r.stderr).strip().replace('\n', ' | ')[:400], flush=True)
        try:
            rapport.update(json.load(open(sortie + 'rapport.json')))
        except (OSError, ValueError):
            manques.append((d, 'rapport'))
        for n in lot:
            for v in var.get(n, DEFAUT):
                p = sortie + n + '-' + v + '.png'
                if not os.path.isfile(p) or os.path.getmtime(p) < os.path.getmtime(EC + d + '/' + n + '.html'):
                    manques.append((d, n, v))
                    continue
                im = Image.open(p).convert('RGB')
                taille = im.size
                if im.size[1] > 16383:
                    im = im.resize((round(im.size[0] * 16383 / im.size[1]), 16383), Image.LANCZOS)
                im.save(EC + d + '/' + n + '-' + v + '.webp', 'WEBP', lossless=True, quality=100, method=4)
                faites.append((d, n, v, taille, im.size))
json.dump(rapport, open(T + 'rapport-captures.json', 'w'), ensure_ascii=False, indent=1)
print('captures écrites', len(faites), '; manquantes', len(manques))
for m in manques:
    print('  MANQUE', m)
for f in faites:
    if f[3] != f[4]:
        print('  réduite', f)
