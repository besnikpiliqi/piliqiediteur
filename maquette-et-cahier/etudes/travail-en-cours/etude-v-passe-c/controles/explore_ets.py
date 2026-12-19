import sys,os,re,collections
sys.argv=[sys.argv[0]]
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/controles')
import commun as c
commit,S,V,reg=c.charger()
ets=reg['etablissements']
codes={k.split('@')[0] for k in ets}
socnoms={'MOBILE EXPRESS':'0641','MAISON FERRAND':'0702','ATELIER MOREL':'0427','LEBRUN MOBILE':'0633','TROC MULTIMÉDIA':'0655','TROC MULTIMEDIA':'0655'}
cnt=collections.Counter(); ex={}
for p,v in V.items():
    t=c.ns(v.get('ecran',''))
    for m in re.finditer(r"(Mobile Express|Maison Ferrand|Atelier Morel|Lebrun Mobile|Troc Multimédia) · ([A-ZÉ][\w’'\-éèàô]+(?: [\w’'\-éèàô]+)?(?: · [A-ZÉ][\w’'\-éèàôê]+)?)",t):
        key=(m.group(1),m.group(2)); cnt[key]+=1; ex.setdefault(key,(p,t[max(0,m.start()-40):m.end()+40]))
for k,n in cnt.most_common(80):
    print(n,k, '|', ex[k][0][:70])
