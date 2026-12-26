import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20b')
from lib import *
MOD={
 'clients':('images-module-04/E4.1-clients-exporter-importer-et-statut.html','Clients','catalogue.md l. 23'),
 'factures':('images-module-06/E6.2-factures-nature-et-recherche.html','Factures','documents-de-vente.md l. 116'),
 'paiements':('images-module-06/E6.5-paiements-modes-et-cloture.html','Paiements','paiements-et-avoirs.md l. 14'),
 'clotures':('images-module-06/E6.7-clotures-onglets-et-archives.html','Clôtures de caisse','caisse-et-clotures.md l. 39'),
 'registre':('images-module-06/E6.8-registre-nouveaux-evenements.html','Caisse sécurisée','caisse-et-clotures.md l. 120'),
 'services':('images-module-04/E4.5-services-exporter-importer-et-categories.html','Services','catalogue.md l. 38'),
 'achats':('images-module-05/E5.4-liste-achats.html','Factures d’achat','achats-et-stock.md l. 35'),
 'inventaire':('images-module-05/E5.8-liste-inventaires.html','Inventaire d’ouverture','achats-et-stock.md l. 37'),
 'avoirs':('images-module-06/E6.4-avoirs-nature.html','Avoirs','paiements-et-avoirs.md l. 14'),
}
# cibles des boutons de gestes (pages existantes de la maquette)
CIBLE={
 'Nouveau client':'04:E4.2-creer-client-entite-publique',
 'Nouveau service':'04:E4.6-nouveau-service-ou-taxe',
 'Nouvelle facture d’achat':'04:E4.11-nouvelle-facture-d-achat-fournisseur',
 'Nouvel avoir':'06:E6.10-avoir-apercu-de-l-imputation',
 'Clôturer la journée':'06:F6.15-cloturer-la-journee-confirmation',
 'Afficher':'05:E5.8-fiche-inventaire',
 'Importer des clients':'19:E19.11-clients-fichier',
 'Importer des services':'04:N4.7-importer-des-services-apercu',
 'Archives':'06:E6.7-clotures-onglets-et-archives',
 'Nouvelle facture':'06:E6.2-factures-nature-et-recherche',
 'Nouveau paiement':'06:E6.5-paiements-modes-et-cloture',
 'Nouvel inventaire d’ouverture':'affichage',
}
def retirer_bouton(m,libelle):
    """retire un bouton (et son enveloppe .ajout--inline vide) portant ce libellé"""
    pat=re.compile(r'(<div class="ajout ajout--inline"[^>]*>)?<button\b[^>]*>(?:(?!</button>).)*?%s(?:<kbd[^>]*>[^<]*</kbd>)?</button>(?(1)</div>)'%re.escape(libelle),re.S)
    assert pat.search(m),'bouton absent '+libelle
    return pat.sub('',m,count=1)

def liens_main(nom,m):
    vus=set()
    for t in re.finditer(r'<(button|a|select|input)\b([^>]*)>(.*?)(?=</\1>|<(?:button|a|select|input)\b|$)',m,re.S):
        tag,attrs,inner=t.groups()
        if 'type="hidden"' in attrs: continue
        lab=re.search(r'aria-label="([^"]*)"',attrs)
        k=re.search(r'<span class="(?:k|l)">(.*?)</span>',inner,re.S)
        txt=re.sub(r'<[^>]+>','',re.sub(r'<svg.*?</svg>','',inner,flags=re.S)).strip()
        txt=re.sub(r'N$','',txt) if 'rf-kbd' in inner else txt
        libelle=(re.sub('<[^>]+>','',k.group(1)).strip() if k else (lab.group(1) if lab else txt))
        if tag=='button' and 'rf-kbd' in inner:
            libelle=re.sub(r'<[^>]+>','',re.sub(r'<kbd.*?</kbd>','',inner,flags=re.S)).strip()
        if tag=='button' and not k and lab is None: libelle=re.sub(r'\s+',' ',libelle)
        libelle=libelle.strip()
        if not libelle: continue
        if tag in('select','input'): libelle=lab.group(1) if lab else libelle
        if tag=='select' and not lab: continue
        c=CIBLE.get(libelle,'affichage') if tag in('button','a') else 'affichage'
        if (nom,libelle) in vus: continue
        vus.add((nom,libelle)); lien(nom,libelle,c)

def construire(id_,cle,nav,compte,role,retraits,ajouts,titre_court,coord=None):
    e=ecran(id_); d=e['depart']; nomp=e['page_nouvelle']
    modele,h1,regle=MOD[cle] if cle in MOD else (None,None,None)
    p=Page(d['chemin'])
    p.titre('%s · %s'%(titre_court,compte))
    p.retirer_pop().nettoyer().css_marque()
    mp=Page(modele); mp.nettoyer()
    p.css_manquant(modele,'w20b-css-'+cle)
    m=main_de(mp.s)
    m=re.sub(r'(<details class="menu-gestes") open=""',r'\1',m)
    for r in retraits: m=retirer_bouton(m,r)
    interne=re.search(r'<main\b[^>]*>(.*)</main>',m,re.S).group(1)
    interne=re.sub(r'(<input[^>]*aria-label="Rechercher[^"]*"[^>]*?) value="[^"]*"',r'\1 value=""',interne)
    p.main_remplacer(interne)
    p.nav_on(nav)
    p.bande([li_nouveau('« %s » du panneau de l’établissement, vue par %s'%(h1,compte+', '+role),'la liste de l’établissement de la session, avec les gestes que ce compte a','ecrans.md l. 73')]+ajouts(regle))
    p.ecrire(e['dossier'],nomp)
    liens_main(nomp,interne)
    return nomp

R73='ecrans.md l. 73'
def aj_base(compte,h1,extra):
    def f(regle):
        return [li_ajout('même écran que pour le responsable de l’établissement : le menu de %s est celui de l’établissement de la session, et la liste en est lue sans rien montrer d’un autre établissement'%compte,R73)]+extra(regle)
    return f
def rien(regle): return []
