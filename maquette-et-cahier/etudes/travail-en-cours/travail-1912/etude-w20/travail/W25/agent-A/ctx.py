import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25/agent-A')
from voir import fichier
nn,pg,i=sys.argv[1],sys.argv[2],int(sys.argv[3])
w=int(sys.argv[4]) if len(sys.argv)>4 else 600
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I
f=fichier(nn,pg)
t=open(f,encoding='utf8').read()
# retrouver le bouton : n-ième élément interactif ; on cherche par libellé et position approximative via I
e=I.P(nn).pages[pg]['elements'][i]
lib=e['libelle']
# occurrences du libellé
ms=[m.start() for m in re.finditer(re.escape(lib.split('  ')[0][:40]),t)]
print(f, 'occurrences',len(ms))
# rang parmi éléments du même libellé
rang=sum(1 for x in I.P(nn).pages[pg]['elements'][:i] if x['libelle']==lib)
k=ms[min(rang,len(ms)-1)] if ms else 0
seg=t[max(0,k-w):k+w//2]
seg=re.sub(r'<svg.*?</svg>','',seg,flags=re.S)
print(seg)
