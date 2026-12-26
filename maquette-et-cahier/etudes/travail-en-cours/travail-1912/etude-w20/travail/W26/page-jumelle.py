"""W26b : la page N17.12-charge-validee-collaboratrice (copie de F17.12 après « Valider ») prend, élément par élément,
les décisions de sa page de départ (alignement par (zone, libellé)), hors les éléments décidés à la main par W26b ;
les deux « Corriger » de la page des contrôles de la partie 13 prennent ceux de la page jumelle de la partie 17."""
import difflib, json, os, sys
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/'
sys.path.insert(0, M)
os.chdir(M)
import decisions

mains = set()
for f in ('decisions-w26b.json', 'decisions-w26b-recalees.json'):
    for x in json.load(open(W + f, encoding='utf8')):
        mains.add((x['partie'], x['page'], x['index']))


def ajouter(nn, neuves):
    f = 'parties/%s/w20.json' % nn
    old = json.load(open(f, encoding='utf8'))['entrees']
    cl = {(x['page'], x['index']) for x in neuves}
    json.dump({'partie': nn, 'entrees': [x for x in old if (x['page'], x['index']) not in cl] + neuves},
              open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1)


DEP, NEUVE = 'F17.12-R14.2-charges-collaboratrice', 'N17.12-charge-validee-collaboratrice'
inv, dec = decisions.charger('17')
final = decisions.fusionner(inv, dec)[0]
pages = {p['page']: p['elements'] for p in inv['pages']}
a, b = pages[DEP], pages[NEUVE]
paire = {}
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [(e['zone'], e['libelle']) for e in a],
                                                    [(e['zone'], e['libelle']) for e in b], autojunk=False).get_opcodes():
    if tag == 'equal':
        for k in range(i2 - i1):
            paire[j1 + k] = i1 + k
premier = {}
for k, e in enumerate(a):
    premier.setdefault((e['zone'], e['libelle']), k)
neuves = []
for j, e in enumerate(b):
    if e['zone'] in ('menu', 'entete', 'note') or ('17', NEUVE, e['i']) in mains:
        continue
    k = paire.get(j, premier.get((e['zone'], e['libelle'])))
    if k is None:
        continue
    v = final[DEP][a[k]['i']]
    act = v.get('action')
    d = {'page': NEUVE, 'index': e['i'], 'libelle': e['libelle'], 'w20': 'W26b', 'w16': 'nouveau', 'decision': act,
         'raison': 'W26b : comme le même élément de la page avant « Valider »'}
    if act == 'page':
        d['cible'] = v['cible']
        if d['cible'] == DEP and e['libelle'] == 'Valider':
            d['decision'] = 'affichage'
            del d['cible']
    elif act == 'hors':
        d['cible_hors'] = v.get('cible_hors')
        d['candidats_hors'] = v.get('candidats_hors', [])
    elif act not in ('affichage', 'sans_effet'):
        continue
    x = final[NEUVE][e['i']]
    if (x.get('action'), x.get('cible'), x.get('cible_hors')) != (d['decision'], d.get('cible'), d.get('cible_hors')):
        neuves.append(d)
        print(NEUVE[:12], e['i'], e['libelle'][:30], d['decision'], d.get('cible') or d.get('cible_hors'))
ajouter('17', neuves)
print(len(neuves), 'entrées partie 17')

CTRL = 'N13.4-comptabilite-tenue-par-le-cabinet-controles'
ajouter('13', [
    {'page': CTRL, 'index': 41, 'libelle': 'Corriger', 'w20': 'W26b', 'w16': 'nouveau', 'decision': 'hors',
     'cible_hors': '17:F17.12-R14.2-charges-collaboratrice', 'candidats_hors': [],
     'raison': 'W26b : pièces reçues à valider, comme la page jumelle de la partie 17'},
    {'page': CTRL, 'index': 42, 'libelle': 'Corriger', 'w20': 'W26b', 'w16': 'nouveau', 'decision': 'page',
     'cible': 'N13.4-comptabilite-tenue-par-le-cabinet-banque',
     'raison': 'W26b : rapprochement bancaire, comme la page jumelle de la partie 17'}])
