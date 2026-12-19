import re, os, json
from bs4 import BeautifulSoup
BASE='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
D23=BASE+'/images-module-23'; D1D=BASE+'/images-module-1d'
RETIRED=['N23.1-compte-poste-reconnu','N23.1-compte-societe-suspendue','N23.1-versements','N23.2-notifications','N23.2-notifications-vide','N23.6-fenetre-brancher-le-compte','N23.6-fenetre-brancher-titulaire-refuse','N23.6-fenetre-changer-le-secret','N23.6-fenetre-couper-le-compte','N23.6-fenetre-double-authentification']
def sources():
    out={}
    for f in sorted(os.listdir(D23)):
        if not f.endswith('.html') or f.startswith('depart-') or f=='index.html': continue
        n=f[:-5]
        p=D1D+'/images-module-23-'+f
        out[n]=('part',p) if os.path.exists(p) else ('orig',D23+'/'+f)
    return out
def gallery():
    s=open(D23+'/index.html',encoding='utf8').read()
    soup=BeautifulSoup(s,'html.parser')
    meta={}
    grp=None
    for el in soup.find_all(['h3','section']):
        if el.name=='h3' and el.get('id','').startswith('sec-'):
            grp=el.get_text(' ',strip=True)
        elif el.name=='section' and 'ecran' in (el.get('class') or []):
            n=el.get('id')
            t=el.find('h3').get_text(' ',strip=True)
            p=el.find('p')
            d=p.get_text(' ',strip=True).replace('Ouvrir la page','').strip() if p else ''
            et=el.find('span',class_='etiquette')
            meta[n]=dict(title=t,desc=d,group=grp,kind=et.get_text(strip=True) if et else '')
    return meta
if __name__=='__main__':
    S=sources(); G=gallery()
    print(len(S),len(G))
    for n in S:
        if n not in G: print('NOT IN GALLERY',n)
    for n in G:
        if n not in S: print('GALLERY ONLY',n)
    for n in RETIRED: print(n, n in S, n in G)
