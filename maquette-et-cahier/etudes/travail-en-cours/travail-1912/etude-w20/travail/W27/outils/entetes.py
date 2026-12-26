import json, re, collections
T = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils/textes.json'))
c = collections.Counter()
for p, t in T.items():
    for m in re.finditer(r'\n([A-ZÀ-Ü][A-ZÀ-Ü\.\' ,\-]{2,40}) · ([A-Z0-9]{2,5})\n', t):
        c[(m.group(1).strip(), m.group(2))] += 1
for k, v in c.most_common(80):
    print(v, k)
