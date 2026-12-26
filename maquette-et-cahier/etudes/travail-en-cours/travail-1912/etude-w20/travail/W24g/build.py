import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import mission
try:
    import conseil
except ImportError:
    conseil = None

def construit(p):
    s = open(AVANT + p, encoding='utf-8').read()
    nom = os.path.basename(p)[:-5]
    if nom in mission.NOMS:
        t = mission.refait(s, mission.NOMS[nom])
        sw = mission.SWAPS.get(nom, ())
    else:
        t = conseil.refait(s, nom)
        sw = conseil.SWAPS.get(nom, ())
    li = L_PAGE
    if nom == 'R18.1-onglets-societe-suspendue':
        li += conseil.LIGNE_SUSPENDUE
    return edite_bande(t, li, sw)

if __name__ == '__main__':
    cibles = sys.argv[1:]
    for p in LISTE:
        nom = os.path.basename(p)[:-5]
        if cibles and nom not in cibles: continue
        t = construit(p)
        open(EC + p, 'w', encoding='utf-8').write(t)
        print('écrit', p, len(t))
