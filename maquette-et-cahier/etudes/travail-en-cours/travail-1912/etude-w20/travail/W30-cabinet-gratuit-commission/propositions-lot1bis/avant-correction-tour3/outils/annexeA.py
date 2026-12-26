import openpyxl, sys
wb = openpyxl.load_workbook(sys.argv[1], read_only=True)
for ws in wb:
    if ws.title.startswith('Codelists') or 'Tableau' in ws.title or 'Acteurs' in ws.title:
        continue
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        cells = [str(c).strip().replace("\n", " / ") for c in r if c not in (None, '')]
        if cells:
            print(f"[{ws.title}] {i+1}: " + " | ".join(cells))
