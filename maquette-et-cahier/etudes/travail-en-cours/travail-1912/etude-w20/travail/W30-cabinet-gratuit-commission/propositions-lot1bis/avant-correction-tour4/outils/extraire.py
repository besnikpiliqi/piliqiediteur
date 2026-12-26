"""Affiche, mot pour mot, des lignes de la copie des règles : python3 -I extraire.py DEPOT fichier:n[,n...] ..."""
import os, sys
depot = sys.argv[1]
for arg in sys.argv[2:]:
    f, ns = arg.rsplit(':', 1)
    lignes = open(os.path.join(depot, f), encoding='utf-8').read().split('\n')
    for n in ns.split(','):
        n = int(n)
        print(f'==== {f}:{n} ({len(lignes[n-1])} car.)')
        print(lignes[n - 1])
