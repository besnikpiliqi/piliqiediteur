"""Passe C (remplacé par fenetres_c2.py) : bas de la bande des pages de FENETRES_C, d'après la passe (ligne LIGNE_FENETRE
comprise), et recouvrement après la passe, mesurés dans Chromium à 1 280 et 390 px (calcul de etude-v/scripts/js/fenetres.js, dans
outils/mesure.js). Pages lues au commit de la liste ; rien n'est écrit hors de passe-c/tmp/ (effacé).
Usage : python3 -I fenetres_c.py"""
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c')
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/outils')
import palette_c as C
import mesurer

g = C.git(C.COMMIT_BASE)
textes = {}
for rel in C.FENETRES_C:
    t = g(rel)
    n, k, st, sig = C.regles_c(t)
    if sig:
        print('signalement', rel, sig)
    textes[rel] = C.avec_ligne(n, rel)
avant = {rel: g(rel) for rel in C.FENETRES_C}
mes = mesurer.mesurer(textes, journal=False)
mav = mesurer.mesurer(avant, journal=False)
for rel in sorted(C.FENETRES_C):
    f = mes[rel].get('fenetre', {})
    fa = mav[rel].get('fenetre', {})
    print('%-80s %s | avant %s | après %s' % (rel, C.FENETRES_C[rel],
          {w: (x['bas_bande'], x['haut_fenetre'], x['recouvre']) for w, x in fa.items()},
          {w: (x['bas_bande'], x['haut_fenetre'], x['recouvre'], x['dessus']) for w, x in f.items()}))
    print('   alertes après :', {v: len(l) for v, l in mes[rel].items() if isinstance(l, list)})
