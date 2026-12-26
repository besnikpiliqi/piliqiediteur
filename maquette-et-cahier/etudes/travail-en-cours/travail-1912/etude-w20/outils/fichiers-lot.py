"""Fichiers d'un ou plusieurs lots W20 (chemins relatifs au dépôt de la maquette) : pages, images, LISEZMOI.
usage : python3 -I fichiers-lot.py W20a W20b …"""
import json
import os
import re
import sys

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEPOT = os.path.join(os.path.dirname(W), 'maquette')
EC = os.path.join(DEPOT, 'maquette-et-cahier', 'en-cours')
VARIANTES = ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390')


def pages(e):
    d = os.path.join(EC, e['dossier'])
    n = e['page_nouvelle']
    out = [n] if os.path.isfile(os.path.join(d, n + '.html')) else []
    out += sorted(f[:-5] for f in os.listdir(d) if f.endswith('.html') and re.fullmatch(re.escape(n) + r'-apres(-\d+)?', f[:-5]))
    return out


manque = 0
for lot in sys.argv[1:]:
    for e in json.load(open(os.path.join(W, 'lots', lot + '.json')))['ecrans']:
        ps = pages(e)
        if not ps:
            print('MANQUE page ' + e['dossier'] + '/' + e['page_nouvelle'], file=sys.stderr)
            manque += 1
        for p in ps:
            for f in [p + '.html'] + ['%s-%s.webp' % (p, v) for v in VARIANTES]:
                ch = os.path.join(EC, e['dossier'], f)
                if os.path.isfile(ch):
                    print(os.path.relpath(ch, DEPOT))
                else:
                    print('MANQUE ' + os.path.relpath(ch, DEPOT), file=sys.stderr)
                    manque += 1
    li = os.path.join(EC, 'images-module-1d', 'LISEZMOI-ECH-%s.md' % lot)
    if os.path.isfile(li):
        print(os.path.relpath(li, DEPOT))
    else:
        print('MANQUE ' + os.path.relpath(li, DEPOT), file=sys.stderr)
        manque += 1
sys.exit(1 if manque else 0)
