"""Vague B : décisions des éléments des 42 écrans nouveaux, comme `integrer.py preparer` (les lots WB décrivent leurs écrans
sous « ecrans_nouveaux », un schéma que integrer.py ne lit pas). Page modèle du lot, puis page de départ, puis page proche.
Seules les entrées des pages nouvelles sont écrites : aucune décision d'une page d'avant ne change.
Usage : python3 -I ecrans_wb.py"""
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/'
I = W + 'travail/vague-b-dessin/integration/'
sys.path.insert(0, W + 'outils')
sys.path.insert(0, I)
os.environ['W20_SANS_INVENTAIRE'] = '1'
import integrer as G  # noqa: E402
from galeries_wb import ecrans_nouveaux  # noqa: E402


def cle(chemin):
    """'images-…/x.html' ou nom d'image de module -> (partie ou None, page)."""
    nom = os.path.basename(chemin)[:-5]
    dos = os.path.dirname(chemin)
    m = re.fullmatch(r'images-module-([0-9a-z]+)-(.+)', nom)
    if m:
        return m.group(1), m.group(2)
    nom = re.sub(r'^images-remises-p1-p2-', '', nom)
    md = re.fullmatch(r'images-module-([0-9a-z]+)', dos)
    return (md.group(1) if md and md.group(1) != '1d' else None), nom


def localiser(chemin):
    nn, page = cle(chemin)
    if nn and page in G.P(nn).pages:
        return nn, page
    for nn2 in G.toutes_parties():
        if page in G.P(nn2).pages:
            return nn2, page
    return None


ECRANS = []
for e in ecrans_nouveaux():
    modele = e.get('modele')
    if modele and '/' not in modele:
        modele = 'images-module-1d/' + modele
    dep = e.get('page_de_depart')
    base = localiser(modele or dep)
    if base is None:
        # modèle hors de la maquette cliquable (la fenêtre « Brancher le compte » n'y est pas) : la page de sa partie
        assert e['id'] == 'W30-CASE-COCHEE', (e['id'], modele)
        base = ('23', 'N23.1-compte-branche')
    modeles = ['%s:%s' % localiser(dep)] if dep and localiser(dep) else []
    assert e['page'] in G.P(e['partie']).pages, ('page nouvelle absente de l’inventaire', e['partie'], e['page'])
    ECRANS.append({'id': 'VB-' + e['id'], 'dossier': 'images-module-' + e['partie'], 'page_nouvelle': e['page'],
                   'depart': {'page': base[1]}, 'ecran': e['nom'], 'modeles_vus_par_un_autre_compte': modeles})
    print(e['partie'], e['page'][:50], '<-', base[0], base[1][:55])

NEUVES = {(e['dossier'][len('images-module-'):], e['page_nouvelle']) for e in ECRANS}
G.lot = lambda nom: {'ecrans': ECRANS}
G.liens_du_lot = lambda nom: []
G.pages_du_lot_ecran = lambda e: [e['page_nouvelle']]
avant = {}
for nn in G.toutes_parties():
    f = os.path.join(G.MOTEUR, 'parties', nn, 'w20.json')
    if os.path.isfile(f):
        avant[nn] = open(f, encoding='utf-8').read()
G.preparer(['VB'])
for nn in G.toutes_parties():
    f = os.path.join(G.MOTEUR, 'parties', nn, 'w20.json')
    if not os.path.isfile(f):
        continue
    apres = json.load(open(f, encoding='utf-8'))['entrees']
    vieux = json.loads(avant[nn]) if nn in avant else {'partie': nn, 'entrees': []}
    neuves = []
    for x in apres:
        if (nn, x['page']) in NEUVES:
            x['w20'] = 'vagueB'
            neuves.append(x)
    cles = {(x['page'], x['index']) for x in neuves}
    if not neuves:
        if nn in avant:
            open(f, 'w', encoding='utf-8').write(avant[nn])
        else:
            os.remove(f)
        continue
    vieux['entrees'] = [x for x in vieux['entrees'] if (x['page'], x['index']) not in cles] + neuves
    G.ecrire_json(f, vieux)
    fd = os.path.join(G.MOTEUR, 'parties', nn, 'decisions.json')
    dec = G.lire_json(fd)
    dec['elements'] = [x for x in dec.get('elements', []) if (x.get('page'), x.get('index')) not in cles] + neuves
    G.ecrire_json(fd, dec)
    print('partie', nn, ':', len(neuves), 'décisions des écrans nouveaux')
open(I + 'o-ecrans_wb.txt', 'w', encoding='utf-8').write('\n'.join(G.JOURNAL) + '\n')
print(len(G.JOURNAL), 'lignes de journal')
