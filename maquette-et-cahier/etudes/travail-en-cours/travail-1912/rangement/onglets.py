import sys, re, os, glob, collections
EC = sys.argv[1]
sets = collections.Counter(); exemples = {}
sans = []
for f in sorted(glob.glob(EC + 'images-module-*/*.html')):
    b = os.path.basename(f)
    if b.startswith('depart-') or b == 'index.html':
        continue
    t = open(f, encoding='utf-8').read()
    for m in re.finditer(r'<nav[^>]*aria-label="Onglets du dossier"[^>]*>(.*?)</nav>', t, re.S):
        labs = [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<(?:button|a)[^>]*>(.*?)</(?:button|a)>', m.group(1), re.S)]
        labs = [re.sub(r'\s+', ' ', x) for x in labs if x]
        k = ' | '.join(labs)
        sets[k] += 1; exemples.setdefault(k, f.replace(EC, ''))
        if 'Paie et DSN' not in labs:
            sans.append(f.replace(EC, ''))
print('barres d’onglets du dossier :', sum(sets.values()))
for k, n in sets.most_common():
    print(n, '·', k, '·', exemples[k])
print('sans « Paie et DSN » :', len(sans))
