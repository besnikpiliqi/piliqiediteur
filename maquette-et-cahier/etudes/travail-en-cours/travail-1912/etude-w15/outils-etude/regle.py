"""Affiche des lignes des règles : regle.py fichier.md N [N2 ...] ou fichier.md N-M."""
import sys
R = '/home/user/piliqiediteur/.claude/rules/'
f = sys.argv[1]
lignes = open(R + f, encoding='utf-8').read().split('\n')
for a in sys.argv[2:]:
    if '-' in a:
        d, e = map(int, a.split('-'))
    else:
        d = e = int(a)
    for n in range(d, e + 1):
        print(f'--- {f} l. {n}')
        print(lignes[n - 1])
