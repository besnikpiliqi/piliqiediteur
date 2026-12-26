"""Pages remplacées par une page plus récente : liens menés à la remplaçante, puis pages vers retires/v25/. --faire pour écrire."""
import glob,json,os,re,shutil,sys
from multiprocessing import Pool
R='/tmp/claude-0/s/776445562285/scratchpad/'; E=R+'maquette/maquette-et-cahier/en-cours/'; OUT=R+'retires/v25/'
M=json.load(open(R+'plan-parties/outils/dossiers-ecrans/anciennes.json',encoding='utf-8'))
V='site-public/SP10-aide-et-contact.html'
for a,b in (('images-module-21/E21.5-n13-aide-et-contact-exercer-mes-droits',V),('images-module-25/E25.5-aide-et-contact-demande',V),('images-module-2b/N13-aide-et-contact-recuperation',V),('images-module-21/E21.6-n10-politique-de-confidentialite-donnees-personnelles','images-module-2b/N10-politique-de-confidentialite.html')): M[a+'.html']=b
while any(v in M for v in M.values()): M={k:M.get(v,v) for k,v in M.items()}
faire='--faire' in sys.argv
def f(p):
    s=open(p,encoding='utf-8',errors='surrogateescape').read(); d=os.path.dirname(p); n=[]
    def g(m):
        c=os.path.relpath(os.path.normpath(os.path.join(d,m[2])),E)
        if c in M: n.append(c); return m[1]+os.path.relpath(E+M[c],d)+'"'
        return m[0]
    t=re.sub(r'(href=")([^"#?:]+\.html)(?:#[^"]*)?"',g,s)
    if n and faire: open(p,'w',encoding='utf-8',errors='surrogateescape').write(t)
    return os.path.relpath(p,E),n
if __name__=='__main__':
    print(len(M),'pages ; absentes',[k for k in M if not os.path.exists(E+k)],'; remplaçantes absentes',[v for v in M.values() if not os.path.exists(E+v)])
    P=[p for p in glob.glob(E+'images-module-*/*.html')+glob.glob(E+'site-public/*.html') if os.path.relpath(p,E) not in M and '/depart-' not in p and not p.endswith('/index.html')]
    with Pool(8) as k: X=[x for x in k.map(f,P,chunksize=40) if x[1]]
    print(len(X),'pages avec un lien,',sum(len(x[1]) for x in X),'liens',X[:4]); n=0
    if faire:
        for p in M:
            for g in [E+p]+[E+p[:-5]+'-'+x+'.webp' for x in ('clair-1280','clair-390','sombre-1280','sombre-390')]:
                if os.path.exists(g): n+=1; o=OUT+os.path.relpath(g,E); os.makedirs(os.path.dirname(o),exist_ok=True); shutil.move(g,o)
        print(n,'fichiers mis de côté'); json.dump(M,open(R+'plan-parties/outils/dossiers-ecrans/remplacees-v25.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
