import sys,json,os
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from decisions import *
nn=sys.argv[1]
inv,dec=charger(nn)
final,err,st=fusionner(inv,dec)
P={p['page']:p for p in inv['pages']}
def elems():
    for n,p in P.items():
        for e in p['elements']:
            yield n,p,e,final[n][e['i']]
if __name__=='__main__':
    mode=sys.argv[2]
    for n,p,e,x in elems():
        if e['zone'] in('menu','entete','note'): continue
        if mode=='dess' and x['action']=='a_dessiner':
            print(n,e['i'],'|',e['libelle'][:40],'|',x['ecran'][:70],'|',x['source'],'|',p['compte'][:25])
        if mode=='proche' and x.get('au_plus_proche'):
            print(n,e['i'],'|',e['libelle'][:30],'->',x['cible'],'|',x['motif'][:100])
