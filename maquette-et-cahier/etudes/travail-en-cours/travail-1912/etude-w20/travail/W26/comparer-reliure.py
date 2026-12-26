"""Compare les liens de _reliure.json d'avant le lot W26 et d'aujourd'hui, élément par élément (zone, libellé, rang),
sur les pages d'avant le lot."""
import collections, json, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/travail/W26/'
old = json.load(open(R + 'maquette-cliquable/sauvegardes-moteur/avant-w26/_reliure.json'))['liens']
new = json.load(open(R + 'maquette-cliquable/moteur/_reliure.json'))['liens']


def rangs(els):
    c = collections.Counter()
    r = {}
    for e in els:
        k = (e['zone'], e['libelle'])
        r[e['i']] = (k[0], k[1], c[k])
        c[k] += 1
    return r


perdus, changes = [], []
for nn, pages in old.items():
    try:
        vi = {p['page']: rangs(p['elements']) for p in json.load(open(W + 'tmp-avant/parties/%s/inventaire.json' % nn))['pages']}
    except FileNotFoundError:
        print('sans copie', nn)
        continue
    ni = {p['page']: {v: i for i, v in rangs(p['elements']).items()} for p in json.load(open(R + 'maquette-cliquable/moteur/parties/%s/inventaire.json' % nn))['pages']}
    for pg, liens in pages.items():
        for i, cible in liens.items():
            k = vi.get(pg, {}).get(int(i))
            if k is None or pg not in ni:
                continue
            j = ni[pg].get(k)
            if j is None:
                perdus.append((nn, pg, k, cible, 'élément retiré'))
                continue
            x = new.get(nn, {}).get(pg, {}).get(str(j))
            if x is None:
                perdus.append((nn, pg, k, cible, 'plus relié'))
            elif x != cible:
                changes.append((nn, pg, k, cible, x))
print('liens perdus', len(perdus), 'changés', len(changes))
json.dump({'perdus': perdus, 'changes': changes}, open(W + 'reliure-comparee.json', 'w'), ensure_ascii=False, indent=0)
print(collections.Counter(p[4] for p in perdus))
for p in [q for q in perdus if q[4] == 'plus relié'][:40]:
    print('P', p[0], p[1][:50], p[2][0], p[2][1][:30], p[3])
c = collections.Counter((q[2][0], q[2][1][:30], str(q[3])[:60], str(q[4])[:60]) for q in changes)
for k, v in c.most_common(40):
    print('C', v, k)
