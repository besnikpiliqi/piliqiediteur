import sys,re
exec(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/outils/noyau.py').read().replace("for p in pages():","for p in pages():",1))
keys=sys.argv[1:]
seen=set()
for f,L in sorted(res.items()):
    if '/depart-' in f or not any(k in f for k in keys): continue
    for l in L:
        k=l.strip()[:150]
        if k in seen: continue
        seen.add(k); print(f.split('en-cours/')[1][:60],'|',k)
