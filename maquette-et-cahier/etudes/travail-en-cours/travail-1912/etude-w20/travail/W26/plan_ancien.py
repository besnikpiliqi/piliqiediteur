"""Sortie du plan d'onglets.py de chaque page, gardée avant une correction : ancien-plan.json (chemin -> page attendue)."""
import json, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import barres as B
import onglets as O
par_cle = O.matrice()
out, diff = {}, []
for x in O.cibles():
    src, edits, info = O.plan_page(x, par_cle, depuis_avant=True)
    if not edits:
        continue
    new = O.appliquer(src, edits)
    out[x['f']] = new
    if O.lire(os.path.join(B.EC, x['f'])) != new:
        diff.append(x['f'])
json.dump(out, open(os.path.join(ICI, 'avant-relecture', 'ancien-plan.json'), 'w'), ensure_ascii=False)
print(len(out), 'pages au plan ;', len(diff), 'différentes de la page actuelle :', diff)
