"""Pages de la maquette (hors depart-*, essai-factures-recues/) dont l'écran porte chaque texte donné, aujourd'hui.
python3 -I compter_avants.py "texte 1" "texte 2" ..."""
import os
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts')
from lire import lire, ecran, ns, EC
T = {}
for racine, d, fs in os.walk(EC):
    for f in fs:
        if f.endswith('.html') and not f.startswith('depart-') and f != 'index.html':
            rel = os.path.relpath(os.path.join(racine, f), EC)
            if not rel.startswith('essai-factures-recues/'):
                T[rel] = ecran(lire(rel))
for a in sys.argv[1:]:
    a = ns(a)
    l = sorted(p for p, e in T.items() if a in e)
    print('«', a, '» :', len(l))
    for p in l:
        print('   ', p)
