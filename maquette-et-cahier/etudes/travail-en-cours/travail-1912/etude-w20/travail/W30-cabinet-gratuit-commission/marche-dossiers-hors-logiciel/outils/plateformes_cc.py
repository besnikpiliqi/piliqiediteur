import re, sys
s = open(sys.argv[1], encoding='utf-8', errors='replace').read()
s = s.replace('\\"', '"')
res = []
for m in re.finditer(r'"key":"([A-Z]{3}\d+(?:-\d+)?)","name":"([^"]{1,80})","count":(\d+)', s):
    res.append((int(m.group(3)), m.group(2), m.group(1), m.start()))
res.sort(reverse=True)
seen = set()
rank = 0
for c, n, k, p in res:
    if k in seen:
        continue
    seen.add(k)
    rank += 1
    print(rank, n, c)
print('plateformes', len(seen), 'somme', sum(c for c,n,k,p in {r[2]: r for r in res}.values()))
