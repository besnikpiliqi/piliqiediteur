import sys, openpyxl
path = sys.argv[1]
wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
print([ws.title for ws in wb.worksheets])
for ws in wb.worksheets:
    if 'motifs' in ws.title.lower():
        for i, row in enumerate(ws.iter_rows(values_only=True), 1):
            cells = ['' if c is None else str(c).replace('\n', ' / ') for c in row]
            if any(cells):
                print(f"[{ws.title}] r{i}: " + " | ".join(cells))
