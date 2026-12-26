import json
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/W20c.json'))
mine={e['page_nouvelle'] for e in d['ecrans']}
mine|={m+'-apres' for m in mine}
r=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-W20c/rapport-cumule.json'))
for k,v in r.items():
    if k in mine:
        for a in v:
            if 'contraste' in a or 'TROP HAUTE' in a: print(k[:50],a[:300])
