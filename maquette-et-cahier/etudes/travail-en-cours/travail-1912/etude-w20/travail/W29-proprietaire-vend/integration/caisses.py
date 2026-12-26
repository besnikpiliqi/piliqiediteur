import json,sys,collections,os
sys.path.insert(0,'.')
def g_de(p):
    import re
    for e in p['elements']:
        if e['zone']=='menu' and re.match(r'^[A-Z]{2} .+ · [A-Z]{3}$',e['libelle']): return e['libelle'][-3:]
    return 'data_r:' + str(g_de_r(p))
def g_de_r(p):
    gs=collections.Counter()
    for e in p['elements']:
        if e['zone']=='menu' and e.get('data_r'):
            try: g=json.loads(e['data_r']).get('g')
            except Exception: g=None
            if g: gs[g]+=1
    return gs.most_common(1)[0][0] if gs else None
pages={}
for nn in sorted(os.listdir('parties')):
    f='parties/%s/inventaire.json'%nn
    if not os.path.isfile(f): continue
    for p in json.load(open(f))['pages']:
        pages[(nn,p['page'])]=p
tills=collections.defaultdict(list)
for k,p in pages.items():
    ma=str(p.get('menu_actif'))
    if set(p.get('menu_actif') or []) & {'Caisse','Ma caisse'}:
        tills[(p['compte'],g_de(p),str(p.get('menu_actif')))].append(k)
if __name__=='__main__':
    print('TILLS')
    for k,v in sorted(tills.items(),key=str):
        if 'Propri' in k[0] : print(' ',k[0][:50],k[1],k[2],len(v),v[:4])
    need=collections.defaultdict(list)
    for k,p in pages.items():
        if 'Propri' not in p['compte']: continue
        for e in p['elements']:
            if e['libelle']=='Caisse': need[(p['compte'],g_de(p),e['zone'])].append(k)
    print('NEED')
    for k,v in sorted(need.items(),key=str):
        print(' ',k[0][:50],k[1],k[2],len(v),collections.Counter(x[0] for x in v))
