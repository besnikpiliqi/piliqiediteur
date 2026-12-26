"""Applique etude-w15/plan-a-ajouter.md au plan de construction.

Usage : python3 -I appliquer-plan.py <cahier/5-plan-de-construction.md> <etude-w15/plan-a-ajouter.md>

Chaque ajout « ## n. … » donne sa zone (`#### Lnn ·`, du titre au titre `#### ` suivant, ou tout le plan),
puis deux blocs de code : le texte à remplacer, qui doit se trouver une seule fois dans la zone, et son
remplacement. Les ajouts s'appliquent dans leur ordre ; au moindre ancrage absent ou en double, rien n'est écrit.
"""
import re
import sys

P, A = sys.argv[1], sys.argv[2]
s = open(P, encoding='utf-8').read()
a = open(A, encoding='utf-8').read()

sections = re.split(r'\n(?=## \d+\. )', a)
ajouts = []
for sec in sections[1:]:
    m = re.match(r'## (\d+)\. ', sec)
    num = int(m.group(1))
    z = re.search(r'\nZone : (?:`#### (L\d+) ·`|(tout le plan))\n', sec)
    assert z, f'ajout {num} : zone illisible'
    blocs = re.findall(r'```\n(.*?)\n```', sec, re.S)
    assert len(blocs) == 2, f'ajout {num} : {len(blocs)} blocs au lieu de 2'
    ajouts.append((num, z.group(1), blocs[0], blocs[1]))

attendu = re.search(r'\n(\d+) ajouts\.\n', a)
assert attendu and int(attendu.group(1)) == len(ajouts), (attendu and attendu.group(1), len(ajouts))
assert [n for n, *_ in ajouts] == list(range(1, len(ajouts) + 1)), 'numéros des ajouts'


def zone(lot):
    if lot is None:
        return 0, len(s)
    i = s.find(f'\n#### {lot} ·')
    assert i != -1, f'zone {lot} absente'
    assert s.find(f'\n#### {lot} ·', i + 1) == -1, f'zone {lot} en double'
    j = s.find('\n#### ', i + 1)
    return i, (j if j != -1 else len(s))


for num, lot, vieux, neuf in ajouts:
    i, j = zone(lot)
    k = s.find(vieux, i)
    assert k != -1 and k + len(vieux) <= j, f'ajout {num} ({lot}) : ancrage absent de la zone : {vieux[:90]}'
    k2 = s.find(vieux, k + 1)
    assert k2 == -1 or k2 + len(vieux) > j, f'ajout {num} ({lot}) : ancrage en double dans la zone : {vieux[:90]}'
    assert neuf != vieux, f'ajout {num} : rien ne change'
    s = s[:k] + neuf + s[k + len(vieux):]

open(P, 'w', encoding='utf-8').write(s)
print('ok', len(ajouts), 'ajouts,', len(s), 'caractères')
