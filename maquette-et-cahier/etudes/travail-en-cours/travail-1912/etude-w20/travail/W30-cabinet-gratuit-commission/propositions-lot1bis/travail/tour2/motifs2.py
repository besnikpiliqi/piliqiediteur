import sys, openpyxl
path = sys.argv[1]
wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
ws = wb['Tableau des motifs de STATUTS']
rows = list(ws.iter_rows(values_only=True))
hdr = rows[0]
for r in rows[1:]:
    if not r or not r[0]:
        continue
    cols = [str(hdr[i]).replace('\n',' ') for i in range(8, 18) if i < len(r) and r[i] not in (None, '')]
    print(r[0], '|', r[1], '|', (str(r[2]) if r[2] else '')[:160].replace('\n',' / '), '| statuts :', cols)
