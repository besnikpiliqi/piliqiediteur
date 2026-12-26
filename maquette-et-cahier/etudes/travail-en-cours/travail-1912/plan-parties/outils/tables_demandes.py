#!/usr/bin/env python3
"""Ce que les autres groupes demandent aux tables d'un groupe. tables_demandes.py GROUPE   (sans groupe : le compte de tous)"""
import collections, csv, glob, os, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
groupe = {r['table']: r['groupe'] for r in csv.DictReader(open(P + '/donnees/tables-canon.tsv', encoding='utf-8'), delimiter='\t')}
compte, hors = collections.Counter(), []
for f in sorted(glob.glob(P + '/tables-demandes/*.tsv')):
    de = os.path.basename(f)[:-4]
    for l in open(f, encoding='utf-8').read().split('\n')[1:]:
        c = l.split('\t')
        if len(c) < 3:
            continue
        if c[0] not in groupe:
            hors.append((de, c[0])); continue
        compte[groupe[c[0]]] += 1
        if sys.argv[1:] == [groupe[c[0]]]:
            print(f'{c[0]} · demandé par {de}\n  {c[1]}\n  pourquoi : {c[2]}')
if not sys.argv[1:]:
    print(dict(compte))
if hors:
    print('TABLES INCONNUES :', hors)
