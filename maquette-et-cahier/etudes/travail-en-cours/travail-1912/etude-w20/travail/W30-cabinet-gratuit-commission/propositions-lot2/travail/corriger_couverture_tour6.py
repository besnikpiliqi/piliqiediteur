"""Tour 6 : met à jour couverture-lot2.tsv depuis sa copie d'avant (avant-correction-tour6/couverture-lot2.tsv).

Usage : python3 -I corriger_couverture_tour6.py
Les deux lignes de couverture de `isolation-et-lectures.md` l. 51, « laissée » jusqu'ici, citent maintenant la correction
du tour 6, qui remplace cette ligne sur place. Aucune autre ligne ne change.
"""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(ICI)
SOURCE = os.path.join(D, 'avant-correction-tour6', 'couverture-lot2.tsv')
SORTIE = os.path.join(D, 'couverture-lot2.tsv')
FICHIER = '.claude/rules/isolation-et-lectures.md'
NOUVEAU = ("correction du tour 6 (T6-1, T6-4) : la relecture du lien par un compte du cabinet vérifie aussi que l'instant "
           "de sa naissance ne précède pas le dernier passage « Résiliée » de la société du cabinet ; le verrou partagé "
           "de la ligne du lien, sur lequel s'appuie la garde « client lié », reste (relevé D7 ; ic39, "
           "NEW-tables-de-la-base-suite (2))")

lignes = open(SOURCE, encoding='utf-8').read().split('\n')
n = 0
for i, l in enumerate(lignes):
    c = l.split('\t')
    if len(c) >= 6 and c[2] == FICHIER and c[3] == '51':
        if not c[4].startswith('laissée : '):
            sys.exit('ligne de couverture inattendue : ' + c[4][:80])
        c[4] = NOUVEAU
        lignes[i] = '\t'.join(c)
        n += 1
if n != 2:
    sys.exit(f'{n} lignes trouvées au lieu de 2')
open(SORTIE, 'w', encoding='utf-8').write('\n'.join(lignes))
print(f'{n} lignes changées dans {SORTIE}')
