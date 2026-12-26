import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
DEP='images-module-1d/images-module-07-F7.5-fiche-devis-sans-autorisation.html'
MENU={'Tableau de bord':'E244','Clients':'E245','Factures':'E246','Avoirs':'E247','Factures et devis':'E248','Relances':'E249'}
def base(titre_,entree):
    s=lire(DEP)
    s=titre(s,titre_); s=strip_marques(s); s=marque_css(s)
    s=rempl(s,'title="H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux">CM','title="C. Morel · Observateur de l’établissement Montreuil · Croix-de-Chavaux">CM')
    s=allumer(s,entree)
    return s
def main_de(p):
    s=lire(p)
    return re.search(r'<main class="main" id="main">(.*?)</main>',s,re.S).group(1)
def lecture_seule(m):
    m=strip_marques(m)
    m=re.sub(r' ?class="ajout--(?:sans-marge|inline)"','',m)
    m=re.sub(r'<div class="acts">.*?</header>','</header>',m,count=1,flags=re.S)
    m=re.sub(r'<th class="cx-ck">.*?</th>','',m,flags=re.S)
    m=re.sub(r'<td class="cx-ck">.*?</td>','',m,flags=re.S)
    m=re.sub(r'<button aria-label="Modifier [^"]*"[^>]*>.*?</button>','',m,flags=re.S)
    m=re.sub(r'<button aria-haspopup="true" aria-label="Autres actions[^"]*"[^>]*>.*?</button>','',m,flags=re.S)
    return m
def liens_menu(nom_,entree):
    for lib_,i in MENU.items():
        if lib_!=entree:
            lien(nom_,lib_,'07:'+nom(i))
def fin(I,s,entree,items):
    s=bande(s,items)
    ecrire(dos(I),nom(I),s)
    liens_menu(nom(I),entree)
