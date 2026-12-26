import sys,json,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import commun
from bs4 import BeautifulSoup
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/reste-104.json'))
cache={}
for k,x in enumerate(d):
    import os
    f=EC+x['fichier']
    f1=EC+'images-module-1d/images-module-%s-%s.html'%(x['partie'],x['page'])
    if os.path.exists(f1): f=f1
    if f not in cache:
        s=commun.lire_fichier(f)
        soup=BeautifulSoup(commun.corps_seul(s),'lxml')
        cache[f]=(soup,commun.extraire(soup))
    soup,els=cache[f]
    e=els[x['index']]
    el=e['el']
    assert e['libelle']==x['libelle'] or True
    p=el
    while p.parent is not None and len(commun.norm(p.get_text(' ')))<60:
        q=p.parent
        same=[a for a in q.find_all(True) if commun.est_cliquable(a) and commun.libelle(a)==x['libelle']]
        if len(same)>1: break
        p=q
    t=commun.norm(p.get_text(' '))
    # position of label in t
    ann=soup.find('aside',class_='annotation')
    print(k,x['partie'],x['page'],'#',x['index'],x['libelle'],'||',e['libelle']==x['libelle'],'\n   CTX:',t[:320])
