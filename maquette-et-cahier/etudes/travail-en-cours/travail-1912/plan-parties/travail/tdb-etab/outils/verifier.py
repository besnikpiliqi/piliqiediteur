import json, csv, re, collections
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
S=P+'/sortie/etablissement/'
R='/home/user/piliqiediteur/.claude/rules/'
pb=[]
main=open(S+'tableau-de-bord.md',encoding='utf-8').read()
g=json.load(open(S+'tableau-de-bord.regles.json',encoding='utf-8'))
att=[r['id'] for r in csv.DictReader(open(P+'/donnees/regles-par-partie.tsv',encoding='utf-8'),delimiter='\t') if r['partie']=='etablissement/tableau-de-bord']
vues=[i for x in g for i in x['ids']]
if sorted(att)!=sorted(vues) or len(vues)!=len(set(vues)): pb.append('ids')
src={}
def lignes(fi):
    if fi not in src: src[fi]=open(R+fi,encoding='utf-8').read().split('\n')
    return src[fi]
def parent(i):
    fi,n=i.rsplit(':',1); s=lignes(fi); n=int(n); t=s[n-1]
    ind=len(t)-len(t.lstrip(' '))
    if not t.lstrip().startswith(('- ','* ')) or ind==0: return None
    for k in range(n-2,-1,-1):
        if s[k].strip() and len(s[k])-len(s[k].lstrip(' '))<ind: return f'{fi}:{k+1}'
for x in g:
    for k,i in enumerate(x['ids']):
        m=parent(i)
        if m and m in att and m not in x['ids'][:k]: pb.append('mère '+i+' '+m)
if main.count('<!-- RÈGLES -->')!=1: pb.append('marque')
for n in range(1,10):
    if not re.search(rf'^## {n}\.',main,re.M): pb.append(f'section {n}')
bloc=[]
for x in g:
    if x['sous_titre'].strip(): bloc.append('### '+x['sous_titre']+'\n')
    for i in x['ids']:
        fi,n=i.rsplit(':',1); bloc.append(lignes(fi)[int(n)-1])
    bloc.append('')
ass=main.replace('<!-- RÈGLES -->','\n'.join(bloc).rstrip('\n'))
print('principal',len(main),'assemblé',len(ass))
if len(ass)>=40000: pb.append('taille assemblée')
for suf in ('ecrans','donnees'):
    t=open(S+f'tableau-de-bord.{suf}.md',encoding='utf-8').read()
    print(suf,len(t))
    if len(t)>=40000: pb.append('taille '+suf)
    if f'tableau-de-bord.{suf}.md' not in main: pb.append('annexe non nommée '+suf)
# boutons
J=json.load(open(P+'/donnees/parties/etablissement/tableau-de-bord.ecrans.json',encoding='utf-8'))
an=open(S+'tableau-de-bord.ecrans.md',encoding='utf-8').read()
parts=re.split(r'^### ',an,flags=re.M)[1:]
byc={p.split(' ·')[0]:p for p in parts}
tot=0
for e in J['ecrans']:
    p=byc.get(e['code'])
    if p is None: pb.append('écran absent '+e['code']); continue
    n=sum(int(m) for m in re.findall(r'^- (?!Pages)(?:[A-Z][0-9a-z]*|X·[a-z/-]+) \((\d+)\) :',p,re.M))
    tot+=n
    if n!=len(e['boutons']): pb.append(f"{e['code']} {n}!={len(e['boutons'])}")
    for b in e['boutons']:
        if b['libelle'] not in p: pb.append(f"{e['code']} libellé absent {b['libelle'][:30]}")
print('écrans',len(J['ecrans']),'boutons',tot,'règles',len(vues))
for w in ('Simple','Essentielle','Étendue','Complète','@'):
    for t,nm in ((main,'main'),(an,'ecrans')):
        if re.search(r'\b'+w+r'\b',t) and w!='@': pb.append(f'mot {w} dans {nm}')
print('PROBLÈMES',pb)
# catalogue du fichier principal contre l'annexe
cat=main[main.index('### Gestes'):main.index('## 4.')]
rel=collections.Counter(); hors=collections.Counter()
for line in an.split('\n'):
    m=re.match(r'- (?!Pages)([A-Z][0-9a-z]*|X·[a-z/-]+) \((\d+)\) :',line)
    if m: rel['X' if m.group(1).startswith('X·') else m.group(1)]+=int(m.group(2))
    if line.startswith('- Dessinés hors du relevé'):
        for n,g in re.findall(r'×(\d+) \(([A-Z][0-9a-z]*)\)',line): hors[g]+=int(n)
def grp(c):
    if c.startswith('N12') and c!='N12o': return 'N12a à N12n'
    return c
R2=collections.Counter(); H2=collections.Counter()
for k,v in rel.items(): R2[grp(k)]+=v
for k,v in hors.items(): H2[grp(k)]+=v
vus=set()
for line in cat.split('\n'):
    if not re.match(r'\| (A|L|W|N|X)',line): continue
    cells=[c.strip() for c in line.strip('|').split('|')]
    code=cells[0]; vus.add(code)
    if code=='X': r,h=int(re.match(r'(\d+)',cells[1]).group(1)),0
    else:
        m=re.search(r'(\d+)(?: \+ (\d+))?\s*$',cells[1])
        r,h=(int(m.group(1)),int(m.group(2) or 0)) if m else (0,0)
    if (r,h)!=(R2.get(code,0),H2.get(code,0)): pb.append(f'catalogue {code} {r}+{h} annexe {R2.get(code,0)}+{H2.get(code,0)}')
for c in set(R2)|set(H2):
    if c not in vus: pb.append('code sans définition '+c)
print('catalogue', sum(R2.values()), sum(H2.values()))
print('PROBLÈMES 2',pb)
