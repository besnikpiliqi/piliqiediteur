"""Affiche, pour chaque règle demandée, les colonnes de profils et de flux de l'annexe A (XP Z12-012) ou de l'annexe 7.

Usage : python3 -I colonnes_flux.py CLASSEUR.xlsx REGLE[,REGLE...]
Lecture seule ; pour chaque cellule égale à une règle, imprime l'en-tête (lignes 1 à 6) et la ligne, colonne par colonne,
sur toute la largeur à droite de la cellule (30 colonnes), avec le nom d'en-tête le plus proche au-dessus.
"""
import sys
import openpyxl

wb = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)
voulues = set(sys.argv[2].split(','))
for ws in wb.worksheets:
    rows = [['' if v is None else str(v).replace('\n', ' / ') for v in r] for r in ws.iter_rows(values_only=True)]
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            if v.strip() in voulues:
                print(f'=== {ws.title} ligne {i + 1} colonne {j} : {v.strip()}')
                for k in range(j, min(j + 30, len(r))):
                    tete = ''
                    for h in range(min(8, len(rows))):
                        if k < len(rows[h]) and rows[h][k].strip():
                            tete = rows[h][k].strip()[:45]
                    val = r[k].strip()[:70]
                    if val or tete:
                        print(f'   [{k}] {tete!r} -> {val!r}')
