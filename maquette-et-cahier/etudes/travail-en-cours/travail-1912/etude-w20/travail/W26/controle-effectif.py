"""Destination effective (affichage, sans_effet, page de la partie, lien relié d'une autre partie, rien) de chaque élément de
contenu, d'en-tête ou de fenêtre d'avant le lot W26, comparée à aujourd'hui, hors les 104 boutons et les onglets du lot.
Avec --rendre : pose une entrée « W26-avant » là où la destination d'avant existe encore et a changé."""
import collections, json, os, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
M = R + 'maquette-cliquable/moteur'
W = R + 'etude-w20/travail/W26/'
rendre = '--rendre' in sys.argv
sys.path.insert(0, M)
os.chdir(M)
import decisions

corr = {(c['partie'], c['page']) for c in json.load(open(R + 'etude-w20/lots/W26b.json'))['pages_a_corriger']}
neuves = set()
for f in ('decisions-w26b.json', 'decisions-w26b-recalees.json'):
    for x in json.load(open(W + f)):
        neuves.add((x['partie'], x['page'], x['index']))
ONGLETS = ('Paie et DSN', 'Juridique', 'Conseil et IS')
old_rel = json.load(open(R + 'maquette-cliquable/sauvegardes-moteur/avant-w26/_reliure.json'))['liens']
new_rel = json.load(open('_reliure.json'))['liens']


def rangs(els):
    c = collections.Counter()
    r = {}
    for e in els:
        k = (e['zone'], e['libelle'])
        r[(k[0], k[1], c[k])] = e['i']
        c[k] += 1
    return r


def effet(nn, pg, i, x, rel):
    a = x.get('action')
    if a == 'page':
        return ('lien', nn + ':' + x['cible'])
    if a == 'hors':
        l = rel.get(nn, {}).get(pg, {}).get(str(i))
        return ('lien', l.replace('|x', '')) if l else ('rien', None)
    if a in ('affichage', 'sans_effet'):
        return (a, None)
    return ('rien', None)


noms = sorted(os.listdir(W + 'tmp-avant/parties'))
finals, invs, existantes = {}, {}, set()
for nn in noms:
    if os.path.isfile(W + 'tmp-avant/parties/%s/inventaire.json' % nn):
        ni, nd = decisions.charger(nn)
        invs[nn] = {p['page']: p for p in ni['pages']}
        finals[nn] = decisions.fusionner(ni, nd)[0]
        existantes |= {nn + ':' + p for p in invs[nn]}
ecarts, pose = [], collections.defaultdict(list)
for nn in noms:
    D = W + 'tmp-avant/parties/' + nn + '/'
    if nn not in invs:
        continue
    vi = json.load(open(D + 'inventaire.json'))
    vd = json.load(open(D + 'decisions.json')) if os.path.isfile(D + 'decisions.json') else {}
    vf = decisions.fusionner(vi, vd)[0]
    for p in vi['pages']:
        n = p['page']
        if (nn, n) in corr or n not in invs[nn]:
            continue
        nr = rangs(invs[nn][n]['elements'])
        for k, i in rangs(p['elements']).items():
            j = nr.get(k)
            # finitions W26 (M5) : la zone « menu » est contrôlée aussi ; une entrée de menu n'est jamais rendue par --rendre
            # (sa cible se juge par les tests absolus de liens_finitions.py --bilan : accueil du dossier, même compte)
            if j is None or k[0] == 'note' or k[1] in ONGLETS or (nn, n, j) in neuves:
                continue
            a = effet(nn, n, i, vf[n][i], old_rel)
            b = effet(nn, n, j, finals[nn][n][j], new_rel)
            if a == b or a[0] == 'rien':
                continue
            ecarts.append({'partie': nn, 'page': n, 'i': j, 'libelle': k[1], 'zone': k[0], 'avant': a, 'apres': b,
                           'fenetre': bool(invs[nn][n].get('a_fenetre')) and k[0] != 'fenetre'})
            if k[0] == 'menu':
                continue
            d = {'page': n, 'index': j, 'libelle': k[1], 'w20': 'W26-avant', 'w16': 'nouveau',
                 'raison': 'W26 : destination d’avant le lot'}
            if a[0] != 'lien':
                d['decision'] = a[0]
            else:
                if a[1] not in existantes:
                    continue
                mm, c = a[1].split(':', 1)
                if mm == nn:
                    if c == n:
                        d['decision'] = 'affichage'
                    else:
                        d['decision'], d['cible'] = 'page', c
                else:
                    d['decision'], d['cible_hors'], d['candidats_hors'] = 'hors', a[1], []
            pose[nn].append(d)
json.dump(ecarts, open(W + 'ecarts-effectifs.json', 'w'), ensure_ascii=False, indent=0)
print('écarts', len(ecarts), 'dont au fond d’une fenêtre', sum(e['fenetre'] for e in ecarts))
c = collections.Counter((e['zone'], e['libelle'][:30], str(e['avant'][1] or e['avant'][0])[:60], str(e['apres'][1] or e['apres'][0])[:60]) for e in ecarts)
for k, v in c.most_common(30):
    print(v, k)
if rendre:
    for nn, liste in pose.items():
        f = 'parties/%s/w20.json' % nn
        cur = json.load(open(f, encoding='utf8'))['entrees'] if os.path.isfile(f) else []
        cles = {(x['page'], x['index']) for x in liste}
        json.dump({'partie': nn, 'entrees': [x for x in cur if (x['page'], x['index']) not in cles] + liste},
                  open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        print(nn, len(liste), 'rendues')
