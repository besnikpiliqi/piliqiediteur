"""Contrôle de restauration de la vague A, plus strict que W25 et W26 : chaque décision d'élément de decisions.json d'AVANT
(sauvegardes-moteur/vague-a) doit se retrouver telle quelle, au nouvel index de son bouton, dans decisions.json actuel.
Seules causes admises d'une différence : page retirée par la vague A, bouton ôté par le redessin, menu et en-tête de F6.10
(vue par un autre compte), décision reprise par une entrée « W29 ». Code 1 s'il reste un autre écart. Lecture seule."""
import collections
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import reindexer_w29 as X  # noqa: E402

CHAMPS = ('decision', 'cible', 'cible_hors', 'candidats_hors', 'ecran', 'au_plus_proche', 'w20')
AV = X.AV + 'moteur/parties/'
MOT = X.MOT + 'parties/'

res, ret, nouv, probs = X.cartes()
assert not probs, probs
ret = set(ret)
c = collections.Counter()
ecarts, regles = [], []
for nn in X.parties():
    a, b = X.lire_json(AV + nn + '/decisions.json'), X.lire_json(MOT + nn + '/decisions.json')
    maintenant = {(e['page'], e['index']): e for e in b.get('elements', [])}
    for e in a.get('elements', []):
        k = (nn, e['page'])
        if k in ret:
            c['page retirée'] += 1
            continue
        j = e['index']
        if k in res:
            r = res[k]
            j = r['carte'].get(j)
            if j is None:
                c['bouton ôté'] += 1
                continue
            if r['compte_v'] != r['compte_n'] and r['neufs'][j]['zone'] in ('menu', 'entete'):
                c['menu ou en-tête de F6.10'] += 1
                continue
        m = maintenant.get((e['page'], j))
        if m is not None and m.get('w20') == 'W29':
            c['reprise par W29'] += 1
        elif m is None or any(m.get(x) != e.get(x) for x in CHAMPS):
            ecarts.append((nn, e['page'], e['index'], j, e.get('w20'), (m or {}).get('w20')))
        else:
            c['pareille'] += 1
    ra = [json.dumps(x, sort_keys=True, ensure_ascii=False) for x in a.get('regles', [])]
    rb = [json.dumps(x, sort_keys=True, ensure_ascii=False) for x in b.get('regles', [])]
    regles += [(nn, 'ôtée ou changée', x[:200]) for x in ra if x not in rb] + [(nn, 'ajoutée ou changée', x[:200]) for x in rb if x not in ra]
print(dict(c))
print('règles :', len(regles))
for x in regles:
    print('  ', x)
print('écarts inexpliqués :', len(ecarts))
for x in ecarts[:40]:
    print('  ', x)
sys.exit(1 if ecarts else 0)
