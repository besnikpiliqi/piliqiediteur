import sys,re,collections,json
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/controles'); sys.argv=['x']
import commun as c
commit,S,V,reg=c.charger()
P=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-u/plan.json',encoding='utf-8'))
lot_de={x['page']:(l,x['ids']) for l,xs in P['lots'].items() for x in xs}
cnt=collections.Counter(); ex={}
for p,v in V.items():
    t=c.ns(v.get('ecran',''))
    T=(v.get('tenant') or {}).get('nom')
    for pat in [r'Fort-de-France · Centre', r'(?<!Express · )Lyon LYO', r'(?<!· )\bLYO · ', r'\bFDF · (?!Martinique)']:
        for m in re.finditer(pat,t):
            k=(pat,p); cnt[k]+=1; ex.setdefault(k,(T,t[max(0,m.start()-60):m.end()+60]))
pages=collections.defaultdict(list)
for (pat,p),n in cnt.items(): pages[p].append(pat)
for p,pats in sorted(pages.items()):
    l=lot_de.get(p,('—',[]))
    w=[i for i in l[1] if i in ('W273','W274','W275','W276')]
    print(l[0], w, p[:80], '|', ex[(pats[0],p)][0], '|', ex[(pats[0],p)][1][:150])
