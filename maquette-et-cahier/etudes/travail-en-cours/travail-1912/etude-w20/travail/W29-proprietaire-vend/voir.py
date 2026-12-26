import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend')
from cherche import *
w=int(sys.argv[1])
for p in sys.argv[2:]:
    r=scan(p)
    if r:
        print('#####',os.path.relpath(p,B))
        for i,ks,n,a,b in r:
            print(i,','.join(ks),'|',n[max(0,a-w):b+w].strip())
