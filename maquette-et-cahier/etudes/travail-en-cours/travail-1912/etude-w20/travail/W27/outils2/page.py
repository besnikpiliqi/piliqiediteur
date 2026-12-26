import json,sys,re
T=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils/textes.json'))
deb=sys.argv[1]; lim=int(sys.argv[2])
for p in sys.argv[3:]:
    t=T[p]
    k=t.find(deb) if deb else 0
    if k<0: k=0
    s=t[k:k+lim]
    # couper les annotations
    a=s.find('Annotation de maquette')
    if a>0: s=s[:a]
    print('=====',p); print(re.sub(r'\n',' | ',s))
