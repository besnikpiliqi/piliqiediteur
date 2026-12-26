"""Tour 7 : met à jour couverture-lot2.tsv depuis sa copie d'avant (avant-correction-tour7/couverture-lot2.tsv).

Usage : python3 -I corriger_couverture_tour7.py
  - Les deux lignes de couverture de `isolation-et-lectures.md` l. 51 disent « l'instant de la naissance du lien » au lieu
    de « l'instant de sa naissance », comme la ligne qu'elles citent depuis la correction du tour 7 (T7-1).
  - Une ligne est ajoutée à la fin, après la ligne « correction du tour 1 » : `isolation-cabinets.md` l. 44, qu'aucune
    ligne de couverture ne citait et que la correction du tour 7 remplace sur place (T7-1).
  Aucune autre ligne ne change.
"""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(ICI)
SOURCE = os.path.join(D, 'avant-correction-tour7', 'couverture-lot2.tsv')
SORTIE = os.path.join(D, 'couverture-lot2.tsv')
F51 = '.claude/rules/isolation-et-lectures.md'
F44 = '.claude/rules/isolation-cabinets.md'
ANCIEN = "vérifie aussi que l'instant de sa naissance ne précède pas"
NOUVEAU = "vérifie aussi que l'instant de la naissance du lien ne précède pas"
LIGNE44 = '\t'.join([
    'correction du tour 7',
    'T7-1',
    F44,
    '44',
    "correction du tour 7 (T7-1) : la liste des liens actifs du propriétaire d'un cabinet nomme l'instant de la naissance "
    "du lien, qu'elle lit pour tenir pour fini un lien né avant le dernier passage « Résiliée » de la société du cabinet "
    "(NEW-tables-de-la-base-suite, « Instants du départ d'un cabinet »)",
    'lot 2',
])

texte = open(SOURCE, encoding='utf-8').read()
if not texte.endswith('\n'):
    sys.exit('copie d\'avant sans saut de ligne final')
lignes = texte[:-1].split('\n')
n = 0
for i, l in enumerate(lignes):
    c = l.split('\t')
    if len(c) >= 6 and c[2] == F51 and c[3] == '51':
        if c[4].count(ANCIEN) != 1:
            sys.exit('ligne de couverture inattendue : ' + c[4][:80])
        c[4] = c[4].replace(ANCIEN, NOUVEAU)
        lignes[i] = '\t'.join(c)
        n += 1
if n != 2:
    sys.exit(f'{n} lignes de la l. 51 trouvées au lieu de 2')
if any(len(c) >= 6 and c[2] == F44 and c[3] == '44' for c in (l.split('\t') for l in lignes)):
    sys.exit('isolation-cabinets.md l. 44 : une ligne de couverture existe déjà')
lignes.append(LIGNE44)
open(SORTIE, 'w', encoding='utf-8').write('\n'.join(lignes) + '\n')
print(f'{n} lignes changées et 1 ligne ajoutée dans {SORTIE} ({len(lignes)} lignes, en-tête compris)')
