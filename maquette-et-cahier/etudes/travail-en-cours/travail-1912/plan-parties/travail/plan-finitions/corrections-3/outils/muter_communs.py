"""Pose sept fautes dans les fichiers de commun/tables-de-la-base d'une racine d'essai (jamais dans le plan).

Usage : python3 -I -B muter_communs.py RACINE
Chaque faute retouche une ligne existante sans ajouter ni retirer de ligne, et l'outil le vérifie ; il écrit dans
RACINE/fautes-posees.tsv : fichier, ligne, contrôle attendu, extrait posé.
"""
import os
import sys

sys.dont_write_bytecode = True
RACINE = os.path.abspath(sys.argv[1])
if '/travail/plan-finitions/corrections-3/' not in RACINE + '/':
    raise SystemExit('racine hors de corrections-3 : refusé')
FAUTES = [
    # (fichier, ligne, ancien texte (exact, une fois dans la ligne), nouveau texte, contrôle attendu)
    ('tables-de-la-base.md', 109, 'techniques » : tables-de-la-base.md:78 veut',
     'techniques » : `tables-de-la-base.md:78` veut', 'C11 accents'),
    ('tables-de-la-base.md', 71, 'Aucun geste : commun sans bouton.',
     'Aucun geste : commun sans bouton (isolation-et-lectures.md:9999).', 'C12'),
    ('tables-de-la-base.md', 75, 'Dans l\'annexe 2.', 'Dans l\'annexe 2, jamais « Je vends moi-même ici ».', 'C22'),
    ('tables-de-la-base.md', 79, 'Dans les annexes 2 et 3.', 'Dans les annexes 2 et 3 (inconnu-zz.md:3).',
     'C11 inconnu'),
    ('tables-de-la-base.donnees-2.md', 160, 'Fuseaux de outillage.md:46.', 'Fuseaux de `outillage.md:46`.',
     'C11 accents'),
    ('tables-de-la-base.donnees-2.md', 350, 'Chaque verrou a ses étapes,',
     'Chaque verrou (isolation-et-lectures.md:9999) a ses étapes,', 'C12'),
    ('tables-de-la-base.donnees-2.md', 378, 'L03, L04 et L50 écrivent',
     'L03, L04 et L50, jamais « Je facture moi-même ici », écrivent', 'C22'),
]
lignes_par_fichier = {}
for f, n, ancien, neuf, attendu in FAUTES:
    chemin = f'{RACINE}/sortie/commun/{f}'
    if chemin not in lignes_par_fichier:
        lignes_par_fichier[chemin] = open(chemin, encoding='utf-8').read().split('\n')
    ls = lignes_par_fichier[chemin]
    if ls[n - 1].count(ancien) != 1:
        raise SystemExit(f'{f}:{n} : « {ancien} » trouvé {ls[n - 1].count(ancien)} fois')
    ls[n - 1] = ls[n - 1].replace(ancien, neuf)
for chemin, ls in lignes_par_fichier.items():
    avant = open(chemin, encoding='utf-8').read().split('\n')
    if len(avant) != len(ls) or sum(a != b for a, b in zip(avant, ls)) != sum(
            1 for f, *_ in FAUTES if chemin.endswith('/' + f)):
        raise SystemExit(f'{chemin} : nombre de lignes ou de lignes changées inattendu')
    open(chemin, 'w', encoding='utf-8').write('\n'.join(ls))
with open(f'{RACINE}/fautes-posees.tsv', 'w', encoding='utf-8') as o:
    o.write('# fichier\tligne\tattendu\textrait\n')
    for f, n, ancien, neuf, attendu in FAUTES:
        o.write(f'{f}\t{n}\t{attendu}\t{neuf}\n')
print(f'{len(FAUTES)} fautes posées dans {RACINE}')
