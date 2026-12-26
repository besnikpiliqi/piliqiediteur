import json,re
M=json.load(open('modeles.json')); ct=json.load(open('pages-ct.json'))
def norm(s): return re.sub(r'[\d][\d\s.,/]*','#',s).strip().lower()
def has(h,lst):
    n=norm(h)[:22]
    return any(norm(x).startswith(n) or n in norm(x) for x in lst)
for k,v in ct.items():
    if 'erreur' in v: continue
    f=k.split('__')[1]
    if re.match(r'(N17\.1-cloture|F17\.12-(F16|N13|F17\.13)|N17\.8-(ajouter|compte|reglages|retirer))',f): continue
    tva = 'tva' in f.lower() or f.startswith('N17.8') or 'F17.4' in f
    mk='soc-tva' if tva else 'soc-charges'
    mh=M[mk]['h2']; ph=v['h2']
    miss=[h for h in mh if not has(h,ph)]
    extra=[h[:45] for h in ph if not has(h,mh)]
    print(f'{k}\n   H2 page={ [h[:40] for h in ph][:9] }\n   manque={miss} ; en plus={extra[:7]}')
