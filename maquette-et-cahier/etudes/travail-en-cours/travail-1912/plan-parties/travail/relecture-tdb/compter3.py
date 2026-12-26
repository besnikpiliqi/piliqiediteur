import json,re,collections
d=json.load(open('donnees/parties/etablissement/tableau-de-bord.ecrans.json',encoding='utf-8'))
ann=open('sortie/etablissement/tableau-de-bord.ecrans.md',encoding='utf-8').read()
secs=re.split(r'^### ',ann,flags=re.M)[1:]
sec={s.split('\n',1)[0].split(' · ')[0]:s for s in secs}
allg=collections.defaultdict(collections.Counter)
for e in d['ecrans']:
    s=sec[e['code']]
    listed=collections.Counter()
    for line in s.split('\n'):
        m=re.match(r'- (A\d+|L\d+|W\d+|N\d+[a-z]?|X·[^ ]+) \((\d+)\) : (.*)\.$',line)
        if not m: continue
        g=m.group(1)
        for it in m.group(3).split(' · '):
            p=it.split(' → ')
            lib=re.sub(r' \((désactivé|maquette : N9.8)\)','',p[0].strip())
            tgt=p[1].strip() if len(p)>1 else ''
            listed[(lib,tgt)]+=1
            allg[g][(lib,tgt)]+=1
    js=collections.Counter()
    for b in e['boutons']:
        c=b['cible'].split(' · ')[0] if b['cible'] else ''
        js[(b['libelle'],c)]+=1
    d1=js-listed; d2=listed-js
    if d1 or d2: print(e['code'],'\n  json:',dict(d1),'\n  annex:',dict(d2))
# gesture-level groupings: print which (lib,target) per gesture
for g in sorted(allg):
    print(g, sum(allg[g].values()), sorted(set(l for l,t in allg[g]))[:15])
