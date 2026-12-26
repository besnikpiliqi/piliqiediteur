#!/bin/bash
# captures des pages de captures.txt, par paquets de 12, quatre à la fois
export LC_ALL=C.UTF-8
R=/tmp/claude-0/s/776445562285/scratchpad; cd $R/maquette/maquette-et-cahier/en-cours
python3 -I - <<'P'
from collections import defaultdict
d=defaultdict(list)
for l in open('/dev/shm/ed/captures.txt'):
    f,n=l.strip().rsplit('/',1); d[f].append(n[:-5])
i=0
with open('/dev/shm/ed/paquets.txt','w') as o:
    for f,v in sorted(d.items()):
        for k in range(0,len(v),12): i+=1; o.write(' '.join(['ECH-T%02d'%i,f]+v[k:k+12])+'\n')
P
xargs -P 4 -L 1 bash $R/dessin-1d/outils/cap-lot.sh < /dev/shm/ed/paquets.txt > /dev/shm/ed/cap.log 2>&1
echo fini; tail -2 /dev/shm/ed/cap.log
