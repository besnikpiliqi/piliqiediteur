import csv, re, os, sys
base='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/'
inv='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/tri-des-tables/inventaire.tsv'
r=list(csv.reader(open(inv),delimiter='\t'))
h=r[0]
grp=sys.argv[1] if len(sys.argv)>1 else 'B'
only=sys.argv[2:] 
for x in r[1:]:
    d=dict(zip(h,x))
    if d['groupe']!=grp: continue
    t=d['table']
    if only and t not in only: continue
    p=base+t+'.md'
    if not os.path.exists(p):
        print('##',t,'SANS FICHE'); continue
    s=open(p).read()
    chg=re.search(r'- Ce qui change : (.*)',s)
    cols=re.findall(r'^\| `([a-z0-9_]+)` \| ([^|]+)\|[^|]*\|[^|]*\| ([^|]*)\|',s,re.M)
    uni=re.search(r'- Unicités :\n((?:  - .*\n)*)',s)
    print('##',t,'|',(chg.group(1)[:300] if chg else ''))
    print('  cols:',', '.join(c[0]+('('+c[2].strip()[:40]+')' if c[2].strip() else '') for c in cols))
    if uni: print('  uniq:',' ; '.join(l.strip()[2:] for l in uni.group(1).splitlines())[:300])
