import json, sys, os, re
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
chg = set()
for f in sys.argv[3:]:
    for l in open(f):
        l = l.strip()
        m = re.search(r'images-module-1d/images-module-([0-9a-z-]+?)-([A-Z].*)\.html$', l)
        if m: chg.add((m.group(1), m.group(2))); continue
        m = re.search(r'images-module-([0-9a-z-]+)/([^/]+)\.html$', l)
        if m: chg.add((m.group(1), m.group(2)))
chgp = {p for _, p in chg}
for nn in b:
    pa, pb = a.get(nn, {}), b[nn]
    diff_chg = diff_autre = 0; ex = []
    for pg in set(pa) | set(pb):
        if pa.get(pg) != pb.get(pg):
            if pg in chgp: diff_chg += 1
            else:
                diff_autre += 1
                if len(ex) < 3: ex.append(pg)
    if diff_chg or diff_autre:
        print(nn, 'pages changées par W15/W16 :', diff_chg, '| autres pages :', diff_autre, ex)
