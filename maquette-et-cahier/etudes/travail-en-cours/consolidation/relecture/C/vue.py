import json, sys
R='/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
D='/home/user/piliqiediteur/.claude/rules/'
f=sys.argv[1]
j=json.load(open(R+'journal/'+f+'.json',encoding='utf-8'))
old=open(D+f,encoding='utf-8').read().split('\n')
def nl(dest):
    df,dl=dest.rsplit(':',1)
    return open(R+'nouveau/'+df,encoding='utf-8').read().split('\n')[int(dl)-1]
for e in j['anciennes']:
    if e['etat']=='inchangée': continue
    print('='*10, 'anc', e['ligne'], e['etat'], '->', e.get('nouvelle'), e.get('S'), '| disparait:', e.get('disparait'))
    print('AVANT:', old[e['ligne']-1])
    if e.get('nouvelle'):
        print('APRES:', nl(e['nouvelle']))
for e in j.get('nouvelles_sans_ancienne',[]):
    print('='*10,'AJOUT', e['nouvelle'], e.get('S'))
    print('APRES:', nl(e['nouvelle']))
