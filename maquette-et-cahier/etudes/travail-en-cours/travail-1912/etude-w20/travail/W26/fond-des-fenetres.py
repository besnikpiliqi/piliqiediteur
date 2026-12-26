"""W26b : les éléments du fond des deux fenêtres nouvelles de la partie 14 (copie de la page de départ sous la fenêtre)
prennent la décision finale de l'élément pareil (zone, libellé, rang) de la page de fond."""
import collections, json, os, sys
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur'
sys.path.insert(0, M)
os.chdir(M)
import decisions

FOND = 'R14.1-fenetre-poser-une-question-apres'
NOUVELLES = ('R14.1-fenetre-encaissements-carte-troc-nantes', 'R14.1-fenetre-reglement-du-deposant')
inv, dec = decisions.charger('14')
final = decisions.fusionner(inv, dec)[0]
pages = {p['page']: p['elements'] for p in inv['pages']}


def cles(els):
    rang = collections.Counter()
    res = {}
    for e in els:
        k = (e['zone'], e['libelle'])
        res[(k, rang[k])] = e
        rang[k] += 1
    return res


fond = cles(pages[FOND])
neuves = []
for n in NOUVELLES:
    for k, e in cles(pages[n]).items():
        x = final[n][e['i']]
        if e['zone'] in ('menu', 'entete', 'note', 'fenetre') or k not in fond:
            continue
        v = final[FOND][fond[k]['i']]
        a = v.get('action')
        if not (x.get('source') == 'a_decider' or x.get('action') == 'a_dessiner'):
            continue
        d = {'page': n, 'index': e['i'], 'libelle': e['libelle'], 'w20': 'W26b', 'w16': 'nouveau', 'decision': a,
             'raison': 'W26b : fond de la fenêtre, comme l’élément pareil de la page de fond'}
        if a == 'page':
            d['cible'] = v['cible']
        elif a == 'hors':
            d['cible_hors'] = v.get('cible_hors')
            d['candidats_hors'] = v.get('candidats_hors', [])
        elif a not in ('affichage', 'sans_effet'):
            print('REFUS', n, e['i'], e['libelle'], a)
            continue
        neuves.append(d)
        print(n, e['i'], e['libelle'][:30], a, v.get('cible') or v.get('cible_hors'))
f = 'parties/14/w20.json'
old = json.load(open(f, encoding='utf8'))['entrees']
cl = {(x['page'], x['index']) for x in neuves}
json.dump({'partie': '14', 'entrees': [x for x in old if (x['page'], x['index']) not in cl] + neuves},
          open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(neuves), 'entrées')
