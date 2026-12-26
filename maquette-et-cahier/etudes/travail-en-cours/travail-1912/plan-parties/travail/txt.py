import re,glob,sys
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
pat,mot,av,ap=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
vus=set()
for f in sorted(glob.glob(E+'images-module-*/'+pat+'.html')):
    if '/depart-' in f: continue
    s=open(f,encoding='utf-8').read(); i=s.find('<body'); s=s[i:]; s=re.sub(r'<(style|script)[^>]*>.*?</\1>',' ',s,flags=re.S); s=re.sub(r'<[^>]+>',' ',s); s=re.sub(r'\s+',' ',s)
    for m in list(re.finditer(mot,s))[:3]:
        x=s[max(0,m.start()-av):m.end()+ap]
        if x[:200] in vus: continue
        vus.add(x[:200]); print('##',f[len(E):],'|',x,'\n')
