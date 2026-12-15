"""Liste des chemins à commiter pour des lots U passés à leur porte officielle : pages du lot et leurs images changées,
LISEZMOI des lots, porte et contrôles recopiés dans maquette-et-cahier/etudes/. Recopie aussi ces fichiers d'étude.
Usage : python3 -I liste_commit.py <sortie.txt> U1 U2 …"""
import json
import os
import shutil
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
DEPOT = R + 'maquette/'
EC_REL = 'maquette-et-cahier/en-cours/'
ET_REL = 'maquette-et-cahier/etudes/'
PLAN = json.load(open(R + 'etude-u/plan.json', encoding='utf-8'))
sortie, lots = sys.argv[1], sys.argv[2:]

st = subprocess.run(['git', '-C', DEPOT, 'status', '--porcelain', '-uall', '--', EC_REL], capture_output=True, text=True).stdout.splitlines()
changes = {l[3:] for l in st}
chemins, manque = [], []
for lot in lots:
    for x in PLAN['lots'][lot]:
        rel = EC_REL + x['page']
        base = rel[:-5]
        for f in [rel] + [base + s for s in ('-clair-1280.webp', '-clair-390.webp', '-sombre-1280.webp', '-sombre-390.webp', '-clair-a4.webp')]:  # A4 : page d'impression
            if f in changes:
                chemins.append(f)
        if rel not in changes and x['facon'] != 'retiree':
            manque.append(x['page'])
    lis = EC_REL + 'images-module-1d/LISEZMOI-ECH-%s.md' % lot
    if lis in changes:
        chemins.append(lis)
    else:
        manque.append('LISEZMOI-ECH-' + lot)
    # LISEZMOI des dossiers qui reçoivent les lignes « Pages retirées » du lot (plan.json)
    for lm in PLAN.get('lignes_lisezmoi_pages_retirees', {}).get(lot, {}):
        f = EC_REL + lm
        if f in changes and f not in chemins:
            chemins.append(f)

# fichiers d'étude recopiés
COPIES = [
    ('etude-u/verif/porte-lot.py', 'plan-u/verif/porte-lot.py'),
    ('etude-u/verif/porte-lot.avant-origine-sans-bande.py', 'plan-u/verif/porte-lot.avant-origine-sans-bande.py'),
    ('etude-u/verif/porte-lot.avant-copies-autres-lots.py', 'plan-u/verif/porte-lot.avant-copies-autres-lots.py'),
    ('etude-u/scripts/liste_commit.py', 'plan-u/scripts/liste_commit.py'),
    ('controles/exceptions.json', 'controles/exceptions.json'),
    ('controles/LISEZMOI.md', 'controles/LISEZMOI.md'),
    ('controles/registre.json', 'controles/registre.json'),
    ('controles/pages-suivies.json', 'controles/pages-suivies.json'),
    ('controles/pages-suivies.md', 'controles/pages-suivies.md'),
    ('controles/conflits.md', 'controles/conflits.md'),
    ('revue-menus/generer-u.py', 'plan-u/revue/generer-u.py'),
    # plan et consignes corrigés pendant le dessin (plan.md, « Corrections du plan pendant le dessin »)
    ('etude-u/plan.json', 'plan-u/plan.json'),
    ('etude-u/plan.md', 'plan-u/plan.md'),
    ('etude-u/consignes-dessin-u.md', 'plan-u/consignes-dessin-u.md'),
    ('etude-u/copies-a-bande-propre.json', 'plan-u/copies-a-bande-propre.json'),
    ('etude-u/scripts/copies_bande_propre.py', 'plan-u/scripts/copies_bande_propre.py'),
    ('etude-u/suites-apres-u.md', 'plan-u/suites-apres-u.md'),
    ('etude-u/verif/porte-lot.avant-copies-bande-propre.py', 'plan-u/verif/porte-lot.avant-copies-bande-propre.py'),
    ('etude-u/verif/porte-lot.avant-image-a4.py', 'plan-u/verif/porte-lot.avant-image-a4.py'),
    ('etude-u/verif/porte-lot.avant-mots-entiers.py', 'plan-u/verif/porte-lot.avant-mots-entiers.py'),
    ('controles/c-etats.py', 'controles/c-etats.py'),
    ('controles/c-etats.avant-J23.py', 'controles/c-etats.avant-J23.py'),
    ('controles/c-etablissements.py', 'controles/c-etablissements.py'),
    ('controles/c-etablissements.avant-nom-inconnu.py', 'controles/c-etablissements.avant-nom-inconnu.py'),
]
for lot in lots:
    COPIES.append(('etude-u/o-porte-%s-officielle.txt' % lot, 'plan-u/verif/porte-%s.txt' % lot))
    d = 'controles/resultats/porte-%s' % lot
    for racine, _, fichiers in os.walk(R + d):
        for f in fichiers:
            src = os.path.join(racine, f)[len(R):]
            COPIES.append((src, 'controles/resultats/porte-%s/' % lot + os.path.join(racine, f)[len(R + d) + 1:]))
for src, dst in COPIES:
    if not os.path.exists(R + src):
        manque.append(src)
        continue
    cible = DEPOT + ET_REL + dst
    os.makedirs(os.path.dirname(cible), exist_ok=True)
    shutil.copy2(R + src, cible)
    chemins.append(ET_REL + dst)

open(sortie, 'w').write('\n'.join(chemins) + '\n')
print(len(chemins), 'chemins dans', sortie)
if manque:
    print('MANQUE :', ', '.join(manque))
    sys.exit(1)
