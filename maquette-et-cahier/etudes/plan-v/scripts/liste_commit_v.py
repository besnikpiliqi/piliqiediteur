"""Liste des chemins à commiter pour la passe P, des lots V ou la recapture finale du plan V, passés à leur porte (faite depuis
etude-u/scripts/liste_commit.py). Recopie aussi les fichiers d'étude dans maquette-et-cahier/etudes/plan-v/ (et les contrôles
officiels dans maquette-et-cahier/etudes/controles/, comme le plan U).

Usage : python3 -I liste_commit_v.py <sortie.txt> P            passe P (après porte-passe-p.py)
        python3 -I liste_commit_v.py <sortie.txt> V1 V2 …      lots V (après porte-lot-v.py de chacun)
        python3 -I liste_commit_v.py <sortie.txt> R            recapture finale (après porte-recapture.py)
        … --essai                                               n'écrit rien dans la maquette : dit ce qui serait listé et recopié

Ce que chaque étape prend (seulement les fichiers changés ou ajoutés dans le dossier de travail, git status) :
  P  : les pages de la passe (scripts/passe-p-liste.json : pages à leur place, pages à part créées, copies ; jamais un écran de
       scripts/passe-p-sans-page-a-part.json, sa page à part ni ses copies) et
       images-module-1d/LISEZMOI-ECH-P.md ; la passe ne capture rien ;
  Vn : les pages du lot et leurs images (quatre, ou celles de dessin-26b/variantes.json ; l'image A4 d'une page d'impression,
       « -clair-a4.webp » ou « -sombre-a4.webp », si elle a changé), images-module-1d/LISEZMOI-ECH-Vn.md et les LISEZMOI des
       dossiers du lot qui ont changé (galeries, « Pages retirées ») ;
  R  : les images des pages de la passe qui ne sont dans aucun lot V.
Puis les fichiers d'étude : plan, questions, scripts de la passe, portes et leurs sorties, contrôles officiels et résultats de la
porte de chaque étape (controles/resultats/porte-<étape>/).
"""
import json
import os
import re
import shutil
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
DEPOT = R + 'maquette/'
EC_REL = 'maquette-et-cahier/en-cours/'
ET_REL = 'maquette-et-cahier/etudes/'
PLAN = json.load(open(R + 'etude-v/plan.json', encoding='utf-8'))
LISTE = json.load(open(R + 'etude-v/scripts/passe-p-liste.json', encoding='utf-8'))
VARIANTES = json.load(open(R + 'dessin-26b/variantes.json', encoding='utf-8'))
QUATRE = ['clair-1280', 'clair-390', 'sombre-1280', 'sombre-390']
essai = '--essai' in sys.argv
args = [a for a in sys.argv[1:] if a != '--essai']
sortie, etapes = args[0], args[1:]
for e in etapes:
    if e not in ('P', 'R') and e not in PLAN['lots']:
        raise SystemExit('étape inconnue : %s (P, %s, R)' % (e, ', '.join(PLAN['lots'])))

st = subprocess.run(['git', '-C', DEPOT, 'status', '--porcelain', '-uall', '--', EC_REL], capture_output=True, text=True).stdout.splitlines()
changes = {l[3:] for l in st}
chemins, manque = [], []
PASSE = sorted(set(LISTE['en_place']) | {x['page'] for x in LISTE['a_part']} | {x['copie'] for x in LISTE['copies']})
DANS_UN_LOT = {x['page'] for xs in PLAN['lots'].values() for x in xs}


def images(pg):
    nom = pg.split('/')[-1][:-5]
    return [EC_REL + pg[:-5] + '-' + v + '.webp' for v in VARIANTES.get(nom, QUATRE)]


def prendre(f, obligatoire=True):
    if f in changes:
        if f not in chemins:
            chemins.append(f)
    elif obligatoire:
        manque.append(f)


for e in etapes:
    if e == 'P':
        for pg in PASSE:
            prendre(EC_REL + pg)
        prendre(EC_REL + 'images-module-1d/LISEZMOI-ECH-P.md')
    elif e == 'R':
        for pg in PASSE:
            if pg in DANS_UN_LOT:
                continue
            for f in images(pg):
                prendre(f)
    else:
        dossiers = set()
        for x in PLAN['lots'][e]:
            prendre(EC_REL + x['page'])
            dossiers.add(x['page'].split('/')[0])
            if x['facon'] != 'galerie':
                for f in images(x['page']):
                    prendre(f)
                for s in ('-clair-a4.webp', '-sombre-a4.webp'):
                    prendre(EC_REL + x['page'][:-5] + s, obligatoire=False)
        prendre(EC_REL + 'images-module-1d/LISEZMOI-ECH-%s.md' % e)
        for f in sorted(changes):
            if re.fullmatch(re.escape(EC_REL) + r'([^/]+)/LISEZMOI[^/]*\.md', f) and f.split('/')[2] in dossiers:
                prendre(f, obligatoire=False)

# fichiers d'étude recopiés
COPIES = [
    ('etude-v/plan.md', 'plan-v/plan.md'),
    ('etude-v/plan.json', 'plan-v/plan.json'),
    ('etude-v/plan.avant-qm101.md', 'plan-v/plan.avant-qm101.md'),
    ('etude-v/plan.avant-qm101.json', 'plan-v/plan.avant-qm101.json'),
    ('etude-v/questions.txt', 'plan-v/questions.txt'),
    ('etude-v/o-essai-p.txt', 'plan-v/o-essai-p.txt'),
    ('etude-v/scripts/palette_v.py', 'plan-v/scripts/palette_v.py'),
    ('etude-v/scripts/passe-p-liste.json', 'plan-v/scripts/passe-p-liste.json'),
    ('etude-v/scripts/passe-p-pages.json', 'plan-v/scripts/passe-p-pages.json'),
    ('etude-v/scripts/passe-p-sans-page-a-part.json', 'plan-v/scripts/passe-p-sans-page-a-part.json'),
    ('etude-v/scripts/passe-p-liste.avant-sans-page-a-part.json', 'plan-v/scripts/passe-p-liste.avant-sans-page-a-part.json'),
    ('etude-v/plan.avant-sans-page-a-part.md', 'plan-v/plan.avant-sans-page-a-part.md'),
    ('etude-v/plan.avant-sans-page-a-part.json', 'plan-v/plan.avant-sans-page-a-part.json'),
    ('etude-v/scripts/v.py', 'plan-v/scripts/v.py'),
    ('etude-v/scripts/copies_bande_propre_v.py', 'plan-v/scripts/copies_bande_propre_v.py'),
    ('etude-v/scripts/liste_commit_v.py', 'plan-v/scripts/liste_commit_v.py'),
    ('etude-v/scripts/capturer_essai_p.py', 'plan-v/scripts/capturer_essai_p.py'),
    ('etude-v/scripts/js/fenetres.js', 'plan-v/scripts/js/fenetres.js'),
    ('etude-v/scripts/js/cap-essai.js', 'plan-v/scripts/js/cap-essai.js'),
    ('etude-v/scripts/js/contraste.js', 'plan-v/scripts/js/contraste.js'),
    ('etude-v/explo-p/recapture_estimee.py', 'plan-v/explo-p/recapture_estimee.py'),
    ('etude-v/explo-p/contraste-lot.js', 'plan-v/explo-p/contraste-lot.js'),
    ('etude-v/explo-p/recapture-estimee.json', 'plan-v/explo-p/recapture-estimee.json'),
    ('etude-v/explo-p/rc-avant-sortie.json', 'plan-v/explo-p/rc-avant-sortie.json'),
    ('etude-v/explo-p/simuler_porte_p.py', 'plan-v/explo-p/simuler_porte_p.py'),
    ('etude-v/verif/porte-passe-p.py', 'plan-v/verif/porte-passe-p.py'),
    ('etude-v/verif/porte-lot-v.py', 'plan-v/verif/porte-lot-v.py'),
    ('etude-v/verif/porte-recapture.py', 'plan-v/verif/porte-recapture.py'),
    ('controles/LISEZMOI.md', 'controles/LISEZMOI.md'),
    ('controles/exceptions.json', 'controles/exceptions.json'),
    ('controles/tout.py', 'controles/tout.py'),
    ('controles/outils_v.py', 'controles/outils_v.py'),
    ('controles/c-compteurs.py', 'controles/c-compteurs.py'),
    ('controles/registre.json', 'controles/registre.json'),
    ('controles/pages-suivies.json', 'controles/pages-suivies.json'),
    ('controles/pages-suivies.md', 'controles/pages-suivies.md'),
    ('controles/conflits.md', 'controles/conflits.md'),
    # lots V1 à V6 : consignes des dessinateurs, copies d'avant des outils changés pendant les lots, variantes de capture
    ('etude-v/consignes-dessin-v.md', 'plan-v/consignes-dessin-v.md'),
    ('etude-v/plan.avant-e66-compteurs.json', 'plan-v/plan.avant-e66-compteurs.json'),
    ('etude-v/plan.avant-x32f-page-2.json', 'plan-v/plan.avant-x32f-page-2.json'),
    ('etude-v/plan.avant-x32f-page-2.md', 'plan-v/plan.avant-x32f-page-2.md'),
    ('etude-v/questions.avant-passe-reelle.txt', 'plan-v/questions.avant-passe-reelle.txt'),
    ('controles/c-bande-ecran.avant-classes.py', 'controles/c-bande-ecran.avant-classes.py'),
    ('controles/c-compteurs.avant-entrees.py', 'controles/c-compteurs.avant-entrees.py'),
    ('controles/LISEZMOI.avant-j30.md', 'controles/LISEZMOI.avant-j30.md'),
    ('controles/LISEZMOI.avant-j31.md', 'controles/LISEZMOI.avant-j31.md'),
    ('dessin-26b/variantes.json', 'plan-v/dessin-26b-variantes.json'),
]
for f in ('avant-rapport-contraste', 'avant-titres', 'avant-v3', 'avant-ellipse-initiale', 'avant-balisage', 'avant-listes'):
    COPIES.append(('etude-v/verif/porte-lot-v.%s.py' % f, 'plan-v/verif/porte-lot-v.%s.py' % f))
for c in ('c-totaux', 'c-ordre-annonce', 'c-par-page', 'c-cellule-etat', 'c-filtre-couleur', 'c-stripe', 'c-dates-calculees',
          'c-bande-ecran', 'c-api', 'c-contraste'):
    COPIES.append(('controles/%s.py' % c, 'controles/%s.py' % c))
for f in ('tout', 'LISEZMOI', 'exceptions', 'c-compteurs'):
    ext = '.md' if f == 'LISEZMOI' else ('.json' if f == 'exceptions' else '.py')
    COPIES.append(('controles/%s.avant-v%s' % (f, ext), 'controles/%s.avant-v%s' % (f, ext)))
for e in etapes:
    nom = {'P': 'porte-P', 'R': 'porte-recapture'}.get(e, 'porte-' + e)
    COPIES.append(('etude-v/verif/o-%s.txt' % nom, 'plan-v/verif/o-%s.txt' % nom))
    for d in (['controles/resultats/2026-12-15-V0'] if e == 'P' else []) + (['controles/resultats/' + nom] if e != 'R' else []):
        for racine, _, fichiers in os.walk(R + d):
            for f in fichiers:
                src = os.path.join(racine, f)[len(R):]
                COPIES.append((src, 'controles/resultats/%s/' % os.path.basename(d) + os.path.join(racine, f)[len(R + d) + 1:]))
recopies = 0
for src, dst in COPIES:
    if not os.path.exists(R + src):
        manque.append(src)
        continue
    cible = DEPOT + ET_REL + dst
    if not essai:
        os.makedirs(os.path.dirname(cible), exist_ok=True)
        shutil.copy2(R + src, cible)
    recopies += 1
    chemins.append(ET_REL + dst)

if not essai:
    open(sortie, 'w').write('\n'.join(chemins) + '\n')
print('%d chemins%s (%d fichiers d’étude recopiés)' % (len(chemins), '' if essai else ' dans ' + sortie, recopies))
if manque:
    print('MANQUE (%d) : %s' % (len(manque), ', '.join(manque[:20]) + (' …' if len(manque) > 20 else '')))
    sys.exit(1)
