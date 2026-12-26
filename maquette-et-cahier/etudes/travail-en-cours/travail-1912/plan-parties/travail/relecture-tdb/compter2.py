import json,re,collections
d=json.load(open('donnees/parties/etablissement/tableau-de-bord.ecrans.json',encoding='utf-8'))
ann=open('sortie/etablissement/tableau-de-bord.ecrans.md',encoding='utf-8').read()
secs=re.split(r'^### ',ann,flags=re.M)[1:]
sec={s.split('\n',1)[0].split(' · ')[0]:s for s in secs}
for e in d['ecrans']:
    s=sec[e['code']]
    listed=collections.Counter()
    sumn=0
    for line in s.split('\n'):
        m=re.match(r'- (A\d+|L\d+|W\d+|N\d+[a-z]?|X·[^ ]+) \((\d+)\) : (.*)\.$',line)
        if not m: continue
        g,n,rest=m.group(1),int(m.group(2)),m.group(3)
        sumn+=n
        items=rest.split(' · ')
        if len(items)!=n: print(e['code'],g,'count',n,'items',len(items),rest[:200])
        for it in items:
            lib=it.split(' → ')[0].strip()
            listed[lib]+=1
    js=collections.Counter()
    for b in e['boutons']:
        lab=b['libelle']
        js[lab]+=1
    if sumn!=len(e['boutons']): print(e['code'],'sum',sumn,'json',len(e['boutons']))
    diff1=js-listed; diff2=listed-js
    if diff1 or diff2: print(e['code'],'json-not-listed',dict(diff1),'listed-not-json',dict(diff2))
