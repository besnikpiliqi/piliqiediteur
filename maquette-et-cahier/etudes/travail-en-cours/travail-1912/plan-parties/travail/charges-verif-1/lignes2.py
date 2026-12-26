import re, os, difflib, sys
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
A=f'{P}/travail/charges-correction-2/avant-origine'
S=f'{P}/sortie/societe'
noms=['charges.md','charges.ecrans.md','charges.ecrans-2.md','charges.donnees.md','charges.donnees-2.md','charges.donnees-3.md','charges.donnees-4.md']
def lignes(d):
    out=[]
    for n in noms:
        f=f'{d}/{n}'
        if not os.path.exists(f): continue
        for i,l in enumerate(open(f,encoding='utf-8').read().split('\n'),1):
            if l.strip() and not l.startswith('  - "') and l.strip()!='---' and not l.startswith('paths:'): out.append((n,i,l.strip()))
    return out
av=lignes(A); ap=lignes(S)
apset=set(l for _,_,l in ap)
aptext='\n'.join(l for _,_,l in ap)
aptext_n=re.sub(r'\s+',' ',aptext)
fichier=sys.argv[1]
for n,i,l in av:
    if n!=fichier or l in apset: continue
    # words of the line missing in the whole new text
    mots=set(re.findall(r'`[^`]+`|«[^»]+»|[A-Za-zÀ-ÿ0-9_\'’.-]{4,}',l))
    manq=[m for m in mots if m not in aptext]
    print(f'### {n}:{i}')
    print('AVANT:',l[:3000])
    print('MOTS ABSENTS:',sorted(manq))
    print()
