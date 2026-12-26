"""Contrôle que chaque cible_hors de parties/2b/decisions.json et de liens-entre-parties.json est une page de _global.json."""
import json
R = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/'
g = json.load(open(R + '_global.json'))
d = json.load(open(R + '2b/decisions.json'))
mauvais = []
n = 0
for x in d['regles'] + d['elements']:
    c = x.get('cible_hors')
    if x.get('decision') == 'hors' and c:
        n += 1
        if c not in g:
            mauvais.append((x.get('cle') or (x['page'], x['index']), c))
liens = json.load(open(R + '2b/liens-entre-parties.json'))
rows = liens.get('liens') if isinstance(liens, dict) else liens
m2 = 0
for r in rows or []:
    c = r.get('cible_hors')
    if c and c not in g:
        m2 += 1
print('cibles_hors de decisions.json :', n, '; absentes de _global.json :', len(mauvais), mauvais[:5])
print('cibles_hors de liens-entre-parties.json absentes de _global.json (mécaniques et décidées) :', m2)
