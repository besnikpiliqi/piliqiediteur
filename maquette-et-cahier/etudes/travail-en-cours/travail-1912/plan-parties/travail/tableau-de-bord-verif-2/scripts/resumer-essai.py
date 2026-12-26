import re, sys
txt = open(sys.argv[1]).read()
blocs = re.split(r'^### ', txt, flags=re.M)[1:]
for b in blocs:
    titre = b.splitlines()[0][:95]
    scans = re.findall(r'(Seq Scan on \w+|Index Only Scan(?: Backward)? using \w+|Index Scan(?: Backward)? using \w+|Bitmap Index Scan on \w+)[^\n]*?\(actual rows=([\d.]+) loops=(\d+)\)', b)
    retires = re.findall(r'Rows Removed by (?:Filter|Join Filter): (\d+)', b)
    filtres = re.findall(r'^\s+Filter: (.{0,70})', b, flags=re.M)
    temps = re.findall(r'Execution Time: ([\d.]+) ms', b)
    buf = [int(x) for x in re.findall(r'^ (?:\S.*)\n\s+Buffers: shared hit=(\d+)', b, flags=re.M)[:1]]
    tops = re.findall(r'^\s*Buffers: shared (hit=\d+(?: read=\d+)?)', b, flags=re.M)
    print(f"{titre}\n    scans: " + "; ".join(f"{s} ({float(r):.0f}x{l})" for s, r, l in scans))
    print(f"    retirés: {','.join(retires) or '0'} ; tampons (premier): {tops[0] if tops else '-'} ; temps: {','.join(temps) or '-'} ms")
