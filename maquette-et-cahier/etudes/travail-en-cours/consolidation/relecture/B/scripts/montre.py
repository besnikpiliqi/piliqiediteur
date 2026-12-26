import json, sys
R='/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
DEPOT='/home/user/piliqiediteur/'
def anc(f):
    if f=='feuille-de-route.md': return DEPOT+'.claude/feuille-de-route.md'
    if f=='CLAUDE.md': return DEPOT+'CLAUDE.md'
    return DEPOT+'.claude/rules/'+f
def lignes(p):
    t=open(p,encoding='utf-8').read()
    return t.split('\n')[:-1] if t.endswith('\n') else t.split('\n')
f=sys.argv[1]
j=json.load(open(R+'journal/'+f+'.json',encoding='utf-8'))
old=lignes(anc(f))
nv={}
def nouv(df):
    if df not in nv: nv[df]=lignes(R+'nouveau/'+df)
    return nv[df]
for e in j['anciennes']:
    if e['etat']=='inchangée': continue
    n=e['ligne']
    print(f"### ANC {n} [{e['etat']}] S={e.get('S')} -> {e.get('nouvelle')}  disparait={e.get('disparait')!r}")
    print('  OLD:', old[n-1])
    d=e.get('nouvelle')
    if d and e['etat']!='supprimée':
        df,dl=d.rsplit(':',1)
        print('  NEW:', nouv(df)[int(dl)-1])
    elif d:
        df,dl=d.rsplit(':',1)
        print('  (voir):', nouv(df)[int(dl)-1][:300])
    print()
for e in j.get('nouvelles_sans_ancienne',[]):
    df,dl=e['nouvelle'].rsplit(':',1)
    print(f"### AJOUT {e['nouvelle']} S={e.get('S')}")
    print('  NEW:', nouv(df)[int(dl)-1]); print()
