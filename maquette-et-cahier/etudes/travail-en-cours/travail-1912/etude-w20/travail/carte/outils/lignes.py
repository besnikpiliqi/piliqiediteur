import sys,re
exec(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/outils/noyau.py').read())
F=re.compile(sys.argv[1]); seen=set()
for f in sorted(res):
    if not F.search(f): continue
    out=[]
    for l in res[f]:
        k=re.sub(r'\d+','9',l)
        if k not in seen: seen.add(k); out.append(l[:int(sys.argv[2]) if len(sys.argv)>2 else 300])
    if out: print('## '+f.replace('en-cours/','').replace('images-module-','m').replace('.html',''), *out, sep='\n')
