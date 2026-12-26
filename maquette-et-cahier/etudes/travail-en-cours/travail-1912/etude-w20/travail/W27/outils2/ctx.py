import json,re,sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils2')
from corps import corps
pat=re.compile(sys.argv[1],re.I); n=int(sys.argv[2])
for p in sys.argv[3:]:
    s=corps(p).replace('\n',' | ')
    out=[]
    for m in pat.finditer(s):
        out.append(s[max(0,m.start()-n):m.end()+n])
    print('##',p,len(out)); 
    for o in out[:8]: print('  -',o)
