"""Pour chaque élément à décider hors menu : texte de la ligne/carte qui le porte (aide à la décision)."""
import sys, os, json, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))
from commun import *
from bs4 import BeautifulSoup
inv = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'inventaire.json')))
gal = galerie('18')[1]
src, _ = sources('18', gal)
out = {}
for p in inv['pages']:
    n = p['page']
    soup = BeautifulSoup(corps_seul(lire_fichier(src[n][1])), 'html.parser')
    el = extraire(soup)
    for e in p['elements']:
        if e['decision']['etat'] == 'decide' or e['zone'] == 'menu':
            continue
        t = el[e['i']]['el']
        a = t
        txt = ''
        for _ in range(6):
            a = a.parent
            if a is None: break
            tx = norm(a.get_text(' '))
            if len(tx) > len(norm(t.get_text(' '))) + 15:
                txt = tx
                break
        out.setdefault(n, {})[e['i']] = (e['libelle'], txt[:260])
json.dump(out, open('/tmp/claude-0/s/776445562285/scratchpad/ctx18.json', 'w'), ensure_ascii=False)
