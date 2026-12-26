"""Pages qu'aucun index ne liste, et leurs pages à part de images-module-1d : vers retires/vague-c/. --essai | --faire"""
import glob,os,re,shutil,sys
from multiprocessing import Pool
R='/tmp/claude-0/s/776445562285/scratchpad/'; E=R+'maquette/maquette-et-cahier/en-cours/'; OUT=R+'retires/vague-c/'
L=set()
for d in sorted(glob.glob(E+'images-module-*')):
    if d.endswith('-1d'): continue
    ids=set(re.findall(r'<section class="ecran" id="([^"]+)"',open(d+'/index.html',encoding='utf-8').read()))
    L|={os.path.basename(d)+'/'+os.path.basename(p)[:-5] for p in glob.glob(d+'/*.html') if not os.path.basename(p).startswith(('index','depart-')) and os.path.basename(p)[:-5] not in ids}
for p in glob.glob(E+'images-module-1d/images-module-*.html'):
    n=os.path.basename(p)[:-5]; m=re.match(r'images-module-(\d+[a-z]?(?:-exemples)?)-(.*)',n)
    if m and ('images-module-%s/%s'%(m[1],m[2]) in L or os.path.exists(OUT+'images-module-%s/%s.html'%(m[1],m[2])) or re.search(r'api-et-webhooks|jeton',m[2])): L.add('images-module-1d/'+n)
def f(p):
    s=open(p,encoding='utf-8',errors='ignore').read(); d=os.path.dirname(p)
    return os.path.relpath(p,E),{os.path.relpath(os.path.join(d,h),E)[:-5] for h in re.findall(r'href="([^"#?:]+\.html)',s)}&L
if __name__=='__main__':
    V=[p for p in glob.glob(E+'images-module-*/*.html') if os.path.relpath(p,E)[:-5] not in L and '/depart-' not in p]
    with Pool(8) as P: X=[x for x in P.map(f,V,chunksize=40) if x[1]]
    print(len(L),'pages ; liens vers elles :',X[:10]); n=0
    if '--faire' in sys.argv and not X:
        for p in sorted(L):
            for g in [E+p+'.html']+[E+p+'-'+x+'.webp' for x in ('clair-1280','clair-390','sombre-1280','sombre-390')]:
                if os.path.exists(g): n+=1; o=OUT+os.path.relpath(g,E); os.makedirs(os.path.dirname(o),exist_ok=True); shutil.move(g,o)
        print(n,'fichiers déplacés')
