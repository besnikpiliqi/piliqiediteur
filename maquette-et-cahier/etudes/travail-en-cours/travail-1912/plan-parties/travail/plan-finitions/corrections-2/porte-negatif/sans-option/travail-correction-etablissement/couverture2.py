import json, re, os, sys
def expand(p):
    m=re.search(r'\{([^{}]*)\}',p)
    if not m: return [p]
    out=[]
    for alt in m.group(1).split(','):
        out+=expand(p[:m.start()]+alt+p[m.end():])
    return out
def to_re(p):
    r=''; i=0
    while i<len(p):
        if p.startswith('**/',i): r+='(?:.*/)?'; i+=3
        elif p.startswith('**',i): r+='.*'; i+=2
        elif p[i]=='*': r+='[^/]*'; i+=1
        elif p[i]=='?': r+='[^/]'; i+=1
        else: r+=re.escape(p[i]); i+=1
    return re.compile('^'+r+'$')
d=json.load(open(sys.argv[1],encoding='utf-8'))
pats=[]
for p in d['parties']+d['communs_proposes']:
    for c in p['paths']:
        for e in expand(c):
            rx=to_re(e)
            if rx.match('app/Domain/Zzz/Zzz.php') or rx.match('app/Domain/Facturation/Zzz/Zzz.php'):
                print('large',p['id'],c); continue
            pats.append((p['id'],rx))
root='/home/user/piliqiediteur'
n=0
for D in ['Facturation','CaisseSecurisee','Catalogue','Achats','Stock']:
    for dp,_,fs in os.walk(f'{root}/app/Domain/{D}'):
        for fn in sorted(fs):
            rel=os.path.relpath(os.path.join(dp,fn),root)
            if not any(rx.match(rel) for _,rx in pats): print('ORPHELIN',rel); n+=1
print('orphelins',n)
