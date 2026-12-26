"""Défaut 1 de la vérification 1 des finitions : la colonne des sources du registre des noms et une partie dont
l'identifiant est une sous-chaîne d'un autre (sept paires, dont etablissement/caisse et etablissement/caisse-securisee).

Pour chaque outil (celui d'avant, gardé dans corrections-1/avant/outils, et celui d'aujourd'hui, outils/), une copie
du plan (outils, donnees, decoupage, sortie) dans racine-<outil>/, où trois cas sont posés :
A. nom ajouté : etablissement/caisse déclare nom_essai_a, source « repris de etablissement/caisse-securisee » ;
B. nom déjà au registre, source « etablissement/avoirs-fournisseur » : etablissement/avoirs le demande ;
C. nom ajouté dont la source nomme déjà la partie : etablissement/caisse déclare nom_essai_c, source
   « etablissement/caisse (essai) », qui ne doit pas être doublée.
La fusion est lancée deux fois avec --ecrire sur etablissement/caisse et etablissement/avoirs, dans la copie seule.
Écrit sources.txt à côté de ce script. Le plan réel n'est pas touché. Usage : python3 -I essai_sources.py
"""
import os
import shutil
import subprocess
import sys

PLAN = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
ICI = os.path.dirname(os.path.abspath(__file__))
OUTILS = {'avant': f'{PLAN}/travail/plan-finitions/corrections-1/avant/outils', 'nouveau': f'{PLAN}/outils'}
ENTETE = '# nom\tsorte\tsignature\tpartie\tlot\tetat\tsource\n'
SIG = '(x bigint) RETURNS bigint'
out = []


def source_de(reg, nom):
    for l in open(reg, encoding='utf-8'):
        x = l.rstrip('\n').split('\t')
        if x[0] == nom:
            return x[6]
    return None


for outil, src_outils in OUTILS.items():
    R = f'{ICI}/racine-{outil}'
    if os.path.exists(R):
        shutil.rmtree(R)
    os.makedirs(R)
    shutil.copytree(src_outils, f'{R}/outils', ignore=shutil.ignore_patterns('__pycache__'))
    for x in ('donnees', 'decoupage', 'sortie'):
        shutil.copytree(f'{PLAN}/{x}', f'{R}/{x}')
    shutil.copy(f'{PLAN}/CONSIGNES.md', f'{R}/CONSIGNES.md')
    reg = f'{R}/donnees/noms-partages.tsv'
    with open(reg, 'a', encoding='utf-8') as f:
        f.write(f'nom_essai_b\tfonction\t{SIG}\tetablissement/avoirs-fournisseur\tL10\tfixé\tetablissement/avoirs-fournisseur\n')
    open(f'{R}/sortie/etablissement/caisse.noms.tsv', 'w', encoding='utf-8').write(
        ENTETE + f'nom_essai_a\tfonction\t{SIG}\tetablissement/caisse\tL10\tfixé\trepris de etablissement/caisse-securisee\n'
        + f'nom_essai_c\tfonction\t{SIG}\tetablissement/caisse\tL10\tfixé\tetablissement/caisse (essai)\n')
    open(f'{R}/sortie/etablissement/avoirs.noms.tsv', 'w', encoding='utf-8').write(
        ENTETE + f'nom_essai_b\tfonction\t{SIG}\tetablissement/avoirs-fournisseur\tL10\tdemandé\tetablissement/avoirs\n')
    out.append(f'== outil {outil} ({src_outils})')
    for passe in (1, 2):
        p = subprocess.run([sys.executable, '-I', f'{R}/outils/fusionner_propositions.py', '--racine', R, '--ecrire',
                            'etablissement/caisse', 'etablissement/avoirs'], capture_output=True, text=True)
        lignes = [l for l in (p.stdout + p.stderr).split('\n') if l.startswith(('ACTION', 'CONFLIT', 'FORME', 'ÉCRIT'))
                  or 'fichier(s) écrit(s)' in l or 'partie(s) lue(s)' in l]
        out.append(f'passe {passe} : code {p.returncode}')
        out += ['  ' + l for l in lignes]
        for nom in ('nom_essai_a', 'nom_essai_b', 'nom_essai_c'):
            out.append(f'  registre, {nom} : source « {source_de(reg, nom)} »')
open(f'{ICI}/sources.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
