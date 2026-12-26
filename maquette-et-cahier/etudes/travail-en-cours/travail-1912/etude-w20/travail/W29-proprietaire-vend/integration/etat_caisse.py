import json,sys,collections,os
sys.path.insert(0,'.')
exec(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/integration/caisses.py').read().replace('__name__==','0 and '))
import decisions
old={}
for nn in sorted(os.listdir('parties')):
    f='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/sauvegardes-moteur/vague-a/moteur/parties/%s/inventaire.json'%nn
    if os.path.isfile(f):
        for p in json.load(open(f))['pages']: old[(nn,p['page'])]=p
rel=json.load(open('_reliure.json'))['liens']
finals={}
LIB=('Caisse','Nouvelle facture','Nouveau paiement','Fermer ma caisse','Nouveau paiement N','Ma caisse')
res=collections.defaultdict(list)
for (nn,n),p in pages.items():
    if 'Propri' not in p['compte']: continue
    els=[e for e in p['elements'] if e['libelle'] in LIB or e['libelle'].startswith('Nouveau paiement')]
    if not els: continue
    if nn not in finals:
        inv,dec=decisions.charger(nn); finals[nn]=decisions.fusionner(inv,dec)[0]
    for e in els:
        x=finals[nn][n][e['i']]
        nouv = (nn,n) not in old or sum(1 for o in old[(nn,n)]['elements'] if o['libelle']==e['libelle'] and o['zone']==e['zone'])==0
        res[(p['compte'].split(' Propri')[0],g_de(p),e['zone'],e['libelle'],'NEUF' if nouv else 'ancien',x['action'],str(x.get('cible') or x.get('cible_hors') or x.get('ecran'))[:70])].append((nn,n,e['i']))
for k,v in sorted(res.items(),key=str): print(len(v),k,v[0][:2] if len(v)<3 else (v[0][0],v[0][1][:40]))
