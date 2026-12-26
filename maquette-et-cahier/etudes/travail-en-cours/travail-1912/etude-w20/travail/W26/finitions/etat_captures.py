"""Finitions W26 : chaque page de a-capturer.json a-t-elle ses 4 captures plus récentes que son HTML ?"""
import json, os
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
lots = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'a-capturer.json')))
ok, mauvais = 0, []
for lot, rels in lots.items():
    for rel in rels:
        d, n = rel[:-5].split('/', 1)
        h = EC + d + '/' + n + '.html'
        t = os.path.getmtime(h)
        manque = [v for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390')
                  if not os.path.isfile(EC + d + '/' + n + '-' + v + '.webp') or os.path.getmtime(EC + d + '/' + n + '-' + v + '.webp') < t]
        if manque:
            mauvais.append((d, n, manque))
        else:
            ok += 1
print('à jour', ok, 'en retard', len(mauvais))
for m in mauvais:
    print(m)
