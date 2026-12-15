"""Lit les 185 fonctions de inventaire.md et les écrit en JSON (n, qui, fonction, regle, partie).
Usage : python3 -I lire_inventaire.py <inventaire.md> <sortie.json>"""
import json, re, sys
src, out = sys.argv[1], sys.argv[2]
partie = None
lignes = []
for l in open(src, encoding='utf-8'):
    m = re.match(r'^## (\d+)\. (.*)$', l)
    if m:
        partie = (int(m.group(1)), m.group(2).strip())
        continue
    if l.startswith('| P') and re.match(r'^\| P\d\d-\d\d \|', l):
        cols = [c.strip() for c in l.strip().strip('|').split(' | ')]
        lignes.append({'n': cols[0], 'qui': cols[1], 'fonction': cols[2], 'regle': cols[3],
                       'partie': partie[0], 'titre_partie': partie[1]})
json.dump(lignes, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(lignes), 'fonctions;', sum(1 for x in lignes if x['qui'].startswith('Soci')), 'société')
