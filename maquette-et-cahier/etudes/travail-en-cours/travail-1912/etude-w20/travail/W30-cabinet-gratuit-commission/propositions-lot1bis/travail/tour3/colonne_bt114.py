import sys, openpyxl
wb = openpyxl.load_workbook(sys.argv[1], read_only=True)
for nom in ['Flux 2 UBL EXT-CTC-FR', 'Flux 2 UBL EN16931 FR', 'CII D22B & FX EXT-CTC-FR', 'CII D22B & FX EN16931 FR']:
    ws = wb[nom]
    lignes = list(ws.iter_rows(values_only=True))
    for i, r in enumerate(lignes):
        if any(c == 'BT-114' for c in r):
            for j, c in enumerate(r):
                if isinstance(c, str) and ('applied in France' in c or 'pratiqu' in c or 'praiqu' in c):
                    entetes = [str(lignes[k][j]).replace('\n', ' ') for k in range(0, 4) if j < len(lignes[k]) and lignes[k][j] not in (None, '')]
                    print(nom, 'ligne', i + 1, 'colonne', openpyxl.utils.get_column_letter(j + 1), repr(c), '| en-têtes :', entetes)
            break
