import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25/agent-B")
import sys,re
from voir import *
nn,page=sys.argv[1],sys.argv[2]
f=fichier(nn,page); s=open(f,encoding='utf8').read()
m=re.search(r'<main.*?</main>',s,flags=re.S)
t=m.group(0) if m else s
# mark buttons
t=re.sub(r'<(a|button)\b[^>]*>(.*?)</\1>',lambda m:' [['+re.sub(r'<[^>]+>','',m.group(2)).strip()+']] ',t,flags=re.S)
t=txt(t)
n=int(sys.argv[3]) if len(sys.argv)>3 else 3500
print(t[:n])
