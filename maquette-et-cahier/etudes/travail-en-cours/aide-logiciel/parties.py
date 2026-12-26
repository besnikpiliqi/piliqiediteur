import re,glob,json,os
B='/home/user/piliqiediteur/.claude/rules/'
P=[f[len(B):-3] for d in ('acces','etablissement','societe') for f in sorted(glob.glob(B+d+'/*.md')) if '.ecrans' not in f and '.regles-2' not in f]
P=[p for p in P if p not in ('acces/demonstration',)]
o={}
for p in P:
    s=open(B+p+'.md',encoding='utf-8').read()
    m=re.search(r'## Boutons qui enregistrent\n(.*?)(?=\n## )',s,re.S); t=m.group(1).split('\n### ')[0] if m else ''
    b=[]
    for l in t.split('\n'):
        c=[x.strip() for x in l.strip().strip('|').split(' | ')]
        if l.startswith('| ') and c[0] not in('Bouton','---') and len(c)>=3: b.append({'b':c[0].replace('« ','').replace(' »',''),'e':c[1],'q':c[2],'r':re.findall(r'[A-Z]{3}\d+',c[-1])})
    o[p]={'titre':re.search(r'^# (.*)',s,re.M).group(1),'boutons':b,'groupes':[x for x in re.findall(r'^### (.*)',s,re.M) if x!='Sans effet'],'ouvre':re.findall(r'^- (« [^\n]*)',re.search(r"## Boutons qui l.ouvrent\n(.*?)(?=\n## )",s,re.S).group(1),re.M)}
json.dump(o,open('parties.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(o),sum(len(x['boutons']) for x in o.values()))
