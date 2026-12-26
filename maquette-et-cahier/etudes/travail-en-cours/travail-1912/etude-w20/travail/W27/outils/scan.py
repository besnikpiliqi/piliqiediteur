import os, re, sys, json, collections
sys.path.insert(0, os.path.dirname(__file__))
from txt import texte
RACINE = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
SORTIE = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils/textes.json'
res = {}
for dossier, _, fichiers in os.walk(RACINE):
    for f in fichiers:
        if f.endswith('.html'):
            c = os.path.join(dossier, f)
            try:
                res[os.path.relpath(c, RACINE)] = texte(c)
            except Exception as e:
                res[os.path.relpath(c, RACINE)] = ''
json.dump(res, open(SORTIE, 'w'), ensure_ascii=False)
print(len(res))
