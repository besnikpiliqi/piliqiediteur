import json, sys
R='/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
DEPOT='/home/user/piliqiediteur/.claude/rules/'
def lignes(p):
    t=open(p,encoding='utf-8').read()
    return t.split('\n')[:-1] if t.endswith('\n') else t.split('\n')
f=sys.argv[1]
j=json.load(open(R+'journal/'+f+'.json',encoding='utf-8'))
vieux=lignes(DEPOT+f)
cache={}
def nv(df):
    if df not in cache: cache[df]=lignes(R+'nouveau/'+df)
    return cache[df]
for e in j['anciennes']:
    if e['etat']=='inchangée': continue
    n=e['ligne']
    print(f"### ancienne {n} [{e['etat']}] -> {e.get('nouvelle')} S={e.get('S')} disparait={e.get('disparait')!r}")
    print('AVANT:', vieux[n-1])
    if e.get('nouvelle') and e['etat']!='supprimée':
        df,dl=e['nouvelle'].rsplit(':',1)
        print('APRES:', nv(df)[int(dl)-1])
    print()
for e in j.get('nouvelles_sans_ancienne',[]):
    df,dl=e['nouvelle'].rsplit(':',1)
    print(f"### AJOUT {e['nouvelle']} S={e.get('S')}")
    print('APRES:', nv(df)[int(dl)-1])
    print()
