"""Passe C : pages où une déclaration que la page donne déjà tient le seuil AA en sombre (mesure du commit de base,
mesure/mesure-9d3c173b.json), pour les règles C19 (liens du livre de police : la couleur de la page reste en sombre) et C22
(raison de l'aperçu : la règle ne s'applique que là où le gris 400 est sous le seuil en sombre). Écrit les tables à recopier dans
palette_c.py (SOMBRE_SEULEMENT, SOMBRE_GARDE).

Usage : python3 -I outils/sombre_au_seuil.py
"""
import json
import sys

PC = '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/'
sys.path.insert(0, PC)
sys.path.insert(0, PC + 'outils')
import palette_c as C  # noqa: E402

base = json.load(open(PC + 'mesure/mesure-%s.json' % C.COMMIT_BASE, encoding='utf-8'))['mesures']


def alertes_sombres(rel, sels):
    out = []
    for var, l in base.get(rel, {}).items():
        if not var.startswith('sombre') or not isinstance(l, list):
            continue
        for a in l:
            if 'ratio' in a and (a.get('couleur') or {}).get('sel') in sels:
                out.append((var, a['el'], a['fg'], a['bg'], a['ratio']))
    return out


L = C.liste()
g = C.git(C.COMMIT_BASE)
pages = list(L['en_place']) + [x['origine'] for x in L['a_part']]
for rid, sels in (('C19', ('.lk.lp-bonlk', '.lk.lp-nlk', '.lp-comment summary')), ('C22', ('.apercu__raison',))):
    regles = [rg for rg in C.REGLES if rg['id'] == rid]
    ancre, sous = [], []
    for rel in pages:
        t = g(rel)
        st = {}
        for rg in regles:
            C.appliquer_regle(t, rg, st)
        if st:
            ancre.append(rel)
            if alertes_sombres(rel, sels):
                sous.append(rel)
    print(rid, 'ancre sur', len(ancre), 'pages ; sous le seuil en sombre sur', len(sous))
    for rel in sous:
        print('   sous le seuil :', rel, alertes_sombres(rel, sels)[:2])
    if rid == 'C19':
        for rel in sorted(set(ancre) - set(sous)):
            print('   au seuil (ou sans texte rendu) :', rel)
