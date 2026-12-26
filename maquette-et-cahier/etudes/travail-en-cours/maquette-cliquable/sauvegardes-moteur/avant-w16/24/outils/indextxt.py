import json,os,re,pickle
from bs4 import BeautifulSoup
B='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
g=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/_global.json'))
out={}
for k,v in g.items():
    if k.startswith('24:'): continue
    part,page=k.split(':',1)
    f1='%s/images-module-1d/images-module-%s-%s.html'%(B,part,page)
    f0='%s/images-module-%s/%s.html'%(B,part,page)
    f=f1 if os.path.exists(f1) else f0
    try: s=BeautifulSoup(open(f,encoding='utf8').read(),'lxml')
    except Exception: continue
    for t in s(['style','script']): t.decompose()
    for t in s.select('nav.side,header.top'): t.decompose()
    for t in s.select('aside'): t.decompose()
    out[k]=' '.join(s.get_text(' ',strip=True).split())
pickle.dump(out,open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/24/outils/_txt.pkl','wb'))
print(len(out))
