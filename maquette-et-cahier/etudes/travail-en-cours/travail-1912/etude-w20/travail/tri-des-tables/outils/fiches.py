import csv,re,sys,os
D='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/'
inv=list(csv.DictReader(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/tri-des-tables/inventaire.tsv'),delimiter='\t'))
names=sys.argv[1:] or [x['table'] for x in inv if x['groupe']=='A']
for t in names:
    p=D+t+'.md'
    if not os.path.exists(p): print('##',t,'SANS FICHE'); continue
    s=open(p).read()
    m=re.search(r'Ce qui change : (.*)',s)
    cols=[]
    for line in s.splitlines():
        mm=re.match(r'\| `([^`]+)` \| ([^|]+)\|[^|]*\|[^|]*\| ([^|]*)\|',line)
        if mm:
            c,ty,role=mm.group(1),mm.group(2).strip(),mm.group(3).strip()
            if c in ('id','uuid','created_at','updated_at','etablissement_id','societe_id'): continue
            cols.append(c+(('('+role[:50]+')') if role else ''))
    print('##',t,'|',(m.group(1)[:250] if m else ''))
    print('   ', ', '.join(cols)[:900])
