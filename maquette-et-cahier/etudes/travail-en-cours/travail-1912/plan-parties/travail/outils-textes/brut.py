import re,sys,glob
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
p,rx,av,ap=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); n=int(sys.argv[5]) if len(sys.argv)>5 else 1
t=open(glob.glob(E+p)[0],encoding='utf8').read(); b=t[t.find('<body'):]
for m in list(re.finditer(rx,b))[:n]: print('…',re.sub(r'<svg.*?</svg>','{S}',b[max(0,m.start()-av):m.end()+ap],flags=re.S),'\n')
