import sys,os,re,collections
sys.argv=[sys.argv[0]]
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/controles')
import commun as c
commit,S,V,reg=c.charger()
short={'Mobile Express':'0641','Maison Ferrand':'0702','Atelier Morel':'0427','Lebrun Mobile':'0633','Troc Multimédia':'0655'}
up={'MOBILE EXPRESS':'0641','MAISON FERRAND':'0702','ATELIER MOREL':'0427','LEBRUN MOBILE':'0633','TROC MULTIMÉDIA':'0655','TROC MULTIMEDIA':'0655','CABINET EXEMPLE':'CAB','HOTEL DES TILLEULS':'0512'}
ten=collections.Counter((v.get('tenant') or {}).get('nom') for v in V.values()); print(ten.most_common(30))
cnt=collections.Counter();ex={}
for p,v in V.items():
    T=(v.get('tenant') or {}).get('nom'); tk=up.get(re.sub(r'^(SAS|SARL|EI) ','',T or '').upper())
    t=c.ns(v.get('ecran',''))
    for m in re.finditer(r"(Mobile Express|Maison Ferrand|Atelier Morel|Lebrun Mobile|Troc Multimédia) · ",t):
        if tk and tk not in ('CAB',) and short[m.group(1)]!=tk:
            key=(T,m.group(1)); cnt[key]+=1; ex.setdefault(key,[]).append((p,t[m.start():m.end()+50]))
for k,n in cnt.most_common():
    print(n,k); 
    for e in ex[k][:4]: print('    ',e[0][:80],'|',e[1])
print('--- Lyon fermé')
for p,v in V.items():
    t=c.ns(v.get('ecran',''))
    for m in re.finditer(r"Mobile Express · Lyon(?! · Presqu)",t):
        print(p[:80],'|',t[max(0,m.start()-30):m.end()+60]); break
