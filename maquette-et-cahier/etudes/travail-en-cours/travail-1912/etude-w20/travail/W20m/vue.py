import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
# usage: vue.py chemin [debut fin]
s=lire(sys.argv[1]); s=lite(s)
s=re.sub(r'<svg.*?</svg>','<svg/>',s,flags=re.S)
a=int(sys.argv[2]) if len(sys.argv)>2 else 0
b=int(sys.argv[3]) if len(sys.argv)>3 else len(s)
print(len(s)); print(s[a:b])
