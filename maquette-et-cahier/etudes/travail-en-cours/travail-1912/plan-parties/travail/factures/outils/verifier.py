import json,csv,re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/'
R='/home/user/piliqiediteur/.claude/rules/'
S=P+'sortie/etablissement/'
md=open(S+'factures.md',encoding='utf-8').read()
g=json.load(open(S+'factures.regles.json',encoding='utf-8'))
print('marque',md.count('<!-- RÈGLES -->'))
bloc=[]
for x in g:
    bloc.append('### '+x['sous_titre']+'\n')
    for i in x['ids']:
        f,n=i.rsplit(':',1)
        bloc.append(open(R+f,encoding='utf-8').read().split('\n')[int(n)-1])
    bloc.append('')
txt=md.replace('<!-- RÈGLES -->','\n'.join(bloc).rstrip('\n'))
print('principal seul',len(md),'assemblé',len(txt),'limite 40000')
for n in range(1,10): print(n, ('## %d.'%n) in md, end='; ')
print()
for a in ('ecrans','donnees'):
    print(a,'nommée',f'factures.{a}.md' in txt)
e=open(S+'factures.ecrans.md',encoding='utf-8').read(); print('annexe écrans',len(e))
print('@ dans principal',md.count('@'))
print('modèles interdits', re.findall(r'(claude-[a-z0-9-]+|opus|sonnet|haiku)',md+e,re.I))
# ordre mère/sous-puce
def ind(t): return len(t)-len(t.lstrip(' '))
for x in g:
    for k,i in enumerate(x['ids']):
        f,n=i.rsplit(':',1); lines=open(R+f,encoding='utf-8').read().split('\n'); n=int(n)
        t=lines[n-1]
        if not t.lstrip().startswith('- ') or ind(t)==0: continue
        j=n-2
        while j>=0 and not (lines[j].lstrip().startswith('- ') and ind(lines[j])<ind(t)): j-=1
        m=f'{f}:{j+1}'
        if m in sum([y['ids'] for y in g],[]) and m not in x['ids'][:k]: print('ORDRE',i,m)
print('ok')
