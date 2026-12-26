import openpyxl, re, sys
p = sys.argv[1]
wb = openpyxl.load_workbook(p, read_only=True)
for ws in wb:
    if ws.title == 'EN16931 Codelists':
        continue
    header = None
    rows = list(ws.iter_rows(values_only=True))
    print("=== SHEET", ws.title)
    for i, r in enumerate(rows):
        cells = [str(c) for c in r if c is not None]
        if not cells:
            continue
        line = " | ".join(c.replace("\n", " / ") for c in cells)
        print(f"{i+1}: {line}")
