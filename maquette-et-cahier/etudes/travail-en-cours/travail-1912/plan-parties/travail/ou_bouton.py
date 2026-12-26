import re,glob,sys
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
q=re.compile(sys.argv[1]); g=re.compile(sys.argv[2])
for p in sorted(glob.glob(E+'images-module-*/*.html')):
    if '/depart-' in p or not g.search(p): continue
    s=open(p,encoding='utf-8').read(); i=s.find('<body'); s=s[i:]
    o={re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m.group(2))).strip().replace('’',"'") for m in re.finditer(r'<(button|a)\b[^>]{0,2000}>(.{0,1500}?)</\1>',s,re.S)}
    o=[x for x in o if q.search(x)]
    if o: print(p[len(E):],o)
