import json, sys
R='/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
DEP='/home/user/piliqiediteur/.claude/rules/'
def L(p):
    t=open(p,encoding='utf-8').read()
    return t.split('\n')[:-1] if t.endswith('\n') else t.split('\n')
f=sys.argv[1]
j=json.load(open(R+'journal/'+f+'.json',encoding='utf-8'))
old=L(DEP+f)
cache={}
def nl(dest):
    df,dl=dest.rsplit(':',1)
    if df not in cache: cache[df]=L(R+'nouveau/'+df)
    return cache[df][int(dl)-1]
for e in j['anciennes']:
    if e['etat']=='inchangée': continue
    print('#'*30, 'anc', e['ligne'], e['etat'], e.get('nouvelle'), e.get('S'), '| disparait:', e.get('disparait'))
    print('ANC:', old[e['ligne']-1])
    if e.get('nouvelle') and e['etat']!='supprimée':
        print('NOU:', nl(e['nouvelle']))
    elif e.get('nouvelle'):
        print('(remplacée par) NOU:', nl(e['nouvelle']))
print('#'*30,'NOUVELLES SANS ANCIENNE')
for e in j.get('nouvelles_sans_ancienne',[]):
    print('+', e['nouvelle'], e.get('S'), ':', nl(e['nouvelle']))
