"""Compare la valeur (action, cible, cible_hors) des décisions « element » d'avant le lot W26 avec l'état actuel, élément
par élément (zone, libellé, rang), hors les 10 pages corrigées par W26b. Écrit la liste des écarts dans ecarts-valeurs.json."""
import collections, json, os, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
M = R + 'maquette-cliquable/moteur'
W = R + 'etude-w20/travail/W26/'
sys.path.insert(0, M)
os.chdir(M)
import decisions

corr = {(c['partie'], c['page']) for c in json.load(open(R + 'etude-w20/lots/W26b.json'))['pages_a_corriger']}


def rangs(els):
    c = collections.Counter()
    r = {}
    for e in els:
        k = (e['zone'], e['libelle'])
        r[(k[0], k[1], c[k])] = e['i']
        c[k] += 1
    return r


ecarts = []
for nn in sorted(os.listdir(W + 'tmp-avant/parties')):
    D = W + 'tmp-avant/parties/' + nn + '/'
    if not (os.path.isfile(D + 'inventaire.json') and os.path.isfile(D + 'decisions.json')):
        continue
    vi, vd = json.load(open(D + 'inventaire.json')), json.load(open(D + 'decisions.json'))
    vf = decisions.fusionner(vi, vd)[0]
    vw = {(x.get('page'), x.get('index')): x.get('w20') for x in vd.get('elements', [])}
    ni, nd = decisions.charger(nn)
    nf = decisions.fusionner(ni, nd)[0]
    nw = {(x.get('page'), x.get('index')): x.get('w20') for x in nd.get('elements', [])}
    npages = {p['page']: p for p in ni['pages']}
    for p in vi['pages']:
        n = p['page']
        if (nn, n) in corr or n not in npages:
            continue
        nr = rangs(npages[n]['elements'])
        for k, i in rangs(p['elements']).items():
            a = vf[n][i]
            if a.get('source') != 'element' or k[0] == 'note':
                continue
            j = nr.get(k)
            if j is None:
                ecarts.append({'partie': nn, 'page': n, 'i': None, 'cle': k, 'avant': [a.get('action'), a.get('cible'), a.get('cible_hors')], 'w_avant': vw.get((n, i)), 'absent': True})
                continue
            b = nf[n][j]
            va = [a.get('action'), a.get('cible'), a.get('cible_hors')]
            vb = [b.get('action'), b.get('cible'), b.get('cible_hors')]
            if va != vb:
                ecarts.append({'partie': nn, 'page': n, 'i': j, 'i_avant': i, 'cle': k, 'avant': va, 'apres': vb,
                               'w_avant': vw.get((n, i)), 'w_apres': nw.get((n, j)), 'fenetre': bool(npages[n].get('a_fenetre')) and k[0] != 'fenetre'})
json.dump(ecarts, open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif-tour4/ecarts-valeurs.json', 'w'), ensure_ascii=False, indent=0)
print('écarts', len(ecarts))
print(collections.Counter((e.get('w_avant'), e.get('w_apres'), e['avant'][0], (e.get('apres') or [None])[0]) for e in ecarts).most_common(60))
