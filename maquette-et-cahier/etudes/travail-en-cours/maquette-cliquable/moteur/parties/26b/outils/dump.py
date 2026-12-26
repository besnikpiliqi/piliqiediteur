import sys,json,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import commun
from bs4 import BeautifulSoup
nn='26b'
d=json.load(open('../inventaire.json'))
pg=commun.galerie(nn)
src,_=commun.sources(nn,pg[1])
cle=sys.argv[1]
lim=int(sys.argv[2]) if len(sys.argv)>2 else 200
def k(e):
    return e['zone']+'|'+commun.norm(re.sub(r'\d+','',e['libelle'])).lower()+'|'+(e.get('data_a') or '')
for p in d['pages']:
    els=[e for e in p['elements'] if e['zone']=='contenu' and k(e)==cle]
    if not els: continue
    soup=BeautifulSoup(commun.corps_seul(commun.lire_fichier(src[p['page']][1])),'html.parser')
    ex=commun.extraire(soup)
    print('##',p['page'],'|',p['compte'][:20])
    for e in els:
        node=ex[e['i']]['el']
        for _ in range(5):
            if node.parent is None or node.parent.name in('body','main'): break
            node=node.parent
            t=commun.norm(node.get_text(' '))
            if len(t)>40 and node is not ex[e['i']]['el']: break
        print(' ',e['i'],'<-',commun.norm(node.get_text(' '))[:lim])
