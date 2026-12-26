"""python3 -I cherche_texte.py "<motif>"… : pages de la maquette dont le texte visible contient le motif."""
import re,glob,sys,html
from multiprocessing import Pool
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'; Q=[re.compile(a,re.I) for a in sys.argv[1:]]
def t(p):
    s=open(p,encoding='utf-8').read(); i=s.find('<body'); s=s[i:] if i>0 else s
    s=re.sub(r'<script\b.*?</script>|<style\b.*?</style>|<svg\b.*?</svg>',' ',s,flags=re.S); s=html.unescape(re.sub(r'<[^>]{0,3000}>',' ',s)); s=re.sub(r'[\s\u00a0\u202f]+',' ',s).replace('’',"'")
    return p[len(E):],[(k,s[max(0,m.start()-90):m.end()+90]) for k,q in enumerate(Q) for m in [q.search(s)] if m]
if __name__=='__main__':
    P=[p for p in glob.glob(E+'images-module-*/*.html') if '/depart-' not in p]
    with Pool(8) as w: R=w.map(t,P,chunksize=40)
    for k,q in enumerate(Q):
        L=[(p,x) for p,l in R for j,x in l if j==k]; print('===',q.pattern,len(L))
        for p,x in L[:int(__import__('os').environ.get('N','14'))]: print(p,'|',x)
