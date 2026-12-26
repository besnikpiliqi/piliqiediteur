"""Rend leur décision d'avant le lot aux éléments que les étapes manuel, corrigees et suite, rejouées après les lots W25,
ont réécrits (lus dans ecarts-valeurs.json). Restent au lot : les décisions des 104 boutons (decisions-w26b*.json), les liens
des onglets posés par W26a et l'export passé en « affichage » par telechargements."""
import collections, json
R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/travail/W26/'
M = R + 'maquette-cliquable/moteur/parties/'
neuves = set()
for f in ('decisions-w26b.json', 'decisions-w26b-recalees.json'):
    for x in json.load(open(W + f)):
        neuves.add((x['partie'], x['page'], x['index']))


def a_rendre(e):
    if (e['partie'], e['page'], e['i']) in neuves:
        return False
    lib = e['cle'][1]
    if lib in ('Conseil et IS', 'Juridique', 'Paie et DSN') and e.get('w_apres') == 'corrigees':
        return False
    if e.get('w_apres') == 'telechargements':
        return False
    return True


par = collections.defaultdict(list)
for e in json.load(open(W + 'ecarts-valeurs.json')):
    if a_rendre(e):
        par[e['partie']].append(e)
for nn, liste in sorted(par.items()):
    avant = {(x['page'], x['index']): x for x in json.load(open(W + 'tmp-avant/parties/' + nn + '/w20.json'))['entrees']}
    f = M + nn + '/w20.json'
    cur = json.load(open(f, encoding='utf8'))['entrees']
    rendues = []
    for e in liste:
        x = avant.get((e['page'], e['i_avant']))
        if x is None:
            print('PAS D’ENTRÉE D’AVANT', nn, e['page'], e['i_avant'], e['cle'][1])
            continue
        rendues.append(dict(x, index=e['i']))
    cles = {(x['page'], x['index']) for x in rendues}
    json.dump({'partie': nn, 'entrees': [x for x in cur if (x['page'], x['index']) not in cles] + rendues},
              open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(nn, len(rendues), 'rendues')
