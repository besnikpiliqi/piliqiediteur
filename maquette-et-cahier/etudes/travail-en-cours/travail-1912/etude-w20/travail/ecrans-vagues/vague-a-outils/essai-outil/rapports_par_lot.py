"""Range les rapports des captures d'essai (RENDU/rapports/<n>.json, appels de RENDU/appels.txt) en rapports cumulés par
lot (SORTIE/ECH-<lot>/rapport-cumule.json, clés : nom de page, comme cap-lot.sh), pour la porte superposée (--rapports)."""
import json, os, sys, collections
RENDU, SORTIE = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
lots = collections.defaultdict(set)
for l in ['W29' + x for x in 'abcdefghij']:
    for e in json.load(open(W + 'lots/%s.json' % l, encoding='utf-8'))['pages_a_corriger']:
        lots[(os.path.dirname(e['chemin']), e['page'])].add(l)
cumul = collections.defaultdict(dict)
for i, ligne in enumerate(open(RENDU + 'appels.txt', encoding='utf-8').read().strip().split('\n'), 1):
    dossier, noms = ligne.split(' ', 1)
    r = json.load(open(RENDU + 'rapports/%d.json' % i, encoding='utf-8'))
    for nom in noms.split():
        for l in lots[(dossier, nom)]:
            cumul[l][nom] = r[nom]
for l, rap in cumul.items():
    os.makedirs(SORTIE + 'ECH-' + l, exist_ok=True)
    json.dump(rap, open(SORTIE + 'ECH-%s/rapport-cumule.json' % l, 'w', encoding='utf-8'), ensure_ascii=False)
print({l: len(r) for l, r in sorted(cumul.items())})
