import sys,re
sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25/agent-B")
from voir import *
nn,page,mot=sys.argv[1],sys.argv[2],sys.argv[3]
n=int(sys.argv[4]) if len(sys.argv)>4 else 1800
f=fichier(nn,page); s=open(f,encoding='utf8').read()
m=re.search(r'<aside class="annotation".*?</aside>',s,flags=re.S); print('ANNOT',txt(m.group(0))[:1200] if m else '')
i=s.rfind(mot)
t=re.sub(r'<(a|button)\b[^>]*>(.*?)</\1>',lambda m:' [['+re.sub(r'<[^>]+>','',m.group(2)).strip()+']] ',s[max(0,i-6000):i+300],flags=re.S)
print(txt(t)[-n:])
