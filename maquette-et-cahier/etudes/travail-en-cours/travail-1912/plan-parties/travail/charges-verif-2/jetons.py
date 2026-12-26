import re, sys, glob, os, collections
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
AV=P+'/travail/charges-correction-2/avant-origine'
AP=P+'/sortie/societe'
NOMS=['charges.md','charges.ecrans.md','charges.ecrans-2.md','charges.donnees.md','charges.donnees-2.md','charges.donnees-3.md','charges.donnees-4.md']
def lire(d):
    t=''
    for n in NOMS:
        f=os.path.join(d,n)
        if os.path.exists(f):
            x=open(f,encoding='utf-8').read()
            if x.startswith('---'):
                x=x.split('\n---',1)[1]
            t+='\n'+x
    return t
a=lire(AV); b=lire(AP)
def jet(t):
    d=collections.Counter()
    for m in re.findall(r'`([^`]+)`',t): d['bt:'+m]+=1
    for m in re.findall(r'«\s*([^»]+?)\s*»',t): d['q:'+m]+=1
    for m in re.findall(r'\b([A-Za-z0-9_-]+\.md:\d+)',t): d['cit:'+m]+=1
    for m in re.findall(r'\b([A-Z][0-9]{1,2}[a-z]?\.[0-9]{1,2})\b',t): d['ecr:'+m]+=1
    for m in re.findall(r'\bL\d{2,3}\b',t): d['lot:'+m]+=1
    for m in re.findall(r'\b[A-Z]\d{1,2}\b',t): d['code:'+m]+=1
    for m in re.findall(r'\b[a-z_]{3,}_[a-z_]+\b',t): d['id:'+m]+=1
    for m in re.findall(r'\b\d[\d  ]*(?:[,.]\d+)?\s?(?:€|%|Mo|octets?|caractères|ans|jours|h)\b',t): d['num:'+m]+=1
    return d
ja=jet(a); jb=jet(b)
manq=sorted(k for k in ja if k not in jb)
print('origine',len(a),'apres',len(b))
print('MANQUANTS',len(manq))
for k in manq: print(k, ja[k])
