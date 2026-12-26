import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25/agent-A')
from voir import fichier
nn,pg,i=sys.argv[1],sys.argv[2],int(sys.argv[3])
w=int(sys.argv[4]) if len(sys.argv)>4 else 600
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I
f=fichier(nn,pg)
t=open(f,encoding='utf8').read()
t=t[t.rfind('<main'):] if '<main' in t else t
t=re.sub(r'<svg.*?</svg>','',t,flags=re.S)
e=I.P(nn).pages[pg]['elements'][i]
lib=e['libelle']
rang=sum(1 for x in I.P(nn).pages[pg]['elements'][:i] if x['libelle']==lib)
ms=[m.start() for m in re.finditer(re.escape(lib[:40]),t)]
k=ms[min(rang,len(ms)-1)] if ms else 0
seg=t[max(0,k-w):k+w]
seg=seg.replace(lib[:40],'«««'+lib[:40]+'»»»',1) if False else seg
seg=re.sub(r'<[^>]*>',' | ',seg)
print(re.sub(r'(\s*\|\s*)+',' | ',seg))
