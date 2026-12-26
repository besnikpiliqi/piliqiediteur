# Éléments à décider · partie 06

2191 éléments à décider en 183 gestes distincts (clé = `zone|libellé|data-a`, ou `menu|compte|libellé`).
Une décision de règle (`regles`) par clé règle tous les éléments de la clé ; une décision d'élément (`elements`) règle un seul élément.

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|prix de vente` · 136 élément(s) · 136 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `N6.1-transformer-en-facture` #30 « Prix de vente »
  - suggestion : `N6.10-prix-vente-etablissement-montreuil-vu-s-haddad-p` · Prix de vente · propriétaire

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|relances` · 136 élément(s) · 136 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N6.1-transformer-en-facture` #31 « Relances »
  - suggestion : `N6.4-reglages-de-la-caisse` · Réglages de la caisse
  - suggestion : `N6.4-reglages-de-la-caisse-lecture-seule` · Réglages de la caisse · lecture seule
  - suggestion : `N6.4-reglages-de-la-caisse-especes` · Réglages de la caisse

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|les caisses` · 129 élément(s) · 129 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N6.1-transformer-en-facture` #14 « Les caisses »
  - suggestion : `E6.6-releves-especes-a-part` · Les caisses · espèces à part et paiements en ligne
  - suggestion : `E6.6-releves-compter-et-ecart` · Les caisses · « Compter » et colonne « Écart »
  - suggestion : `E6.6-releves-aucune-caisse` · Les caisses · journée sans caisse

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|avoirs` · 122 élément(s) · 122 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N6.1-transformer-en-facture` #12 « Avoirs »
  - suggestion : `E6.4-avoirs-nature` · Avoirs · filtre « Nature »
  - suggestion : `E6.4-fiche-avoir-d-annulation` · Fiche d’un avoir · avoir d’annulation d’un ticket transformé
  - suggestion : `E6.4-avoirs-colonne-rembourse` · Avoirs · colonne « Remboursé »

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|caisse sécurisée` · 122 élément(s) · 122 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N6.1-transformer-en-facture` #17 « Caisse sécurisée »
  - suggestion : `N6.6-archives-de-la-caisse` · Archives de la caisse
  - suggestion : `N6.6-archives-vide` · Archives de la caisse · aucune
  - suggestion : `N6.6-archives-echec` · Archives de la caisse · vérification échouée

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|clôtures de caisse` · 116 élément(s) · 116 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N6.1-transformer-en-facture` #15 « Clôtures de caisse »
  - suggestion : `N6.5-clotures-du-mois` · Clôtures du mois
  - suggestion : `N6.5-clotures-de-l-exercice` · Clôtures de l’exercice
  - suggestion : `N6.5-fiche-d-un-mois` · Fiche d’une clôture du mois

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|paiements` · 113 élément(s) · 113 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N6.1-transformer-en-facture` #13 « Paiements »
  - suggestion : `E6.5-paiements-modes-et-cloture` · Paiements · modes, colonne « Clôture »
  - suggestion : `E6.5-paiements-motif-de-la-contre-passation` · Paiements · motif dans la colonne « Correction »
  - suggestion : `E6.5-fiche-paiement-recu` · Fiche d’un paiement · reçu de paiement

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|factures` · 111 élément(s) · 111 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N6.2-retrouver-un-ticket` #11 « Factures »
  - suggestion : `E6.2-factures-nature-et-recherche` · Factures · filtre « Nature » et recherche par numéro
  - suggestion : `E6.2-factures-puces-transforme-et-cheque-impaye` · Factures · puces « Transformé » et « Chèque impayé »
  - suggestion : `E6.2-factures-liste-vide` · Factures · aucun résultat

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|caisse` · 106 élément(s) · 106 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N6.1-transformer-en-facture` #8 « Caisse »
  - suggestion : `E6.1-caisse-retrouver-un-ticket` · Caisse · « Retrouver un ticket »
  - suggestion : `E6.1-caisse-titres-restaurant` · Caisse · titres-restaurant et chèques-vacances
  - suggestion : `E6.1-caisse-refus-especes` · Caisse · refus des espèces au-delà de 1 000 €

## `contenu|ajouter un produit|pvprod` · 40 élément(s) · 40 page(s)
- motif : résultat à nommer
- premier : `N6.2-retrouver-un-ticket` #37 « Ajouter un produit »
  - suggestion : `E6.1-caisse-garantie-legale` (0.5) · Caisse · garantie légale et éco-contribution
  - suggestion : `E6.7-fiche-cloture-dimanche-a-zero` (0.5) · Fiche d’une clôture · dimanche sans vente
  - suggestion : `N6.6-archives-vide` (0.5) · Archives de la caisse · aucune

## `contenu|ajouter un service|pvserv` · 40 élément(s) · 40 page(s)
- motif : résultat à nommer
- premier : `N6.2-retrouver-un-ticket` #38 « Ajouter un service »

## `contenu|chercher un client|pvclcherche` · 40 élément(s) · 40 page(s)
- motif : résultat à nommer
- premier : `N6.2-retrouver-un-ticket` #36 « Chercher un client »
  - suggestion : `E6.1-caisse-client-non-resident` (0.5) · Caisse · client non résident
  - suggestion : `E6.10-avoir-d-acompte` (0.5) · Nouvel avoir · avoir d’acompte
  - suggestion : `E6.11-paiement-aucun-document-du` (0.5) · Nouveau paiement · aucun document dû

## `contenu|ajouter un mode de paiement|capadd` · 33 élément(s) · 33 page(s)
- motif : résultat à nommer
- premier : `N6.2-retrouver-un-ticket` #39 « Ajouter un mode de paiement »
  - suggestion : `E6.11-paiement-en-ligne-choisi` (0.67) · Nouveau paiement · mode « Paiement en ligne » choisi
  - suggestion : `E6.11-paiement-titres-restaurant-et-bulle` (0.67) · Nouveau paiement · modes et bulle de « Reçu le »
  - suggestion : `E6.5-paiements-modes-et-cloture` (0.67) · Paiements · modes, colonne « Clôture »

## `contenu|nouveau client|clnew` · 33 élément(s) · 33 page(s)
- motif : résultat à nommer
- premier : `N6.2-retrouver-un-ticket` #35 « Nouveau client »
  - suggestion : `E6.11-paiement-aucun-document-du` (1.0) · Nouveau paiement · aucun document dû
  - suggestion : `F6.6-paiement-tous-les-clients` (1.0) · Nouveau paiement · tous les clients qui doivent
  - suggestion : `E6.1-caisse-client-non-resident` (0.5) · Caisse · client non résident

## `contenu|retrouver un ticket|go` · 32 élément(s) · 32 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.2-retrouver-un-ticket` #33 « Retrouver un ticket »
  - suggestion : `N6.9-rembourser` · Rembourser
  - suggestion : `N6.9-rembourser-refus-montant` · Rembourser · plus que le crédit
  - suggestion : `N6.9-rembourser-especes` · Rembourser · en espèces
  - ailleurs : 07:E7.7-fiche-avoir-envois, 07:E7.7-fiche-avoir-retractation, 07:F7.6-fiche-avoir-envoyer-par-e-mail

## `contenu|voir le paiement du|go` · 32 élément(s) · 5 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E6.5-paiements-modes-et-cloture` #46 « Voir le paiement du 03/12/2027 »
  - suggestion : `N6.8-acompte-professionnel` · Encaisser un acompte · client professionnel
  - suggestion : `N6.8-acompte-particulier` · Encaisser un acompte · particulier
  - suggestion : `N6.8-acompte-refus-especes` · Encaisser un acompte · espèces refusées
  - ailleurs : 23:F23.1-paiements-liste-filtre-paiement-en-ligne, 26:E26.5-liste-paiements-telephone, 26:N26.20-paiements-panneau-etablissement-vue-fontaine-adm

## `contenu|afficher|go` · 31 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E6.8-registre-attestation-et-archives` #37 « Afficher »
  - suggestion : `N6.6-archives-de-la-caisse` · Archives de la caisse
  - suggestion : `N6.6-fichier-archive-signee-exercice-clos` · Archive signée · fichier
  - suggestion : `N6.6-archives-vide` · Archives de la caisse · aucune
  - ailleurs : 25:E25.9-attestation-version-majeure-et-signataire, 25:F25.10-attestation-version-majeure, 26:E26.5-liste-registre-telephone

## `contenu|client comptoir|pvclpick` · 29 élément(s) · 29 page(s)
- motif : résultat à nommer
- premier : `N6.2-retrouver-un-ticket` #34 « Client comptoir »
  - suggestion : `E6.1-caisse-client-non-resident` (1.0) · Caisse · client non résident
  - suggestion : `E6.11-paiement-aucun-document-du` (1.0) · Nouveau paiement · aucun document dû
  - suggestion : `F6.6-paiement-tous-les-clients` (1.0) · Nouveau paiement · tous les clients qui doivent

## `fenetre|fermer|` · 26 élément(s) · 23 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `N6.1-transformer-en-facture` #38 « Fermer »
  - suggestion : `E6.3-fiche-ticket-transformer-et-reimprimer` (0.965) · Fiche d’un ticket · « Transformer en facture » et « Réimprimer »
  - suggestion : `E6.3-fiche-garantie-legale` (0.856) · Fiche d’un ticket · garantie légale dans l’aperçu
  - suggestion : `F6.10-fiche-ticket-sans-bouton-avoir` (0.643) · Fiche d’un ticket · « Avoir » selon l’autorisation

## `contenu|télécharger le pdf|pdf` · 25 élément(s) · 25 page(s)
- motif : résultat à nommer
- premier : `N6.1-transformer-en-facture` #34 « Télécharger le PDF »
  - suggestion : `N6.5-fiche-d-un-mois` (1.0) · Fiche d’une clôture du mois
  - suggestion : `N6.6-archives-de-la-caisse` (1.0) · Archives de la caisse
  - suggestion : `N6.7-attestation-signee` (1.0) · Attestation · volet 2 signé

## `contenu|annuler|go` · 23 élément(s) · 23 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `N6.8-acompte-professionnel` #35 « Annuler »
  - suggestion : `N6.1-transformer-en-facture` (1.0) · Transformer en facture
  - suggestion : `N6.14-modele-repete-arreter` (1.0) · Modèle répété · arrêter

## `contenu|déplacer|` · 21 élément(s) · 18 page(s)
- motif : résultat à nommer
- premier : `N6.11-ventes-en-attente` #38 « Déplacer »

## `contenu|factures|go` · 21 élément(s) · 21 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `N6.1-transformer-en-facture` #33 « Factures »
  - suggestion : `N6.1-transformer-en-facture-adresse-manquante` · Transformer en facture · adresse du client manquante
  - suggestion : `N6.1-transformer-en-facture-ticket-du` · Transformer en facture · ticket resté dû
  - suggestion : `N6.1-transformer-en-facture-deja-transformee` · Transformer en facture · déjà transformé

## `contenu|supprimer|pvdel` · 21 élément(s) · 18 page(s)
- motif : résultat à nommer
- premier : `N6.11-ventes-en-attente` #39 « Supprimer »

## `contenu|voir z-mtr--|go` · 21 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E6.7-clotures-onglets-et-archives` #46 « Voir Z-MTR-2027-000258 »
  - suggestion : `N6.5-clotures-du-mois` · Clôtures du mois
  - suggestion : `N6.5-clotures-de-l-exercice` · Clôtures de l’exercice
  - suggestion : `N6.5-fiche-d-un-mois` · Fiche d’une clôture du mois
  - ailleurs : 08:E8.9-clotures-hebergement, 08:E8.9-clotures-location, 08:E8.9-clotures-restauration

## `contenu|z-mtr--|` · 20 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `N6.5-fiche-d-un-mois` #35 « Z-MTR-2027-000256 »

## `contenu|abandonner la vente|caab` · 19 élément(s) · 19 page(s)
- motif : résultat à nommer
- premier : `N6.11-ventes-en-attente` #34 « Abandonner la vente »
  - suggestion : `E6.1-caisse-connexion-perdue` (0.5) · Caisse · connexion perdue
  - suggestion : `E6.1-caisse-journee-cloturee` (0.5) · Caisse · journée clôturée
  - suggestion : `E6.1-caisse-numero-tgca-a-saisir` (0.5) · Caisse · numéro TGCA à saisir (Saint-Martin)

## `contenu|paiements|go` · 19 élément(s) · 19 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `N6.8-acompte-professionnel` #33 « Paiements »
  - suggestion : `N6.8-acompte-particulier` · Encaisser un acompte · particulier
  - suggestion : `N6.8-acompte-refus-especes` · Encaisser un acompte · espèces refusées
  - suggestion : `N6.8-acompte-depasse-le-devis` · Encaisser un acompte · plus que le devis

## `fenetre|annuler|` · 18 élément(s) · 18 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `N6.1-transformer-en-facture` #40 « Annuler »
  - suggestion : `E6.3-fiche-ticket-transformer-et-reimprimer` (0.965) · Fiche d’un ticket · « Transformer en facture » et « Réimprimer »
  - suggestion : `E6.3-fiche-garantie-legale` (0.856) · Fiche d’un ticket · garantie légale dans l’aperçu
  - suggestion : `F6.10-fiche-ticket-sans-bouton-avoir` (0.643) · Fiche d’un ticket · « Avoir » selon l’autorisation

## `contenu|créer|` · 17 élément(s) · 17 page(s)
- motif : résultat à nommer
- premier : `N6.8-acompte-professionnel` #34 « Créer »
  - suggestion : `E6.11-paiement-lecture-seule` (1.0) · Nouveau paiement · établissement fermé
  - suggestion : `E6.15-creer-facture-debours` (1.0) · Créer Facture · débours
  - suggestion : `E6.15-creer-facture-ligne-exoneree` (1.0) · Créer Facture · ligne exonérée

## `contenu|voir tk-mtr--|go` · 17 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E6.2-factures-nature-et-recherche` #50 « Voir TK-MTR-2027-008192 »
  - suggestion : `N6.1-transformer-en-facture` · Transformer en facture
  - suggestion : `N6.1-transformer-en-facture-adresse-manquante` · Transformer en facture · adresse du client manquante
  - suggestion : `N6.1-transformer-en-facture-ticket-du` · Transformer en facture · ticket resté dû
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|contre-passer|pacp` · 15 élément(s) · 15 page(s)
- motif : résultat à nommer
- premier : `N6.1-transformer-en-facture` #37 « Contre-passer »
  - suggestion : `E6.3-contre-passer-motif` (1.0) · Fiche d’un paiement · « Contre-passer » : motif et date du rejet
  - suggestion : `E6.2-factures-puces-transforme-et-cheque-impaye` (0.5) · Factures · puces « Transformé » et « Chèque impayé »
  - suggestion : `E6.5-fiche-paiement-recu` (0.5) · Fiche d’un paiement · reçu de paiement

## `contenu|modèles répétés|` · 15 élément(s) · 15 page(s)
- motif : résultat à nommer
- premier : `E6.2-factures-nature-et-recherche` #33 « Modèles répétés »
  - suggestion : `N6.13-modeles-repetes` (1.0) · Modèles répétés
  - suggestion : `N6.13-modeles-repetes-vendeur` (1.0) · Modèles répétés
  - suggestion : `N6.13-modeles-repetes-vide` (1.0) · Modèles répétés

## `contenu|envoyer par e-mail|fenv` · 14 élément(s) · 14 page(s)
- motif : résultat à nommer
- premier : `N6.1-transformer-en-facture` #35 « Envoyer par e-mail »
  - suggestion : `E6.11-paiement-en-ligne-envoyer-par-e-mail` (1.0) · Nouveau paiement · envoyer le lien de paiement par e-mail
  - suggestion : `E6.3-fiche-ticket-transformer-et-reimprimer` (1.0) · Fiche d’un ticket · « Transformer en facture » et « Réimprimer »
  - suggestion : `N6.2-retrouver-un-ticket-trouve` (1.0) · Retrouver un ticket · trouvé

## `contenu|avoir|go` · 13 élément(s) · 13 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.1-transformer-en-facture` #36 « Avoir »
  - suggestion : `N6.9-rembourser` · Rembourser
  - suggestion : `N6.9-rembourser-refus-montant` · Rembourser · plus que le crédit
  - suggestion : `N6.9-rembourser-especes` · Rembourser · en espèces
  - ailleurs : 07:E7.7-fiche-avoir-envois, 07:E7.7-fiche-avoir-retractation, 07:F7.6-fiche-avoir-envoyer-par-e-mail

## `contenu|ouvrir dans l’établissement|go` · 12 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E6.13-caisses-de-la-societe-derniere-cloture` #19 « Ouvrir dans l’établissement »
  - suggestion : `N6.10-compter-la-caisse` · Compter la caisse
  - suggestion : `N6.10-compter-la-caisse-sans-ecart` · Compter la caisse · sans écart
  - suggestion : `E6.6-releves-especes-a-part` · Les caisses · espèces à part et paiements en ligne
  - ailleurs : 08:E8.9-releves-location, 26:E26.5-liste-releves-telephone, 26:N26.20-caisses-panneau-etablissement-vue-fontaine-admin

## `contenu|voir av-mtr--|go` · 12 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E6.4-avoirs-nature` #44 « Voir AV-MTR-2027-000035 »
  - suggestion : `N6.9-rembourser` · Rembourser
  - suggestion : `N6.9-rembourser-refus-montant` · Rembourser · plus que le crédit
  - suggestion : `N6.9-rembourser-especes` · Rembourser · en espèces
  - ailleurs : 07:E7.7-fiche-avoir-envois, 07:E7.7-fiche-avoir-retractation, 07:F7.6-fiche-avoir-envoyer-par-e-mail

## `contenu|avoirs|go` · 11 élément(s) · 11 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `N6.9-rembourser` #33 « Avoirs »
  - suggestion : `N6.9-rembourser-refus-montant` · Rembourser · plus que le crédit
  - suggestion : `N6.9-rembourser-especes` · Rembourser · en espèces
  - suggestion : `E6.4-avoirs-nature` · Avoirs · filtre « Nature »

## `contenu|encaisser|caenc` · 11 élément(s) · 11 page(s)
- motif : résultat à nommer
- premier : `N6.11-ventes-en-attente` #44 « Encaisser »
  - suggestion : `E6.1-caisse-connexion-perdue` (1.0) · Caisse · connexion perdue
  - suggestion : `E6.1-caisse-journee-cloturee` (1.0) · Caisse · journée clôturée
  - suggestion : `E6.1-caisse-refus-especes` (1.0) · Caisse · refus des espèces au-delà de 1 000 €

## `contenu|clm-mtr--|` · 10 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N6.5-fiche-d-un-exercice` #35 « CLM-MTR-2027-000010 »

## `contenu|caisse sécurisée|` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `N6.6-archives-de-la-caisse` #32 « Caisse sécurisée »
  - suggestion : `E6.8-registre-attestation-et-archives` (1.0) · Caisse sécurisée · liens « Attestation » et « Archives »
  - suggestion : `E6.8-registre-chaine-rompue` (1.0) · Caisse sécurisée · « Vérifier l’intégrité », chaîne rompue
  - suggestion : `E6.8-registre-export-xlsx` (1.0) · Caisse sécurisée · export XLSX

## `contenu|retirer la ligne|ppx` · 9 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.10-prix-vente-etablissement-montreuil-vu-s-haddad-p` #33 « Retirer la ligne 1 »
  - suggestion : `E6.1-caisse-connexion-perdue` (0.5) · Caisse · connexion perdue
  - suggestion : `E6.1-caisse-garantie-legale` (0.5) · Caisse · garantie légale et éco-contribution
  - suggestion : `E6.1-caisse-remise-et-attente` (0.5) · Caisse · remise sur le total et vente en attente

## `contenu|archives|` · 8 élément(s) · 8 page(s)
- motif : résultat à nommer
- premier : `N6.5-clotures-du-mois` #32 « Archives »
  - suggestion : `E6.7-clotures-onglets-et-archives` (1.0) · Clôtures de caisse · onglets « Mois » et « Exercices », lien « Archives »
  - suggestion : `E6.8-registre-attestation-et-archives` (1.0) · Caisse sécurisée · liens « Attestation » et « Archives »
  - suggestion : `N6.10-caisse-securisee-etablissement-montreuil-vu-s-ha` (1.0) · Caisse sécurisée · propriétaire

## `contenu|afficher les autres|` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `N6.5-fiche-d-un-mois` #40 « Afficher les 25 autres »
  - suggestion : `E6.1-caisse-regime-de-tva-a-choisir` (1.0) · Caisse · régime de TVA à choisir

## `contenu|clôtures de caisse|` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `N6.5-fiche-d-un-mois` #32 « Clôtures de caisse »
  - suggestion : `E6.7-clotures-onglets-et-archives` (1.0) · Clôtures de caisse · onglets « Mois » et « Exercices », lien « Archives »
  - suggestion : `F6.1-clotures-chaque-jour` (1.0) · Clôtures de caisse · un ticket Z chaque jour
  - suggestion : `F6.1-clotures-liste-vide` (1.0) · Clôtures de caisse · liste vide

## `contenu|créer|pvclnew` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `E6.9-facture-reference-et-adresses` #35 « Créer »
  - suggestion : `E6.11-paiement-lecture-seule` (1.0) · Nouveau paiement · établissement fermé
  - suggestion : `E6.15-creer-facture-debours` (1.0) · Créer Facture · débours
  - suggestion : `E6.15-creer-facture-ligne-exoneree` (1.0) · Créer Facture · ligne exonérée

## `contenu|encaisser un acompte|` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `E6.5-paiements-encaisser-un-acompte` #33 « Encaisser un acompte »
  - suggestion : `E6.11-paiement-titres-restaurant-et-bulle` (1.0) · Nouveau paiement · modes et bulle de « Reçu le »
  - suggestion : `F6.7-facture-phrase-sur-l-acompte` (1.0) · Créer une facture · la phrase sur l’acompte
  - suggestion : `N6.8-acompte-depasse-le-devis` (1.0) · Encaisser un acompte · plus que le devis

## `contenu|fermer ma caisse|relfermer` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `N6.10-compter-la-caisse` #33 « Fermer ma caisse »
  - suggestion : `F6.8-ma-caisse-fermer-ma-caisse` (1.0) · Ma caisse · « Fermer ma caisse » toujours visible
  - suggestion : `N6.10-caisses-etablissement-montreuil-vu-s-haddad-prop` (1.0) · Les caisses · propriétaire
  - suggestion : `E6.1-caisse-bon-d-avoir` (0.5) · Caisse · payer avec un bon d’avoir

## `contenu|tk-mtr--|` · 7 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E6.7-fiche-cloture-documents-et-ereporting` #35 « TK-MTR-2027-008168 »

## `fenetre|nouveau client|` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `N6.1-transformer-en-facture` #39 « Nouveau client »
  - suggestion : `E6.11-paiement-aucun-document-du` (1.0) · Nouveau paiement · aucun document dû
  - suggestion : `F6.6-paiement-tous-les-clients` (1.0) · Nouveau paiement · tous les clients qui doivent
  - suggestion : `E6.1-caisse-client-non-resident` (0.5) · Caisse · client non résident

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|caisse` · 7 élément(s) · 7 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `N6.10-relances-etablissement-montreuil-vu-s-haddad-pro` #7 « Caisse »
  - suggestion : `E6.1-caisse-retrouver-un-ticket` · Caisse · « Retrouver un ticket »
  - suggestion : `E6.1-caisse-titres-restaurant` · Caisse · titres-restaurant et chèques-vacances
  - suggestion : `E6.1-caisse-refus-especes` · Caisse · refus des espèces au-delà de 1 000 €

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|factures` · 7 élément(s) · 7 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `N6.10-relances-etablissement-montreuil-vu-s-haddad-pro` #10 « Factures »
  - suggestion : `E6.2-factures-nature-et-recherche` · Factures · filtre « Nature » et recherche par numéro
  - suggestion : `E6.2-factures-puces-transforme-et-cheque-impaye` · Factures · puces « Transformé » et « Chèque impayé »
  - suggestion : `E6.2-factures-liste-vide` · Factures · aucun résultat

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|la société` · 7 élément(s) · 7 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `N6.10-relances-etablissement-montreuil-vu-s-haddad-pro` #6 « La société »
  - suggestion : `E6.12-ventes-de-la-societe-par-etablissement` · Ventes de la société · colonne et filtre « Établissement »
  - suggestion : `E6.13-caisses-de-la-societe-derniere-cloture` · Les caisses de la société · dernière clôture du jour
  - suggestion : `E6.13-caisses-de-la-societe-z-manquant` · Les caisses de la société · ticket Z manquant

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|équipe de l’établissement` · 7 élément(s) · 7 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `N6.10-relances-etablissement-montreuil-vu-s-haddad-pro` #26 « Équipe de l’établissement »
  - suggestion : `F6.13-caisses-de-la-societe-heure` · Les caisses de la société · heure de l’établissement

## `contenu|annuler|avann` · 6 élément(s) · 6 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `E6.10-avoir-motif-en-liste` #36 « Annuler »
  - suggestion : `N6.1-transformer-en-facture` (1.0) · Transformer en facture
  - suggestion : `N6.14-modele-repete-arreter` (1.0) · Modèle répété · arrêter

## `contenu|chercher|avch` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E6.10-avoir-motif-en-liste` #34 « Chercher »

## `contenu|clôturer la journée|zclot` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E6.7-clotures-onglets-et-archives` #34 « Clôturer la journée »
  - suggestion : `F6.15-cloturer-la-journee-confirmation` (1.0) · Clôturer la journée · confirmation
  - suggestion : `E6.1-caisse-journee-cloturee` (0.5) · Caisse · journée clôturée
  - suggestion : `E6.6-releves-aucune-caisse` (0.5) · Les caisses · journée sans caisse

## `contenu|clôtures de caisse|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `E6.7-fiche-cloture-contenu` #33 « Clôtures de caisse »
  - suggestion : `N6.5-clotures-du-mois` · Clôtures du mois
  - suggestion : `N6.5-clotures-de-l-exercice` · Clôtures de l’exercice
  - suggestion : `N6.5-fiche-d-un-mois` · Fiche d’une clôture du mois

## `contenu|créer & ajouter un autre|pvautre` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E6.9-facture-reference-et-adresses` #40 « Créer & Ajouter un autre »
  - suggestion : `E6.1-caisse-ouverte-ailleurs` (0.33) · Caisse · caisse ouverte sur un autre poste
  - suggestion : `E6.10-avoir-motif-en-liste` (0.33) · Nouvel avoir · motif en liste
  - suggestion : `E6.11-paiement-lecture-seule` (0.33) · Nouveau paiement · établissement fermé

## `contenu|exporter le journal (csv)|regexp` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E6.8-registre-attestation-et-archives` #36 « Exporter le journal (CSV) »
  - suggestion : `E6.1-caisse-client-non-resident` (0.5) · Caisse · client non résident
  - suggestion : `E6.10-avoir-motif-en-liste` (0.5) · Nouvel avoir · motif en liste
  - suggestion : `E6.3-contre-passer-motif` (0.5) · Fiche d’un paiement · « Contre-passer » : motif et date du rejet

## `contenu|fermer la caisse d’un vendeur|relfermerv` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N6.10-compter-la-caisse` #34 « Fermer la caisse d’un vendeur »
  - suggestion : `E6.6-ma-caisse-especes-a-part` (0.67) · Ma caisse · espèces à part et paiements en ligne
  - suggestion : `E6.6-releves-especes-a-part` (0.67) · Les caisses · espèces à part et paiements en ligne
  - suggestion : `F6.8-ma-caisse-fermer-ma-caisse` (0.67) · Ma caisse · « Fermer ma caisse » toujours visible

## `contenu|tk-lyn--|go` · 6 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #52 « TK-LYN-2027-005062 »
  - suggestion : `N6.1-transformer-en-facture` · Transformer en facture
  - suggestion : `N6.1-transformer-en-facture-adresse-manquante` · Transformer en facture · adresse du client manquante
  - suggestion : `N6.1-transformer-en-facture-ticket-du` · Transformer en facture · ticket resté dû
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|tk-mtr--|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.9-rembourser` #35 « TK-MTR-2027-007556 »
  - suggestion : `N6.1-transformer-en-facture` · Transformer en facture
  - suggestion : `N6.1-transformer-en-facture-adresse-manquante` · Transformer en facture · adresse du client manquante
  - suggestion : `N6.1-transformer-en-facture-ticket-du` · Transformer en facture · ticket resté dû
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|télécharger le pdf|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N6.5-fiche-d-un-mois` #33 « Télécharger le PDF »
  - suggestion : `N6.6-archives-de-la-caisse` (1.0) · Archives de la caisse
  - suggestion : `N6.7-attestation-signee` (1.0) · Attestation · volet 2 signé

## `contenu|voir le brouillon|go` · 6 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E6.2-factures-puces-transforme-et-cheque-impaye` #50 « Voir le brouillon »
  - suggestion : `N6.1-transformer-en-facture` · Transformer en facture
  - suggestion : `N6.1-transformer-en-facture-adresse-manquante` · Transformer en facture · adresse du client manquante
  - suggestion : `N6.1-transformer-en-facture-ticket-du` · Transformer en facture · ticket resté dû
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|voir|go` · 6 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #45 « Voir »
  - suggestion : `N6.1-transformer-en-facture` · Transformer en facture
  - suggestion : `N6.1-transformer-en-facture-adresse-manquante` · Transformer en facture · adresse du client manquante
  - suggestion : `N6.1-transformer-en-facture-ticket-du` · Transformer en facture · ticket resté dû
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|vérifier la signature|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N6.5-fiche-d-un-mois` #34 « Vérifier la signature »
  - suggestion : `E6.7-fiche-cloture-documents-et-ereporting` (0.5) · Fiche d’une clôture · documents, e-reporting, empreinte
  - suggestion : `E6.8-registre-attestation-et-archives` (0.5) · Caisse sécurisée · liens « Attestation » et « Archives »
  - suggestion : `E6.8-registre-chaine-rompue` (0.5) · Caisse sécurisée · « Vérifier l’intégrité », chaîne rompue

## `contenu|vérifier l’intégrité|regverif` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E6.8-registre-attestation-et-archives` #35 « Vérifier l’intégrité »
  - suggestion : `E6.8-registre-chaine-rompue` (1.0) · Caisse sécurisée · « Vérifier l’intégrité », chaîne rompue
  - suggestion : `N6.12-ticket-80-mm-duplicata-saint-martin` (0.5) · Ticket de caisse de 80 mm · duplicata à Saint-Martin
  - suggestion : `N6.5-fiche-d-un-mois` (0.5) · Fiche d’une clôture du mois

## `contenu|émettre l’avoir|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E6.10-avoir-motif-en-liste` #35 « Émettre l’avoir »
  - suggestion : `E6.1-caisse-bon-d-avoir` (0.5) · Caisse · payer avec un bon d’avoir
  - suggestion : `E6.10-avoir-apercu-de-l-imputation` (0.5) · Nouvel avoir · aperçu de l’imputation du crédit
  - suggestion : `E6.10-avoir-d-acompte` (0.5) · Nouvel avoir · avoir d’acompte

## `fenetre|valider|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N6.3-ticket` #43 « Valider »
  - suggestion : `N6.3-ticket-adresse-invalide` (1.0) · Ticket · adresse invalide

## `contenu|annuler|` · 5 élément(s) · 5 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `N6.4-reglages-de-la-caisse` #43 « Annuler »
  - suggestion : `N6.1-transformer-en-facture` (1.0) · Transformer en facture
  - suggestion : `N6.14-modele-repete-arreter` (1.0) · Modèle répété · arrêter

## `contenu|enregistrer|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `N6.4-reglages-de-la-caisse` #42 « Enregistrer »
  - suggestion : `E6.9-creer-facture-emettre-et-encaisser` (1.0) · Créer une facture · PILIQI
  - suggestion : `N6.14-modele-repete-modifier` (1.0) · Modèles répétés · Modifier la facture répétée
  - suggestion : `N6.4-reglages-de-la-caisse-lecture-seule` (1.0) · Réglages de la caisse · lecture seule

## `contenu|factures|lxf` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `E6.2-factures-nature-et-recherche` #40 « Factures 0 »
  - suggestion : `E6.2-factures-lecture-seule` (1.0) · Factures · établissement fermé
  - suggestion : `E6.2-factures-liste-vide` (1.0) · Factures · aucun résultat
  - suggestion : `E6.2-factures-puces-transforme-et-cheque-impaye` (1.0) · Factures · puces « Transformé » et « Chèque impayé »

## `contenu|mettre en attente|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `E6.1-caisse-remise-et-attente` #33 « Mettre en attente »
  - suggestion : `N6.11-ventes-en-attente` (0.5) · Ventes en attente
  - suggestion : `N6.11-ventes-en-attente-repris-ailleurs` (0.5) · Ventes en attente · repris sur un autre poste

## `contenu|nouveau paiement n|go` · 5 élément(s) · 5 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E6.5-paiements-modes-et-cloture` #33 « Nouveau paiement N »
  - suggestion : `N6.8-acompte-professionnel` · Encaisser un acompte · client professionnel
  - suggestion : `N6.8-acompte-particulier` · Encaisser un acompte · particulier
  - suggestion : `N6.8-acompte-refus-especes` · Encaisser un acompte · espèces refusées
  - ailleurs : 23:F23.1-paiements-liste-filtre-paiement-en-ligne, 26:E26.5-liste-paiements-telephone, 26:N26.20-paiements-panneau-etablissement-vue-fontaine-adm

## `contenu|tickets|lxf` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `E6.2-factures-nature-et-recherche` #41 « Tickets 1 »
  - suggestion : `F6.16-fiche-cloture-numero-sur-six-chiffres` (1.0) · Fiche d’une clôture · numéro sur six chiffres
  - suggestion : `N6.2-retrouver-un-ticket-plusieurs` (1.0) · Retrouver un ticket · plusieurs tickets
  - suggestion : `N6.5-clotures-du-mois` (1.0) · Clôtures du mois

## `contenu|tout|lxf` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `E6.2-factures-nature-et-recherche` #39 « Tout 1 »

## `contenu|télécharger l’attestation (pdf)|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `N6.7-attestation-a-signer` #33 « Télécharger l’attestation (PDF) »
  - suggestion : `N6.7-attestation-signee` (1.0) · Attestation · volet 2 signé
  - suggestion : `E6.8-registre-attestation-et-archives` (0.5) · Caisse sécurisée · liens « Attestation » et « Archives »
  - suggestion : `N6.10-caisse-securisee-etablissement-montreuil-vu-s-ha` (0.5) · Caisse sécurisée · propriétaire

## `contenu|attestation|` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E6.8-registre-attestation-et-archives` #33 « Attestation »
  - suggestion : `N6.10-caisse-securisee-etablissement-montreuil-vu-s-ha` (1.0) · Caisse sécurisée · propriétaire
  - suggestion : `N6.7-attestation-a-signer` (1.0) · Attestation · volet 2 à signer
  - suggestion : `N6.7-attestation-signee` (1.0) · Attestation · volet 2 signé

## `contenu|encaisser|fenc` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E6.3-encaisser-titres-restaurant-et-date` #34 « Encaisser »
  - suggestion : `E6.1-caisse-connexion-perdue` (1.0) · Caisse · connexion perdue
  - suggestion : `E6.1-caisse-journee-cloturee` (1.0) · Caisse · journée clôturée
  - suggestion : `E6.1-caisse-refus-especes` (1.0) · Caisse · refus des espèces au-delà de 1 000 €

## `contenu|montrer le lien et le qr code|` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E6.11-paiement-en-ligne-choisi` #35 « Montrer le lien et le QR code »
  - suggestion : `E6.11-paiement-en-ligne-lien-et-qr-code` (0.67) · Nouveau paiement · lien de paiement et son QR code
  - suggestion : `E6.11-paiement-en-ligne-envoyer-par-e-mail` (0.33) · Nouveau paiement · envoyer le lien de paiement par e-mail
  - suggestion : `E6.11-paiement-titres-restaurant-et-bulle` (0.33) · Nouveau paiement · modes et bulle de « Reçu le »

## `contenu|nouvel avoir n|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E6.4-avoirs-nature` #33 « Nouvel avoir N »
  - suggestion : `N6.9-rembourser` · Rembourser
  - suggestion : `N6.9-rembourser-refus-montant` · Rembourser · plus que le crédit
  - suggestion : `N6.9-rembourser-especes` · Rembourser · en espèces
  - ailleurs : 07:E7.7-fiche-avoir-envois, 07:E7.7-fiche-avoir-retractation, 07:F7.6-fiche-avoir-envoyer-par-e-mail

## `contenu|nouvelle facture n|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E6.2-factures-nature-et-recherche` #34 « Nouvelle facture N »
  - suggestion : `N6.1-transformer-en-facture` · Transformer en facture
  - suggestion : `N6.1-transformer-en-facture-adresse-manquante` · Transformer en facture · adresse du client manquante
  - suggestion : `N6.1-transformer-en-facture-ticket-du` · Transformer en facture · ticket resté dû
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|sélectionnez une option|pvclpick` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E6.9-facture-reference-et-adresses` #34 « Sélectionnez une option »

## `fenetre|reprendre|` · 4 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N6.11-ventes-en-attente` #46 « Reprendre »
  - suggestion : `E6.9-creer-facture-emettre-et-encaisser` (1.0) · Créer une facture · PILIQI
  - suggestion : `N6.14-modele-repete-suspendu` (1.0) · Modèle répété · suspendu

## `contenu|aperçu|` · 3 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.10-relances-etablissement-montreuil-vu-s-haddad-pro` #36 « Aperçu »
  - suggestion : `E6.10-avoir-apercu-de-l-imputation` (1.0) · Nouvel avoir · aperçu de l’imputation du crédit
  - suggestion : `E6.3-fiche-garantie-legale` (1.0) · Fiche d’un ticket · garantie légale dans l’aperçu
  - suggestion : `E6.7-fiche-cloture-documents-et-ereporting` (1.0) · Fiche d’une clôture · documents, e-reporting, empreinte

## `contenu|arrêter|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N6.14-modele-repete` #35 « Arrêter »
  - suggestion : `N6.14-modele-repete-arreter` (1.0) · Modèle répété · arrêter
  - suggestion : `N6.14-modele-repete-arreter-apres` (1.0) · Modèle répété · arrêté
  - suggestion : `N6.14-modele-repete-suspendu` (1.0) · Modèle répété · suspendu

## `contenu|lucas bernard|pvclpick` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N6.16-remise-de-fidelite-proposee` #36 « Lucas Bernard »
  - suggestion : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` (0.5) · Tableau de bord de Lyon 3e

## `contenu|nouveau modèle|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N6.13-modeles-repetes` #34 « Nouveau modèle »
  - suggestion : `E6.11-paiement-aucun-document-du` (0.5) · Nouveau paiement · aucun document dû
  - suggestion : `E6.11-paiement-en-ligne-choisi` (0.5) · Nouveau paiement · mode « Paiement en ligne » choisi
  - suggestion : `E6.11-paiement-en-ligne-envoyer-par-e-mail` (0.5) · Nouveau paiement · envoyer le lien de paiement par e-mail

## `contenu|retirer le palier|prx` · 3 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.10-relances-etablissement-montreuil-vu-s-haddad-pro` #32 « Retirer le palier »

## `contenu|télécharger|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N6.6-archives-de-la-caisse` #33 « Télécharger »
  - suggestion : `N6.5-fiche-d-un-mois` (1.0) · Fiche d’une clôture du mois
  - suggestion : `N6.7-attestation-signee` (1.0) · Attestation · volet 2 signé

## `contenu|vérifier l’archive|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N6.6-archives-de-la-caisse` #34 « Vérifier l’archive »
  - suggestion : `E6.8-registre-attestation-et-archives` (0.5) · Caisse sécurisée · liens « Attestation » et « Archives »
  - suggestion : `E6.8-registre-chaine-rompue` (0.5) · Caisse sécurisée · « Vérifier l’intégrité », chaîne rompue
  - suggestion : `N6.12-ticket-80-mm-duplicata-saint-martin` (0.5) · Ticket de caisse de 80 mm · duplicata à Saint-Martin

## `fenetre|envoyer par e-mail|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N6.2-retrouver-un-ticket-trouve` #45 « Envoyer par e-mail »
  - suggestion : `E6.11-paiement-en-ligne-envoyer-par-e-mail` (1.0) · Nouveau paiement · envoyer le lien de paiement par e-mail
  - suggestion : `E6.3-fiche-ticket-transformer-et-reimprimer` (1.0) · Fiche d’un ticket · « Transformer en facture » et « Réimprimer »
  - suggestion : `N6.3-ticket` (1.0) · Ticket · à la demande du client

## `fenetre|transformer en facture|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N6.1-transformer-en-facture` #41 « Transformer en facture »
  - suggestion : `E6.3-fiche-ticket-transformer-et-reimprimer` (1.0) · Fiche d’un ticket · « Transformer en facture » et « Réimprimer »
  - suggestion : `N6.1-transformer-en-facture-adresse-manquante` (1.0) · Transformer en facture · adresse du client manquante
  - suggestion : `N6.1-transformer-en-facture-client-professionnel` (1.0) · Transformer en facture · client professionnel

## `contenu|afficher le mot de passe|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N6.7-attestation-a-signer` #34 « Afficher le mot de passe »

## `contenu|clôture ↕|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E6.5-paiements-modes-et-cloture` #43 « Clôture ↕ »
  - suggestion : `E6.1-caisse-journee-cloturee` (1.0) · Caisse · journée clôturée
  - suggestion : `E6.13-caisses-de-la-societe-derniere-cloture` (1.0) · Les caisses de la société · dernière clôture du jour
  - suggestion : `E6.13-caisses-de-la-societe-z-manquant` (1.0) · Les caisses de la société · ticket Z manquant

## `contenu|créer le modèle|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N6.14-modele-repete-nouveau` #35 « Créer le modèle »
  - suggestion : `E6.11-paiement-lecture-seule` (0.5) · Nouveau paiement · établissement fermé
  - suggestion : `E6.15-creer-facture-debours` (0.5) · Créer Facture · débours
  - suggestion : `E6.15-creer-facture-ligne-exoneree` (0.5) · Créer Facture · ligne exonérée

## `contenu|fac-mtr--|go` · 2 élément(s) · 2 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E6.5-fiche-paiement-recu` #36 « FAC-MTR-2027-000394 »
  - suggestion : `N6.1-transformer-en-facture` · Transformer en facture
  - suggestion : `N6.1-transformer-en-facture-adresse-manquante` · Transformer en facture · adresse du client manquante
  - suggestion : `N6.1-transformer-en-facture-ticket-du` · Transformer en facture · ticket resté dû
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|signer le volet|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N6.7-attestation-a-signer` #35 « Signer le volet 2 »
  - suggestion : `N6.7-pdf-attestation-editeur-etablissement` (1.0) · Attestation de l’éditeur · PDF
  - suggestion : `E6.8-registre-nouveaux-evenements` (0.5) · Caisse sécurisée · nouveaux événements
  - suggestion : `N6.7-attestation-signee` (0.5) · Attestation · volet 2 signé

## `contenu|suspendre|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N6.14-modele-repete` #34 « Suspendre »
  - suggestion : `N6.14-modele-repete-suspendu` (1.0) · Modèle répété · suspendu

## `contenu|télécharger le reçu (pdf)|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E6.5-fiche-paiement-recu` #34 « Télécharger le reçu (PDF) »
  - suggestion : `E6.11-paiement-titres-restaurant-et-bulle` (0.5) · Nouveau paiement · modes et bulle de « Reçu le »
  - suggestion : `E6.3-contre-passer-motif` (0.5) · Fiche d’un paiement · « Contre-passer » : motif et date du rejet
  - suggestion : `E6.3-fiche-facture-acomptes-deduits` (0.5) · Fiche d’une facture · acomptes déduits

## `contenu|télécharger le volet signé|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N6.7-attestation-signee` #34 « Télécharger le volet 2 signé »
  - suggestion : `N6.7-attestation-signee-a-la-main` (0.67) · Attestation · volet 2 signé à la main
  - suggestion : `N6.7-pdf-volet-2-signe-attestation` (0.67) · Volet 2 signé · PDF
  - suggestion : `E6.8-registre-nouveaux-evenements` (0.33) · Caisse sécurisée · nouveaux événements

## `contenu|émettre et encaisser|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E6.3-facture-brouillon` #37 « Émettre et encaisser »
  - suggestion : `E6.1-caisse-connexion-perdue` (0.5) · Caisse · connexion perdue
  - suggestion : `E6.1-caisse-journee-cloturee` (0.5) · Caisse · journée clôturée
  - suggestion : `E6.1-caisse-refus-especes` (0.5) · Caisse · refus des espèces au-delà de 1 000 €

## `contenu|émettre|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E6.3-facture-brouillon` #36 « Émettre »
  - suggestion : `N6.14-modele-repete-modifier` (1.0) · Modèles répétés · Modifier la facture répétée
  - suggestion : `N6.15-a-emettre` (1.0) · À émettre
  - suggestion : `N6.15-a-emettre-refus-prix-fixe` (1.0) · À émettre

## `fenetre|abandonner un panier|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N6.11-ventes-en-attente` #48 « Abandonner un panier »
  - suggestion : `E6.1-caisse-connexion-perdue` (0.5) · Caisse · connexion perdue
  - suggestion : `N6.11-ventes-en-attente-repris-ailleurs` (0.5) · Ventes en attente · repris sur un autre poste

## `fenetre|encaisser l’acompte|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N6.8-acompte-professionnel` #38 « Encaisser l’acompte »
  - suggestion : `E6.11-paiement-titres-restaurant-et-bulle` (1.0) · Nouveau paiement · modes et bulle de « Reçu le »
  - suggestion : `E6.5-paiements-encaisser-un-acompte` (1.0) · Paiements · « Encaisser un acompte »
  - suggestion : `F6.7-facture-phrase-sur-l-acompte` (1.0) · Créer une facture · la phrase sur l’acompte

## `fenetre|enregistrer le comptage|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N6.10-compter-la-caisse` #37 « Enregistrer le comptage »
  - suggestion : `E6.9-creer-facture-emettre-et-encaisser` (0.5) · Créer une facture · PILIQI
  - suggestion : `N6.14-modele-repete-modifier` (0.5) · Modèles répétés · Modifier la facture répétée
  - suggestion : `N6.4-reglages-de-la-caisse-lecture-seule` (0.5) · Réglages de la caisse · lecture seule

## `fenetre|fermer sans compter|` · 2 élément(s) · 2 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `N6.10-compter-la-caisse` #36 « Fermer sans compter »
  - suggestion : `E6.6-releves-compter-et-ecart` (0.831) · Les caisses · « Compter » et colonne « Écart »
  - suggestion : `E6.6-releves-especes-a-part` (0.81) · Les caisses · espèces à part et paiements en ligne
  - suggestion : `E6.6-releves-lecture-seule` (0.753) · Les caisses · établissement fermé

## `fenetre|imprimer|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N6.12-ticket-80-mm` #43 « Imprimer »
  - suggestion : `N6.3-ticket` (1.0) · Ticket · à la demande du client
  - suggestion : `N6.3-ticket-adresse-invalide` (1.0) · Ticket · adresse invalide
  - suggestion : `N6.3-ticket-e-mail-non-parti` (1.0) · Ticket · e-mail non parti

## `fenetre|noter le remboursement|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N6.9-rembourser` #38 « Noter le remboursement »
  - suggestion : `E6.10-avoir-apercu-de-l-imputation` (0.5) · Nouvel avoir · aperçu de l’imputation du crédit
  - suggestion : `E6.10-avoir-d-acompte` (0.5) · Nouvel avoir · avoir d’acompte
  - suggestion : `E6.10-avoir-motif-en-liste` (0.5) · Nouvel avoir · motif en liste

## `fenetre|réimprimer|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N6.2-retrouver-un-ticket-trouve` #44 « Réimprimer »
  - suggestion : `E6.3-fiche-ticket-transformer-et-reimprimer` (1.0) · Fiche d’un ticket · « Transformer en facture » et « Réimprimer »

## `menu|HP H. Perrin Responsable de l’établissement Marigot · Rue de|avoirs` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N6.12-ticket-80-mm-duplicata-saint-martin` #12 « Avoirs »
  - suggestion : `E6.4-avoirs-nature` · Avoirs · filtre « Nature »
  - suggestion : `E6.4-fiche-avoir-d-annulation` · Fiche d’un avoir · avoir d’annulation d’un ticket transformé
  - suggestion : `E6.4-avoirs-colonne-rembourse` · Avoirs · colonne « Remboursé »

## `menu|HP H. Perrin Responsable de l’établissement Marigot · Rue de|caisse sécurisée` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N6.12-ticket-80-mm-duplicata-saint-martin` #17 « Caisse sécurisée »
  - suggestion : `N6.6-archives-de-la-caisse` · Archives de la caisse
  - suggestion : `N6.6-archives-vide` · Archives de la caisse · aucune
  - suggestion : `N6.6-archives-echec` · Archives de la caisse · vérification échouée

## `menu|HP H. Perrin Responsable de l’établissement Marigot · Rue de|clôtures de caisse` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N6.12-ticket-80-mm-duplicata-saint-martin` #15 « Clôtures de caisse »
  - suggestion : `N6.5-clotures-du-mois` · Clôtures du mois
  - suggestion : `N6.5-clotures-de-l-exercice` · Clôtures de l’exercice
  - suggestion : `N6.5-fiche-d-un-mois` · Fiche d’une clôture du mois

## `menu|HP H. Perrin Responsable de l’établissement Marigot · Rue de|factures` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N6.12-ticket-80-mm-duplicata-saint-martin` #11 « Factures »
  - suggestion : `E6.2-factures-nature-et-recherche` · Factures · filtre « Nature » et recherche par numéro
  - suggestion : `E6.2-factures-puces-transforme-et-cheque-impaye` · Factures · puces « Transformé » et « Chèque impayé »
  - suggestion : `E6.2-factures-liste-vide` · Factures · aucun résultat

## `menu|HP H. Perrin Responsable de l’établissement Marigot · Rue de|les caisses` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N6.12-ticket-80-mm-duplicata-saint-martin` #14 « Les caisses »
  - suggestion : `E6.6-releves-especes-a-part` · Les caisses · espèces à part et paiements en ligne
  - suggestion : `E6.6-releves-compter-et-ecart` · Les caisses · « Compter » et colonne « Écart »
  - suggestion : `E6.6-releves-aucune-caisse` · Les caisses · journée sans caisse

## `menu|HP H. Perrin Responsable de l’établissement Marigot · Rue de|paiements` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N6.12-ticket-80-mm-duplicata-saint-martin` #13 « Paiements »
  - suggestion : `E6.5-paiements-modes-et-cloture` · Paiements · modes, colonne « Clôture »
  - suggestion : `E6.5-paiements-motif-de-la-contre-passation` · Paiements · motif dans la colonne « Correction »
  - suggestion : `E6.5-fiche-paiement-recu` · Fiche d’un paiement · reçu de paiement

## `menu|HP H. Perrin Responsable de l’établissement Marigot · Rue de|prix de vente` · 2 élément(s) · 2 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `N6.12-ticket-80-mm-duplicata-saint-martin` #30 « Prix de vente »
  - suggestion : `N6.10-prix-vente-etablissement-montreuil-vu-s-haddad-p` · Prix de vente · propriétaire

## `menu|HP H. Perrin Responsable de l’établissement Marigot · Rue de|relances` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N6.12-ticket-80-mm-duplicata-saint-martin` #31 « Relances »
  - suggestion : `N6.4-reglages-de-la-caisse` · Réglages de la caisse
  - suggestion : `N6.4-reglages-de-la-caisse-lecture-seule` · Réglages de la caisse · lecture seule
  - suggestion : `N6.4-reglages-de-la-caisse-especes` · Réglages de la caisse

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|les caisses` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `E6.12-ventes-de-la-societe-par-etablissement` #13 « Les caisses »
  - suggestion : `E6.13-caisses-de-la-societe-derniere-cloture` · Les caisses de la société · dernière clôture du jour
  - suggestion : `E6.13-caisses-de-la-societe-z-manquant` · Les caisses de la société · ticket Z manquant
  - suggestion : `E6.13-caisses-de-la-societe-ecarts-du-jour` · Les caisses de la société · écarts de caisse du jour

## `contenu|ajouter un débours|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.15-creer-facture-debours` #39 « Ajouter un débours »
  - suggestion : `E6.7-fiche-cloture-contenu` (0.5) · Fiche d’une clôture · contenu de la journée

## `contenu|ajouter une ligne|ppadd` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.10-prix-vente-etablissement-montreuil-vu-s-haddad-p` #32 « Ajouter une ligne »
  - suggestion : `E6.1-caisse-connexion-perdue` (0.5) · Caisse · connexion perdue
  - suggestion : `E6.1-caisse-garantie-legale` (0.5) · Caisse · garantie légale et éco-contribution
  - suggestion : `E6.1-caisse-remise-et-attente` (0.5) · Caisse · remise sur le total et vente en attente

## `contenu|ajouter|pradd` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.10-relances-etablissement-montreuil-vu-s-haddad-pro` #35 « Ajouter »

## `contenu|appliquer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.16-remise-de-fidelite-proposee` #47 « Appliquer 5 % »
  - suggestion : `N6.16-remise-de-fidelite-appliquee` (1.0) · Caisse · remise de fidélité appliquée

## `contenu|association les amis du quartier|pvclpick` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.9-creer-facture-emettre-et-encaisser` #34 « Association Les Amis du Quartier »

## `contenu|caisse|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #30 « Caisse »
  - suggestion : `N6.2-retrouver-un-ticket` · Retrouver un ticket
  - suggestion : `N6.2-retrouver-un-ticket-trouve` · Retrouver un ticket · trouvé
  - suggestion : `N6.2-retrouver-un-ticket-plusieurs` · Retrouver un ticket · plusieurs tickets
  - ailleurs : 05:E5.10-caisse-contributions-et-avertissements, 08:E8.1-caisse-hebergement-nuitee, 08:E8.1-caisse-location-depots

## `contenu|carte microsd go|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #61 « Carte microSD 128 Go »
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|choisir un fichier|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.7-attestation-signee-a-la-main` #34 « Choisir un fichier »
  - suggestion : `E6.1-caisse-regime-de-tva-a-choisir` (0.5) · Caisse · régime de TVA à choisir
  - suggestion : `N6.6-fichier-archive-signee-exercice-clos` (0.5) · Archive signée · fichier

## `contenu|compter|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.6-releves-compter-et-ecart` #33 « Compter »
  - suggestion : `N6.10-compter-la-caisse` (1.0) · Compter la caisse
  - suggestion : `N6.10-compter-la-caisse-sans-ecart` (1.0) · Compter la caisse · sans écart

## `contenu|déconnexion|umout` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #34 « Déconnexion »

## `contenu|enregistrer le brouillon|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.9-creer-facture-emettre-et-encaisser` #39 « Enregistrer le brouillon »
  - suggestion : `E6.3-facture-brouillon` (0.5) · Facture (brouillon) · PILIQI
  - suggestion : `N6.14-modele-repete-arreter` (0.5) · Modèle répété · arrêter
  - suggestion : `N6.14-modele-repete-modifier` (0.5) · Modèles répétés · Modifier la facture répétée

## `contenu|essayer le barème|ppessayer` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.10-prix-vente-etablissement-montreuil-vu-s-haddad-p` #45 « Essayer le barème »

## `contenu|exporter le journal (xlsx)|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.8-registre-export-xlsx` #37 « Exporter le journal (XLSX) »
  - suggestion : `E6.1-caisse-client-non-resident` (0.33) · Caisse · client non résident
  - suggestion : `E6.10-avoir-motif-en-liste` (0.33) · Nouvel avoir · motif en liste
  - suggestion : `E6.3-contre-passer-motif` (0.33) · Fiche d’un paiement · « Contre-passer » : motif et date du rejet

## `contenu|fac-lyn--|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #58 « FAC-LYN-2027-000396 »
  - suggestion : `N6.1-transformer-en-facture` · Transformer en facture
  - suggestion : `N6.1-transformer-en-facture-adresse-manquante` · Transformer en facture · adresse du client manquante
  - suggestion : `N6.1-transformer-en-facture-ticket-du` · Transformer en facture · ticket resté dû
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|fac-mtr--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.12-ventes-de-la-societe-par-etablissement` #23 « FAC-MTR-2027-000394 »

## `contenu|fac-par--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.12-ventes-de-la-societe-par-etablissement` #22 « FAC-PAR-2027-000333 »

## `contenu|facture d’achat|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #33 « Facture d’achat »
  - ailleurs : 04:E4.11-nouvelle-facture-d-achat-fournisseur, 04:E4.11-nouvelle-facture-d-achat-fournisseur-archive, 05:E5.4-liste-achats

## `contenu|facturer|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #43 « Facturer »
  - ailleurs : 07:E7.1-devis-colonne-envoi, 07:E7.1-devis-etat-retracte, 07:E7.1-devis-filtres-retracte-et-hors-etablissement

## `contenu|factures|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.3-facture-brouillon` #33 « Factures »
  - suggestion : `E6.2-factures-lecture-seule` (1.0) · Factures · établissement fermé
  - suggestion : `E6.2-factures-liste-vide` (1.0) · Factures · aucun résultat
  - suggestion : `E6.2-factures-nature-et-recherche` (1.0) · Factures · filtre « Nature » et recherche par numéro

## `contenu|inès garnier|pvclpick` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.16-remise-de-fidelite-proposee-sous-le-seuil` #36 « Inès Garnier »

## `contenu|les caisses|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #36 « Les caisses »
  - suggestion : `N6.10-compter-la-caisse` · Compter la caisse
  - suggestion : `N6.10-compter-la-caisse-sans-ecart` · Compter la caisse · sans écart
  - suggestion : `E6.6-releves-especes-a-part` · Les caisses · espèces à part et paiements en ligne
  - ailleurs : 08:E8.9-releves-location, 26:E26.5-liste-releves-telephone, 26:N26.20-caisses-panneau-etablissement-vue-fontaine-admin

## `contenu|m. paul girard|pvclpick` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.15-creer-facture-ligne-exoneree` #31 « M. Paul Girard »

## `contenu|modifier|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.3-facture-brouillon` #34 « Modifier »
  - suggestion : `N6.14-modele-repete-modifier` (1.0) · Modèles répétés · Modifier la facture répétée
  - suggestion : `N6.4-reglages-de-la-caisse-lecture-seule` (1.0) · Réglages de la caisse · lecture seule

## `contenu|nouveau devis|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #32 « Nouveau devis »
  - ailleurs : 07:E7.1-devis-colonne-envoi, 07:E7.1-devis-etat-retracte, 07:E7.1-devis-filtres-retracte-et-hors-etablissement

## `contenu|nouvelle facture|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #31 « Nouvelle facture »
  - suggestion : `N6.1-transformer-en-facture` · Transformer en facture
  - suggestion : `N6.1-transformer-en-facture-adresse-manquante` · Transformer en facture · adresse du client manquante
  - suggestion : `N6.1-transformer-en-facture-ticket-du` · Transformer en facture · ticket resté dû
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|produits en stock bas|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #60 « Produits en stock bas »
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|relancer|frel` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.3-encaisser-refus-especes` #37 « Relancer »

## `contenu|rembourser|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.4-fiche-avoir-rembourser` #34 « Rembourser »
  - suggestion : `N6.9-rembourser` (1.0) · Rembourser
  - suggestion : `N6.9-rembourser-especes` (1.0) · Rembourser · en espèces
  - suggestion : `N6.9-rembourser-refus-montant` (1.0) · Rembourser · plus que le crédit

## `contenu|remboursé ↕|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.4-avoirs-colonne-rembourse` #42 « Remboursé ↕ »

## `contenu|reprendre|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.14-modele-repete-suspendu` #34 « Reprendre »
  - suggestion : `E6.9-creer-facture-emettre-et-encaisser` (1.0) · Créer une facture · PILIQI
  - suggestion : `N6.11-ventes-en-attente` (1.0) · Ventes en attente

## `contenu|retirer le mot-clé coque|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.10-prix-vente-etablissement-montreuil-vu-s-haddad-p` #34 « Retirer le mot-clé coque »

## `contenu|retirer le mot-clé montre|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.10-prix-vente-etablissement-montreuil-vu-s-haddad-p` #40 « Retirer le mot-clé montre »
  - suggestion : `E6.1-caisse-garantie-legale` (0.5) · Caisse · garantie légale et éco-contribution
  - suggestion : `E6.4-fiche-avoir-d-annulation` (0.5) · Fiche d’un avoir · avoir d’annulation d’un ticket transformé
  - suggestion : `E6.7-fiche-cloture-contenu` (0.5) · Fiche d’une clôture · contenu de la journée

## `contenu|retirer le mot-clé étui|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.10-prix-vente-etablissement-montreuil-vu-s-haddad-p` #35 « Retirer le mot-clé étui »

## `contenu|retrouver un ticket|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.1-caisse-retrouver-un-ticket` #33 « Retrouver un ticket »
  - suggestion : `N6.12-ticket-80-mm` (1.0) · Ticket de caisse de 80 mm
  - suggestion : `N6.2-retrouver-un-ticket` (1.0) · Retrouver un ticket
  - suggestion : `N6.2-retrouver-un-ticket-aucun` (1.0) · Retrouver un ticket · aucun résultat

## `contenu|réimprimer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.3-fiche-ticket-transformer-et-reimprimer` #35 « Réimprimer »
  - suggestion : `N6.2-retrouver-un-ticket-trouve` (1.0) · Retrouver un ticket · trouvé

## `contenu|sas nettoyage pro est|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.14-modele-repete-modifier` #34 « SAS Nettoyage Pro Est »
  - suggestion : `N6.14-modele-repete-suspendu` (1.0) · Modèle répété · suspendu
  - suggestion : `N6.5-pdf-recu-paiement-serie-rp` (1.0) · Reçu de paiement · PDF

## `contenu|sas nettoyage pro est|pvclpick` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.15-creer-facture-debours` #34 « SAS Nettoyage Pro Est »
  - suggestion : `N6.14-modele-repete-suspendu` (1.0) · Modèle répété · suspendu
  - suggestion : `N6.5-pdf-recu-paiement-serie-rp` (1.0) · Reçu de paiement · PDF

## `contenu|supprimer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.3-facture-brouillon` #35 « Supprimer »

## `contenu|tk-vin--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.12-ventes-de-la-societe-par-etablissement` #21 « TK-VIN-2027-004871 »

## `contenu|transformer en facture|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.3-fiche-ticket-transformer-et-reimprimer` #34 « Transformer en facture »
  - suggestion : `N6.1-transformer-en-facture` (1.0) · Transformer en facture
  - suggestion : `N6.1-transformer-en-facture-adresse-manquante` (1.0) · Transformer en facture · adresse du client manquante
  - suggestion : `N6.1-transformer-en-facture-client-professionnel` (1.0) · Transformer en facture · client professionnel

## `contenu|valider|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #44 « Valider »
  - ailleurs : 04:E4.11-nouvelle-facture-d-achat-fournisseur, 04:E4.11-nouvelle-facture-d-achat-fournisseur-archive, 05:E5.4-liste-achats

## `contenu|voir les avoirs|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #62 « Voir les avoirs »
  - suggestion : `E6.4-avoirs-colonne-rembourse` (1.0) · Avoirs · colonne « Remboursé »
  - suggestion : `E6.4-avoirs-nature` (1.0) · Avoirs · filtre « Nature »
  - suggestion : `F6.12-avoirs-sans-encadre-propose` (1.0) · Avoirs

## `contenu|voir les factures à encaisser|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #59 « Voir les factures à encaisser »
  - suggestion : `N6.1-transformer-en-facture` · Transformer en facture
  - suggestion : `N6.1-transformer-en-facture-adresse-manquante` · Transformer en facture · adresse du client manquante
  - suggestion : `N6.1-transformer-en-facture-ticket-du` · Transformer en facture · ticket resté dû
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|voir les relances parties|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.10-relances-etablissement-montreuil-vu-s-haddad-pro` #39 « Voir les relances parties »

## `contenu|à émettre ()|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.13-modeles-repetes` #33 « À émettre (1) »
  - suggestion : `N6.14-modele-repete-modifier` (1.0) · Modèles répétés · Modifier la facture répétée
  - suggestion : `N6.15-a-emettre` (1.0) · À émettre
  - suggestion : `N6.15-a-emettre-refus-prix-fixe` (1.0) · À émettre

## `contenu|écart ↕|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.6-releves-compter-et-ecart` #36 « Écart ↕ »
  - suggestion : `N6.10-compter-la-caisse-sans-ecart` (1.0) · Compter la caisse · sans écart

## `contenu|émettre la sélection|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.15-a-emettre` #34 « Émettre la sélection »
  - suggestion : `N6.14-modele-repete-modifier` (0.5) · Modèles répétés · Modifier la facture répétée
  - suggestion : `N6.15-a-emettre-refus-prix-fixe` (0.5) · À émettre
  - suggestion : `N6.15-a-emettre-vide` (0.5) · À émettre

## `contenu|émettre|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m` #42 « Émettre »
  - suggestion : `N6.1-transformer-en-facture` · Transformer en facture
  - suggestion : `N6.1-transformer-en-facture-adresse-manquante` · Transformer en facture · adresse du client manquante
  - suggestion : `N6.1-transformer-en-facture-ticket-du` · Transformer en facture · ticket resté dû
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `fenetre|arrêter|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.14-modele-repete-arreter` #38 « Arrêter »
  - suggestion : `N6.14-modele-repete-arreter-apres` (1.0) · Modèle répété · arrêté
  - suggestion : `N6.14-modele-repete-suspendu` (1.0) · Modèle répété · suspendu

## `fenetre|clôturer la journée|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `F6.15-cloturer-la-journee-confirmation` #54 « Clôturer la journée »
  - suggestion : `E6.7-clotures-onglets-et-archives` (1.0) · Clôtures de caisse · onglets « Mois » et « Exercices », lien « Archives »
  - suggestion : `E6.1-caisse-journee-cloturee` (0.5) · Caisse · journée clôturée
  - suggestion : `E6.6-releves-aucune-caisse` (0.5) · Les caisses · journée sans caisse

## `fenetre|contre-passer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.3-contre-passer-motif` #38 « Contre-passer »
  - suggestion : `E6.2-factures-puces-transforme-et-cheque-impaye` (0.5) · Factures · puces « Transformé » et « Chèque impayé »
  - suggestion : `E6.5-fiche-paiement-recu` (0.5) · Fiche d’un paiement · reçu de paiement

## `fenetre|copier le lien|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.11-paiement-en-ligne-lien-et-qr-code` #38 « Copier le lien »
  - suggestion : `E6.11-paiement-en-ligne-envoyer-par-e-mail` (0.5) · Nouveau paiement · envoyer le lien de paiement par e-mail
  - suggestion : `E6.11-paiement-titres-restaurant-et-bulle` (0.5) · Nouveau paiement · modes et bulle de « Reçu le »
  - suggestion : `E6.13-caisses-de-la-societe-derniere-cloture` (0.5) · Les caisses de la société · dernière clôture du jour

## `fenetre|créer le devis|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N6.8-acompte-sans-devis` #38 « Créer le devis »
  - suggestion : `E6.9-facture-acomptes-a-deduire` (1.0) · Créer une facture · acomptes à déduire
  - suggestion : `F6.7-facture-phrase-sur-l-acompte` (1.0) · Créer une facture · la phrase sur l’acompte
  - suggestion : `E6.10-avoir-d-acompte` (0.5) · Nouvel avoir · avoir d’acompte

## `fenetre|encaisser|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.3-encaisser-titres-restaurant-et-date` #41 « Encaisser »
  - suggestion : `E6.1-caisse-connexion-perdue` (1.0) · Caisse · connexion perdue
  - suggestion : `E6.1-caisse-journee-cloturee` (1.0) · Caisse · journée clôturée
  - suggestion : `E6.1-caisse-refus-especes` (1.0) · Caisse · refus des espèces au-delà de 1 000 €

## `fenetre|envoyer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.11-paiement-en-ligne-envoyer-par-e-mail` #38 « Envoyer »
  - suggestion : `E6.3-fiche-ticket-transformer-et-reimprimer` (1.0) · Fiche d’un ticket · « Transformer en facture » et « Réimprimer »
  - suggestion : `N6.2-retrouver-un-ticket-trouve` (1.0) · Retrouver un ticket · trouvé
  - suggestion : `N6.3-ticket` (1.0) · Ticket · à la demande du client

## `fenetre|retour d’articles|` · 1 élément(s) · 1 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `N6.2-retrouver-un-ticket-trouve` #42 « Retour d’articles »
  - suggestion : `E6.10-avoir-motif-en-liste` (1.0) · Nouvel avoir · motif en liste
  - suggestion : `E6.1-caisse-retrouver-un-ticket` (0.5) · Caisse · « Retrouver un ticket »
  - suggestion : `N6.11-ventes-en-attente` (0.5) · Ventes en attente

## `fenetre|retour|` · 1 élément(s) · 1 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `E6.11-paiement-en-ligne-envoyer-par-e-mail` #39 « Retour »
  - suggestion : `E6.1-caisse-retrouver-un-ticket` (1.0) · Caisse · « Retrouver un ticket »
  - suggestion : `E6.10-avoir-motif-en-liste` (1.0) · Nouvel avoir · motif en liste
  - suggestion : `N6.2-retrouver-un-ticket` (1.0) · Retrouver un ticket

## `fenetre|tk-mtr--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.8-registre-fiche-d-une-ligne` #43 « TK-MTR-2027-008192 »

## `fenetre|voir la facture|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E6.11-paiement-en-ligne-paye` #38 « Voir la facture »
  - suggestion : `E6.10-avoir-apercu-de-l-imputation` (1.0) · Nouvel avoir · aperçu de l’imputation du crédit
  - suggestion : `E6.10-avoir-refus-ticket-transforme` (1.0) · Nouvel avoir · ticket déjà transformé
  - suggestion : `E6.15-creer-facture-debours` (1.0) · Créer Facture · débours

## `menu|RD R. Diallo Vendeur de l’établissement Montreuil · Croix-de|paiements` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `N6.16-remise-de-fidelite-proposee-vendeur` #11 « Paiements »
  - suggestion : `E6.5-paiements-modes-et-cloture` · Paiements · modes, colonne « Clôture »
  - suggestion : `E6.5-paiements-motif-de-la-contre-passation` · Paiements · motif dans la colonne « Correction »
  - suggestion : `E6.5-fiche-paiement-recu` · Fiche d’un paiement · reçu de paiement

## `menu|RD R. Diallo Vendeur · établissement Montreuil · Croix-de-Ch|avoirs` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `F6.10-fiche-ticket-sans-bouton-avoir` #11 « Avoirs »
  - suggestion : `E6.4-avoirs-nature` · Avoirs · filtre « Nature »
  - suggestion : `E6.4-fiche-avoir-d-annulation` · Fiche d’un avoir · avoir d’annulation d’un ticket transformé
  - suggestion : `E6.4-avoirs-colonne-rembourse` · Avoirs · colonne « Remboursé »

## `menu|RD R. Diallo Vendeur · établissement Montreuil · Croix-de-Ch|ma caisse` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `F6.10-fiche-ticket-sans-bouton-avoir` #13 « Ma caisse »
  - suggestion : `E6.6-releves-especes-a-part` · Les caisses · espèces à part et paiements en ligne
  - suggestion : `E6.6-releves-compter-et-ecart` · Les caisses · « Compter » et colonne « Écart »
  - suggestion : `E6.6-releves-aucune-caisse` · Les caisses · journée sans caisse

## `menu|RD R. Diallo Vendeur · établissement Montreuil · Croix-de-Ch|paiements` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `F6.10-fiche-ticket-sans-bouton-avoir` #12 « Paiements »
  - suggestion : `E6.5-paiements-modes-et-cloture` · Paiements · modes, colonne « Clôture »
  - suggestion : `E6.5-paiements-motif-de-la-contre-passation` · Paiements · motif dans la colonne « Correction »
  - suggestion : `E6.5-fiche-paiement-recu` · Fiche d’un paiement · reçu de paiement
