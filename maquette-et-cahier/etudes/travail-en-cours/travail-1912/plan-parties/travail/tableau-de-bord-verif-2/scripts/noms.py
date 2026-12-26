import re, json, csv
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
md=open(f'{P}/sortie/etablissement/tableau-de-bord.md',encoding='utf-8').read()
m=re.search(r'^### Noms partagés\n(.*?)(?=^#{2,3} )',md,re.M|re.S)
lst=[]
for l in m.group(1).split('\n'):
    mm=re.match(r'^- `([^`]+)` · ([^·]+) · (fourni|pris à ([a-z-]+/[a-z0-9-]+))\s*$',l.strip())
    if mm: lst.append((mm.group(1),mm.group(2).strip(),'etablissement/tableau-de-bord' if mm.group(3)=='fourni' else mm.group(4)))
tsv=[]
for l in open(f'{P}/sortie/etablissement/tableau-de-bord.noms.tsv',encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    x=l.rstrip('\n').split('\t'); tsv.append((x[0],x[1],x[3]))
print('section',len(lst),'tsv',len(tsv))
print('ordre/contenu identiques:', lst==tsv)
for a,b in zip(lst,tsv):
    if a!=b: print('DIFF',a,b)
print('dans section pas tsv', set(lst)-set(tsv)); print('dans tsv pas section', set(tsv)-set(lst))
parties=json.load(open(f'{P}/donnees/parties.json',encoding='utf-8'))['parties']
pids=set(parties.keys()) if isinstance(parties,dict) else set(p['id'] for p in parties)
for n,s,p in lst:
    if p not in pids: print('PARTIE ABSENTE',n,p)
reg={}
for l in open(f'{P}/donnees/noms-partages.tsv',encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    x=l.rstrip('\n').split('\t'); reg[x[0]]=x
for n,s,p in lst:
    if n in reg: print('registre',n,reg[n][3],reg[n][5])
# tables de totaux in tables-par-partie
tpp={}
for r in csv.DictReader(open(f'{P}/donnees/tables-par-partie.tsv',encoding='utf-8'),delimiter='\t'): tpp[r['table']]=r['partie']
for n,s,p in lst:
    if s=='table de totaux': print('table',n,'decoupage:',tpp.get(n),'nom pris a',p, 'OK' if tpp.get(n)==p else 'ECART')
