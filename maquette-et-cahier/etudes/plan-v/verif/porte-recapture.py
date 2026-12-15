"""Porte de la recapture finale du plan V : la recapture n'est faite que si tout passe.

Usage :
  python3 -I porte-recapture.py               vérifie les images et les rapports de capture de toutes les pages de la passe P
  python3 -I porte-recapture.py --commandes   écrit seulement les commandes de capture des pages qui n'ont pas encore leurs images
                                              à jour (une commande par dossier, lot ECH-VR-<dossier>), sans rien vérifier

Pages : celles de la passe P (etude-v/scripts/passe-p-liste.json : pages changées à leur place, pages à part créées, copies).
Chaque page se capture une fois après la passe : dans son lot V (rapport dessin-1d/ECH-V<n>/rapport-cumule.json), ou à la
recapture finale, dossier par dossier, par dessin-1d/outils/cap-lot.sh ECH-VR-<dossier> <EC>/<dossier> <noms…> (rapport
dessin-1d/ECH-VR-<dossier>/rapport-cumule.json).
Vérifications :
  1. chaque page a ses images : quatre (clair et sombre, 1 280 et 390 px), ou celles de sa ligne de dessin-26b/variantes.json (deux
     pour les pages d'impression N26.6, QM104 a) ; chaque image est plus récente que la page et non vide ;
  2. chaque page a son entrée dans le rapport de capture de son lot V, ou de ECH-VR-<son dossier> (le rapport est rangé par nom de
     page : chaque page se lit dans le rapport de son lot ou de son dossier, jamais dans celui d'un autre dossier) ;
  3. aucune ligne de ces entrées ne contient « contraste ».
Sortie : l'écran et etude-v/verif/o-porte-recapture.txt ; 0 si tout passe, 1 sinon.
"""
import collections
import json
import os
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
D1 = R + 'dessin-1d/'
ICI = R + 'etude-v/verif/'
L = json.load(open(R + 'etude-v/scripts/passe-p-liste.json', encoding='utf-8'))
PLAN = json.load(open(R + 'etude-v/plan.json', encoding='utf-8'))
VARIANTES = json.load(open(R + 'dessin-26b/variantes.json', encoding='utf-8'))
QUATRE = ['clair-1280', 'sombre-1280', 'clair-390', 'sombre-390']
IMPRESSION = {'images-module-26/N26.6-impression-liste-des-factures.html', 'images-module-26/N26.6-impression-fiche-d-une-facture.html'}
LOT_DE = {x['page']: k for k, xs in PLAN['lots'].items() for x in xs}
PAGES = sorted(set(L['en_place']) | {x['page'] for x in L['a_part']} | {x['copie'] for x in L['copies']})


def variantes(pg):
    if pg in IMPRESSION:
        return ['clair-1280', 'sombre-1280']
    return VARIANTES.get(pg.split('/')[-1][:-5], QUATRE)


def a_jour(pg):
    """Liste des problèmes d'images d'une page (vide si ses images sont à jour)."""
    out = []
    for v in variantes(pg):
        w = EC + pg[:-5] + '-' + v + '.webp'
        if not os.path.exists(w):
            out.append('image absente ' + w)
        elif os.path.getsize(w) < 5000:
            out.append('image vide ou tronquée ' + w)
        elif os.path.getmtime(w) < os.path.getmtime(EC + pg):
            out.append('image plus vieille que la page ' + w)
    return out


if '--commandes' in sys.argv:
    par = collections.defaultdict(list)
    for pg in PAGES:
        if pg not in LOT_DE and a_jour(pg):
            d, b = pg[:-5].split('/', 1)
            par[d].append(b)
    for d, noms in sorted(par.items()):
        for i in range(0, len(noms), 60):
            print('bash %sdessin-1d/outils/cap-lot.sh ECH-VR-%s %s%s %s' % (R, d, EC, d, ' '.join(noms[i:i + 60])))
    sys.exit(0)

pb, av = [], []
rapports = {}


def rapport(lot):
    if lot not in rapports:
        f = D1 + lot + '/rapport-cumule.json'
        rapports[lot] = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else None
    return rapports[lot]


for pg in PAGES:
    if not os.path.exists(EC + pg):
        pb.append('page absente ' + pg)
        continue
    pb += a_jour(pg)
    d, b = pg[:-5].split('/', 1)
    lot = 'ECH-' + LOT_DE[pg] if pg in LOT_DE else 'ECH-VR-' + d
    r = rapport(lot)
    if r is None:
        pb.append('rapport de capture absent : %sdessin-1d/%s/rapport-cumule.json (page %s)' % ('', lot, pg))
        continue
    if b not in r:
        pb.append('page sans entrée dans le rapport de capture de %s : %s' % (lot, pg))
        continue
    for ligne in r[b]:
        if 'contraste' in ligne:
            pb.append('%s : %s (%s)' % (pg, ligne[:200], lot))

sortie = ['recapture finale du plan V : %d pages de la passe P ; %d problèmes ; %d avertissements' % (len(PAGES), len(pb), len(av))]
sortie += ['  PROBLÈME ' + l for l in pb] + ['  à relire ' + l for l in av]
print('\n'.join(sortie[:400]))
if len(sortie) > 400:
    print('  … (%d lignes de plus dans o-porte-recapture.txt)' % (len(sortie) - 400))
with open(ICI + 'o-porte-recapture.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(sortie) + '\n')
sys.exit(1 if pb else 0)
