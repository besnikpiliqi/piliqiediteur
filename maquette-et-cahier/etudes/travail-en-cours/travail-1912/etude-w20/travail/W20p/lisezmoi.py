EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
CF='C. Ferrand · Propriétaire · SAS Maison Ferrand'
CD='Claire D. · Propriétaire du cabinet'
HP='H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux'
R=[]
def a(i,d,p,t,c,s,m,r): R.append((i,d,p,t,c,s,m,r))
M1='images-module-1'
a('E015',M1,'N1-retirer-compte-societe-confirmation','Équipe · retirer de la société',CF+' (Lyon · Les Halles)','fenêtre','confirmation du retrait du compte de D. Roux, sessions fermées, rôle gardé','comptes-et-equipe.md l. 75, l. 86, l. 87')
a('E015',M1,'N1-retirer-compte-societe-confirmation-apres','Équipe · compte retiré',CF,'après','D. Roux « Retiré », sans geste, message de confirmation','comptes-et-equipe.md l. 86')
a('E019',M1,'N1-suspendre-compte-etablissement-confirmation','Équipe · suspendre un compte',CF,'fenêtre','confirmation de la suspension de D. Roux','comptes-et-equipe.md l. 86')
a('E019',M1,'N1-suspendre-compte-etablissement-confirmation-apres','Équipe · compte suspendu',CF,'après','D. Roux « Suspendu », menu Réactiver et Retirer','comptes-et-equipe.md l. 86')
a('E037',M1,'N1-nommer-responsable-vendeur-ou-observateur-confir','Équipe · nommer responsable',CF,'fenêtre','confirmation de la nomination de D. Roux comme responsable','comptes-et-equipe.md l. 50')
a('E037',M1,'N1-nommer-responsable-vendeur-ou-observateur-confir-apres','Équipe · responsable nommé',CF,'après','D. Roux devient Responsable, filtres à jour','comptes-et-equipe.md l. 50')
a('E075',M1,'N1-creer-compte-dans-etablissement-role-identifiant','Équipe · créer un compte',CF,'fenêtre','nom, rôle (vendeur, observateur, responsable) et identifiant du nouveau compte','comptes-et-equipe.md l. 53 ; connexion-et-securite.md l. 68')
a('E075',M1,'N1-creer-compte-dans-etablissement-role-identifiant-apres','Équipe · compte créé',CF,'après','carte de L. Marchand, identifiant 57320486, quatre comptes','comptes-et-equipe.md l. 53 ; connexion-et-securite.md l. 68')
a('E252',M1,'N1-reactiver-compte-suspendu-confirmation','Équipe · réactiver un compte',CF,'fenêtre','confirmation de la réactivation de E. Caron','comptes-et-equipe.md l. 86')
a('E252',M1,'N1-reactiver-compte-suspendu-confirmation-apres','Équipe · compte réactivé',CF,'après','E. Caron redevient Actif, message de confirmation','comptes-et-equipe.md l. 86')
M19='images-module-19'
P19='H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux'
a('E043',M19,'N19.2-fiche-casse-validee-perte-vol-ou-destruction-acc','Stock · casse validée',P19,'aperçu','fiche de casse validée CAS-MTR-2027-0002 : destruction accidentelle, trois lignes, pièce du constat','achats-et-stock.md l. 74 à 81')
a('E053',M19,'N19.2-fiche-validee-comptage-ou-casse-vue-compte-sans','Stock · fiche validée sans valeur',P19,'aperçu','comptage CMP-MTR-2027-0002 vu par un compte sans la valeur : quantités seules','achats-et-stock.md l. 81')
a('E086',M19,'N19.1-fiche-comptage-ou-casse-validee-lue-lecture-seul','Stock · fiche lue par le cabinet',CD,'aperçu','casse validée CAS-MTR-2027-0005 lue en lecture seule par le cabinet','achats-et-stock.md l. 72 ; isolation-cabinets.md l. 26')
a('E087',M19,'N19.1-fiche-comptage-ou-casse-validee-lue-lecture-seul-2','Stock · fiche lue par l’expert-comptable',"Jean P. · expert-comptable déclaré",'aperçu','même fiche lue par l’expert-comptable déclaré, retour à la liste des comptages et casses','achats-et-stock.md l. 72 ; isolation-cabinets.md l. 28')
a('E324',M19,'N19.4-don-valide-dont-attestation-beneficiaire-est-joi','Stock · don avec attestation jointe',P19,'aperçu','don CAS-MTR-2027-0003 validé, attestation du bénéficiaire jointe, sans bouton de dépôt','achats-et-stock.md l. 80')
M2='images-module-2'
a('E172',M2,'N2-profil-apres-retrait-appareil-confiance-ligne-di','Profil · appareil retiré',CF,'après','liste des appareils de confiance vide après le retrait, message de confirmation','connexion-et-securite.md l. 47')
a('E212',M2,'N2-ecran-justificatifs-expert-comptable-declare-s-m','Justificatifs · expert-comptable',"S. Marchetti · expert-comptable déclaré de SAS Maison Ferrand",'menu','liste en lecture des dépôts de novembre 2027, état Nouveau ou Utilisé, Télécharger','cabinet-hors-des-etablissements.md l. 38')
a('E213',M2,'N2-fenetre-changer-mot-passe-expert-comptable-decla','Profil · changer le mot de passe',"S. Marchetti · expert-comptable déclaré",'fenêtre','changer son mot de passe avec le mot de passe actuel','connexion-et-securite.md l. 53')
a('E213',M2,'N2-fenetre-changer-mot-passe-expert-comptable-decla-apres','Profil · mot de passe changé',"S. Marchetti · expert-comptable déclaré",'après','profil avec la date de modification à jour, autres sessions fermées','connexion-et-securite.md l. 48')
a('E214',M2,'N2-fenetre-mettre-service-double-authentification-e','Profil · mettre en service la double authentification',"S. Marchetti · expert-comptable déclaré",'fenêtre','QR code, mot de passe actuel et premier code','connexion-et-securite.md l. 33, l. 36')
a('E214',M2,'N2-fenetre-mettre-service-double-authentification-e-apres','Profil · codes de secours',"S. Marchetti · expert-comptable déclaré",'après','dix codes de secours montrés une fois','connexion-et-securite.md l. 37')
a('E328',M2,'N2-mise-service-double-authentification-membre-cabi','Cabinet · mettre en service la double authentification','L. Garnier · membre du cabinet','fenêtre','mise en service à la première connexion : QR code, mot de passe actuel, premier code','connexion-et-securite.md l. 34, l. 36')
a('E328',M2,'N2-mise-service-double-authentification-membre-cabi-apres','Cabinet · codes de secours','L. Garnier · membre du cabinet','après','dix codes de secours montrés une fois, rappel du secret professionnel ensuite','connexion-et-securite.md l. 35, l. 37')
M26='images-module-26b'
a('E179',M26,'N16.10-refus-demande-lien-dr-k','Dossier · refuser la demande de lien',CD,'fenêtre','confirmation du refus de la demande du Dr A. K., délai de 7 × 24 heures','cabinets.md l. 43, l. 96')
a('E179',M26,'N16.10-refus-demande-lien-dr-k-apres','Dossier · demande refusée',CD,'après','dossier 0388 « Demande refusée », date du nouveau délai','cabinets.md l. 96')
a('E180',M26,'N26.22-administration-societe-cabinet-page-comptes','Administration de la société · Comptes',CD,'menu','page « Comptes » de la société du cabinet : les membres du cabinet, « Transmettre la propriété » seul','ecrans.md l. 100 ; comptes-et-equipe.md l. 72')
a('E181',M26,'N26.22-retrait-invitation-ou-demande-rattachement-envoy','Dossiers · retirer une invitation',CD,'fenêtre','confirmation du retrait de l’invitation envoyée à SARL Boulangerie des Quais','cabinets.md l. 43')
a('E181',M26,'N26.22-retrait-invitation-ou-demande-rattachement-envoy-apres','Dossiers · invitation retirée',CD,'après','invitation sortie de la liste, dossier 0719 « Non lié », filtres à jour','cabinets.md l. 43')
a('E221',M26,'N26.22-noter-date-fin-relation-avec-client','Accueil · noter la date de fin de relation',CD,'fenêtre','date de fin de la relation avec Café Rivoli, conservation de la vigilance','equipe-du-cabinet.md l. 76')
a('E221',M26,'N26.22-noter-date-fin-relation-avec-client-apres','Accueil · date de fin notée',CD,'après','ligne retirée de l’« À faire », compteurs à jour','equipe-du-cabinet.md l. 76')
a('E411',M26,'N26.22-revue-annuelle-vigilance-dossier','Accueil · revue de la vigilance',CD,'fenêtre','revue annuelle de la vigilance du dossier 0427 : décision de garder la mission','equipe-du-cabinet.md l. 30, l. 51')
a('E411',M26,'N26.22-revue-annuelle-vigilance-dossier-apres','Accueil · vigilance revue',CD,'après','ligne « 1 vigilance à revoir » retirée de « Mes signatures »','equipe-du-cabinet.md l. 51')
M20='images-module-20b'
a('E003',M20,'N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif','Charges · écrire les chiffres',HP,'fenêtre','taux, HT, TVA et TTC d’une charge de carburant déposée par le client','charges-et-tva.md l. 44, l. 56')
a('E003',M20,'N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif-apres','Charges · chiffres écrits',HP,'après','la charge reste à valider, « Écrire les chiffres » disparu','charges-et-tva.md l. 56')
a('E004',M20,'N20.6-confirmation-suppression-charge-valider','Charges · supprimer une charge à valider',HP,'fenêtre','confirmation de la suppression d’une charge non validée','charges-et-tva.md l. 46')
a('E004',M20,'N20.6-confirmation-suppression-charge-valider-apres','Charges · charge supprimée',HP,'après','ligne retirée, totaux du mois et case de carburant à jour','charges-et-tva.md l. 46')
a('E034',M20,'N20.2-fenetre-types-charge-societe-liste-types-societe','Charges · types de charge de la société','S. Haddad · Propriétaire · SAS Mobile Express','fenêtre','types ajoutés par la société, ce qu’ils précisent, leur compte, leur état','charges-et-tva.md l. 31')
a('E051',M20,'N20b.2-fenetre-reprendre-commande-choix-commande-fourni','Facture d’achat · reprendre une commande',HP,'fenêtre','choix d’une commande envoyée au fournisseur avec des lignes non reçues','achats-et-stock.md l. 113')
a('E051',M20,'N20b.2-fenetre-reprendre-commande-choix-commande-fourni-apres','Facture d’achat · commande reprise',HP,'après','numéro du bon de commande recopié, lignes reprises','achats-et-stock.md l. 113')
M3='images-module-03'
a('E025',M3,'N3.5-saisie-ou-modification-credit-tva-depart-societe','TVA · indiquer le crédit de départ','N. Lebrun · Propriétaire · SAS Lebrun Mobile','fenêtre','déclaration et solde du crédit de TVA de départ','charges-et-tva.md l. 106, l. 107, l. 114')
a('E025',M3,'N3.5-saisie-ou-modification-credit-tva-depart-societe-apres','TVA · crédit de départ indiqué','N. Lebrun · Propriétaire · SAS Lebrun Mobile','après','crédit « à vérifier par votre comptable », TVA à payer avec le crédit reporté','charges-et-tva.md l. 95, l. 108, l. 114')
a('E123',M3,'N3.6-changement-numero-tgca-ou-etat-mensuel-trimestri','TGCA · changer le numéro ou l’état',CF.replace('C. Ferrand','C. Ferrand'),'fenêtre','numéro d’identification, état mensuel ou trimestriel daté, code de double authentification','territoires-et-ventes-hors-de-france.md l. 32 ; tva-exigible-et-regimes.md l. 74')
a('E123',M3,'N3.6-changement-numero-tgca-ou-etat-mensuel-trimestri-apres','TGCA · état changé',CF,'après','la fenêtre « TGCA de Saint-Martin » avec l’état changé et son message','territoires-et-ventes-hors-de-france.md l. 32')
a('E184',M3,'N3.4-documents-verifier-dossier-vue-cabinet','Veille · documents à vérifier du cabinet',CD,'aperçu','documents à vérifier d’une loi rétroactive, par dossier, lecture seule','developpement.md l. 54 ; equipe-du-cabinet.md l. 47')
a('E222',M3,'N3.6-societe-etablissement-corse-ajaccio','La société · Ajaccio',"H. Perrin · Responsable de l’établissement Ajaccio · Cours Napoléon",'menu','identité et réglages fiscaux en lecture seule, code et activités de l’établissement','inscription-et-verification.md l. 74')
M1B='images-module-1b'
a('E211',M1B,'N1.3-ne-plus-indiquer-etablissement-comme-principal-c','Établissement · ne plus indiquer comme principal',CF,'fenêtre','confirmation depuis la fiche de Lyon · Les Halles','societe-et-etablissements.md l. 96')
a('E211',M1B,'N1.3-ne-plus-indiquer-etablissement-comme-principal-c-apres','Établissement · principal retiré',CF,'après','fiche avec le geste « Indiquer comme principal » et le message','societe-et-etablissements.md l. 96')
a('E325',M1B,'N1.1-liste-etablissements-apres-changement-etablissem','Établissements · nouveau principal',CF,'après','Fort-de-France · Martinique principal à la place de Lyon · Les Halles','societe-et-etablissements.md l. 96')
a('E326',M1B,'N1.2-liste-etablissements-apres-changement-siret-lyon','Établissements · nouveau SIRET de Lyon',CF,'après','Lyon · Les Halles sous le SIRET 007 788 995 00038, même historique','societe-et-etablissements.md l. 105')
a('E327',M1B,'N1.3-equipe-etablissement-apres-redonner-acces-vidal','Équipe · accès redonné à A. Vidal',CF,'après','équipe après le geste, message de confirmation','connexion-et-securite.md l. 80, l. 81')
txt=('# LISEZMOI du lot ECH-W20p\n\n20/12/2026. Lot W20p : 32 écrans manquants de la maquette cliquable, dessinés en %d pages nouvelles (fenêtres, pages d’après le geste, pages de menu, lectures). '
 'Chaque page part d’une page de départ copiée sans la changer, avec sa bande « Nouvel écran » ; les images sont sous le nom ECH-W20p. Quelques écrans n’ont pas de règle plus précise : '
 'les trois « Retirer » de « Invitations et demandes » ouvrent la fenêtre du premier (invitation de SARL Boulangerie des Quais) ; la carte d’un compte retiré n’offre pas « Réintégrer » ; '
 'les types de risque de la revue de vigilance ne sont pas dessinés, aucune règle ne les nomme.\n\n'
 '| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |\n|---|---|---|---|---|---|---|---|\n') % len(R)
for r in R: txt+='| '+' | '.join(r)+' |\n'
open(EC+'images-module-1d/LISEZMOI-ECH-W20p.md','w',encoding='utf-8').write(txt)
print(len(R))
