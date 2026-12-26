"""Fraîcheur du contenu publié : pour chaque page changée au tour 3 (et au tour 2), le texte servi par publie-tout (donnees/*.json)
est-il celui de la page source ? Corps hors bande et bande comparés à part. Lecture seule."""
import base64
import re
import glob
import gzip
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texte import texte  # noqa: E402

MC = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/'

man = json.load(open(MC + 'publie-tout/manifeste.json'))
src_vers = {}
for f in glob.glob(MC + 'moteur/parties/*/sources.json'):
    nn = f.split('/')[-2]
    for page, chemin in json.load(open(f)).items():
        src_vers.setdefault(os.path.realpath(chemin), []).append((nn, page))
cache = {}


def servi(nn, page):
    if nn not in cache:
        fichier = man['parties'][nn]['fichier']
        d = json.load(open(MC + 'publie-tout/' + fichier))
        cache[nn] = json.loads(gzip.decompress(base64.b64decode(d['z'])))
    noms = [x[0] for x in man['parties'][nn]['pages']]
    if page not in noms:
        return None
    return cache[nn][noms.index(page)]


pages = [l.strip() for l in open(W + 'avant-finitions-tour3/pages-tour3.txt') if l.strip()]
pages += [l.strip() for l in open(W + 'avant-finitions-tour3/lot2/pages-lot2.txt') if l.strip() and not l.strip().endswith('/index.html')]
pages += [l.strip() for l in open(W + 'finitions-tour2/pages-changees-tour2.txt') if l.strip()]
ok, ecarts, non_servies = 0, [], []
for rel in pages:
    rel = rel.replace('maquette-et-cahier/en-cours/', '')
    chemin = os.path.realpath(EC + rel)
    cibles = src_vers.get(chemin, [])
    if not cibles:
        non_servies.append(rel)
        continue
    t, m, c, b = texte(chemin)
    for nn, page in cibles:
        h = servi(nn, page)
        if h is None:
            non_servies.append(rel + ' (absente du manifeste %s)' % nn)
            continue
        t2, m2, c2, b2 = texte(None, h)
        c2 = re.sub(r' ?← Index de la partie \S+ Notes du dessin$', '', c2)
        if c == c2 and b == b2:
            ok += 1
        else:
            i = next((k for k in range(min(len(c), len(c2))) if c[k] != c2[k]), min(len(c), len(c2)))
            ecarts.append((rel, nn, page, 'corps égal' if c == c2 else 'corps différent : source « %s » / servi « %s »'
                           % (c[max(0, i - 60):i + 80], c2[max(0, i - 60):i + 80]), 'bande égale' if b == b2 else 'bande différente'))
print('pages contrôlées', len(pages), '; servies et égales :', ok, '; écarts :', len(ecarts), '; non servies :', len(non_servies))
for e in ecarts:
    print('ÉCART', e)
for n in non_servies:
    print('non servie', n)

# a-publier-v21.json et fraîcheur de l'assemblage
import hashlib
ap = json.load(open(MC + 'a-publier-v21.json'))
print('a-publier-v21.json :', type(ap).__name__, len(ap))
