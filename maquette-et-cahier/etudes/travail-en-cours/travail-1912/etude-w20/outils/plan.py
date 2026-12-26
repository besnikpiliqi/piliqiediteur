# Construit le plan W20 : écrans « à dessiner » de la maquette cliquable, regroupés, avec leurs boutons.
import json, os, re, collections, sys
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
TELE = re.compile(r'(fichier (export|télécharg|csv|xlsx|tableur))|(^export des écritures)|(^téléchargement du csv)')
ecrans = collections.OrderedDict()
for nn in sorted(os.listdir(M)):
    f = os.path.join(M, nn, 'ecrans-a-dessiner.json')
    if not os.path.isfile(f): continue
    src = json.load(open(os.path.join(M, nn, 'sources.json')))
    inv = {p['page']: p for p in json.load(open(os.path.join(M, nn, 'inventaire.json')))['pages']}
    for e in json.load(open(f))['ecrans']:
        k = re.sub(r'\s+', ' ', e['ecran'].strip().lower())
        x = ecrans.setdefault(k, {'ecran': e['ecran'].strip(), 'boutons': []})
        for b in e['boutons']:
            p = inv.get(b['page'], {})
            el = next((y for y in p.get('elements', []) if y['i'] == b['index']), {})
            chemin = src.get(b['page'], '')
            x['boutons'].append({'partie': nn, 'page': b['page'], 'index': b['index'], 'libelle': b['libelle'],
                                 'zone': el.get('zone', ''), 'raison': b.get('raison', ''), 'source': b.get('source', ''),
                                 'chemin': chemin[len(EC):] if chemin.startswith(EC) else chemin,
                                 'compte': p.get('compte', ''), 'a_fenetre': p.get('a_fenetre', False)})
plan = []
for i, (k, x) in enumerate(sorted(ecrans.items(), key=lambda kv: -len(kv[1]['boutons'])), 1):
    parts = collections.Counter(b['partie'] for b in x['boutons'])
    maison = parts.most_common(1)[0][0]
    plan.append({'id': 'E%03d' % i, 'ecran': x['ecran'], 'telechargement': bool(TELE.search(k)),
                 'partie': maison, 'parties': dict(parts), 'nb_boutons': len(x['boutons']), 'boutons': x['boutons']})
json.dump(plan, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
t = [p for p in plan if p['telechargement']]
print('écrans', len(plan), 'boutons', sum(p['nb_boutons'] for p in plan), 'téléchargements', len(t), sum(p['nb_boutons'] for p in t))
par = collections.Counter(); parb = collections.Counter()
for p in plan:
    if not p['telechargement']: par[p['partie']] += 1; parb[p['partie']] += p['nb_boutons']
print(sorted(par.items(), key=lambda x: -x[1]))
