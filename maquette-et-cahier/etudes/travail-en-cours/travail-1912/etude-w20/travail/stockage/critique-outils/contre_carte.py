import json, sys, os, re
sim='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/travail-propositions/simulation'
props=json.load(open(sys.argv[1]))
def path(f):
    return os.path.join(sim,'CLAUDE.md') if f=='CLAUDE.md' else os.path.join(sim,'.claude/rules',f)
texts={}
rd=os.path.join(sim,'.claude/rules')
for f in os.listdir(rd):
    if f.endswith('.md'): texts[f]=open(os.path.join(rd,f),encoding='utf-8').read().split('\n')
texts['CLAUDE.md']=open(os.path.join(sim,'CLAUDE.md'),encoding='utf-8').read().split('\n')
print('--- anciens contre la simulation de la carte')
for i,p in enumerate(props):
    if p['ligne']=='fin': continue
    f=p['fichier']; L=texts[f]
    ok=L[p['ligne']-1]==p['ancien']
    print(i,f,p['ligne'],'OK' if ok else 'NE CORRESPOND PLUS')
titles={}
for f,L in texts.items():
    for l in L:
        if l.startswith('# '): titles[l[2:].strip()]=f; break
def starts(f,s):
    out=[]
    for i,l in enumerate(texts[f]):
        t=l.lstrip()
        if t.startswith('- '): t=t[2:]
        if t.startswith(s): out.append(i+1)
    return out
print('--- renvois contre la simulation de la carte')
for i,p in enumerate(props):
    f=p['fichier']; t=p['nouveau']
    for m in re.finditer(r'voir « ([^»]+) »(?:, « ([^»]+) »)?', t):
        T,S=m.group(1),m.group(2)
        if T not in titles: print(i,f,'TITRE ABSENT:',T,'/',S); continue
        if S and not starts(titles[T],S):
            if not any(S in x for x in ['Place des documents déposés','Refus faute de place']):
                print(i,f,'ANCRE ABSENTE:',T,'/',S)
    for m in re.finditer(r'(ci-dessus|ci-dessous), « ([^»]+) »', t):
        S=m.group(2)
        if not starts(f,S) and 'place_documents' not in S: print(i,f,'ANCRE LOCALE ABSENTE:',S)
    for m in re.finditer(r'« ([^»]+) » \((ci-dessus|ci-dessous)\)', t):
        S=m.group(1)
        if not starts(f,S): print(i,f,'ANCRE LOCALE ABSENTE (forme 2):',S)
# existing carte rules on place
for f in ('emails-audit-fichiers.md','abonnements-formules.md'):
    for j,l in enumerate(texts[f]):
        if 'Place des fichiers déposés' in l[:40] or l.lstrip('- ').startswith('Stockage'):
            print('CARTE a déjà :',f,j+1,l[:120])
