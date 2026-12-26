import json,sys,collections
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/21/inventaire.json'))
cl=collections.defaultdict(list)
for p in d['pages']:
    for e in p['elements']:
        if e['decision']['etat']!='decide':
            cl[e['cle']].append((p['page'],e['i'],p['compte'][:2]))
pat=sys.argv[1]
for k,v in cl.items():
    if pat in k:
        print(k,len(v))
        agg=collections.Counter((p,c) for p,i,c in v)
        for (p,c),n in agg.items(): print('   ',p,c,n)
