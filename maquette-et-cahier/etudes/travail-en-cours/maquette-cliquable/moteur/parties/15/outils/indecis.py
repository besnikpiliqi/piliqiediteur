"""Aide : éléments encore à décider d'une page, avec leur ligne (lit inventaire.json, relancer inventaire.py avant)."""
import sys, json
sys.path.insert(0, '.')
import contexte as X
INV = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/15/inventaire.json'
inv = json.load(open(INV))
P = {p['page']: p for p in inv['pages']}
for n in sys.argv[1:]:
    p = P[n]
    ctx = {i: c for i, z, l, c in X.contexte(n, ('contenu', 'fenetre', 'menu'))}
    print('==', n, '|', p['titre'], '|', p['compte'][:30])
    for e in p['elements']:
        if e['decision']['etat'] != 'decide' and e['zone'] in ('contenu', 'fenetre'):
            print(e['i'], e['zone'][:1], '«%s»' % e['libelle'][:45], e.get('data_a') or '', '::', ctx.get(e['i'], '')[:190])
