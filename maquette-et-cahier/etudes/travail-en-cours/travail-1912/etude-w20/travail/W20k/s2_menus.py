import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20k')
from lib import *
DEP='images-module-06/F6.10-fiche-ticket-sans-bouton-avoir.html'
DOS='images-module-06'
def menu(nom,modele,entree,t_titre,id_,titre_gal,ce,nouveau_txt,regle_n,ajouts,lk,retirer=None,remplacer=None):
    s=fiche_base(DEP,t_titre)
    mod=nettoyer(lire(modele))
    m=main_de(mod)
    if retirer: m=retirer(m)
    s=remplace_main(s,m)
    s=menu_on(s,entree)
    s=css_du_modele(s,mod)
    s=bande(s,[li_nouveau(t_titre,nouveau_txt,regle_n)]+[li_ajout(a) for a in ajouts])
    ecrire(DOS,nom,s)
    liens(nom,*lk)
    enreg(id_,DOS,nom,titre_gal,CPT_SH,'menu',ce,'')
    return s
def sans_acts(m):
    return re.sub(r'<div class="acts">.*?</div></header>','</header>',m,count=1,flags=re.S)
def sans_bouton(m,libelle):
    n=len(re.findall(re.escape(libelle),m))
    assert n>=1,libelle
    return m
OWNER='S. Haddad, propriétaire de SAS Mobile Express'
def e232():
    return menu('N6.10-avoirs-etablissement-montreuil-vu-s-haddad-propr','images-module-06/E6.4-avoirs-nature.html','Avoirs',
     'Avoirs de l’établissement vus par S. Haddad','E232','Avoirs · propriétaire','La liste des avoirs de Montreuil · Croix-de-Chavaux ouverte par S. Haddad, propriétaire : crédités, crédit restant, motif, émetteur.',
     'l’entrée « Avoirs » du menu de Montreuil · Croix-de-Chavaux ouverte par '+OWNER+' : la liste des avoirs de l’établissement, avec leur crédit restant, leur motif et leur émetteur','comptes-et-equipe.md l. 32 et l. 35',
     ['le propriétaire a tous les droits sans autorisation à cocher : il lit la liste et « Nouvel avoir » lui reste, car il fait les avoirs ; il n’y rembourse rien, un remboursement exigeant d’encaisser, ce qu’il ne fait que là où il a coché « Je vends moi-même ici » (comptes-et-equipe.md l. 32 et l. 35 ; paiements-et-avoirs.md l. 62).'],
     [('Nouvel avoir','06:E6.10-avoir-motif-en-liste'),('Voir AV-MTR-2027-000035','06:E6.4-fiche-avoir-d-annulation'),('Voir AV-MTR-2027-000034','06:E6.4-fiche-avoir-d-annulation'),('Voir AV-MTR-2027-000033','06:E6.4-fiche-avoir-d-annulation'),('Crédit restant','affichage'),('Période','affichage'),('Colonnes','affichage')])
def e233():
    return menu('N6.10-paiements-etablissement-montreuil-vu-s-haddad-pr','images-module-06/E6.5-paiements-modes-et-cloture.html','Paiements',
     'Paiements de l’établissement vus par S. Haddad','E233','Paiements · propriétaire','La liste des paiements de Montreuil · Croix-de-Chavaux ouverte par S. Haddad, propriétaire, sans « Nouveau paiement ».',
     'l’entrée « Paiements » du menu de Montreuil · Croix-de-Chavaux ouverte par '+OWNER+' : la liste des paiements reçus, avec leur mode, leur clôture et la personne qui les a enregistrés','comptes-et-equipe.md l. 32 et l. 34',
     ['pas de « Nouveau paiement » : le propriétaire n’a pas coché « Je vends moi-même ici » à Montreuil, où il n’enregistre donc aucun encaissement ; il lit la liste et contre-passe un paiement saisi par erreur (comptes-et-equipe.md l. 34 et l. 35 ; paiements-et-avoirs.md l. 31).'],
     [('Voir le paiement du 03/12/2027','06:E6.5-fiche-paiement-recu'),('Mode','affichage'),('Période','affichage'),('Colonnes','affichage'),('Suivant','affichage')],
     retirer=sans_acts)
def e234():
    def r(m):
        n=m.count('Fermer ma caisse')
        m=re.sub(r'<button[^>]*>(?:(?!</button>).)*?Fermer ma caisse(?:(?!</button>).)*?</button>','',m,count=1,flags=re.S)
        assert 'Fermer ma caisse' not in m
        return m
    return menu('N6.10-caisses-etablissement-montreuil-vu-s-haddad-prop','images-module-06/E6.6-releves-especes-a-part.html','Les caisses',
     'Les caisses de l’établissement vues par S. Haddad','E234','Les caisses · propriétaire','Les relevés de caisse de Montreuil · Croix-de-Chavaux ouverts par S. Haddad, propriétaire, sans « Fermer ma caisse ».',
     'l’entrée « Les caisses » du menu de Montreuil · Croix-de-Chavaux ouverte par '+OWNER+' : les relevés de caisse de chaque vendeur, ceux encore ouverts compris','caisse-et-clotures.md l. 84',
     ['le menu s’appelle « Les caisses » pour qui ne tient pas de caisse sans voir les relevés de toute l’équipe (caisse-et-clotures.md l. 84).',
      'pas de « Fermer ma caisse » : le propriétaire n’a pas coché « Je vends moi-même ici » à Montreuil, où il n’a donc pas de caisse personnelle ; « Fermer la caisse d’un vendeur » lui reste (caisse-et-clotures.md l. 18 et l. 39 ; comptes-et-equipe.md l. 34 et l. 35).'],
     [('Fermer la caisse d’un vendeur','affichage')][:0],retirer=r)
def e235():
    return menu('N6.10-clotures-caisse-etablissement-montreuil-vu-s-had','images-module-06/E6.7-clotures-onglets-et-archives.html','Clôtures de caisse',
     'Clôtures de caisse vues par S. Haddad','E235','Clôtures de caisse · propriétaire','Les clôtures de caisse de Montreuil · Croix-de-Chavaux ouvertes par S. Haddad, propriétaire : journées, mois, exercices, archives.',
     'l’entrée « Clôtures de caisse » du menu de Montreuil · Croix-de-Chavaux ouverte par '+OWNER+' : les clôtures du jour, avec « Archives » et « Clôturer la journée »','caisse-et-clotures.md l. 38 et l. 39',
     ['le propriétaire clôture la journée de l’établissement et lit chaque clôture, sans caisse personnelle à Montreuil (caisse-et-clotures.md l. 38 et l. 39 ; comptes-et-equipe.md l. 35).'],
     [('Clôturer la journée','06:F6.15-cloturer-la-journee-confirmation'),('Archives','06:N6.6-archives-de-la-caisse'),('Voir Z-MTR-2027-0258','06:E6.7-fiche-cloture-contenu'),('Voir Z-MTR-2027-0257','06:E6.7-fiche-cloture-contenu'),('Voir Z-MTR-2027-0256','06:E6.7-fiche-cloture-contenu'),('Voir Z-MTR-2027-0255','06:E6.7-fiche-cloture-contenu'),('Voir Z-MTR-2027-0254','06:E6.7-fiche-cloture-contenu'),('Voir Z-MTR-2027-0253','06:E6.7-fiche-cloture-contenu'),('Période','affichage'),('Colonnes','affichage'),('Suivant','affichage')])
def e236():
    return menu('N6.10-caisse-securisee-etablissement-montreuil-vu-s-ha','images-module-06/E6.8-registre-attestation-et-archives.html','Caisse sécurisée',
     'Caisse sécurisée vue par S. Haddad','E236','Caisse sécurisée · propriétaire','Le registre signé de Montreuil · Croix-de-Chavaux ouvert par S. Haddad, propriétaire : attestation, archives, vérification, export.',
     'l’entrée « Caisse sécurisée » du menu de Montreuil · Croix-de-Chavaux ouverte par '+OWNER+' : le registre signé, avec « Attestation », « Archives » et « Vérifier l’intégrité »','caisse-et-clotures.md l. 120',
     ['le registre tient six suites chaînées par l’empreinte de la ligne précédente ; « Afficher » ouvre la fiche d’une ligne, sans rien écrire (caisse-et-clotures.md l. 120).',
      '« Attestation » et « Archives » mènent à l’attestation de l’éditeur de l’établissement et aux archives signées des exercices clos (caisse-et-clotures.md l. 66 ; caisse-et-clotures.md l. 114).'],
     [('Attestation','06:N6.7-attestation-a-signer'),('Archives','06:N6.6-archives-de-la-caisse'),('Vérifier l’intégrité','06:E6.8-registre-chaine-rompue'),('Afficher','06:E6.8-registre-fiche-d-une-ligne'),('Toutes','affichage')])
def e237():
    return menu('N6.10-prix-vente-etablissement-montreuil-vu-s-haddad-p','images-module-05/E5.9-prix-de-vente.html','Prix de vente',
     'Prix de vente vu par S. Haddad','E237','Prix de vente · propriétaire','Le réglage « Prix de vente » de Montreuil · Croix-de-Chavaux ouvert par S. Haddad, propriétaire : barème par palier, arrondi, seuil de revente à perte.',
     'l’entrée « Prix de vente » des paramètres de Montreuil · Croix-de-Chavaux ouverte par '+OWNER+' : le barème de bénéfice par palier, l’arrondi, l’essai et le coefficient des denrées','prix-et-tva.md l. 25 et l. 38',
     ['le propriétaire a tous les droits sans autorisation à cocher : il règle le barème et l’arrondi de l’établissement, réglage daté en ajout seul (comptes-et-equipe.md l. 32 ; prix-et-tva.md l. 38).',
      'le coefficient des denrées alimentaires se lit, il ne se règle pas : il est fixé par la loi (prix-et-tva.md l. 25).'],
     [('Ajouter un palier','affichage'),('Retirer le palier','affichage'),('Enregistrer','06:N6.10-prix-vente-etablissement-montreuil-vu-s-haddad-p')][:2])
def e238():
    return menu('N6.10-relances-etablissement-montreuil-vu-s-haddad-pro','images-module-07/E7.5-relances-texte-des-paliers.html','Relances',
     'Relances vues par S. Haddad','E238','Relances · propriétaire','Le réglage « Relances » de Montreuil · Croix-de-Chavaux ouvert par S. Haddad, propriétaire : paliers, particuliers, texte de chaque relance.',
     'l’entrée « Relances » des paramètres de Montreuil · Croix-de-Chavaux ouverte par '+OWNER+' : les paliers, la case « Relancer aussi les particuliers », le texte de chaque relance et le lien vers les relances parties','catalogue.md l. 66',
     ['le propriétaire a tous les droits sans autorisation à cocher : il règle les relances de l’établissement, chaque changement s’inscrivant au journal d’audit (comptes-et-equipe.md l. 32 ; catalogue.md l. 66).'],
     [('Ajouter','affichage'),('Retirer le palier','affichage'),('Aperçu','affichage'),('Voir les relances parties','07:N7.2-envois')])
if __name__=='__main__':
    for f in (e232,e233,e234,e235,e236,e237,e238): f(); print(f.__name__)
