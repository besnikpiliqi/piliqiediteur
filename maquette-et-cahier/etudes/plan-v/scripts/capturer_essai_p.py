"""Essai de la passe P : capture des pages d'avant et d'après (etude-v/essai-p/avant et apres), en clair et en sombre, à 1 280 et
390 px, par scripts/js/cap-essai.js (copie de dessin-26b/outils/cap.js qui coupe toute requête hors du disque) ; images WebP sans
perte dans essai-p/images/<avant|apres>/<dossier>/, PNG effacés ; rapports dans essai-p/rapport-<avant|apres>.json.
Usage : python3 -I capturer_essai_p.py [avant|apres]…   (sans argument : les deux)"""
import collections
import glob
import json
import os
import shutil
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
E = R + 'etude-v/essai-p/'
CAP = R + 'etude-v/scripts/js/cap-essai.js'
WEBP = R + 'dessin-26b/outils/towebp.py'
VARIANTES = R + 'dessin-26b/variantes.json'


def un_cote(cote):
    racine = E + cote + '/'
    par = collections.defaultdict(list)
    for f in sorted(glob.glob(racine + '*/*.html')):
        d, n = os.path.relpath(f, racine).split('/')
        par[d].append(n[:-5])
    rapport = {}
    racine_npm = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True, check=True).stdout.strip()
    env = dict(os.environ, NODE_PATH=racine_npm, VARIANTES=VARIANTES)
    for d, noms in par.items():
        png = E + 'png-%s/%s/' % (cote, d)
        os.makedirs(png, exist_ok=True)
        subprocess.run(['node', CAP, racine + d, png] + noms, env=env, check=True)
        rapport.update({'%s/%s.html' % (d, k): v for k, v in json.load(open(png + 'rapport.json', encoding='utf-8')).items()})
        out = E + 'images/%s/%s/' % (cote, d)
        os.makedirs(out, exist_ok=True)
        subprocess.run([sys.executable, '-I', WEBP, png, out], check=True)
        shutil.rmtree(png)
    shutil.rmtree(E + 'png-%s' % cote, ignore_errors=True)
    with open(E + 'rapport-%s.json' % cote, 'w', encoding='utf-8') as f:
        json.dump(rapport, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    for cote in (sys.argv[1:] or ['avant', 'apres']):
        un_cote(cote)
