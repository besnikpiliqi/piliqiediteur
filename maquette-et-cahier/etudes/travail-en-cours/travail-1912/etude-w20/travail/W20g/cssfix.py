import re,sys
sys.path.insert(0,'.')
from lib import *
SOURCES=['images-module-13/R13.2-accueil-chef-de-mission.html','images-module-13/R13.3-dossiers-proprietaire.html','images-module-13/R13.3-dossiers-membre.html',
 'images-module-13/R13.4-membres-vue-membre.html','images-module-13/R13.4-equipes-des-dossiers.html','images-module-13/R13.5-identite-du-cabinet-membre.html',
 'images-module-13/N13.2-dossier-sans-signataire-membre.html','images-module-13/R13.3-dossier-lien-termine.html','images-module-13/R13.3-dossier-equipe-proposee.html',
 'images-module-16/N16.1-demande-lien-dr-k-refusee.html','images-module-1d/images-module-13-E13.1-liaison-et-partage-cabinet-lie.html',
 'images-module-1d/images-module-13-E13.2-cabinet-comptable-cabinet-lie-verifie.html','images-module-24/N24.1-retrait-invitation-envoyee-cabinet-confirmation.html',
 'images-module-13/N13.1-declarer-la-qualite.html']
def css_de(s):
    return '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
def decouper(css):
    """liste de (media, selecteur, texte) ; les @media sont ouverts d'un niveau"""
    out=[]; i=0; n=len(css)
    def bloc(i):
        j=css.index('{',i); d=1; k=j+1
        while d:
            c=css[k]
            if c=='{': d+=1
            elif c=='}': d-=1
            k+=1
        return j,k
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
    n=len(css)
    while i<n:
        if css[i].isspace(): i+=1; continue
        j,k=bloc(i)
        sel=css[i:j].strip()
        if sel.startswith('@media') or sel.startswith('@supports'):
            inner=css[j+1:k-1]
            for (_,s2,t2) in decouper(inner): out.append((sel,s2,t2))
        else: out.append((None,sel,css[i:k].strip()))
        i=k
    return out
def fusion(dest,srcs,filtre=None):
    cd=decouper(css_de(dest)); cles={(m,s) for m,s,_ in cd}
    ajout={}
    for src in srcs:
        for m,s,t in decouper(css_de(src)):
            if (m,s) in cles: continue
            if filtre and not re.search(filtre,s): continue
            cles.add((m,s)); ajout.setdefault(m,[]).append(t)
    if not ajout: return dest,0
    txt=''
    for m,ts in ajout.items():
        txt+= ''.join(ts) if m is None else m+'{'+''.join(ts)+'}'
    i=dest.rfind('</style>',0,dest.find('</head>'))
    return dest[:i]+txt+dest[i:],sum(len(v) for v in ajout.values())
MAP=[('page-dossiers-vue',['images-module-13/R13.3-dossiers-membre.html','images-module-13/R13.3-dossiers-proprietaire.html']),
 ('page-membres-equipes',['images-module-13/R13.4-membres-vue-membre.html','images-module-13/R13.4-equipes-des-dossiers.html']),
 ('page-identite-cabinet',['images-module-13/R13.5-identite-du-cabinet-membre.html']),
 ('page-0702',['images-module-13/N13.2-dossier-sans-signataire-membre.html']),
 ('page-0731',['images-module-13/R13.3-dossier-lien-termine.html']),
 ('page-accueil',['images-module-13/R13.2-accueil-chef-de-mission.html']),
 ('page-liaison-partage',['images-module-1d/images-module-13-E13.1-liaison-et-partage-cabinet-lie.html']),
 ('page-cabinet-comptable-vue-jm',['images-module-1d/images-module-13-E13.2-cabinet-comptable-cabinet-lie-verifie.html']),
 ('dossier-dr-k-apres-acceptation',['images-module-13/R13.3-dossier-equipe-proposee.html']),
 ('dossier-dr-k-apres-refus',['images-module-16/N16.1-demande-lien-dr-k-refusee.html']),
 ('retrait-invitation-envoyee',['images-module-24/N24.1-retrait-invitation-envoyee-cabinet-confirmation.html'],r'p21|p24|liste-donnees')]
if __name__=='__main__':
    for p in open('pages.txt').read().split('\n'):
        for cle,src,*fl in MAP:
            if cle in p:
                f=EC+'images-module-13/'+p+'.html'
                s=open(f,encoding='utf-8').read()
                s2,n=fusion(s,[lire(x) for x in src],fl[0] if fl else None)
                if n: open(f,'w',encoding='utf-8').write(s2)
                print(p[:60],n)
