import json,sys,re
idx=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/pages_idx.json'))
pat=re.compile(sys.argv[1],re.I)
cp=re.compile(sys.argv[2],re.I) if len(sys.argv)>2 else None
for x in idx:
    if pat.search(x['page']) and (not cp or cp.search(x['compte'] or '')):
        print(x['partie'],x['page'],'|',(x['compte'] or '')[:40],'|',(x['titre'] or '')[:70],'| fen' if x['a_fenetre'] else '')
