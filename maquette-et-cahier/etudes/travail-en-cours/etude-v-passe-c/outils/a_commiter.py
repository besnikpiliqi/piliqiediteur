"""Passe C : listes des chemins à commiter (git add --pathspec-from-file), depuis la liste figée (passe-c-liste.json) : pages à
leur place où la passe change quelque chose, galeries, pages à part créées, copies refaites, et images-module-1d/LISEZMOI-ECH-C.md ;
jamais une page d'abonnement (décision de l'éditeur du 19/12/2026 ; palette_c.abonnement()).
  a-commiter.txt                       passe sans les lots V
  a-commiter-galeries-des-lots-v.txt   avec les 4 galeries des lots V (QM109 a, option appliquée)
  a-commiter-avec-lots-v.txt           avec les pages et galeries des lots V (QM109 b)
Usage : python3 -I outils/a_commiter.py
"""
import json
import sys

PC = '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/'
PREF = 'maquette-et-cahier/en-cours/'
sys.path.insert(0, PC)
import palette_c as C  # noqa: E402

L = C.liste()


def chemins(L):
    s = set(L['en_place']) | set(L['galeries']) | {x['page'] for x in L['a_part']} | {x['copie'] for x in L['copies']}
    return s | {C.LISEZMOI}


base = chemins(L)
gal_v = chemins(C.avec_lots_v(L, True))
tout_v = chemins(C.avec_lots_v(L, False))
for nom, s in (('a-commiter.txt', base), ('a-commiter-galeries-des-lots-v.txt', gal_v), ('a-commiter-avec-lots-v.txt', tout_v)):
    ab = sorted(x for x in s if C.abonnement(x))
    if ab:
        raise SystemExit('page d’abonnement dans %s : %s' % (nom, ab[:3]))
    with open(PC + nom, 'w', encoding='utf-8') as f:
        f.write('\n'.join(PREF + x for x in sorted(s)) + '\n')
    print('%s : %d chemins' % (nom, len(s)))
