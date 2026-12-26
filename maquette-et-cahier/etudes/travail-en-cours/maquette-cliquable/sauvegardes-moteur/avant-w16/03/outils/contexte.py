import sys,os,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import commun
from bs4 import BeautifulSoup
page=sys.argv[1]
src,_=commun.sources('03',[{'page':page}])
chemin=src[page][1]
soup=BeautifulSoup(commun.lire_fichier(chemin),'html.parser')
els=commun.extraire(soup)
for t in soup(['script','style']): t.decompose()
for e in els:
    if e['zone'] in('entete','menu'): continue
    el=e['el']
    el.insert_before('⟦%d:%s⟧'%(e['index'],e['libelle'][:30]))
corps=soup.body
# enlever menu et note
for n in corps.select('nav.side, header.top'): n.decompose()
for n in list(corps.find_all(True)):
    if n.decomposed if hasattr(n,'decomposed') else False: continue
txt=commun.norm(corps.get_text(' '))
i=txt.find('⟦')
if i>0: txt=txt[i:]
mx=int(sys.argv[2]) if len(sys.argv)>2 else 2500
print(txt[:mx])
