import openpyxl, sys
wb = openpyxl.load_workbook(sys.argv[1], read_only=True)
for name in [n for n in wb.sheetnames if n.strip() != 'Version']:
    ws = wb[name]
    print("=== SHEET", name)
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        cells = [str(c).strip().replace("\n", " / ") for c in r if c not in (None, '')]
        if cells:
            print(f"{i+1}: " + " | ".join(cells))
