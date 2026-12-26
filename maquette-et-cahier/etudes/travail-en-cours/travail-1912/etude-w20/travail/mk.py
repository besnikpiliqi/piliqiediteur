import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24p')
from lib import *
import os
out=[]
for p,_,_ in PAGES:
    d=os.path.dirname(p); n=os.path.basename(p)[:-5]
    out.append(p)
    for s in SUFFIXES: out.append(d+'/'+n+s)
out.append('donnees-fixes-des-images.md')
open(W+'travail/w24p-a-commiter.txt','w').write('\n'.join(out)+'\n')
print(len(out))
