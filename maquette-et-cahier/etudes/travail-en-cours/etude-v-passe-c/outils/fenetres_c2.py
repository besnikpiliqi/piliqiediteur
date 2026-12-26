"""Passe C : hauteur de la bande des pages qui montrent une fenêtre ouverte posée sur toute la page, telles que la passe les laisse
(ligne LIGNE_FENETRE comprise), mesurée dans Chromium à 1 280 et 390 px (calcul de etude-v/scripts/js/fenetres.js, dans
outils/mesure.js), et place de la fenêtre avec les hauteurs de FENETRES_C.

Pages : celles de palette_c.FENETRES_C et celles de palette_v.FENETRES (passe P : fenêtre posée sous la bande d'avant la passe C,
que la ligne de la passe C allonge).
Usage : python3 -I fenetres_c2.py hauteurs   bas de la bande de chaque page (une page hors de FENETRES_C y est mise, le temps de la
                                             mesure, avec sa sorte de palette_v.FENETRES et une hauteur 0)
        python3 -I fenetres_c2.py verifier   bas de la bande, haut de la fenêtre et recouvrement, avec FENETRES_C tel qu'il est
Pages lues au commit de la liste ; rien n'est écrit hors de passe-c/tmp/ (effacé).
"""
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c')
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/outils')
import palette_c as C  # noqa: E402
import mesurer  # noqa: E402

etape = sys.argv[1] if len(sys.argv) > 1 else 'verifier'
L = C.liste()
g = C.git(C.COMMIT_BASE)
pages = sorted(set(C.FENETRES_C) | set(C.P.FENETRES))
if etape == 'hauteurs':
    for rel in pages:
        if rel not in C.FENETRES_C:
            C.FENETRES_C[rel] = (C.P.FENETRES[rel][0], 0, 0)
textes = {}
for rel in pages:
    a, sig, _, _ = C.calculer(L, g, {rel})
    if sig:
        print('signalement', rel, sig)
    textes[rel] = a[rel][0]
mes = mesurer.mesurer(textes, journal=False)
for rel in pages:
    f = mes[rel].get('fenetre', {})
    print('%-84s %s %s' % (rel, C.FENETRES_C.get(rel), {w: (x['bas_bande'], x['haut_fenetre'], 'RECOUVRE' if x['recouvre'] else 'ok')
                                                        for w, x in sorted(f.items())}))
    al = {v: len(l) for v, l in mes[rel].items() if isinstance(l, list) and ':' not in v and l}
    if al:
        print('   alertes :', al)
