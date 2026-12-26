import sys,re,html,os
B='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def src(p):
    n=p.split('-')[0]
    f=B+'images-module-1d/images-module-05-'+p+'.html'
    if not os.path.exists(f): f=B+'images-module-05/'+p+'.html'
    return f
def text(p):
    t=open(src(p)).read()
    m=re.search(r'<main.*?</main>',t,re.S) or re.search(r'<div class="shell".*',t,re.S)
    t=m.group(0)
    t=re.sub(r'<(script|style)[^>]*>.*?</\1>','',t,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t)
    t=html.unescape(t)
    return re.sub(r'\s+',' ',t)
if __name__=='__main__':
    for p in sys.argv[2:]:
        print('==',p); print(text(p)[:int(sys.argv[1])])
