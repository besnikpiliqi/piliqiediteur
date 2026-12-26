import sys,re,os,html
B='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def src(p):
    a=B+'images-module-1d/images-module-07-%s.html'%p
    return a if os.path.exists(a) else B+'images-module-07/%s.html'%p
def texte(p,n=900):
    t=open(src(p),encoding='utf-8').read()
    m=re.search(r'<main.*?</main>',t,re.S)
    t=m.group(0) if m else t
    t=re.sub(r'<(script|style).*?</\1>','',t,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t)
    t=re.sub(r'\s+',' ',t)
    return t[:n]
if __name__=='__main__':
    for p in sys.argv[2:]:
        print('##',p); print(texte(p,int(sys.argv[1])))
