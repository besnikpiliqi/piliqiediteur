"""Pour chacun des 104 : les éléments de même libellé (et même zone) ailleurs dans la maquette cliquable qui mènent déjà quelque part
(décision finale « page », ou « hors » relié par _reliure.json), du même compte, puis de la même sorte, puis du même côté."""
import json, sys, os, collections, re
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur'
sys.path.insert(0, M); os.chdir(M)
import decisions
from commun import norm, meme_compte, sorte_du_compte, famille_du_compte
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26b/'
rel = json.load(open('_reliure.json'))['liens']
parts = open('../parties-finies.txt').read().split()
idx = collections.defaultdict(list)  # (lib) -> [(nn, page, i, zone, compte, cible)]
for nn in parts:
    inv, dec = decisions.charger(nn)
    final, err, st = decisions.fusionner(inv, dec)
    for p in inv['pages']:
        for e in p['elements']:
            x = final[p['page']][e['i']]
            a = x['action']
            c = None
            if a == 'page':
                c = '%s:%s' % (nn, x['cible'])
            elif a == 'hors':
                r = rel.get(nn, {}).get(p['page'], {}).get(str(e['i']))
                if r: c = r
            elif a in ('affichage', 'sans_effet'):
                c = a
            if c:
                idx[norm(e['libelle']).lower()].append((nn, p['page'], e['i'], e['zone'], p.get('compte') or '', c))
d = json.load(open(W + 'les-104.json'))
out = []
for k, x in enumerate(d):
    lib = norm(x['libelle']).lower()
    cands = [y for y in idx.get(lib, []) if y[3] == x['zone']]
    meme = [y for y in cands if meme_compte(y[4], x['compte'] or '')]
    sorte = [y for y in cands if y not in meme and sorte_du_compte(y[4]) and sorte_du_compte(y[4]) == sorte_du_compte(x['compte'] or '') and famille_du_compte(y[4]) == famille_du_compte(x['compte'] or '')]
    def resume(L):
        return collections.Counter(y[5] for y in L).most_common(6)
    out.append({'k': k, 'page': x['page'], 'libelle': x['libelle'], 'meme_compte': resume(meme), 'meme_sorte': resume(sorte)})
    print(k, x['page'][:45], '«%s»' % x['libelle'][:30], '\n   MÊME:', resume(meme)[:5], '\n   SORTE:', resume(sorte)[:4])
json.dump(out, open(W + 'precedents.json', 'w'), ensure_ascii=False, indent=1)
