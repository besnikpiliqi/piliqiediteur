"""W26b : les entrées de menu et d'en-tête des pages corrigées (le recalage des 104 ne les prend pas) retrouvent leur
décision d'avant : même zone, même libellé, même rang, à leur nouvel index ; une entrée déjà posée reste."""
import collections, json, os
R = '/tmp/claude-0/s/776445562285/scratchpad/'
M = R + 'maquette-cliquable/moteur/parties/'
T = R + 'etude-w20/travail/W26/tmp-avant-w26b/parties/'
pages = {c['page'] for c in json.load(open(R + 'etude-w20/lots/W26b.json'))['pages_a_corriger']}


def cles(els):
    rang = collections.Counter()
    res = {}
    for e in els:
        k = (e['zone'], e['libelle'])
        res[e['i']] = (k, rang[k])
        rang[k] += 1
    return res


for nn in sorted(os.listdir(M)):
    if not (os.path.isfile(T + nn + '/inventaire.json') and os.path.isfile(T + nn + '/w20.json')):
        continue
    vinv = {p['page']: p['elements'] for p in json.load(open(T + nn + '/inventaire.json'))['pages']}
    ninv = {p['page']: p['elements'] for p in json.load(open(M + nn + '/inventaire.json'))['pages']}
    f = M + nn + '/w20.json'
    cur = json.load(open(f, encoding='utf8'))['entrees']
    deja = {(x['page'], x['index']) for x in cur}
    ajout = []
    for e in json.load(open(T + nn + '/w20.json', encoding='utf8'))['entrees']:
        p = e['page']
        if p not in pages or p not in ninv or p not in vinv:
            continue
        cv = cles(vinv[p]).get(e['index'])
        if cv is None or cv[0][0] not in ('menu', 'entete'):
            continue
        inverse = {v: i for i, v in cles(ninv[p]).items()}
        j = inverse.get(cv)
        if j is None or (p, j) in deja:
            continue
        deja.add((p, j))
        ajout.append(dict(e, index=j))
    if ajout:
        json.dump({'partie': nn, 'entrees': cur + ajout}, open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        print(nn, len(ajout), 'rendues')
