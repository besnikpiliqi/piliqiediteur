import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
for b in re.split(r'^### ',t,flags=re.M)[1:]:
    titre=b.splitlines()[0].strip()
    code=titre.split(' ')[0]
    idx=sorted(set(re.findall(r'(?:Index Only Scan(?: Backward)? using|Index Scan(?: Backward)? using|Bitmap Index Scan on) (\w+)',b)))
    seq=re.findall(r'Seq Scan on (\w+)',b)
    rm=re.findall(r'Rows Removed by (?:Filter|Join Filter|Index Recheck): (\d+)',b)
    buf=re.findall(r'Buffers: shared hit=(\d+)',b)[:1]
    rows=re.findall(r'\(actual rows=([\d.]+) loops=(\d+)\)',b)[:1]
    tm=re.findall(r'Execution Time: ([\d.]+) ms',b)
    plan = 'QUERY PLAN' in b
    print(f"{code:10s} plan={plan!s:5s} idx={idx} seq={seq} retires={rm} tampons1={buf} lignes1={rows} t={tm}")
