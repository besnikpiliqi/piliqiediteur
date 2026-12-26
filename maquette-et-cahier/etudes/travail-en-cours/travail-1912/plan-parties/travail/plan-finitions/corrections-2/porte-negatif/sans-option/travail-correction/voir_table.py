import json,sys,subprocess,re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
C='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees'
t=json.load(open(f'{P}/donnees/tables.json'))
T={x['table']:x for x in t['tables']}
for n in sys.argv[1:]:
    print('#####', n)
    x=T.get(n)
    if x:
        print(' niveau:',x['niveau'],'| état:',x['etat'],'| ancienne partie:',re.sub(r'\(.*','',x['partie']),'| modèle:',x['modele'])
        print(' change:',x['ce_qui_change'][:700])
    r=subprocess.run(['rg','-n','--no-heading',r'\b'+n+r'\b','/home/user/piliqiediteur/.claude/rules'],capture_output=True,text=True).stdout
    for l in r.splitlines()[:6]:
        print('  R', l.replace('/home/user/piliqiediteur/.claude/rules/','')[:420])
