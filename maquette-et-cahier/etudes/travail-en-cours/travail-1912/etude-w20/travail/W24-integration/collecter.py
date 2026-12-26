"""Éléments encore « à décider » de chaque partie (après refaire) : partie, page, index, libellé, clé, motif, suggestions.
Écrit travail/W24-integration/a-decider.json et imprime un résumé par (partie, motif court, libellé)."""
import collections
import json
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I  # noqa: E402

out = []
for nn in I.toutes_parties():
    p = I.P(nn)
    final, _, _ = I.decisions.fusionner(p.inv, p.dec)
    for page, pg in p.pages.items():
        fin = final.get(page, {})
        for e in pg['elements']:
            f = fin.get(e['i'])
            if f is None or f.get('action') is None:
                out.append({'partie': nn, 'page': page, 'index': e['i'], 'libelle': e['libelle'], 'cle': e['cle'], 'zone': e['zone'],
                            'motif': (f or {}).get('motif'), 'suggestions': [s['page'] for s in (f or {}).get('suggestions', [])],
                            'compte': pg.get('compte')})
json.dump(out, open('travail/W24-integration/a-decider.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print(len(out))
c = collections.Counter((x['partie'], (x['motif'] or '')[:45], x['libelle'][:50]) for x in out)
for k, n in sorted(c.items()):
    print(k[0], n, '|', k[1], '|', k[2])
