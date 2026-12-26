"""Retraits de la vague C : pages retirées vers retires/vague-c/, puis index_gen.py refait les index.
usage : python3 -I retirer.py --essai | --faire"""
import csv,glob,os,re,shutil,sys
from multiprocessing import Pool
R='/tmp/claude-0/s/776445562285/scratchpad/'; E=R+'maquette/maquette-et-cahier/en-cours/'; EV=R+'etude-w20/travail/ecrans-vagues/'; OUT=R+'retires/vague-c/'
SF=('clair-1280','clair-390','sombre-1280','sombre-390')
faire='--faire' in sys.argv
def pages():
    L=set()
    for r in csv.DictReader(open(EV+'vague-c-table.tsv',encoding='utf-8'),delimiter='\t'):
        if r['sorte']!='retirer': continue
        for p in [r['page_vivante']]+re.split(r'[ ;|,]+',r.get('variantes_a_corriger') or ''):
            p=p.strip().removesuffix('.html')
            if p: L.add(p)
    X=['images-module-13/R13.1-accueil-proprietaire','images-module-1d/images-module-13-R13.1-accueil-proprietaire','images-module-13/R13.3-dossiers-proprietaire','images-module-14/R14.3-stock-et-occasions-retire','images-module-21/F21.1-198-livre-de-police-completer-la-piece-d-identite','images-module-15/R15.1-echanges-consultation']
    L|=set(X)
    for p in glob.glob(E+'images-module-22/*.html'):
        n=os.path.basename(p)[:-5]
        if re.match(r'(E22\.|EM22|N22\.|R22\.)',n): L.add('images-module-22/'+n)
    return {p for p in L if os.path.exists(E+p+'.html') and not os.path.basename(p).startswith('depart-')}
def liens(p):
    s=open(p,encoding='utf-8',errors='ignore').read(); d=os.path.dirname(p)
    return p,{os.path.relpath(os.path.join(d,h),E)[:-5] for h in re.findall(r'href="([^"#?:]+\.html)',s)}
if __name__=='__main__':
    L=pages(); print('à retirer :',len(L))
    V=[p for p in glob.glob(E+'images-module-*/*.html') if os.path.relpath(p,E)[:-5] not in L and not p.endswith('/index.html') and '/depart-' not in p]
    with Pool(8) as P: R_=P.map(liens,V,chunksize=40)
    m=[(os.path.relpath(p,E),sorted(l&L)) for p,l in R_ if l&L]; print('pages vivantes qui citent une page retirée :',len(m)); [print('  ',a,b[:3]) for a,b in m[:20]]
    n=0
    for p in sorted(L):
        for f in [E+p+'.html']+[E+p+'-'+x+'.webp' for x in SF]:
            if os.path.exists(f):
                n+=1
                if faire: d=OUT+os.path.relpath(f,E); os.makedirs(os.path.dirname(d),exist_ok=True); shutil.move(f,d)
    print('fichiers',"déplacés" if faire else "à déplacer",n)
