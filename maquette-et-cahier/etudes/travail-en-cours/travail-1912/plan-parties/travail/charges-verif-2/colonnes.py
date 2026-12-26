import re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
txt=''
for n in ['charges.donnees.md','charges.donnees-2.md','charges.donnees-4.md']:
    txt+=open(P+'/sortie/societe/'+n,encoding='utf-8').read()+'\n'
fiches={}
for m in re.finditer(r'^### (\w+)\n(.*?)(?=^### |^## |\Z)',txt,re.S|re.M):
    fiches[m.group(1)]=m.group(2)
for line in open(P+'/travail/charges-verif-2/colonnes-essai.txt',encoding='utf-8'):
    t,cols=[x.strip() for x in line.split('|',1)]
    cols=cols.split(',')
    f=fiches.get(t)
    if f is None: print('pas de fiche',t); continue
    noms=set()
    for row in re.findall(r'^\| ([^|]+) \|',f,re.M):
        for c in re.split(r',\s*',row):
            c=c.strip().strip('`')
            noms.add(c)
    manq=[c for c in cols if c not in noms]
    print(t, 'colonnes essai:',len(cols),'absentes du tableau de la fiche:',manq)
