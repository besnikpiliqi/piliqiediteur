import json,gzip,sys
T=json.load(gzip.open('/tmp/claude-0/s/776445562285/scratchpad/etude-caisses/controles/cache/textes.json.gz','rt'))
for p in sys.argv[1:]:
    k=p if p in T else next(x for x in T if x.endswith(p))
    t=T[k]
    print('#####',k,'|',(t['tenant'] or {}).get('sous'),'|',t['compte'])
    print(t['main'])
    print()
