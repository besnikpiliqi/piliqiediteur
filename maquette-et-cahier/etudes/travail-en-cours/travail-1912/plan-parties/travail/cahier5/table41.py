import re,sys,json,glob,collections,os
p,PP,REG=sys.argv[1:4]
s=open(p,encoding='utf-8').read(); L=s.split('\n')
suite=next(l for l in L if l.count('→')>40); ordre=re.findall(r'\b(?:L\d+|CT\d)\b',suite); rang={l:k for k,l in enumerate(ordre)}
lots=collections.defaultdict(set)
for f in glob.glob(PP+'/decoupage/*.json'):
    for q in json.load(open(f,encoding='utf-8')).get('parties',[]): lots[q['id']]|=set(q.get('lots',[]))
cites=collections.defaultdict(set); lot=''
for l in L[:next(i for i,l in enumerate(L) if l.startswith('## 4. '))]:
    m=re.match(r'#{2,4} (\w+)',l)
    if m: lot=m[1] if m[1] in rang else ''
    if lot:
        for f in re.findall(r'`([\w-]+\.md)`',l): cites[f].add(lot)
parf=collections.defaultdict(set)
for l in open(PP+'/donnees/regles-par-partie.tsv',encoding='utf-8').read().split('\n')[1:]:
    if l.strip():
        i,part,_=l.split('\t')[:3]; parf[i.rsplit(':',1)[0]].add(part)
out=[]
for f in sorted(x for x in os.listdir(REG) if x.endswith('.md')):
    ls=set().union(*[lots.get(q,set()) for q in parf[f]]) | cites[f]
    com=any(q.startswith('commun/') for q in parf[f])
    if not ls: print('aucun lot',f)
    out.append(f"| `{f}` | {', '.join(sorted(ls,key=lambda z:rang[z])) or 'chaque lot'} | {'oui' if com else 'non'} |")
t="""### 4.1 Fichiers de règles et lots

Le plan par partie range chaque puce de chaque fichier de règles dans une partie de PILIQI ou dans un fichier commun. Ce tableau en est tiré : pour chaque fichier, les lots des parties où ses puces sont rangées et ceux qui le citent, dans l'ordre de 3.1. « Commun » : une part de ses puces est dans un fichier commun, que lit chaque lot qu'il touche.

| Fichier | Lots | Commun |
| --- | --- | --- |
"""+'\n'.join(out)+"\n\n"
a=s.index('### 4.1 '); b=s.index('### 4.2 '); open(p,'w',encoding='utf-8').write(s[:a]+t+s[b:]); print(len(out),'fichiers')
