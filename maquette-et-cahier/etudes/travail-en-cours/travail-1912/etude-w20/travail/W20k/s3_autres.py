import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20k')
from lib import *
DOS='images-module-06'
# ---------------- E107 : liste des modèles répétés ----------------
def e107():
    nom='N6.2-liste-modeles-factures-repetees'
    s=fiche_base('images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html','Modèles répétés')
    mod=nettoyer(lire('images-module-06/N6.13-modeles-repetes.html'))
    s=remplace_main(s,main_de(mod)); s=css_du_modele(s,mod)
    s=bande(s,[li_nouveau('Modèles répétés','la liste qu’ouvre « Modèles répétés » de la page « Factures » : chaque modèle avec son client, son rythme, sa prochaine date, son montant TTC et son état, « À émettre » et « Nouveau modèle »','documents-de-vente.md l. 116 et l. 117'),
      li_ajout('un modèle répété prépare à chaque date prévue le brouillon d’une facture qui revient ; aucune facture ne s’émet d’elle-même (documents-de-vente.md l. 116).'),
      li_ajout('un modèle dont le client est archivé ne prépare rien : il porte « À revoir » avec sa raison (documents-de-vente.md l. 120).'),
      li_ajout('« À émettre » réunit les brouillons de facture que le compte lit ; « Nouveau modèle » est offert à qui peut émettre une facture dans l’établissement (documents-de-vente.md l. 118 et l. 121).')])
    ecrire(DOS,nom,s)
    liens(nom,('À émettre (1)','06:N6.15-a-emettre'),('Nouveau modèle','06:N6.14-modele-repete-nouveau'))
    enreg('E107',DOS,nom,'Modèles répétés · liste',CPT_HP,'menu','La liste des modèles de factures répétées : client, rythme, prochaine date, montant TTC, état « Actif » ou « À revoir ».','documents-de-vente.md l. 116 à l. 121')
# ---------------- E188 : page d'aide SP16 ----------------
def e188():
    nom='N6.11-ecran-page-retiree-sp16-aide-enregistrer-paiemen'
    s=lire('site-public/SP16-aide-enregistrer-un-paiement-recu.html')
    def rel(m):
        a,u=m.group(1),m.group(2)
        if u.startswith(('http','#','../','mailto:','data:','tel:')) or not u: return m.group(0)
        return '%s="../site-public/%s"'%(a,u)
    s=re.sub(r'\b(href|src)="([^"]*)"',rel,s)
    import base64
    f=base64.b64encode(open(EC+'site-public/polices/inter-latin-wght-normal.woff2','rb').read()).decode()
    s=s.replace('url("polices/inter-latin-wght-normal.woff2")','url("data:font/woff2;base64,'+f+'")')
    s=re.sub(r'<link rel="preload"[^>]*polices[^>]*>','',s)
    s=re.sub(r'<title>.*?</title>','<title>Enregistrer un paiement reçu (page d’aide) · PILIQI</title>',s,count=1,flags=re.S)
    s=marques(s)
    s=bande(s,[li_nouveau('Page d’aide « Enregistrer un paiement reçu »','la page publique que « En savoir plus » de la bulle de la date de réception de « Nouveau paiement » ouvre dans un nouvel onglet : le pas à pas des modes, de la date de réception, de ses bornes et de l’imputation','ecrans.md l. 43'),
      li_ajout('le pas à pas dit les modes, la date de réception de chaque mode, ses bornes et l’imputation ; « Bon à savoir », le mois de la TVA, le plafond des espèces, les titres-restaurant et la contre-passation (paiements-et-avoirs.md l. 14, l. 16 et l. 26 ; caisse-et-clotures.md l. 19).'),
      li_ajout('une page d’aide publique, sans droits ni rôles, servie par PILIQI et sans traceur (ecrans.md l. 43).')])
    ecrire(DOS,nom,s)
    liens(nom)
    enreg('E188',DOS,nom,'Aide · Enregistrer un paiement reçu','aucun, page publique de l’aide','aperçu','La page publique d’aide « Enregistrer un paiement reçu », ouverte dans un nouvel onglet par « En savoir plus ».','ecrans.md l. 43 ; paiements-et-avoirs.md l. 14 à l. 26')
# ---------------- E239 : tableau de bord de Lyon 3e ----------------
def e239():
    nom='N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m'
    s=fiche_base('images-module-1d/images-module-06-E6.15-creer-facture-ligne-exoneree.html','Tableau de bord de Lyon 3e · Guillotière')
    mod=nettoyer(lire('images-module-11/E11.1-tableau-de-bord-d-un-etablissement.html'))
    m=main_de(mod)
    def tk(x): return 'TK-LYN-2027-%06d'%(int(x.group(1))-3130)
    m=re.sub(r'TK-MTR-2027-(\d{6})',tk,m)
    m=m.replace('FAC-MTR-2027-000391','FAC-LYN-2027-000396')
    m=m.replace('Montreuil · Croix-de-Chavaux','Lyon 3e · Guillotière').replace('H. Perrin','Y. Bernard').replace('R. Diallo','A. Rossi')
    m=m.replace('"g":"MTR"','"g":"LYN"').replace('MTR','LYN')
    m=m.replace('>HP<','>YB<')
    for k in ('Montreuil','Perrin','Diallo','MTR'): assert k not in m,k
    s=remplace_main(s,m); s=menu_on(s,'Tableau de bord'); s=css_du_modele(s,mod)
    s=bande(s,[li_nouveau('Tableau de bord de Lyon 3e · Guillotière vu par Y. Bernard','l’écran qu’ouvre la carte de l’établissement en tête du menu : le tableau de bord de l’établissement pour Y. Bernard, responsable de l’établissement','tableau-de-bord.md l. 16 et l. 25'),
      li_ajout('« Bonjour » dit le rôle de la personne ; les raccourcis suivent ses droits (« Caisse », « Nouvelle facture », « Nouveau devis », « Facture d’achat ») (tableau-de-bord.md l. 16 ; tableau-de-bord.md l. 26).'),
      li_ajout('« Aujourd’hui », les chiffres d’affaires, « À faire » et « À surveiller », les dernières ventes, les factures à encaisser, le stock à surveiller et les avoirs non utilisés (tableau-de-bord.md l. 17 et l. 18 ; tableau-de-bord.md l. 27 à l. 30).')])
    ecrire(DOS,nom,s)
    liens(nom,('Caisse','affichage')[:0] or ('Les caisses','06:E6.6-releves-especes-a-part'),('Nouvelle facture','06:E6.9-facture-reference-et-adresses'),('Voir les avoirs','06:E6.4-avoirs-nature'))
    enreg('E239',DOS,nom,'Tableau de bord de Lyon 3e',CPT_HP.replace('HP H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux','YB Y. Bernard Responsable de l’établissement Lyon 3e · Guillotière'),'menu','Le tableau de bord de Lyon 3e · Guillotière (LYN) pour Y. Bernard, responsable : aujourd’hui, chiffre d’affaires, à faire, à surveiller, dernières ventes.','tableau-de-bord.md l. 16 ; tableau-de-bord.md l. 25 à l. 30')
if __name__=='__main__':
    for f in (e107,e188,e239): f(); print(f.__name__)
