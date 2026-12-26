import json,re,sys
R='/home/user/piliqiediteur/'
exec(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/outils/balayage_motifs.py').read())
b=json.load(open('balayage.json'))
inc=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else None
exc=sys.argv[2].split(',') if len(sys.argv)>2 else []
W=int(sys.argv[3]) if len(sys.argv)>3 else 90
cache={}
for o in b:
    nom=o['f'].split('/')[-1]
    if inc and nom not in inc: continue
    if nom in exc: continue
    if o['f'] not in cache: cache[o['f']]=open(R+o['f'],encoding='utf-8').read().split('\n')
    l=cache[o['f']][o['n']-1]
    pat='|'.join('(?:%s)'%MOTIFS[t] for t in o['themes'])
    ms=list(re.finditer(pat,l,re.I))[:3]
    sn=' ¦ '.join(l[max(0,m.start()-W):m.end()+W].replace('\n',' ') for m in ms)
    print(f"{nom}:{o['n']} [{','.join(o['themes'])}] {sn}")
