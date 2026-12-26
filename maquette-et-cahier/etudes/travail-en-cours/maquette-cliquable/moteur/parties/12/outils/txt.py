import re,sys,os,html
base='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def src(p):
    f=base+'images-module-1d/images-module-12-%s.html'%p
    if os.path.exists(f): return f
    return base+'images-module-12/%s.html'%p
def txt(p):
    t=open(src(p),encoding='utf-8').read()
    t=re.sub(r'<(script|style)[^>]*>.*?</\1>','',t,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t)
    return re.sub(r'\s+',' ',html.unescape(t))
if __name__=='__main__':
    for p in sys.argv[2:]:
        t=txt(p)
        print(p,[m for m in re.findall(sys.argv[1],t)][:12])
