import sys, re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
N=pages_nouveau(); X=Remplacements()
for nn in ('14','16','18'):
    s=open(I+'c/v-%s.txt'%nn).read(); inv,dec=decisions.charger(nn); fin=decisions.fusionner(inv,dec)[0]
    P={p['page']:p for p in inv['pages']}; vus={}
    for pg,i,lib,cible in re.findall(r'^   (\S+) #(\d+) « (.*?) » : entrée de menu ou d\'en-tête vers (\S+), qui',s,re.M):
        i=int(i); x=fin[pg][i]
        k=(nn,P[pg]['compte'][:22],lib,cible,x.get('action'),x.get('cible_hors'),x.get('origine'),x.get('w20'))
        vus.setdefault(k,[]).append(pg)
    for k,v in vus.items(): print(len(v),k,v[0])
for k in [('14','R14.1-journal-achats'),('16','R16.4-recettes-et-depenses'),('18','R18.1-onglets-lien-termine-paie-0731-claire-d')]:
    print(k,N[k]['compte'],N[k]['titre'])
for k,p in N.items():
    if p['compte'].startswith('JP') and 'Ventes et achats' in p['menu_actif']: print('JP VA',k)
    if any(a.startswith(('0388','0731')) for a in p['menu_actif']): print('  act',k,p['compte'][:22],p['titre'][:40])
print('-----')
for nn,pg,i in [('14','E14.1-charges-expert-comptable',6),('16','R16.1-synthese-societe-suspendue',14),('16','N16.4-importer-un-releve',17),('18','R18.1-conseil-et-is-estimation-preparee',18),('18','R18.1-onglets-role-sans-acces-paie-0633-ines-b',None)]:
    inv,dec=decisions.charger(nn); fin=decisions.fusionner(inv,dec)[0]; P={p['page']:p for p in inv['pages']}
    if i is None: continue
    e=P[pg]['elements'][i]; print(nn,pg,i,e.get('cle'),fin[pg][i])
    print('   dec', [x for x in dec['elements'] if x['page']==pg and x['index']==i])
    print('   regles', [r for r in dec.get('regles',[]) if isinstance(r,dict) and str(r.get('cible','')).startswith(fin[pg][i].get('cible','zz'))][:2])
