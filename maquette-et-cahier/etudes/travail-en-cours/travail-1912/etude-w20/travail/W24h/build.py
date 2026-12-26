import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import pages

SWAPS = {
 'R18.2-paie-et-dsn-etablissements-employeurs': [('une carte par établissement employeur, avec son SIRET', 'une grille DSN | variables par établissement employeur, avec son SIRET')],
 'R21.2-222-paie-et-dsn-pieces-d-un-salarie': [],
}
FOND = ('R18.2-paie-et-dsn-depot-remplace', 'N18.2-apercu-compte-rendu-dsn-pdf')

def construit(p):
    s = open(AVANT + p, encoding='utf-8').read()
    nom = os.path.basename(p)[:-5]
    tete, tail, queue = coupe(s)
    try:
        v = pages.vue(nom, tail)
    except KeyError:
        v = pages.vue2(nom, tail)
    nouveau = tete + CSS + '<div class="tabp">' + v + '</div>' + queue
    li = L_FOND if nom in FOND else L_PAGE
    return edite_bande(nouveau, li, SWAPS.get(nom, ()))

if __name__ == '__main__':
    cibles = sys.argv[1:]
    for p in LISTE:
        nom = os.path.basename(p)[:-5]
        if nom.startswith('F14.11a') or nom.startswith('F18.19'): continue
        if cibles and nom not in cibles: continue
        t = construit(p)
        open(EC + p, 'w', encoding='utf-8').write(t)
        print('écrit', p, len(t))
