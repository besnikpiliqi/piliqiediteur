# Éléments à décider · partie 23

838 éléments à décider en 165 gestes distincts (clé = `zone|libellé|data-a`, ou `menu|compte|libellé`).
Une décision de règle (`regles`) par clé règle tous les éléments de la clé ; une décision d'élément (`elements`) règle un seul élément.

## `contenu|affecter|` · 59 élément(s) · 8 page(s)
- motif : résultat à nommer
- premier : `E23.7-affecter-versement-du-prestataire-attente` #28 « Affecter »
  - suggestion : `E23.7-affecter-versement-du-prestataire-charge` (1.0) · Affecter une opération : frais vers la charge de Stripe
  - suggestion : `E23.7-affecter-versement-du-prestataire-choix` (1.0) · Affecter une opération : versement de Stripe
  - suggestion : `E23.7-banque-versements-du-prestataire` (1.0) · Banque : versements de Stripe

## `contenu|voir le message envoyé|` · 39 élément(s) · 19 page(s)
- motif : résultat à nommer
- premier : `E23.1-fiche-facture-contestation` #40 « Voir le message envoyé »
  - suggestion : `E23.1-message-envoye-payer-en-ligne` (1.0) · Fiche d’une facture : message envoyé, payer la facture en ligne
  - suggestion : `E23.1-message-envoye-recu-de-paiement` (1.0) · Facture · message envoyé
  - suggestion : `E23.1-message-envoye-recu-paiement-en-ligne` (1.0) · Fiche d’une facture payée en ligne : reçu envoyé de lui-même

## `fenetre|fermer|` · 26 élément(s) · 16 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `E23.1-fiche-facture-fenetre-lien-cree` #44 « Fermer »
  - suggestion : `E23.1-fiche-facture-paiement-en-attente` (0.902) · Fiche d’une facture : paiement en ligne en attente
  - suggestion : `E23.1-fiche-facture-contestation` (0.881) · Fiche d’une facture : paiement en ligne contesté
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` (0.85) · Fiche de la facture · lien de paiement retiré · PILIQI

## `contenu|télécharger le pdf|pdf` · 25 élément(s) · 25 page(s)
- motif : résultat à nommer
- premier : `E23.1-fiche-facture-contestation` #35 « Télécharger le PDF »

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|comptes` · 25 élément(s) · 25 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `E23.7-affecter-versement-du-prestataire-attente` #7 « Comptes »
  - suggestion : `N23.1-compte-a-reconnecter` · Paiement en ligne : compte à reconnecter
  - suggestion : `N23.1-compte-branche` · Paiement en ligne : compte connecté
  - suggestion : `N23.1-compte-coupe` · Paiement en ligne : compte coupé

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|établissements` · 25 élément(s) · 25 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `E23.7-affecter-versement-du-prestataire-attente` #10 « Établissements »
  - suggestion : `E23.6-menu-etablissement-paiement-en-ligne` · Menu d’un établissement : « Paiement en ligne »
  - suggestion : `E23.9-a-faire-etablissement-proprietaire` · « À faire » de l’établissement : propriétaire

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|tableau de bord` · 24 élément(s) · 24 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `E23.7-affecter-versement-du-prestataire-attente` #5 « Tableau de bord »
  - suggestion : `E23.9-a-faire-societe` · « À faire » de la société : paiement en ligne
  - suggestion : `E23.10-menu-societe-integrations` · Menu de la société : « Intégrations »

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|mo mobile express siren` · 23 élément(s) · 23 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `E23.7-affecter-versement-du-prestataire-attente` #4 « MO MOBILE EXPRESS SIREN 005 569 900 »
  - suggestion : `E23.9-a-faire-societe` · « À faire » de la société : paiement en ligne
  - suggestion : `E23.10-menu-societe-integrations` · Menu de la société : « Intégrations »

## `contenu|avoir|go` · 22 élément(s) · 22 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E23.1-fiche-facture-contestation` #38 « Avoir »
  - suggestion : `E23.8-rembourser-paiement-en-ligne` · Rembourser : mode « Paiement en ligne »
  - suggestion : `E23.8-rembourser-prerempli-depuis-la-facture` · Rembourser : prérempli depuis la facture
  - ailleurs : 06:E6.10-avoir-apercu-de-l-imputation, 06:E6.10-avoir-d-acompte, 06:E6.10-avoir-detaxe

## `contenu|envoyer par e-mail|fenv` · 22 élément(s) · 22 page(s)
- motif : résultat à nommer
- premier : `E23.1-fiche-facture-contestation` #36 « Envoyer par e-mail »
  - suggestion : `E23.3-facture-envoyer-par-e-mail-lien` (1.0) · Envoyer par e-mail : joindre le lien de paiement
  - suggestion : `E23.1-message-envoye-payer-en-ligne` (0.5) · Fiche d’une facture : message envoyé, payer la facture en ligne
  - suggestion : `E23.1-message-envoye-recu-paiement-en-ligne` (0.5) · Fiche d’une facture payée en ligne : reçu envoyé de lui-même

## `contenu|contre-passer|pacp` · 21 élément(s) · 19 page(s)
- motif : résultat à nommer
- premier : `E23.1-fiche-facture-contestation` #39 « Contre-passer »
  - suggestion : `E23.1-fiche-facture-paiement-en-ligne-recu` (1.0) · Fiche d’une facture : payée en ligne
  - suggestion : `N23.13-contre-passer-un-paiement-en-ligne` (1.0) · Contre-passer un paiement en ligne : la fiche
  - suggestion : `N23.13-contre-passer-un-paiement-en-ligne-fenetre` (1.0) · Contre-passer un paiement en ligne : la fenêtre

## `contenu|factures|go` · 21 élément(s) · 21 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `E23.1-fiche-facture-contestation` #33 « Factures »
  - suggestion : `E23.1-fiche-facture-fenetre-lien-cree` · Fiche d’une facture : lien créé
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` · Fiche de la facture · lien de paiement retiré · PILIQI
  - suggestion : `E23.1-fiche-facture-fenetre-nouveau-lien` · Fiche d’une facture : fenêtre « Nouveau lien »

## `contenu|contre-passer l’affectation|` · 20 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `E23.7-affecter-versement-du-prestataire-attente` #31 « Contre-passer l’affectation »
  - suggestion : `N23.7-banque-societe-apres-affectation-versement-strip` (1.0) · Banque de la société · versement de Stripe affecté · PILIQI
  - suggestion : `E23.1-fiche-facture-paiement-en-ligne-recu` (0.67) · Fiche d’une facture : payée en ligne
  - suggestion : `N23.13-contre-passer-un-paiement-en-ligne` (0.67) · Contre-passer un paiement en ligne : la fiche

## `contenu|ouvrir|` · 19 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `E23.9-a-faire-societe` #33 « Ouvrir »

## `contenu|encaisser|fenc` · 14 élément(s) · 14 page(s)
- motif : résultat à nommer
- premier : `E23.1-fiche-facture-contestation` #34 « Encaisser »

## `contenu|voir|` · 14 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `E23.9-a-faire-societe` #35 « Voir »

## `contenu|voir|go` · 14 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E23.9-a-faire-etablissement-proprietaire` #44 « Voir »

## `contenu|tk-mtr--|go` · 13 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E23.8-rembourser-paiement-en-ligne` #35 « TK-MTR-2027-007556 »
  - suggestion : `E23.1-fiche-facture-contestation` · Fiche d’une facture : paiement en ligne contesté
  - suggestion : `E23.1-fiche-facture-fenetre-lien-cree` · Fiche d’une facture : lien créé
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` · Fiche de la facture · lien de paiement retiré · PILIQI
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|ach-mtr--|` · 12 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E23.7-affecter-versement-du-prestataire-attente` #29 « ACH-MTR-2027-000098 »

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|la société` · 12 élément(s) · 12 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `E23.6-menu-etablissement-paiement-en-ligne` #6 « La société »
  - suggestion : `N23.7-banque-societe-apres-affectation-versement-strip` · Banque de la société · versement de Stripe affecté · PILIQI
  - suggestion : `E23.9-a-faire-societe` · « À faire » de la société : paiement en ligne
  - suggestion : `E23.10-menu-societe-integrations` · Menu de la société : « Intégrations »

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|paiements` · 12 élément(s) · 12 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `E23.6-menu-etablissement-paiement-en-ligne` #11 « Paiements »
  - suggestion : `F23.1-paiements-liste-filtre-paiement-en-ligne` · Liste des paiements : filtre « Paiement en ligne »

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|postes reconnus` · 12 élément(s) · 12 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `E23.6-menu-etablissement-paiement-en-ligne` #26 « Postes reconnus »
  - suggestion : `N23.8-compte-de-la-societe-poste-reconnu` · Compte Stripe de la société : poste reconnu

## `contenu|aide|` · 11 élément(s) · 11 page(s)
- motif : résultat à nommer
- premier : `N23.3-page-publique-a-payer` #7 « Aide »

## `contenu|conditions générales d’utilisation|` · 11 élément(s) · 11 page(s)
- motif : résultat à nommer
- premier : `N23.3-page-publique-a-payer` #6 « Conditions générales d’utilisation »

## `contenu|mentions légales|` · 11 élément(s) · 11 page(s)
- motif : résultat à nommer
- premier : `N23.3-page-publique-a-payer` #4 « Mentions légales »

## `contenu|politique de confidentialité|` · 11 élément(s) · 11 page(s)
- motif : résultat à nommer
- premier : `N23.3-page-publique-a-payer` #5 « Politique de confidentialité »

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|clôtures de caisse` · 11 élément(s) · 11 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `E23.6-menu-etablissement-paiement-en-ligne` #13 « Clôtures de caisse »
  - suggestion : `F23.1-cloture-du-jour-paiement-en-ligne` · Clôture du jour : ligne « Paiement en ligne »

## `contenu|afficher|go` · 10 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.11-journal-d-audit-paiement-en-ligne` #32 « Afficher »

## `contenu|lien de paiement|` · 8 élément(s) · 8 page(s)
- motif : résultat à nommer
- premier : `E23.1-fiche-facture-contestation` #37 « Lien de paiement »
  - suggestion : `E23.1-fiche-facture-fenetre-lien-cree` (1.0) · Fiche d’une facture : lien créé
  - suggestion : `E23.1-fiche-facture-fenetre-nouveau-lien` (1.0) · Fiche d’une facture : fenêtre « Nouveau lien »
  - suggestion : `E23.1-fiche-facture-lien-devis-signe-hors-etablissement` (1.0) · Fiche d’une facture : lien refusé sous sept jours

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|factures` · 8 élément(s) · 8 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `E23.1-lien-de-paiement-refus-devis` #11 « Factures »
  - suggestion : `E23.1-fiche-facture-contestation` · Fiche d’une facture : paiement en ligne contesté
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` · Fiche de la facture · lien de paiement retiré · PILIQI
  - suggestion : `E23.1-fiche-facture-paiement-en-attente` · Fiche d’une facture : paiement en ligne en attente

## `contenu|ach-par--|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E23.7-affecter-versement-du-prestataire-attente` #32 « ACH-PAR-2027-000098 »

## `contenu|av-mtr--|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E23.7-affecter-versement-du-prestataire-attente` #42 « AV-MTR-2027-000014 »

## `contenu|av-par--|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E23.7-affecter-versement-du-prestataire-attente` #46 « AV-PAR-2027-000021 »

## `contenu|av-vin--|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E23.7-affecter-versement-du-prestataire-attente` #44 « AV-VIN-2027-000007 »

## `contenu|connecter un autre compte|` · 6 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N23.8-compte-de-la-societe-branche` #22 « Connecter un autre compte »
  - suggestion : `N23.11-compte-stripe-refuse` (0.67) · Retour de Stripe : compte refusé
  - suggestion : `N23.8-fenetre-brancher-le-compte-de-la-societe` (0.67) · Connecter votre compte Stripe : fenêtre
  - suggestion : `E23.1-fiche-facture-trop-percu` (0.33) · Facture · trop-perçu d’un paiement en ligne

## `contenu|importer un relevé|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E23.7-affecter-versement-du-prestataire-attente` #26 « Importer un relevé »

## `contenu|nouveau lien|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E23.1-fiche-facture-fenetre-lien-cree` #40 « Nouveau lien »
  - suggestion : `E23.1-fiche-facture-fenetre-nouveau-lien` (1.0) · Fiche d’une facture : fenêtre « Nouveau lien »
  - suggestion : `E23.1-message-envoye-payer-en-ligne` (1.0) · Fiche d’une facture : message envoyé, payer la facture en ligne
  - suggestion : `E23.1-fiche-facture-contestation` (0.5) · Fiche d’une facture : paiement en ligne contesté

## `contenu|télécharger|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E23.7-affecter-versement-du-prestataire-attente` #27 « Télécharger »

## `contenu|voir le paiement du|go` · 6 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `F23.1-paiements-liste-filtre-paiement-en-ligne` #46 « Voir le paiement du 03/12/2027 »
  - ailleurs : 06:E6.11-paiement-aucun-document-du, 06:E6.11-paiement-en-ligne-choisi, 06:E6.11-paiement-en-ligne-sans-compte-stripe

## `contenu|voir les chiffres|grvoir` · 6 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E23.9-a-faire-societe` #47 « Voir les chiffres »

## `contenu||go` · 6 élément(s) · 2 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E23.9-a-faire-societe` #56 « 10 »

## `fenetre|annuler|` · 6 élément(s) · 6 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `E23.1-fiche-facture-fenetre-nouveau-lien` #46 « Annuler »
  - suggestion : `E23.1-fiche-facture-paiement-en-attente` (0.902) · Fiche d’une facture : paiement en ligne en attente
  - suggestion : `E23.1-fiche-facture-contestation` (0.881) · Fiche d’une facture : paiement en ligne contesté
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` (0.85) · Fiche de la facture · lien de paiement retiré · PILIQI

## `contenu|connecter votre compte stripe|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `N23.8-compte-de-la-societe-non-branche` #21 « Connecter votre compte Stripe »
  - suggestion : `N23.8-fenetre-brancher-le-compte-de-la-societe` (1.0) · Connecter votre compte Stripe : fenêtre
  - suggestion : `EM23.3-email-alerte-de-securite-branche` (0.67) · E-mail : alerte de sécurité, compte connecté
  - suggestion : `EM23.3-email-alerte-de-securite-debranche` (0.67) · E-mail : alerte de sécurité, compte débranché

## `contenu|retirer le lien|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `E23.1-fiche-facture-fenetre-lien-cree` #41 « Retirer le lien »
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` (1.0) · Fiche de la facture · lien de paiement retiré · PILIQI
  - suggestion : `E23.1-fiche-facture-fenetre-nouveau-lien` (0.5) · Fiche d’une facture : fenêtre « Nouveau lien »
  - suggestion : `E23.1-fiche-facture-lien-devis-signe-hors-etablissement` (0.5) · Fiche d’une facture : lien refusé sous sept jours

## `contenu|valider|` · 5 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-a-affecter` #43 « Valider »

## `contenu|voir la pièce|` · 5 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-a-affecter` #49 « Voir la pièce »

## `contenu|brouillons de facture · devis qui expire · achat à valider · pièce du fournisseur manquante · produit en stock bas · avoirs non utilisés ()|go` · 4 élément(s) · 2 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E23.9-a-faire-societe` #57 « 2 brouillons de facture · 1 devis qui expire · 1 achat à valider · 1 pièce du fournisseur manquante · 1 produit en stock bas · 3 avoirs non utilisés (251,80 €) »
  - suggestion : `E23.9-a-faire-etablissement-proprietaire` · « À faire » de l’établissement : propriétaire
  - suggestion : `E23.9-a-faire-etablissement-responsable` · « À faire » de l’établissement : responsable
  - ailleurs : 09-exemples:N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me, 11:E11.1-tableau-de-bord-du-proprietaire, 26:F26.20-menu-du-compte-panneau-proprietaire

## `contenu|classer|` · 4 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-a-affecter` #63 « Classer »

## `contenu|couper le compte|` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `N23.8-compte-de-la-societe-branche` #21 « Couper le compte »
  - suggestion : `N23.12-fenetre-couper-compte-compte-propre-etablissemen` (1.0) · Fenêtre couper le compte propre d’un établissement · PILIQI
  - suggestion : `N23.12-fenetre-couper-compte-compte-propre-etablissemen-apres` (1.0) · Compte propre de Montreuil, coupé · PILIQI
  - suggestion : `N23.8-compte-stripe-societe-etat-coupe-page-n23-8-apre` (1.0) · Compte Stripe de la société, coupé · PILIQI

## `contenu|dossiers|` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` #26 « Dossiers »

## `contenu|déconnexion|umout` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E23.9-a-faire-etablissement-proprietaire` #33 « Déconnexion »

## `contenu|tk-par--|` · 4 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` #57 « TK-PAR-2027-008971 »

## `contenu|ouvrir « intégrations »|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `EM23.3-email-alerte-de-securite-branche` #0 « Ouvrir « Intégrations » »
  - suggestion : `E23.10-menu-societe-integrations` (1.0) · Menu de la société : « Intégrations »
  - suggestion : `N23.5-integrations-administrateur` (1.0) · Intégrations : vue d’un administrateur
  - suggestion : `N23.5-integrations-proprietaire` (1.0) · Intégrations : vue du propriétaire

## `contenu|payer sur la page de stripe|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N23.3-page-publique-a-payer` #3 « Payer 177,06 € sur la page de Stripe »
  - suggestion : `N23.3-page-publique-traceurs-acceptes` (1.0) · Lien de paiement : traceurs acceptés
  - suggestion : `N23.3-page-publique-traceurs-refuses` (1.0) · Lien de paiement : traceurs refusés
  - suggestion : `E23.1-fiche-facture-remboursement-a-noter` (0.5) · Fiche d’une facture : remboursement à noter

## `contenu|reconnecter le compte|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N23.8-compte-stripe-propre-creteil-soleil-etat-coupe-m` #21 « Reconnecter le compte »
  - suggestion : `EM23.2-email-compte-a-reconnecter` (1.0) · E-mail : compte à reconnecter
  - suggestion : `N23.1-compte-a-reconnecter` (1.0) · Paiement en ligne : compte à reconnecter
  - suggestion : `E23.1-lien-de-paiement-refus-compte-non-branche` (0.5) · Lien de paiement refusé : compte non branché

## `contenu|retirer le palier|prx` · 3 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.2-modele-relance-payer-en-ligne` #33 « Retirer le palier »
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` (0.5) · Fiche de la facture · lien de paiement retiré · PILIQI

## `fenetre|affecter|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `E23.7-affecter-versement-du-prestataire-attente` #52 « Affecter »
  - suggestion : `E23.7-affecter-versement-du-prestataire-charge` (1.0) · Affecter une opération : frais vers la charge de Stripe
  - suggestion : `E23.7-affecter-versement-du-prestataire-choix` (1.0) · Affecter une opération : versement de Stripe
  - suggestion : `E23.7-banque-versements-du-prestataire` (1.0) · Banque : versements de Stripe

## `fenetre|ajouter une part|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `E23.7-affecter-versement-du-prestataire-attente` #49 « Ajouter une part »
  - suggestion : `E23.7-affecter-versement-du-prestataire-choix` (0.5) · Affecter une opération : versement de Stripe

## `menu|IB Inès B. Membre du cabinet|ca cabinet exemple siren` · 3 élément(s) · 3 page(s)
- motif : menu : aucune page ne porte ce libellé comme entrée active (écran peut-être dessiné sous un autre nom)
- premier : `R23.1-ventes-et-achats-encaissements-paiement-en-ligne` #4 « CA Cabinet Exemple SIREN 009 900 119 »

## `menu|IB Inès B. Membre du cabinet|mobile express` · 3 élément(s) · 3 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `R23.1-ventes-et-achats-encaissements-paiement-en-ligne` #17 « 0641 Mobile Express »
  - suggestion : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` · Ventes et achats : clôtures avec paiement en ligne

## `menu|IB Inès B. Membre du cabinet|règles fiscales veille et mises à jour` · 3 élément(s) · 3 page(s)
- motif : menu : aucune page ne porte ce libellé comme entrée active (écran peut-être dessiné sous un autre nom)
- premier : `R23.1-ventes-et-achats-encaissements-paiement-en-ligne` #22 « Règles fiscales 2027.4 Veille et mises à jour »

## `contenu|achats|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` #47 « Achats 22 »
  - suggestion : `R23.1-ventes-et-achats-encaissements-paiement-en-ligne` (1.0) · Ventes et achats : encaissements en ligne

## `contenu|annuler la nomination|m1nomannuler` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E23.9-a-faire-societe` #38 « Annuler la nomination »

## `contenu|arrêter l’état au|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-a-affecter` #61 « Arrêter l’état au 30/11 »
  - suggestion : `E23.1-message-envoye-recu-de-paiement` (0.5) · Facture · message envoyé
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` (0.5) · Fiche de la facture · lien de paiement retiré · PILIQI
  - suggestion : `N23.10-banque-versement-du-compte-de-la-societe` (0.5) · Banque : versement du compte Stripe de la société

## `contenu|carte microsd go|go` · 2 élément(s) · 2 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E23.9-a-faire-etablissement-proprietaire` #63 « Carte microSD 128 Go »
  - ailleurs : 26:N26.20-produits-panneau-etablissement-vue-s-haddad-prop, 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse

## `contenu|ce n’est pas le bon compte|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N23.11-confirmer-le-compte-stripe` #22 « Ce n’est pas le bon compte »
  - suggestion : `E23.1-lien-de-paiement-refus-compte-non-branche` (1.0) · Lien de paiement refusé : compte non branché
  - suggestion : `EM23.2-email-compte-a-reconnecter` (1.0) · E-mail : compte à reconnecter
  - suggestion : `EM23.3-email-alerte-de-securite-branche` (1.0) · E-mail : alerte de sécurité, compte connecté

## `contenu|clôtures de caisse|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` #49 « Clôtures de caisse 4 »
  - suggestion : `N23.13-contre-passer-un-paiement-en-ligne-fenetre` (0.5) · Contre-passer un paiement en ligne : la fenêtre

## `contenu|confirmer|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E23.9-a-faire-societe` #31 « Confirmer »
  - suggestion : `N23.11-confirmer-le-compte-stripe` (1.0) · Retour de Stripe : confirmer le compte

## `contenu|encaissements|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` #48 « Encaissements 310 »
  - suggestion : `F23.1-cloture-du-jour-paiement-en-ligne` (1.0) · Clôture du jour : ligne « Paiement en ligne »
  - suggestion : `R23.1-ventes-et-achats-encaissements-paiement-en-ligne` (1.0) · Ventes et achats : encaissements en ligne

## `contenu|exporter|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` #52 « Exporter »

## `contenu|fac-mtr--|go` · 2 élément(s) · 2 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E23.9-a-faire-etablissement-proprietaire` #60 « FAC-MTR-2027-000391 »
  - suggestion : `E23.1-fiche-facture-contestation` · Fiche d’une facture : paiement en ligne contesté
  - suggestion : `E23.1-fiche-facture-fenetre-lien-cree` · Fiche d’une facture : lien créé
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` · Fiche de la facture · lien de paiement retiré · PILIQI
  - ailleurs : 06:F6.10-fiche-ticket-sans-bouton-avoir, 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante

## `contenu|facture d’achat|go` · 2 élément(s) · 2 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E23.9-a-faire-etablissement-proprietaire` #32 « Facture d’achat »
  - ailleurs : 09-exemples:X9.0-factures-recues-exemples, 09-exemples:X9.1-facture-recue-loyer, 09-exemples:X9.10-facture-recue-cadeaux

## `contenu|facturer|go` · 2 élément(s) · 2 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E23.9-a-faire-etablissement-proprietaire` #42 « Facturer »
  - suggestion : `E23.1-lien-de-paiement-refus-devis` · Lien de paiement refusé : devis
  - ailleurs : 26:N26.20-devis-panneau-etablissement-vue-s-haddad-proprie, 07:E7.1-devis-colonne-envoi, 07:E7.1-devis-etat-retracte

## `contenu|garder|m1nomgarder` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E23.9-a-faire-societe` #39 « Garder »

## `contenu|lire l’annonce|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E23.9-a-faire-societe` #36 « Lire l’annonce »

## `contenu|lire l’avis|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E23.9-a-faire-societe` #34 « Lire l’avis »

## `contenu|noter|go` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E23.9-a-faire-etablissement-proprietaire` #45 « Noter »
  - suggestion : `E23.1-fiche-facture-remboursement-a-noter` (1.0) · Fiche d’une facture : remboursement à noter

## `contenu|nouveau devis|go` · 2 élément(s) · 2 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E23.9-a-faire-etablissement-proprietaire` #31 « Nouveau devis »
  - suggestion : `E23.1-lien-de-paiement-refus-devis` · Lien de paiement refusé : devis
  - ailleurs : 26:N26.20-devis-panneau-etablissement-vue-s-haddad-proprie, 07:E7.1-devis-colonne-envoi, 07:E7.1-devis-etat-retracte

## `contenu|produits en stock bas|go` · 2 élément(s) · 2 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E23.9-a-faire-etablissement-proprietaire` #62 « Produits en stock bas »
  - ailleurs : 26:N26.20-produits-panneau-etablissement-vue-s-haddad-prop, 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse

## `contenu|préparer le zip du mois|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` #51 « Préparer le ZIP du mois »
  - suggestion : `N23.12-fenetre-couper-compte-compte-propre-etablissemen-apres` (0.5) · Compte propre de Montreuil, coupé · PILIQI
  - suggestion : `N23.8-compte-stripe-propre-creteil-soleil-etat-coupe-m` (0.5) · Compte Stripe de Créteil · Soleil, coupé · PILIQI
  - suggestion : `N23.8-compte-stripe-societe-etat-coupe-page-n23-8-apre` (0.5) · Compte Stripe de la société, coupé · PILIQI

## `contenu|relancer|frel` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E23.3-facture-relancer-lien` #37 « Relancer »
  - suggestion : `N23.3-fiche-facture-fac-mtr-2027-000391-apres-relance` (1.0) · Fiche de la facture · après la relance · PILIQI

## `contenu|toutes les factures|go` · 2 élément(s) · 2 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `E23.9-a-faire-etablissement-proprietaire` #53 « Toutes les factures »
  - suggestion : `E23.1-fiche-facture-contestation` · Fiche d’une facture : paiement en ligne contesté
  - suggestion : `E23.1-fiche-facture-fenetre-lien-cree` · Fiche d’une facture : lien créé
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` · Fiche de la facture · lien de paiement retiré · PILIQI

## `contenu|valider les propositions prêtes|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-a-affecter` #42 « Valider les 5 propositions prêtes »

## `contenu|valider|go` · 2 élément(s) · 2 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E23.9-a-faire-etablissement-proprietaire` #43 « Valider »
  - ailleurs : 09-exemples:X9.0-factures-recues-exemples, 09-exemples:X9.1-facture-recue-loyer, 09-exemples:X9.10-facture-recue-cadeaux

## `contenu|ventes|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` #46 « Ventes 140 »
  - suggestion : `R23.1-ventes-et-achats-encaissements-paiement-en-ligne` (1.0) · Ventes et achats : encaissements en ligne

## `contenu|voir la liste|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E23.9-a-faire-societe` #30 « Voir la liste »

## `contenu|voir les avoirs|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E23.9-a-faire-etablissement-proprietaire` #64 « Voir les avoirs »
  - suggestion : `E23.1-fiche-facture-trop-percu` (1.0) · Facture · trop-perçu d’un paiement en ligne

## `contenu|voir les factures à encaisser|go` · 2 élément(s) · 2 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E23.9-a-faire-etablissement-proprietaire` #61 « Voir les factures à encaisser »
  - suggestion : `E23.1-fiche-facture-contestation` · Fiche d’une facture : paiement en ligne contesté
  - suggestion : `E23.1-fiche-facture-fenetre-lien-cree` · Fiche d’une facture : lien créé
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` · Fiche de la facture · lien de paiement retiré · PILIQI
  - ailleurs : 06:F6.10-fiche-ticket-sans-bouton-avoir, 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante

## `contenu|vérifié après appel|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E23.9-a-faire-societe` #32 « Vérifié après appel »
  - suggestion : `E23.6-menu-etablissement-paiement-en-ligne` (0.33) · Menu d’un établissement : « Paiement en ligne »
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` (0.33) · Fiche de la facture · lien de paiement retiré · PILIQI
  - suggestion : `N23.12-fenetre-couper-compte-compte-propre-etablissemen-apres` (0.33) · Compte propre de Montreuil, coupé · PILIQI

## `contenu|z-par--|` · 2 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` #53 « Z-PAR-2027-000228 »

## `contenu|émettre|go` · 2 élément(s) · 2 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E23.9-a-faire-etablissement-proprietaire` #41 « Émettre »
  - suggestion : `E23.1-fiche-facture-contestation` · Fiche d’une facture : paiement en ligne contesté
  - suggestion : `E23.1-fiche-facture-fenetre-lien-cree` · Fiche d’une facture : lien créé
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` · Fiche de la facture · lien de paiement retiré · PILIQI
  - ailleurs : 06:F6.10-fiche-ticket-sans-bouton-avoir, 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante

## `fenetre|annuler|mclose` · 2 élément(s) · 2 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `E23.3-facture-envoyer-par-e-mail-lien` #43 « Annuler »
  - suggestion : `E23.6-menu-etablissement-paiement-en-ligne` (0.782) · Menu d’un établissement : « Paiement en ligne »
  - suggestion : `E23.1-fiche-facture-contestation` (0.71) · Fiche d’une facture : paiement en ligne contesté
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` (0.695) · Fiche de la facture · lien de paiement retiré · PILIQI

## `fenetre|couper|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N23.8-fenetre-couper-le-compte-de-la-societe` #29 « Couper »
  - suggestion : `N23.12-fenetre-couper-compte-compte-propre-etablissemen` (1.0) · Fenêtre couper le compte propre d’un établissement · PILIQI
  - suggestion : `N23.12-fenetre-couper-compte-compte-propre-etablissemen-apres` (1.0) · Compte propre de Montreuil, coupé · PILIQI
  - suggestion : `N23.8-compte-stripe-societe-etat-coupe-page-n23-8-apre` (1.0) · Compte Stripe de la société, coupé · PILIQI

## `fenetre|fermer|mclose` · 2 élément(s) · 2 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `E23.3-facture-envoyer-par-e-mail-lien` #40 « Fermer »
  - suggestion : `E23.6-menu-etablissement-paiement-en-ligne` (0.782) · Menu d’un établissement : « Paiement en ligne »
  - suggestion : `E23.1-fiche-facture-contestation` (0.71) · Fiche d’une facture : paiement en ligne contesté
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` (0.695) · Fiche de la facture · lien de paiement retiré · PILIQI

## `fenetre|noter le remboursement|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E23.8-rembourser-paiement-en-ligne` #39 « Noter le remboursement »
  - suggestion : `E23.1-fiche-facture-remboursement-a-noter` (1.0) · Fiche d’une facture : remboursement à noter
  - suggestion : `E23.8-rembourser-prerempli-depuis-la-facture` (0.5) · Rembourser : prérempli depuis la facture

## `fenetre|payer en ligne|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E23.2-modele-envoi-payer-en-ligne` #40 « Payer 295,10 € en ligne »
  - suggestion : `E23.1-message-envoye-payer-en-ligne` (1.0) · Fiche d’une facture : message envoyé, payer la facture en ligne
  - suggestion : `E23.2-modele-relance-payer-en-ligne` (1.0) · E-mail : relance avec « Payer en ligne »
  - suggestion : `E23.1-fiche-facture-contestation` (0.5) · Fiche d’une facture : paiement en ligne contesté

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|intégrations` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `E23.9-a-faire-societe` #18 « Intégrations »
  - suggestion : `N23.8-compte-de-la-societe-non-branche` · Compte Stripe de la société : non connecté
  - suggestion : `N23.8-compte-de-la-societe-branche` · Compte Stripe de la société : connecté
  - suggestion : `N23.8-compte-stripe-propre-creteil-soleil-etat-coupe-m` · Compte Stripe de Créteil · Soleil, coupé · PILIQI

## `contenu|accepter|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N23.3-page-publique-a-payer` #0 « Accepter »
  - suggestion : `N23.3-page-publique-traceurs-acceptes` (1.0) · Lien de paiement : traceurs acceptés

## `contenu|accepter|dvacc` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.1-lien-de-paiement-refus-devis` #37 « Accepter »
  - suggestion : `N23.3-page-publique-traceurs-acceptes` (1.0) · Lien de paiement : traceurs acceptés

## `contenu|afficher les lignes suivantes de la page|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.1-ventes-et-achats-encaissements-paiement-en-ligne` #67 « Afficher les 42 lignes suivantes de la page »
  - suggestion : `F23.1-paiements-liste-filtre-paiement-en-ligne` (0.5) · Liste des paiements : filtre « Paiement en ligne »

## `contenu|ajouter|pradd` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.2-modele-relance-payer-en-ligne` #36 « Ajouter »

## `contenu|banque|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-affecte` #29 « Banque »
  - suggestion : `E23.7-banque-versements-du-prestataire` (1.0) · Banque : versements de Stripe
  - suggestion : `N23.10-banque-versement-du-compte-de-la-societe` (1.0) · Banque : versement du compte Stripe de la société
  - suggestion : `N23.5-integrations-administrateur` (1.0) · Intégrations : vue d’un administrateur

## `contenu|charges|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-affecte` #28 « Charges »

## `contenu|clôture ↕|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `F23.1-paiements-liste-filtre-paiement-en-ligne` #43 « Clôture ↕ »
  - suggestion : `F23.1-cloture-du-jour-paiement-en-ligne` (1.0) · Clôture du jour : ligne « Paiement en ligne »

## `contenu|comptes|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-affecte` #31 « Comptes »

## `contenu|conseil et is|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-affecte` #36 « Conseil et IS »

## `contenu|contrôles|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-affecte` #33 « Contrôles »

## `contenu|demander au client|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-a-affecter` #50 « Demander au client »
  - suggestion : `E23.1-fiche-facture-trop-percu` (0.5) · Facture · trop-perçu d’un paiement en ligne
  - suggestion : `N23.3-page-du-prestataire` (0.5) · Page de Stripe

## `contenu|en savoir plus sur ces traceurs|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N23.3-page-publique-a-payer` #2 « En savoir plus sur ces traceurs »
  - suggestion : `N23.3-notice-savoir-plus-ces-traceurs-stripe-texte-ou` (1.0) · Traceurs de Stripe · PILIQI
  - suggestion : `N23.3-page-publique-traceurs-acceptes` (0.5) · Lien de paiement : traceurs acceptés
  - suggestion : `N23.3-page-publique-traceurs-refuses` (0.5) · Lien de paiement : traceurs refusés

## `contenu|enregistrer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.2-modele-relance-payer-en-ligne` #37 « Enregistrer »

## `contenu|factures|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.1-fiche-facture-lien-devis-signe-hors-etablissement` #32 « Factures »

## `contenu|fiche|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-affecte` #25 « Fiche »

## `contenu|juridique|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-affecte` #35 « Juridique »

## `contenu|mission|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-affecte` #37 « Mission »

## `contenu|noter le remboursement|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.1-fiche-facture-remboursement-a-noter` #38 « Noter le remboursement »
  - suggestion : `E23.8-rembourser-paiement-en-ligne` (0.5) · Rembourser : mode « Paiement en ligne »
  - suggestion : `E23.8-rembourser-prerempli-depuis-la-facture` (0.5) · Rembourser : prérempli depuis la facture

## `contenu|nouveau paiement n|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `F23.1-paiements-liste-filtre-paiement-en-ligne` #33 « Nouveau paiement N »
  - ailleurs : 06:E6.11-paiement-aucun-document-du, 06:E6.11-paiement-en-ligne-choisi, 06:E6.11-paiement-en-ligne-sans-compte-stripe

## `contenu|nouvelle facture|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E23.9-a-faire-etablissement-responsable` #34 « Nouvelle facture »
  - suggestion : `E23.1-fiche-facture-contestation` · Fiche d’une facture : paiement en ligne contesté
  - suggestion : `E23.1-fiche-facture-fenetre-lien-cree` · Fiche d’une facture : lien créé
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` · Fiche de la facture · lien de paiement retiré · PILIQI
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|nouvelle version|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.1-lien-de-paiement-refus-devis` #35 « Nouvelle version »

## `contenu|ouvrir la facture|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `EM23.1-email-paiement-en-ligne-conteste` #0 « Ouvrir la facture »
  - suggestion : `E23.1-fiche-facture-contestation` (1.0) · Fiche d’une facture : paiement en ligne contesté
  - suggestion : `E23.1-fiche-facture-fenetre-lien-cree` (1.0) · Fiche d’une facture : lien créé
  - suggestion : `E23.1-fiche-facture-fenetre-nouveau-lien` (1.0) · Fiche d’une facture : fenêtre « Nouveau lien »

## `contenu|paie et dsn|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-affecte` #34 « Paie et DSN »
  - suggestion : `E23.1-lien-de-paiement-refus-devis` (1.0) · Lien de paiement refusé : devis
  - suggestion : `N23.3-page-du-prestataire` (1.0) · Page de Stripe

## `contenu|payer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N23.3-page-du-prestataire` #0 « Payer 177,06 € »
  - suggestion : `E23.1-lien-de-paiement-refus-rien-a-payer` (1.0) · Lien de paiement refusé : facture soldée
  - suggestion : `E23.1-message-envoye-payer-en-ligne` (1.0) · Fiche d’une facture : message envoyé, payer la facture en ligne
  - suggestion : `E23.2-modele-envoi-payer-en-ligne` (1.0) · E-mail : envoi d’une facture avec « Payer en ligne »

## `contenu|pièces|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-affecte` #26 « Pièces »

## `contenu|politique de confidentialité de stripe|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N23.3-notice-savoir-plus-ces-traceurs-stripe-texte-ou` #0 « Politique de confidentialité de Stripe »
  - suggestion : `E23.1-fiche-facture-remboursement-a-noter` (0.33) · Fiche d’une facture : remboursement à noter
  - suggestion : `E23.1-message-envoye-recu-paiement-en-ligne` (0.33) · Fiche d’une facture payée en ligne : reçu envoyé de lui-même
  - suggestion : `E23.7-affecter-versement-du-prestataire-attente` (0.33) · Affecter une opération : frais en attente

## `contenu|rappeler au client|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.1-lien-de-paiement-refus-devis` #40 « Rappeler au client »
  - suggestion : `E23.1-fiche-facture-trop-percu` (0.5) · Facture · trop-perçu d’un paiement en ligne
  - suggestion : `N23.3-page-du-prestataire` (0.5) · Page de Stripe

## `contenu|reconnecter|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `EM23.2-email-compte-a-reconnecter` #0 « Reconnecter »
  - suggestion : `N23.1-compte-a-reconnecter` (1.0) · Paiement en ligne : compte à reconnecter

## `contenu|refuser|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N23.3-page-publique-a-payer` #1 « Refuser »
  - suggestion : `N23.3-page-publique-traceurs-refuses` (1.0) · Lien de paiement : traceurs refusés

## `contenu|refuser|dvref` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.1-lien-de-paiement-refus-devis` #38 « Refuser »
  - suggestion : `N23.3-page-publique-traceurs-refuses` (1.0) · Lien de paiement : traceurs refusés

## `contenu|rembourser|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.1-fiche-facture-trop-percu` #38 « Rembourser »
  - suggestion : `E23.8-rembourser-paiement-en-ligne` (1.0) · Rembourser : mode « Paiement en ligne »
  - suggestion : `E23.8-rembourser-prerempli-depuis-la-facture` (1.0) · Rembourser : prérempli depuis la facture

## `contenu|renvoyer par e-mail|dvenv` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.1-lien-de-paiement-refus-devis` #36 « Renvoyer par e-mail »
  - suggestion : `E23.1-message-envoye-payer-en-ligne` (0.5) · Fiche d’une facture : message envoyé, payer la facture en ligne
  - suggestion : `E23.1-message-envoye-recu-paiement-en-ligne` (0.5) · Fiche d’une facture payée en ligne : reçu envoyé de lui-même
  - suggestion : `E23.2-modele-envoi-payer-en-ligne` (0.5) · E-mail : envoi d’une facture avec « Payer en ligne »

## `contenu|retirer le lien de réponse|dvlien` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.1-lien-de-paiement-refus-devis` #39 « Retirer le lien de réponse »
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` (0.67) · Fiche de la facture · lien de paiement retiré · PILIQI
  - suggestion : `E23.1-fiche-facture-fenetre-lien-cree` (0.33) · Fiche d’une facture : lien créé
  - suggestion : `E23.1-fiche-facture-fenetre-nouveau-lien` (0.33) · Fiche d’une facture : fenêtre « Nouveau lien »

## `contenu|retour à la page de paiement|` · 1 élément(s) · 1 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `N23.3-notice-savoir-plus-ces-traceurs-stripe-texte-ou` #2 « Retour à la page de paiement »
  - suggestion : `N23.4-retour-en-attente` (1.0) · Retour de Stripe : paiement en attente
  - suggestion : `N23.4-retour-refuse` (1.0) · Retour de Stripe : paiement non fait
  - suggestion : `N23.4-retour-reussi` (1.0) · Retour de Stripe : paiement réussi

## `contenu|réglages des témoins de stripe|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N23.3-notice-savoir-plus-ces-traceurs-stripe-texte-ou` #1 « Réglages des témoins de Stripe »
  - suggestion : `E23.1-fiche-facture-remboursement-a-noter` (0.33) · Fiche d’une facture : remboursement à noter
  - suggestion : `E23.1-message-envoye-recu-paiement-en-ligne` (0.33) · Fiche d’une facture payée en ligne : reçu envoyé de lui-même
  - suggestion : `E23.7-affecter-versement-du-prestataire-attente` (0.33) · Affecter une opération : frais en attente

## `contenu|synthèse|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-affecte` #24 « Synthèse »

## `contenu|tva|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-affecte` #32 « TVA »

## `contenu|ventes et achats|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-affecte` #27 « Ventes et achats »
  - suggestion : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` (1.0) · Ventes et achats : clôtures avec paiement en ligne
  - suggestion : `R23.1-ventes-et-achats-encaissements-paiement-en-ligne` (1.0) · Ventes et achats : encaissements en ligne

## `contenu|vers-qf-|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N23.7-banque-societe-apres-affectation-versement-strip` #28 « VERS-7Q2F-1202 »
  - suggestion : `E23.7-affecter-versement-du-prestataire-charge` (0.5) · Affecter une opération : frais vers la charge de Stripe
  - suggestion : `N23.3-notice-savoir-plus-ces-traceurs-stripe-texte-ou` (0.5) · Traceurs de Stripe · PILIQI

## `contenu|voir les chiffres|grmvoir` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.9-a-faire-etablissement-proprietaire` #65 « Voir les chiffres »

## `contenu|z-mtr--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` #54 « Z-MTR-2027-000228 »

## `contenu|z-vin--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` #55 « Z-VIN-2027-000228 »

## `contenu|échanges|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-affecte` #38 « Échanges »

## `contenu|écritures|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `R23.2-banque-versement-du-prestataire-affecte` #30 « Écritures »

## `fenetre|aperçu|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.3-facture-envoyer-par-e-mail-lien` #41 « Aperçu »
  - suggestion : `E23.2-modele-envoi-payer-en-ligne` (1.0) · E-mail : envoi d’une facture avec « Payer en ligne »
  - suggestion : `E23.2-modele-relance-payer-en-ligne` (1.0) · E-mail : relance avec « Payer en ligne »

## `fenetre|confirmer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N23.8-fenetre-double-authentification` #24 « Confirmer »
  - suggestion : `N23.11-confirmer-le-compte-stripe` (1.0) · Retour de Stripe : confirmer le compte

## `fenetre|continuer vers stripe|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N23.8-fenetre-brancher-le-compte-de-la-societe` #24 « Continuer vers Stripe »
  - suggestion : `E23.7-affecter-versement-du-prestataire-charge` (0.67) · Affecter une opération : frais vers la charge de Stripe
  - suggestion : `N23.3-notice-savoir-plus-ces-traceurs-stripe-texte-ou` (0.67) · Traceurs de Stripe · PILIQI
  - suggestion : `N23.7-banque-societe-apres-affectation-versement-strip` (0.67) · Banque de la société · versement de Stripe affecté · PILIQI

## `fenetre|contre-passer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N23.13-contre-passer-un-paiement-en-ligne-fenetre` #43 « Contre-passer »
  - suggestion : `E23.1-fiche-facture-paiement-en-ligne-recu` (1.0) · Fiche d’une facture : payée en ligne
  - suggestion : `N23.13-contre-passer-un-paiement-en-ligne` (1.0) · Contre-passer un paiement en ligne : la fiche
  - suggestion : `N23.13-fiche-facture-fac-mtr-2027-000394-apres-contre-p` (1.0) · Fiche de la facture · paiement en ligne contre-passé · PILIQI

## `fenetre|copier le lien|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.1-fiche-facture-fenetre-lien-cree` #45 « Copier le lien »
  - suggestion : `E23.1-fiche-facture-fenetre-nouveau-lien` (0.5) · Fiche d’une facture : fenêtre « Nouveau lien »
  - suggestion : `E23.1-fiche-facture-lien-devis-signe-hors-etablissement` (0.5) · Fiche d’une facture : lien refusé sous sept jours
  - suggestion : `E23.1-fiche-facture-paiement-en-attente` (0.5) · Fiche d’une facture : paiement en ligne en attente

## `fenetre|créer un nouveau lien|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.1-fiche-facture-fenetre-nouveau-lien` #45 « Créer un nouveau lien »
  - suggestion : `E23.1-message-envoye-payer-en-ligne` (0.67) · Fiche d’une facture : message envoyé, payer la facture en ligne
  - suggestion : `E23.1-fiche-facture-contestation` (0.33) · Fiche d’une facture : paiement en ligne contesté
  - suggestion : `E23.1-fiche-facture-fenetre-lien-cree` (0.33) · Fiche d’une facture : lien créé

## `fenetre|envoyer par e-mail|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.1-fiche-facture-fenetre-lien-cree` #46 « Envoyer par e-mail »
  - suggestion : `E23.3-facture-envoyer-par-e-mail-lien` (1.0) · Envoyer par e-mail : joindre le lien de paiement
  - suggestion : `E23.1-message-envoye-payer-en-ligne` (0.5) · Fiche d’une facture : message envoyé, payer la facture en ligne
  - suggestion : `E23.1-message-envoye-recu-paiement-en-ligne` (0.5) · Fiche d’une facture payée en ligne : reçu envoyé de lui-même

## `fenetre|envoyer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.3-facture-envoyer-par-e-mail-lien` #42 « Envoyer »

## `fenetre|mettre en attente|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.7-affecter-versement-du-prestataire-attente` #50 « Mettre en attente »
  - suggestion : `E23.1-fiche-facture-paiement-en-attente` (0.5) · Fiche d’une facture : paiement en ligne en attente
  - suggestion : `N23.3-page-publique-en-attente` (0.5) · Lien de paiement : paiement en attente
  - suggestion : `N23.4-retour-en-attente` (0.5) · Retour de Stripe : paiement en attente

## `fenetre|relancer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E23.3-facture-relancer-lien` #41 « Relancer »
  - suggestion : `N23.3-fiche-facture-fac-mtr-2027-000391-apres-relance` (1.0) · Fiche de la facture · après la relance · PILIQI

## `menu|AB A. Bernard Administrateur de tous les établissements|mo mobile express siren` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `N23.5-integrations-administrateur` #4 « MO MOBILE EXPRESS SIREN 005 569 900 »
  - suggestion : `E23.9-a-faire-societe` · « À faire » de la société : paiement en ligne
  - suggestion : `E23.10-menu-societe-integrations` · Menu de la société : « Intégrations »

## `menu|AB A. Bernard Administrateur de tous les établissements|tableau de bord` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `N23.5-integrations-administrateur` #5 « Tableau de bord »
  - suggestion : `E23.9-a-faire-societe` · « À faire » de la société : paiement en ligne
  - suggestion : `E23.10-menu-societe-integrations` · Menu de la société : « Intégrations »

## `menu|CD Claire D. Propriétaire du cabinet|atelier morel` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` #14 « 0427 Atelier Morel »
  - suggestion : `R23.2-banque-versement-du-prestataire-a-affecter` · Banque du dossier : versement de Stripe à affecter
  - suggestion : `R23.2-banque-versement-du-prestataire-affecte` · Banque du dossier : versement de Stripe affecté

## `menu|CD Claire D. Propriétaire du cabinet|ca cabinet exemple siren` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page ne porte ce libellé comme entrée active (écran peut-être dessiné sous un autre nom)
- premier : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` #4 « CA Cabinet Exemple SIREN 009 900 119 »

## `menu|CD Claire D. Propriétaire du cabinet|lebrun mobile` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` #17 « 0633 Lebrun Mobile »
  - suggestion : `R23.1-ventes-et-achats-encaissements-paiement-en-ligne` · Ventes et achats : encaissements en ligne

## `menu|CD Claire D. Propriétaire du cabinet|règles fiscales veille et mises à jour` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page ne porte ce libellé comme entrée active (écran peut-être dessiné sous un autre nom)
- premier : `R23.1-ventes-et-achats-clotures-paiement-en-ligne` #25 « Règles fiscales 2027.4 Veille et mises à jour »

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|mt montreuil · croix-de-chavaux mobile express · mtr` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `E23.9-a-faire-etablissement-responsable` #4 « MT Montreuil · Croix-de-Chavaux MOBILE EXPRESS · MTR »
  - suggestion : `E23.9-a-faire-etablissement-proprietaire` · « À faire » de l’établissement : propriétaire

## `menu|IB Inès B. Membre du cabinet|atelier morel` · 1 élément(s) · 1 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `R23.1-ventes-et-achats-encaissements-paiement-en-ligne` #14 « 0427 Atelier Morel »
  - suggestion : `R23.2-banque-versement-du-prestataire-a-affecter` · Banque du dossier : versement de Stripe à affecter
  - suggestion : `R23.2-banque-versement-du-prestataire-affecte` · Banque du dossier : versement de Stripe affecté

## `menu|RD R. Diallo Vendeur · SAS Mobile Express|factures` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `N23.7-page-non-ouverte-a-votre-compte` #10 « Factures »
  - suggestion : `E23.1-fiche-facture-contestation` · Fiche d’une facture : paiement en ligne contesté
  - suggestion : `N23.1-fiche-facture-avec-lien-retire-section-paiement` · Fiche de la facture · lien de paiement retiré · PILIQI
  - suggestion : `E23.1-fiche-facture-paiement-en-attente` · Fiche d’une facture : paiement en ligne en attente

## `menu|RD R. Diallo Vendeur · SAS Mobile Express|mt montreuil · croix-de-chavaux mobile express · mtr` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `N23.7-page-non-ouverte-a-votre-compte` #4 « MT Montreuil · Croix-de-Chavaux MOBILE EXPRESS · MTR »
  - suggestion : `E23.9-a-faire-etablissement-proprietaire` · « À faire » de l’établissement : propriétaire
  - suggestion : `E23.9-a-faire-etablissement-responsable` · « À faire » de l’établissement : responsable

## `menu|RD R. Diallo Vendeur · SAS Mobile Express|paiements` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `N23.7-page-non-ouverte-a-votre-compte` #12 « Paiements »
  - suggestion : `F23.1-paiements-liste-filtre-paiement-en-ligne` · Liste des paiements : filtre « Paiement en ligne »

## `menu|RD R. Diallo Vendeur · SAS Mobile Express|tableau de bord` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `N23.7-page-non-ouverte-a-votre-compte` #5 « Tableau de bord »
  - suggestion : `E23.9-a-faire-etablissement-proprietaire` · « À faire » de l’établissement : propriétaire
  - suggestion : `E23.9-a-faire-etablissement-responsable` · « À faire » de l’établissement : responsable

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|mt montreuil · croix-de-chavaux mobile express · mtr` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `E23.9-a-faire-etablissement-proprietaire` #4 « MT Montreuil · Croix-de-Chavaux MOBILE EXPRESS · MTR »
  - suggestion : `E23.9-a-faire-etablissement-responsable` · « À faire » de l’établissement : responsable

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|paiement en ligne` · 1 élément(s) · 1 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `E23.6-menu-etablissement-paiement-en-ligne` #30 « Paiement en ligne »
  - suggestion : `N23.1-compte-a-reconnecter` · Paiement en ligne : compte à reconnecter
  - suggestion : `N23.1-compte-branche` · Paiement en ligne : compte connecté
  - suggestion : `N23.1-compte-coupe` · Paiement en ligne : compte coupé
