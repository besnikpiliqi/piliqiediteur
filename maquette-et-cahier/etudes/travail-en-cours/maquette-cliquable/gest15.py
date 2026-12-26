import json,sys,collections
d=json.load(open('parties/15/inventaire.json'))
G=collections.OrderedDict()
for p in d['pages']:
    for e in p['elements']:
        if e['decision']['etat']!='decide':
            G.setdefault(e['cle'],[]).append((p['page'],e['i']))
for k,v in sorted(G.items(), key=lambda kv:-len(kv[1])):
    if k.startswith('menu'): continue
    if len(sys.argv)>1 and sys.argv[1] not in k: continue
    pg=collections.Counter(x[0] for x in v)
    print(k,len(v))
    print('   ',', '.join(f'{p}x{n}' if n>1 else p for p,n in pg.items()))
