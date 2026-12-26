import re,json,csv
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
S=P+'/sortie/etablissement'
parties=json.load(open(P+'/donnees/parties.json',encoding='utf-8'))['parties']
md=open(S+'/factures.md',encoding='utf-8').read()
sec=re.search(r'^### Noms partagés\n(.*?)(?=^#{2,3} )',md,re.M|re.S).group(1)
section={}
for l in sec.split('\n'):
    m=re.match(r'^- `([^`]+)` · ([^·]+) · (fourni|pris à (\S+))\s*$',l.strip())
    if m: section[m.group(1)]=(m.group(2).strip(), 'etablissement/factures' if m.group(3)=='fourni' else m.group(4))
reg={}
for l in open(P+'/donnees/noms-partages.tsv',encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    x=(l.rstrip('\n').split('\t')+['']*7)[:7]; reg[x[0]]=x
tsv={}
for l in open(S+'/factures.noms.tsv',encoding='utf-8'):
    if l.startswith('#') or not l.strip() or l.lower().startswith('nom\t'): continue
    x=(l.rstrip('\n').split('\t')+['']*7)[:7]; tsv[x[0]]=x
print('section',len(section),'tsv',len(tsv),'registre',len(reg))
print('dans tsv hors section:', [n for n in tsv if n not in section])
print('dans section ni tsv ni registre:', [n for n in section if n not in tsv and n not in reg])
for n,(sorte,prop) in section.items():
    src='tsv' if n in tsv else 'reg'
    x=tsv.get(n) or reg.get(n)
    pb=[]
    if prop not in parties: pb.append('partie inexistante')
    if x[3]!=prop: pb.append(f'propriétaire {x[3]} au {src}, section {prop}')
    if n in tsv and n in reg and reg[n][3]!=tsv[n][3]: pb.append(f'registre {reg[n][3]} / tsv {tsv[n][3]}')
    print(('PB ' if pb else 'ok '), n, sorte, prop, src, x[4], x[5], '|', '; '.join(pb))
