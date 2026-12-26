"""Différences de liens entre deux cartes de carte_publie.py. Usage : python3 -I diff_carte.py <avant.json> <après.json>"""
import json, sys
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
if set(a) != set(b):
    print('pages différentes', sorted(set(a) ^ set(b))[:10])
n = 0
for k in sorted(set(a) & set(b)):
    x, y = a[k], b[k]
    if x == y:
        continue
    if len(x) != len(y):
        print(k, 'nombre d’éléments', len(x), len(y)); n += 1; continue
    for i, (u, v) in enumerate(zip(x, y)):
        if u != v:
            n += 1
            print(k, i, u[1][:40], '|', u[2], '->', v[2])
print(n, 'différences')
