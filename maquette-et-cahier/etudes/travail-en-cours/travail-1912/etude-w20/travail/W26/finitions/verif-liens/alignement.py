"""Finitions W26 : les écarts « bon→faux » de classer_ecarts.py sur une page dont les finitions ont retiré des lignes (Q1, Q2)
viennent-ils du décalage des rangs ? Aligne, page par page, la suite (zone, libellé, destination) d'avant W26 et d'aujourd'hui
(difflib) : une page dont l'alignement n'a que des éléments retirés n'a aucune destination changée. Lecture seule."""
import collections, difflib, json, os, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
M = R + 'maquette-cliquable/moteur'
W = R + 'etude-w20/travail/W26/'
OUT = W + 'finitions/verif-liens/'
sys.path.insert(0, M)
os.chdir(M)
import decisions
old_rel = json.load(open(R + 'maquette-cliquable/sauvegardes-moteur/avant-w26/_reliure.json'))['liens']
new_rel = json.load(open('_reliure.json'))['liens']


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


bf = [x for x in json.load(open(OUT + 'ecarts-classes.json')) if x['classe'] == 'bon→faux']
pages = sorted({(x['partie'], x['page']) for x in bf})
res = collections.Counter()
detail = []
cache = {}
for nn, n in pages:
    if nn not in cache:
        D = W + 'tmp-avant/parties/' + nn + '/'
        vi = json.load(open(D + 'inventaire.json'))
        vd = json.load(open(D + 'decisions.json')) if os.path.isfile(D + 'decisions.json') else {}
        ni, nd = decisions.charger(nn)
        cache[nn] = ({p['page']: p for p in vi['pages']}, decisions.fusionner(vi, vd)[0],
                     {p['page']: p for p in ni['pages']}, decisions.fusionner(ni, nd)[0])
    vp, vf, np_, nf = cache[nn]
    a = [(e['zone'], e['libelle'], effet(nn, n, e['i'], vf[n][e['i']], old_rel)) for e in vp[n]['elements'] if e['zone'] != 'note']
    b = [(e['zone'], e['libelle'], effet(nn, n, e['i'], nf[n][e['i']], new_rel)) for e in np_[n]['elements'] if e['zone'] != 'note']
    ops = [o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != 'equal']
    sortes = collections.Counter(o[0] for o in ops)
    # éléments « Ouvrir » changés autrement que par un retrait
    vrais = [(o[0], a[o[1]:o[2]], b[o[3]:o[4]]) for o in ops if o[0] != 'delete'
             and any(t[1] == 'Ouvrir' for t in a[o[1]:o[2]] + b[o[3]:o[4]])]
    res['pages sans « Ouvrir » changé hors retrait' if not vrais else 'pages avec un « Ouvrir » changé'] += 1
    detail.append({'partie': nn, 'page': n, 'retraits': sum(o[2] - o[1] for o in ops if o[0] == 'delete'),
                   'autres': dict(sortes), 'ouvrir_changes': [[x[0], x[1], x[2]] for x in vrais][:5]})
json.dump(detail, open(OUT + 'alignement.json', 'w'), ensure_ascii=False, indent=1)
print(len(bf), 'écarts bon→faux sur', len(pages), 'pages ;', dict(res))
for d in detail:
    print(d['partie'], d['page'], 'retraits', d['retraits'], d['autres'], 'Ouvrir changés :', len(d['ouvrir_changes']))
