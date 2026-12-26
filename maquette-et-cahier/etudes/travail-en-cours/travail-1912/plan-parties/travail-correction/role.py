import json,sys,re
C='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees'
t=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/tables.json'))
T={x['table']:x for x in t['tables']}
for n in sys.argv[1:]:
    x=T[n]; txt=open(f"{C}/{x['fichier']}").read()
    role=re.search(r'^- Rôle : (.*)$',txt,re.M)
    cols=re.findall(r'^\| `([a-z_]+)` \|',txt,re.M)
    fk=[c for c in cols if c.endswith('_id')]
    print(f"{n} | {x['niveau'][:10]} | {re.sub(r'[(\[].*','',x['partie']).strip()} | {role.group(1)[:200] if role else ''} | fk: {' '.join(fk)[:150]}")
