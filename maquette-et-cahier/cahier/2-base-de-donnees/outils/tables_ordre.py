#!/usr/bin/env python3
"""Ordre de création des tables, tiré des clés étrangères de /dev/shm/tables/base.sql (écrit par tables_sql.py) : une
table naît après celles qu'elle vise ; une clé prise dans un cercle se pose par une migration à part, à la fin de son
cercle. Écrit donnees/tables-ordre.tsv (rang, table, tables visées, clés posées après)."""
import collections, csv, os, re, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.environ.get('TABLES_OUT', '/dev/shm/tables') + '/base.sql', encoding='utf-8').read()
tables = re.findall(r'^CREATE TABLE (\w+) \(', s, re.M)
fk = collections.defaultdict(list)
for t, n, u in re.findall(r'^ALTER TABLE (\w+) ADD CONSTRAINT (\w+) FOREIGN KEY \([^)]*\) REFERENCES (\w+)', s, re.M):
    if u != t:
        fk[t].append((n, u))
PREMIERES = ['societes', 'users', 'etablissements', 'liens_cabinet']
reste, faites, sortie, apres = [t for t in PREMIERES if t in tables] + [t for t in tables if t not in PREMIERES], set(), [], []
while reste:
    pret = [t for t in reste if all(u in faites for _, u in fk[t])]
    if pret:
        t = pret[0]
    else:
        t = min(reste, key=lambda x: (len({u for _, u in fk[x] if u not in faites}), reste.index(x)))
    tard = [n for n, u in fk[t] if u not in faites]
    apres += [(n, t, u) for n, u in fk[t] if u not in faites]
    sortie.append((len(sortie) + 1, t, ' '.join(sorted({u for _, u in fk[t]})), ' '.join(tard)))
    faites.add(t)
    reste.remove(t)
with open(f'{P}/donnees/tables-ordre.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['rang', 'table', 'vise', 'cles_posees_apres'])
    w.writerows(sortie)
print(len(sortie), 'tables ;', len(apres), 'clés posées après :')
for x in apres:
    print('  ', *x)
