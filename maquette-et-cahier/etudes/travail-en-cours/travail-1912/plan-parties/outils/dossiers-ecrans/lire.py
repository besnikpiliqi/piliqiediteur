"""Lit chaque écran en vigueur : partie, titre et phrase de l'index, espace affiché en haut de la page. Écrit lus.tsv."""
import csv,glob,html,os,re
from concurrent.futures import ProcessPoolExecutor
R='/tmp/claude-0/s/776445562285/scratchpad/'; E=R+'maquette/maquette-et-cahier/en-cours/'; ICI=R+'dossiers-ecrans/'
net=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]*>','',s or ''))).strip()
def index():
    d={}
    for f in glob.glob(E+'images-module-*/index.html'):
        dos=os.path.basename(os.path.dirname(f)); t=open(f,encoding='utf-8').read()
        for s in re.findall(r'<section class="ecran".*?</section>',t,re.S):
            a=re.search(r'href="([^"]+\.html)"',s)
            if not a: continue
            h=re.search(r'<h3>(.*?)</h3>',s,re.S); p=re.search(r'</div><p>(.*?)<a href',s,re.S)
            d[os.path.normpath(os.path.join(dos,a.group(1)))]=(net(h and h.group(1)),net(p and p.group(1)))
    return d
def page(c):
    t=open(E+c,encoding='utf-8').read(); i=t.find('<body'); b=t[i:]
    m=re.search(r'class="bctx"[^>]*>(.*?)</span>',b,re.S); sp=re.search(r'<body[^>]*data-sp="([^"]*)"',b); w=re.search(r'class="who-t"[^>]*>(.*?)</span>',b,re.S)
    an=re.search(r'<aside class="annotation".*?</aside>',b,re.S); h1=re.search(r'<h1[^>]*>(.*?)</h1>',b,re.S); on=re.search(r'class="ni on"[^>]*>.*?<span class="nl">(.*?)</span>',b,re.S)
    return [sp.group(1) if sp else '',net(m and m.group(1)),re.sub(r'\s*\|\s*',' · ',html.unescape(re.sub(r'<[^>]*>','|',w.group(1)))).strip(' ·') if w else '',net(h1 and h1.group(1)),net(on and on.group(1)),net(an and an.group(0))]
if __name__=='__main__':
    r=list(csv.DictReader(open(R+'plan-parties/donnees/ecrans-des-parties.tsv',encoding='utf-8'),delimiter='\t')); ix=index()
    with ProcessPoolExecutor(4) as ex: v=list(ex.map(page,[x['chemin'] for x in r],chunksize=50))
    w=csv.writer(open(ICI+'lus.tsv','w',encoding='utf-8',newline=''),delimiter='\t',lineterminator='\n')
    w.writerow(['chemin','partie','code','titre','phrase','sp','espace','qui','h1','menu','annotation'])
    for x,p in zip(r,v):
        t,ph=ix.get(x['chemin'],(x['titre'],'')); w.writerow([x['chemin'],x['partie'],x['code'],t or x['titre'],ph]+p)
    print(len(r),'lus')
