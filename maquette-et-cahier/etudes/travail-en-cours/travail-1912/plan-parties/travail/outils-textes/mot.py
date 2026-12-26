import sys,re,glob,os
from concurrent.futures import ProcessPoolExecutor
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'; M=sys.argv[1]
def un(f):
    t=open(f,encoding='utf-8',errors='ignore').read(); i=t.find('</head>'); return f[len(E):],[t[max(0,m.start()-60):m.end()+50].replace('\n',' ') for m in re.finditer(re.escape(M),t[i:] and t) if m.start()>i]
if __name__=='__main__':
    F=glob.glob(E+'images-module-*/*.html')
    with ProcessPoolExecutor(4) as ex:
        for f,l in ex.map(un,F,chunksize=40):
            if l: print(f,len(l),'|',l[0])
