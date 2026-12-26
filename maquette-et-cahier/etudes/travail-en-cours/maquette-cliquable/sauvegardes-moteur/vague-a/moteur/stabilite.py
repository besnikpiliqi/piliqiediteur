"""Contrôle de stabilité : compare (page, index, libellé) et les clés de règles de chaque partie à une sauvegarde.
Usage : python3 -I stabilite.py <dossier de sauvegarde> [parties...]"""
import json, os, sys
S = sys.argv[1]
ICI = os.path.dirname(os.path.abspath(__file__))
parties = sys.argv[2:] or open(os.path.join(ICI, '..', 'parties-finies.txt')).read().split()
def sig(inv):
    el = set(); cles = set()
    for p in inv['pages']:
        for e in p['elements']:
            el.add((p['page'], e['i'], e.get('libelle', '')))
            cles.add(e.get('cle'))
    return el, cles
mal = 0
for nn in parties:
    if not os.path.isfile(os.path.join(S, nn, 'inventaire.json')):
        print('%s : absente de la sauvegarde, non comparée' % nn)
        continue
    a = json.load(open(os.path.join(S, nn, 'inventaire.json'), encoding='utf8'))
    b = json.load(open(os.path.join(ICI, 'parties', nn, 'inventaire.json'), encoding='utf8'))
    ea, ca = sig(a); eb, cb = sig(b)
    if ea != eb or ca != cb:
        mal += 1
        print('%s : éléments -%d +%d ; clés -%d +%d' % (nn, len(ea - eb), len(eb - ea), len(ca - cb), len(cb - ca)))
        for x in sorted(ea - eb)[:3]: print('   -', x)
        for x in sorted(eb - ea)[:3]: print('   +', x)
print('STABLE' if not mal else 'INSTABLE : %d parties' % mal)
