"""Relevé des liens effectifs du moteur actuel (v22-releve/liens_finitions.py, pointé sur maquette-cliquable/moteur au lieu de
sa copie de la version 22). Lecture seule. Usage : python3 -I liens_v23.py <sortie.json>"""
import json
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
src = open(R + 'v22-releve/liens_finitions.py', encoding='utf-8').read()
ancien = "M = '/tmp/claude-0/s/776445562285/scratchpad/v22-releve/maquette-cliquable/moteur/'"
assert src.count(ancien) == 1
sortie = sys.argv[1]
L = {'__name__': 'liens_finitions_v23', '__file__': R + 'v22-releve/liens_finitions.py'}
exec(compile(src.replace(ancien, "M = R + 'maquette-cliquable/moteur/'"), 'liens_finitions', 'exec'), L)
parts, pages, finals, servies, ordre, rel = L['charger']()
out = {}
for k in ordre:
    nn, n = k.split(':', 1)
    p = pages[k]
    for e in p['elements']:
        x = finals[nn][n][e['i']]
        lien = rel.get(nn, {}).get(n, {}).get(str(e['i']))
        t = L['effectif'](finals, rel, nn, n, e)
        marque = bool(lien and lien.endswith('|x')) or bool(x.get('autre_exemple'))
        out['%s#%d' % (k, e['i'])] = [e['zone'], e['libelle'][:80], t, marque, p['compte'][:60]]
with open(sortie, 'w', encoding='utf-8') as h:
    json.dump(out, h, ensure_ascii=False)
print(len(pages), 'pages ;', len(out), 'éléments relevés')
