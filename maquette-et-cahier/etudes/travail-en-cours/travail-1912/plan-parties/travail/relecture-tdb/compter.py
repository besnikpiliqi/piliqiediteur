import json,re,sys,collections
d=json.load(open('donnees/parties/etablissement/tableau-de-bord.ecrans.json',encoding='utf-8'))
ann=open('sortie/etablissement/tableau-de-bord.ecrans.md',encoding='utf-8').read()
secs=re.split(r'^### ',ann,flags=re.M)[1:]
sec={}
for s in secs:
    head=s.split('\n',1)[0]
    code=head.split(' · ')[0]
    n=re.search(r'· (\d+) boutons?$',head)
    sec[code]=(int(n.group(1)) if n else None, s)
tot=0; pages=0
for e in d['ecrans']:
    b=e['boutons']; tot+=len(b); pages+=len(e['pages'])
    n,s=sec.get(e['code'],(None,''))
    flag='' if n==len(b) else ' <<< MISMATCH'
    # check each libelle present in section
    miss=[]
    body=s
    cnt=collections.Counter(x['libelle'] for x in b)
    for lib,c in cnt.items():
        if lib not in body:
            miss.append(lib)
    print(e['code'], len(e['pages']), len(b), n, flag, 'missing:',miss[:10])
print('total boutons',tot,'pages',pages,'ecrans',len(d['ecrans']))
print('sections in annex not in json', set(sec)-{e['code'] for e in d['ecrans']})
