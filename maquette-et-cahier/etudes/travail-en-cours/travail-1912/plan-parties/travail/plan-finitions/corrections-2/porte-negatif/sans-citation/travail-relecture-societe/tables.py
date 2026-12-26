import json, re
from collections import defaultdict
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
t=json.load(open(f'{P}/donnees/tables.json'))
names={x['table'] for x in t['tables']}
migs=t['migrations']
print('migrations type',type(migs), (list(migs)[:3] if isinstance(migs,(list,dict)) else ''))
groups={g:json.load(open(f'{P}/decoupage/{g}.json')) for g in ['societe','cabinet','etablissement','autres']}
owner=defaultdict(list)
for g,d in groups.items():
    for p in d['parties']+d.get('communs_proposes',[]):
        for pa in p.get('paths',[]):
            m=re.match(r'database/migrations/\*_create_(.+)_table\.php$',pa)
            if m: owner[m.group(1)].append(p['id'])
soc=groups['societe']
print('--- tables citées par la société absentes de tables.json :')
for p in soc['parties']+soc['communs_proposes']:
    for pa in p['paths']:
        m=re.match(r'database/migrations/\*_create_(.+)_table\.php$',pa)
        if m and m.group(1) not in names: print('  ',p['id'],m.group(1))
print('--- tables à deux propriétaires (au moins un de la société) :')
for k,v in owner.items():
    if len(v)>1 and any(x.startswith('societe/') or x=='commun/ecritures-comptables' for x in v): print('  ',k,v)
# tables in tables.json whose partie mention societe-related and no owner
print('nb tables',len(names),'possédées',len([n for n in names if n in owner]))
print('--- tables sans propriétaire, niveau Société/Lien/Racine/Site :')
for x in t['tables']:
    if x['table'] not in owner and any(k in x['niveau'] for k in ('Société','Lien','Racine','Site','Dérivée','Technique')):
        print(f"  {x['table']:45s} | {x['niveau'][:28]:28s} | {re.sub(r'\(.*?\)','',x['partie'])[:60]}")
