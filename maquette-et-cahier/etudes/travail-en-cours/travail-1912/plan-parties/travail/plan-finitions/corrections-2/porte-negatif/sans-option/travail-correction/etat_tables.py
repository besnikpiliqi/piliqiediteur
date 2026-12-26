import json,glob,re,collections,csv
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
t=json.load(open(f'{P}/donnees/tables.json'))
T={x['table']:x for x in t['tables']}
ren={}
for x in t['tables']:
    ne=x['nom_existant'].strip('`')
    if ne and 'aucun' not in ne and ne!=x['table']: ren[ne]=x['table']
full={}
for n,x in T.items(): full[n]=('cahier/2',x['niveau'],x['etat'])
for m in t['migrations']:
    if m not in T and m not in ren: full[m]=('migration',  '?', 'existe')
for r in csv.DictReader(open(f'{P}/donnees/tables-citees-sans-fichier.tsv'),delimiter='\t'):
    full[r['table']]=('règles',r['citee_dans'],'nouvelle')
own=collections.defaultdict(list)
for f in sorted(glob.glob(f'{P}/decoupage/*.json')):
    d=json.load(open(f))
    for kind in ('parties','communs_proposes'):
        for p in d.get(kind,[]):
            for pa in p.get('paths',[]):
                if pa.startswith('database/migrations/') and pa!='database/migrations/**':
                    m=re.fullmatch(r'database/migrations/\*_(?:create_)?(.+?)(?:_table)?\*?\.php',pa)
                    if m: own[m.group(1)].append(p['id'])
                    else: print('motif ?',p['id'],pa)
for k,v in own.items(): own[k]=sorted(set(v))
if __name__=='__main__':
    print(len(full))
    unk=[k for k in own if k not in full]
    print('motifs sans table connue', unk)
    none=[k for k in full if k not in own]
    print('sans propriétaire', len(none))
    by=collections.defaultdict(list)
    for k in none: by[full[k][1] if full[k][0]=='cahier/2' else full[k][0]].append(k)
    for k,v in by.items(): print(k, len(v), ' '.join(sorted(v)))
    print('ren', ren)
