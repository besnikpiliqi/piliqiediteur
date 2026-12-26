"""Met à jour couverture-lot2.tsv pour la simplification (lot 2 bis) depuis sa copie d'avant.

Usage : python3 -I couverture.py
Lit avant-simplification/couverture-lot2.tsv et écrit couverture-lot2.tsv dans propositions-lot2bis.
"""
import os
import sys

BASE = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/propositions-lot2bis'

with open(os.path.join(BASE, 'avant-simplification', 'couverture-lot2.tsv'), encoding='utf-8') as fh:
    lignes = fh.read().split('\n')
fin = lignes[-1] == ''
if fin:
    lignes = lignes[:-1]

IEL51 = ("laissée : verrou partagé de la ligne du lien, sur lequel s'appuie la garde « client lié » (relevé D7 ; ic39, "
         "NEW-tables-de-la-base-suite (2))")
MISSIONS15 = ("simplification (QW26, décision de Claude) : un membre ne voit dans la barre d'onglets d'un dossier que les "
              "onglets que son rôle ouvre, l'adresse d'un onglet tapée à la main par un autre rôle ouvrant « Cette page "
              "n'est pas ouverte à votre compte. » ; tous les dossiers sont liés ou au lien terminé (relevé A27)")
ABO81 = ("simplification : un cabinet parti se réactive seulement une fois son départ terminé (NEW-cabinets-suite, "
         "« Départ d'un cabinet ») ; la réactivation d'une société ne fait revivre aucun lien (af46)")

changees = 0
sortie = []
for n, ligne in enumerate(lignes, 1):
    champs = ligne.split('\t')
    if n == 1:
        sortie.append(ligne)
        continue
    fichier, num = champs[2], champs[3]
    if fichier == '.claude/rules/isolation-cabinets.md' and num == '44' and champs[0] == 'correction du tour 7':
        changees += 1
        continue
    if fichier == '.claude/rules/isolation-et-lectures.md' and num == '51':
        assert champs[4].startswith('correction du tour 6 (T6-1, T6-4)'), champs[4]
        champs[4] = IEL51
        changees += 1
    elif fichier == '.claude/rules/missions-du-cabinet.md' and num == '15':
        assert champs[4] == 'laissée : tous les dossiers sont liés ou au lien terminé (relevé A27)', champs[4]
        champs[4] = MISSIONS15
        changees += 1
    elif fichier == '.claude/rules/abonnements.md' and num == '81':
        assert champs[4] == 'laissée : réactivation d\'une société : elle ne fait revivre aucun lien (af46)', champs[4]
        champs[4] = ABO81
        changees += 1
    sortie.append('\t'.join(champs))

if changees != 7:
    sys.exit(f'{changees} lignes touchées, 7 attendues')
with open(os.path.join(BASE, 'couverture-lot2.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(sortie) + ('\n' if fin else ''))
print('lignes de données :', len(sortie) - 1, '; lignes changées ou retirées :', changees)
