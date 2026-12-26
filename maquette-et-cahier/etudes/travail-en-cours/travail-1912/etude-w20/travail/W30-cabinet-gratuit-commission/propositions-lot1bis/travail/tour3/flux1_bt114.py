import sys, openpyxl
wb = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)
for nom in ['Flux 2 UBL EXT-CTC-FR', 'Flux 2 UBL EN16931 FR']:
    ws = wb[nom]
    lignes = list(ws.iter_rows(values_only=True))
    for i, r in enumerate(lignes):
        if len(r) > 2 and r[1] == 'BT-114':
            for j, c in enumerate(r):
                ent = [str(lignes[k][j]).replace('\n', ' ')[:60] for k in range(0, 4) if j < len(lignes[k]) and lignes[k][j] not in (None, '')]
                if c not in (None, '') and ent:
                    print(nom, i + 1, openpyxl.utils.get_column_letter(j + 1), repr(c)[:60], '|', ent)
            break
