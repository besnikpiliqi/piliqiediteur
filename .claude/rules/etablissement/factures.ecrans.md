---
paths:
  - "app/Filament/App/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "resources/views/**/*facture*"
---

# Factures : écrans

Suite de `etablissement/factures`.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C8.2 | `images-module-08/C8.2-facture-moins-de-1000-euros`, `images-module-08/C8.2-facture-travaux-d-urgence` | Créer Facture ; Facture ; Lignes |
| C9.1 | `images-module-09/C9.1-annuler-et-refaire-fenetre`, `images-module-09/C9.1-facture-refusee-annuler-et-refaire`, `images-module-09/C9.1-facture-rejetee-annuler-et-refaire` | Facture FAC-MTR-2027-000394 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus ; Transmission électronique ; Facture FAC-MTR-2027-000395 |
| E12.6 | `images-module-1d/images-module-12-E12.6-facture-dix-mille`, `images-module-1d/images-module-12-E12.6-facture-reprise`, `images-module-1d/images-module-12-E12.6-facture-reprise-deja-utilisee` | Créer Facture ; Facture ; Lignes ; Facture FAC-MTR-2027-000388 ; TVA par taux ; Totaux et règlement ; Transmission électronique |
| E21.4 | `images-module-1d/images-module-21-E21.4-creer-facture-soins-sans-fiche-nominative` | Créer Facture ; Facture ; Lignes |
| E23.1 | `images-module-1d/images-module-23-E23.1-fiche-facture-contestation`, `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-lien-cree`, `images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-nouveau-lien`, `images-module-1d/images-module-23-E23.1-fiche-facture-lien-devis-signe-hors-etablissement`, `images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-attente`, `images-module-1d/images-module-23-E23.1-fiche-facture-paiement-en-ligne-recu`, `images-module-1d/images-module-23-E23.1-fiche-facture-remboursement-a-noter`, `images-module-1d/images-module-23-E23.1-fiche-facture-trop-percu`, `images-module-1d/images-module-23-E23.1-lien-de-paiement-refus-compte-non-branche`, `images-module-1d/images-module-23-E23.1-lien-de-paiement-refus-rien-a-payer`, `images-module-1d/images-module-23-E23.1-message-envoye-payer-en-ligne`, `images-module-1d/images-module-23-E23.1-message-envoye-recu-de-paiement`, `images-module-1d/images-module-23-E23.1-message-envoye-recu-paiement-en-ligne` | Facture FAC-MTR-2027-000394 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus ; Paiement en ligne ; Passages à la page de Stripe |
| E23.2 | `images-module-1d/images-module-23-E23.2-modele-envoi-payer-en-ligne` | Facture FAC-MTR-2027-000394 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus ; Transmission électronique |
| E23.3 | `images-module-1d/images-module-23-E23.3-facture-envoyer-par-e-mail-lien`, `images-module-1d/images-module-23-E23.3-facture-relancer-lien` | Facture FAC-MTR-2027-000394 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus ; Transmission électronique ; Facture FAC-MTR-2027-000391 |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-factures-telephone` | Factures |
| E4.10 | `images-module-1d/images-module-04-E4.10-creer-facture-adresse-et-reference`, `images-module-1d/images-module-04-E4.10-creer-facture-adresse-manquante`, `images-module-1d/images-module-04-E4.10-creer-facture-entite-publique`, `images-module-1d/images-module-04-E4.10-creer-facture-vies-indisponible`, `images-module-1d/images-module-04-E4.10-creer-facture-vies-non-valide` | Créer Facture ; Facture ; Lignes |
| E4.4 | `images-module-1d/images-module-04-E4.4-creation-rapide-d-un-client` | Créer Facture ; Facture ; Lignes |
| E6.15 | `images-module-1d/images-module-06-E6.15-creer-facture-debours`, `images-module-1d/images-module-06-E6.15-creer-facture-ligne-exoneree` | Créer Facture ; Facture ; Lignes |
| E6.2 | `images-module-1d/images-module-06-E6.2-factures-lecture-seule`, `images-module-1d/images-module-06-E6.2-factures-liste-vide`, `images-module-1d/images-module-06-E6.2-factures-nature-et-recherche`, `images-module-1d/images-module-06-E6.2-factures-puces-transforme-et-cheque-impaye` | Factures |
| E6.3 | `images-module-1d/images-module-06-E6.3-encaisser-refus-especes`, `images-module-1d/images-module-06-E6.3-encaisser-titres-restaurant-et-date`, `images-module-1d/images-module-06-E6.3-facture-brouillon`, `images-module-1d/images-module-06-E6.3-fiche-facture-acomptes-deduits`, `images-module-1d/images-module-06-E6.3-fiche-garantie-legale`, `images-module-1d/images-module-06-E6.3-fiche-ticket-transformer-et-reimprimer` | Facture FAC-MTR-2027-000391 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Transmission électronique ; Facture FAC-MTR-2027-000394 ; Paiements reçus |
| E6.9 | `images-module-1d/images-module-06-E6.9-creer-facture-emettre-et-encaisser`, `images-module-1d/images-module-06-E6.9-facture-acomptes-a-deduire`, `images-module-1d/images-module-06-E6.9-facture-reference-et-adresses`, `images-module-1d/images-module-06-E6.9-facture-remise-sur-le-total` | Créer Facture ; Facture ; Lignes |
| E7.6 | `images-module-1d/images-module-07-E7.6-facture-encaisser-intervention-urgente`, `images-module-1d/images-module-07-E7.6-facture-encaisser-refuse-sept-jours`, `images-module-1d/images-module-07-E7.6-facture-envoyer-par-e-mail-premier-envoi`, `images-module-1d/images-module-07-E7.6-facture-envoyer-prefere-le-papier`, `images-module-1d/images-module-07-E7.6-fiche-facture-devis-signe-hors-etablissement`, `images-module-1d/images-module-07-E7.6-fiche-facture-envois` | Facture FAC-MTR-2027-000410 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus ; Facture FAC-MTR-2027-000415 ; Facture FAC-MTR-2027-000394 |
| E7.8 | `images-module-1d/images-module-07-E7.8-creer-facture-livraison-enlevee-par-le-client` | Créer Facture ; Facture ; Livraison ; Transport* ; Lignes |
| E8.3 | `images-module-08/E8.3-facture-certification-manquante`, `images-module-1d/images-module-08-E8.3-facture-chantier-situation`, `images-module-1d/images-module-08-E8.3-facture-meuble`, `images-module-1d/images-module-08-E8.3-facture-reservation-non-honoree`, `images-module-1d/images-module-08-E8.3-facture-restauration`, `images-module-08/E8.3-facture-sans-attestation`, `images-module-1d/images-module-08-E8.3-facture-sejour`, `images-module-1d/images-module-08-E8.3-facturer-la-reservation-non-honoree` | Créer Facture ; Facture ; Lignes ; Factures |
| E8.4 | `images-module-1d/images-module-08-E8.4-fiche-facture-chantier`, `images-module-1d/images-module-08-E8.4-fiche-facture-retenue-echue`, `images-module-1d/images-module-08-E8.4-fiche-facture-sejour`, `images-module-1d/images-module-08-E8.4-fiche-facture-sejour-signale`, `images-module-1d/images-module-08-E8.4-fiche-ticket-sejour` | Facture FAC-RRN-2027-000131 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus ; Transmission électronique ; Facture FAC-RRN-2027-000044 |
| E9.3 | `images-module-1d/images-module-09-E9.3-fiche-facture-deposee`, `images-module-1d/images-module-09-E9.3-fiche-facture-non-transmise-incident`, `images-module-1d/images-module-09-E9.3-fiche-facture-refusee-erreur-de-routage`, `images-module-1d/images-module-09-E9.3-fiche-facture-refusee-par-la-conversion`, `images-module-09/E9.3-fiche-facture-refusee-par-le-client`, `images-module-09/E9.3-fiche-facture-rejetee`, `images-module-1d/images-module-09-E9.3-liste-des-factures-transmission` | Facture FAC-MTR-2027-000393 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Transmission électronique ; Facture FAC-MTR-2027-000396 ; Facture FAC-MTR-2027-000391 |
| E9.5 | `images-module-1d/images-module-09-E9.5-creer-facture-e-reporting`, `images-module-1d/images-module-09-E9.5-creer-facture-entite-publique`, `images-module-1d/images-module-09-E9.5-creer-facture-entite-publique-par-la-plateforme`, `images-module-1d/images-module-09-E9.5-creer-facture-plateforme-agreee`, `images-module-1d/images-module-09-E9.5-creer-facture-societe-non-connectee` | Créer Facture ; Facture ; Lignes |
| F12.9 | `images-module-12/F12.9-facture-pdf` | Créer Facture ; Facture ; Lignes |
| F6.10 | `images-module-06/F6.10-fiche-ticket-sans-bouton-avoir` | Ticket TK-MTR-2027-008192 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus |
| F6.12 | `images-module-06/F6.12-factures-sans-encadre-propose` | Factures |
| F6.16 | `images-module-06/F6.16-fiche-facture-numero-du-recu` | Facture FAC-MTR-2027-000394 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus ; Transmission électronique |
| F6.7 | `images-module-06/F6.7-facture-phrase-sur-l-acompte` | Créer Facture ; Facture ; Lignes |
| F7.1 | `images-module-07/F7.1-creer-facture-natures-et-mentions` | Créer Facture ; Facture ; Livraison ; Transport* ; Lignes |
| F7.2 | `images-module-07/F7.2-creer-facture-pays-ou-territoire` | Créer Facture ; Facture ; Livraison ; Transport* ; Lignes |
| F7.7 | `images-module-07/F7.7-fiche-facture-nature-de-l-operation` | Facture FAC-MTR-2027-000399 ; Facture ; Lignes ; Mentions ; TVA par taux ; Totaux et règlement |
| F9.1 | `images-module-09/F9.1-circuit-reglementaire-de-la-facture` | Facture FAC-MTR-2027-000393 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Transmission électronique |
| N23.1 | `images-module-23/N23.1-fiche-facture-avec-lien-retire-section-paiement` | Facture FAC-MTR-2027-000394 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus ; Paiement en ligne ; Passages à la page de Stripe |
| N23.13 | `images-module-23/N23.13-contre-passer-un-paiement-en-ligne`, `images-module-23/N23.13-contre-passer-un-paiement-en-ligne-fenetre`, `images-module-23/N23.13-fiche-facture-fac-mtr-2027-000394-apres-contre-p` | Facture FAC-MTR-2027-000394 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus ; Paiement en ligne ; Passages à la page de Stripe |
| N23.3 | `images-module-23/N23.3-fiche-facture-fac-mtr-2027-000391-apres-relance` | Facture FAC-MTR-2027-000391 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Envois ; Transmission électronique |
| N26.20 | `images-module-26/N26.20-factures-panneau-etablissement-vue-fontaine-admi` | Factures |
| N26.5 | `images-module-26/N26.5-modeles-factures-repetees` | Modèles répétés |
| N6.1 | `images-module-06/N6.1-transformer-en-facture`, `images-module-06/N6.1-transformer-en-facture-adresse-manquante`, `images-module-06/N6.1-transformer-en-facture-client-professionnel`, `images-module-06/N6.1-transformer-en-facture-deja-transformee`, `images-module-06/N6.1-transformer-en-facture-detaxe`, `images-module-06/N6.1-transformer-en-facture-repris-par-un-avoir`, `images-module-06/N6.1-transformer-en-facture-ticket-du` | Ticket TK-MTR-2027-008192 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus |
| N6.13 | `images-module-06/N6.13-modeles-repetes`, `images-module-06/N6.13-modeles-repetes-vendeur`, `images-module-06/N6.13-modeles-repetes-vide` | Modèles répétés |
| N6.14 | `images-module-06/N6.14-modele-repete`, `images-module-06/N6.14-modele-repete-arreter`, `images-module-06/N6.14-modele-repete-arreter-apres`, `images-module-1d/images-module-06-N6.14-modele-repete-modifier`, `images-module-06/N6.14-modele-repete-nouveau`, `images-module-06/N6.14-modele-repete-refus-prix`, `images-module-06/N6.14-modele-repete-suspendu` | SAS Nettoyage Pro Est ; Modèle ; Factures préparées ; Modifier la facture répétée ; Nouveau modèle |
| N6.15 | `images-module-06/N6.15-a-emettre`, `images-module-06/N6.15-a-emettre-refus-prix-fixe`, `images-module-06/N6.15-a-emettre-vide` | À émettre |
| N7.12 | `images-module-07/N7.12-imprimer-un-bon-de-livraison`, `images-module-07/N7.12-imprimer-un-bon-de-livraison-refus-quantite`, `images-module-07/N7.12-imprimer-un-bon-de-livraison-sans-bien` | Imprimer un bon de livraison ; Document d’origine ; Biens à livrer |
| N7.13 | `images-module-07/N7.13-bon-de-livraison-imprime` | Bon de livraison ; Biens livrés |
| N7.14 | `images-module-07/N7.14-creer-facture-vente-a-distance-refusee`, `images-module-07/N7.14-creer-facture-vente-a-distance-taux-du-pays`, `images-module-07/N7.14-fiche-facture-vente-a-distance-taux-du-pays` | Créer Facture ; Facture ; Livraison ; Transport* ; Lignes ; Facture FAC-MTR-2027-000402 ; TVA par taux ; Totaux et règlement |
| N7.3 | `images-module-07/N7.3-modele-envoi-d-une-facture` | Facture FAC-MTR-2027-000394 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus ; Transmission électronique |
| N7.4 | `images-module-07/N7.4-annuler-la-preuve`, `images-module-07/N7.4-annuler-la-preuve-sans-motif`, `images-module-07/N7.4-modele-de-declaration-de-l-acquereur`, `images-module-07/N7.4-noter-une-preuve`, `images-module-07/N7.4-noter-une-preuve-date-future`, `images-module-07/N7.4-noter-une-preuve-deja-notee`, `images-module-07/N7.4-noter-une-preuve-export`, `images-module-07/N7.4-preuves-etablie-par-le-client`, `images-module-07/N7.4-preuves-export-a-fournir`, `images-module-07/N7.4-preuves-export-en-retard`, `images-module-07/N7.4-preuves-export-prouve`, `images-module-07/N7.4-preuves-intracommunautaire-incomplete`, `images-module-07/N7.4-preuves-intracommunautaire-prouvee`, `images-module-07/N7.4-preuves-lecture-seule`, `images-module-07/N7.4-preuves-preuve-annulee`, `images-module-07/N7.4-preuves-saint-martin`, `images-module-07/N7.4-preuves-sans-autorisation` | Facture FAC-MTR-2027-000398 ; Facture ; Lignes ; Mentions ; TVA par taux ; Totaux et règlement ; Preuves de l’opération ; Facture FAC-MTR-2027-000399 |
| N7.5 | `images-module-07/N7.5-factures-vu-observateur-etablissement-c-morel-le` | Factures |
| N7.6 | `images-module-07/N7.6-detaxe-aucun-bordereau`, `images-module-07/N7.6-detaxe-avoir-emis`, `images-module-07/N7.6-detaxe-bordereau-deja-note`, `images-module-07/N7.6-detaxe-bordereau-note`, `images-module-07/N7.6-detaxe-bordereau-sous-le-seuil`, `images-module-07/N7.6-detaxe-noter-l-annulation`, `images-module-07/N7.6-detaxe-noter-le-bordereau`, `images-module-07/N7.6-detaxe-noter-le-visa`, `images-module-07/N7.6-detaxe-rembourser-la-detaxe`, `images-module-07/N7.6-detaxe-sans-visa-dans-le-delai`, `images-module-07/N7.6-detaxe-societe-suspendue`, `images-module-07/N7.6-detaxe-visa-hors-delai`, `images-module-07/N7.6-detaxe-visa-note`, `images-module-07/N7.6-fiche-ticket-annulation-bordereau-notee` | Ticket TK-MTR-2027-008124 ; Ticket ; Lignes ; Totaux ; Détaxe ; Ticket TK-MTR-2027-008138 ; Ticket TK-MTR-2027-006610 |
| N7.7 | `images-module-07/N7.7-regulariser-la-vente`, `images-module-07/N7.7-regulariser-la-vente-preuve-notee`, `images-module-07/N7.7-regulariser-la-vente-tva-en-plus`, `images-module-07/N7.7-vente-deja-regularisee` | Facture FAC-MTR-2027-000262 ; Facture ; Lignes ; Mentions ; TVA par taux ; Totaux et règlement ; Preuves de l’opération |
| N9.7 | `images-module-09/N9.7-redeposer-code-de-routage-vide`, `images-module-09/N9.7-redeposer-la-facture-rejetee`, `images-module-09/N9.7-retransmettre-la-facture-refusee` | Facture FAC-MTR-2027-000394 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus ; Transmission électronique ; Facture FAC-MTR-2027-000391 |
| WC4 | `images-module-1d/images-module-26-WC4-facture-refusee-client-non-lie` | Facture (brouillon) ; Facture ; Lignes ; Totaux |

## Boutons qui ouvrent

- « Factures » (C8.2) : E6.2 · Factures
- « M. Hamon » (C8.2)
- « Chercher un client » (C8.2)
- « Mme Dubreuil » (C8.2)
- « Sélectionnez une option » (E12.6)
- « En savoir plus : TVA % » (E12.6)
- « Vente sans fiche nominative » (E21.4)
- « Lien de paiement » (E23.1) : E23.1 · Fiche d’une facture : fenêtre « Nouveau lien »
- « Voir le message envoyé » (E23.1) : E23.2 · E-mail : envoi d’une facture avec « Payer en ligne »
- « Nouveau lien » (E23.1) : E23.1 · Fiche d’une facture : fenêtre « Nouveau lien »
- « Modèles répétés » (E26.5) : N26.5 · Modèles de factures répétées · H. Perrin · PILIQI
- « Nouvelle facture N » (E26.5) : E4.10 · Créer Facture · adresse du client, livraison, référence
- « Ventes 8 2 factures · 6 tickets » (E26.5)
- « À émettre 2 2 brouillons pas encore émis » (E26.5)
- « À encaisser 0,00 € Aucune facture ouverte » (E26.5)
- « En retard 0,00 € Aucune facture échue » (E26.5)
- « Tout 8 » (E26.5)
- « Factures 2 » (E26.5)
- « Tickets 6 » (E26.5)
- « Colonnes » (E26.5)
- « Numéro ↕ » (E26.5)
- « Client ↕ » (E26.5)
- « Statut ↕ » (E26.5)
- « TTC ↕ » (E26.5)
- « Reste dû ↕ » (E26.5)
- « Échéance ↕ » (E26.5)
- « Créée par ↕ » (E26.5)
- « Voir le brouillon » (E26.5) : E4.10 · Créer Facture · adresse du client, livraison, référence
- « Voir TK-MTR-2027-008192 » (E26.5) : E6.3 · Ticket
- « 1 » (E26.5)
- « SAS Nettoyage Pro Est » (E4.10)
- « Commune de Val-des-Roches » (E4.10)
- « i » (E4.4)
- « M. Paul Girard » (E6.15)
- « Ventes 6 2 factures · 4 tickets » (E6.2)
- « Tout 6 » (E6.2)
- « Tickets 4 » (E6.2)
- « À encaisser 7 727,32 € 7 factures ouvertes » (E6.2)
- « En retard 1 353,20 € 1 facture échue » (E6.2)
- « Association Les Amis du Quartier » (E6.9)
- « Atelier Mobile Bruxelles SRL » (E7.8)
- « M. et Mme Le Bihan » (E8.3)
- « Mme Sophie Le Goff » (E8.3)
- « Restaurant d’entreprise Les Quatre Vents » (E8.3)
- « Ventes 872 12 factures · 860 tickets » (E9.3)
- « Tout 872 » (E9.3)
- « Factures 12 » (E9.3)
- « Tickets 860 » (E9.3)
- « Transmission ↕ » (E9.3)
- « Voir FAC-MTR-2027-000396 » (E9.3) : E9.3 · Facture FAC-MTR-2027-000396
- « Mairie de Montreuil » (E9.5)
- « Suivant » (N26.20)
- « Tous 3 » (N26.5)
- « Actifs 2 » (N26.5)
- « Suspendus 1 » (N26.5)
- « Arrêtés 0 » (N26.5)
- « Nouveau client » (N6.1) : E4.4 · Créer Facture
- « À émettre (1) » (N6.13) : N6.15 · À émettre
- « Nouveau modèle » (N6.13) : N6.14 · Modèle répété
- « FAC-MTR-2027-000394 » (N7.12) : E9.3 · Facture FAC-MTR-2027-000394
- « J. Peeters » (N7.14)

## Mène à

- `etablissement/avoirs` : « Annuler et refaire », « Avoir », « Noter le remboursement »
- `etablissement/caisse` : « Ajouter une nuitée »
- `etablissement/clients` : « Créer »
- `etablissement/lien-de-paiement` : « Payer 295,10 € en ligne »
- `etablissement/paiements` : « Contre-passer », « Envoyer par e-mail »
- `etablissement/relances` : « Voir le message envoyé »
- `etablissement/retenues-a-encaisser` : « Encaisser la retenue »
