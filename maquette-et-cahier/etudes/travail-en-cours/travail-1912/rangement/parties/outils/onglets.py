import json, glob, sys, collections, os
base = sys.argv[1]
sp_want = sys.argv[2]
c = collections.Counter()
seqs = collections.Counter()
for f in sorted(glob.glob(os.path.join(base, '*/inventaire.json'))):
    d = json.load(open(f))
    for p in d['pages']:
        if p.get('sp') != sp_want: continue
        tabs = [e['libelle'] for e in p['elements'] if e.get('zone')=='contenu' and (e.get('role')=='tab' or 'tab' in (e.get('classes') or []) or 'onglet' in ' '.join(e.get('classes') or []))]
        if tabs:
            seqs[' | '.join(tabs)] += 1
for s, n in seqs.most_common(60):
    print(n, s[:600])
