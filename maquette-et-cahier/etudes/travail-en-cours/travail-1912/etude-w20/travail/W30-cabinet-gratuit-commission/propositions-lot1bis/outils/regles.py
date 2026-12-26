import openpyxl, re, sys
p = sys.argv[1]
wb = openpyxl.load_workbook(p, read_only=True)
ws = wb['RG Norme EN16931 + EXTCTCFR ']
rows = [list(r) for r in ws.iter_rows(values_only=True)]
h = rows[3]
starts = [i for i, c in enumerate(h) if c == 'ID']
for r in rows[4:]:
    for k, s in enumerate(starts):
        e = starts[k+1] if k+1 < len(starts) else len(h)
        seg = r[s:e]
        if not seg or seg[0] in (None, 'N/A', ''):
            continue
        parts = []
        for j, c in enumerate(seg):
            if c not in (None, ''):
                parts.append(f"{h[s+j]}={str(c).strip()}".replace("\n", " / "))
        print(f"G{k+1} " + " ;; ".join(parts))
