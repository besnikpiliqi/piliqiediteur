import json,sys,collections,os,re
sys.path.insert(0,'.')
exec(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/integration/caisses.py').read().replace('__name__==','0 and '))
rx=re.compile(r'(créer (une )?facture|nouvelle facture|nouveau paiement|créer (un )?paiement|création d.un paiement|saisir (un )?paiement)',re.I)
for k,p in pages.items():
    t=p.get('titre') or ''
    if rx.search(t) or re.search(r'(creer-facture|nouvelle-facture-(?!d-achat)|nouveau-paiement)',k[1]):
        print(k[0],k[1][:60],'|',p['compte'].split(' de l')[0][:35],'|',g_de(p),'|',str(p.get('menu_actif'))[:30],'|',t[:60])
print('N26.2', [ (p['compte'],g_de(p),p.get('titre')) for k,p in pages.items() if k[1]=='N26.2-maintenance-caisse-15-minutes'])
