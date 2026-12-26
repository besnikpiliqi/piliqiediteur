---
paths:
  - "app/Domain/Facturation/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "app/Filament/App/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "app/Policies/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "tests/**/*{Facture,ModeleRepete,BonDeLivraison,Preuve,Detaxe,Bordereau,Regularisation,NatureOperation,CategorieOperation,TransportPar,SequenceDocument,IdentiteDeLaSociete,Transmission}*"
  - "resources/views/**/*facture*"
  - "database/migrations/*_create_bordereaux_detaxe_table.php"
  - "database/migrations/*_create_etats_preuve_facture_table.php"
  - "database/migrations/*_create_factures_table.php"
  - "database/migrations/*_create_lignes_facture_table.php"
  - "database/migrations/*_create_lignes_modele_repete_table.php"
  - "database/migrations/*_create_modeles_repetes_table.php"
  - "database/migrations/*_create_preparations_modele_repete_table.php"
  - "database/migrations/*_create_preuves_operation_table.php"
  - "database/migrations/*_create_sequences_documents_table.php"
  - "database/migrations/*_create_tickets_bordereau_detaxe_table.php"
  - "database/migrations/*_create_totaux_clients_jour_table.php"
  - "database/migrations/*_create_totaux_produits_jour_table.php"
  - "database/migrations/*_create_totaux_ventes_jour_table.php"
  - "database/migrations/*_create_totaux_ventes_taux_jour_table.php"
---

# Factures

Factures et tickets faits hors de la caisse (route `factures`) : création, émission et encaissement, échéance, facture à un professionnel ou à une entité publique, factures répétées et « À émettre », ticket transformé en facture, bon de livraison, réservation non honorée, fiche d’une facture, son lien de paiement et ses envois. Elle est propriétaire des séries de numéros des documents (`sequences_documents`).

## Boutons qui l’ouvrent

- « Factures » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : qui peut vendre dans l’établissement : responsable, vendeur, propriétaire d’office, dans chaque établissement de sa société, administrateur ou observateur seulement avec les autorisations de vente cochées (`comptes-et-equipe.md`, `tableau-de-bord…

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Créer | C8.2, E12.6, E21.4, E4.10, E4.4, E6.15, E6.9, E7.8, E8.3, E9.5, F12.9, F6.7, F7.1, F7.2, N7.14 | Enregistre la facture en brouillon, sans numéro. | `factures`, `lignes_facture` | `documents-de-vente.md:25` |
| Créer & Ajouter un autre | C8.2, E12.6, E21.4, E4.10, E4.4, E6.15, E6.9, E7.8, E8.3, E9.5, F12.9, F6.7, F7.1, F7.2, N7.14 | Enregistre la facture en brouillon et rouvre un formulaire vide. | `factures`, `lignes_facture` | `documents-de-vente.md:25` |
| Annuler et refaire | C9.1, E9.3 | La confirmation émet un avoir interne qui annule la facture et prépare un nouveau brouillon qui la reprend. | `avoirs`, `lignes_avoir`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_avoirs_ouverts`, `paiement_allocations`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `factures`, `lignes_facture`, `totaux_pieces_jour`, `periodes_taxe_sejour` | `facture-electronique.md:110` |
| Encaisser | C9.1, E12.6, E23.1, E23.2, E23.3, E6.3, E7.6, E8.4, E9.3, F6.16, F9.1, N23.1, N23.3, N7.3, N9.7 | Enregistre le paiement de la facture, en un ou plusieurs modes, avec son reçu. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers` | `paiements-et-avoirs.md:19`, `documents-de-vente.md:106` |
| Envoyer par e-mail | C9.1, E12.6, E23.1, E23.2, E23.3, E6.3, E7.6, E8.4, E9.3, F6.10, F6.16, F7.7, F9.1, N23.1, N23.13, N23.3, N6.1, N7.14, N7.3, N7.4, N7.7, N9.7 | Envoie la facture au client, avec le lien de paiement quand il est joint. | `envois_documents`, `liens_paiement` | `emails-audit-fichiers.md:26`, `integrations-et-paiement-en-ligne.md:34` |
| Contre-passer | C9.1, E23.1, E23.2, E23.3, E6.3, E7.6, E8.4, E9.3, F6.16, N23.1, N23.13, N6.1, N7.3, N9.7 | Enregistre le paiement opposé, avec son motif, et remet dû ce qu’il réglait. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_avoirs_ouverts`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers`, `avoirs` | `paiements-et-avoirs.md:53`, `paiements-et-avoirs.md:54` |
| Retirer le lien | E23.1 | Retire le lien de paiement et fait expirer ses passages ouverts. | `liens_paiement`, `paiements_en_ligne` | `integrations-et-paiement-en-ligne.md:34`, `integrations-et-paiement-en-ligne.md:39` |
| Créer un nouveau lien | E23.1 | Retire le lien ouvert et en crée un nouveau. | `liens_paiement`, `paiements_en_ligne` | `integrations-et-paiement-en-ligne.md:35` |
| Créer le lien | E23.1 | Crée le lien de paiement de la facture. | `liens_paiement` | `integrations-et-paiement-en-ligne.md:33`, `integrations-et-paiement-en-ligne.md:34` |
| Relancer | E23.3, E6.3, E9.3, N23.3, N9.7 | Envoie la relance de la facture, avec le lien de paiement quand il est joint. | `envois_documents`, `liens_paiement` | `emails-audit-fichiers.md:18`, `integrations-et-paiement-en-ligne.md:34` |
| Transformer en facture | E6.3, N6.1 | La confirmation annule le ticket par un avoir et émet la facture au nom du client, les paiements reportés sur elle. | `avoirs`, `lignes_avoir`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_avoirs_ouverts`, `paiement_allocations`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `factures`, `lignes_facture`, `totaux_factures_jour`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `periodes_taxe_sejour` | `documents-de-vente.md:122` |
| Encaisser la retenue | E8.4 | La fenêtre enregistre l’encaissement de la retenue de garantie, imputé sur sa facture de situation. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers` | `paiements-et-avoirs.md:78`, `paiements-et-avoirs.md:79` |
| Signaler un départ sans paiement | E8.4 | Note sur le séjour le départ sans paiement et prépare l’avis au maire et la demande d’exonération. | `sejours` | `hebergement-chantiers-location.md:49` |
| Retransmettre | E9.3, N9.7 | Retransmet la facture sans la changer, après la correction de l’annuaire par le client. | `transmissions_pdp`, `evenements_transmission_pdp`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | `facture-electronique.md:114`, `facture-electronique.md:116` |
| Redéposer | E9.3, N9.7 | Redépose la facture après correction des seules données de transmission. | `transmissions_pdp`, `evenements_transmission_pdp`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | `facture-electronique.md:110`, `facture-electronique.md:116` |
| Suspendre | N6.14 | Suspend le modèle répété : il ne prépare plus de brouillon tant qu’il n’est pas repris. | `modeles_repetes` | `documents-de-vente.md:118` |
| Arrêter | N6.14 | La confirmation arrête le modèle répété. | `modeles_repetes` | `documents-de-vente.md:118` |
| Reprendre | N6.14 | Reprend le modèle répété suspendu. | `modeles_repetes` | `documents-de-vente.md:118` |
| Émettre la sélection | N6.15 | Émet chaque brouillon coché, numéroté et signé, chacun avec son jeton. | `factures`, `lignes_facture`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `etats_preuve_facture`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `periodes_taxe_sejour`, `contrats_depot`, `factures_achat`, `lignes_achat`, `taux_factures_achat`, `totaux_achats_jour`, `recus_paiement` | `documents-de-vente.md:121` |
| Annuler la preuve | N7.4 | Annule la preuve par une annulation tracée, avec son motif, et recalcule l’état des preuves de la facture. | `preuves_operation`, `etats_preuve_facture` | `territoires-et-ventes-hors-de-france.md:83` |
| Noter (preuve) | N7.4, N7.6 | Note une preuve de l’opération, avec sa pièce, et recalcule l’état des preuves de la facture. | `preuves_operation`, `etats_preuve_facture`, `pieces_fiche_stock`, `fichiers_en_controle` | `territoires-et-ventes-hors-de-france.md:91`, `territoires-et-ventes-hors-de-france.md:96` |
| Noter (bordereau) | N7.4, N7.6 | Note le bordereau de détaxe et les tickets qu’il désigne, son total figé. | `bordereaux_detaxe`, `tickets_bordereau_detaxe` | `territoires-et-ventes-hors-de-france.md:103` |
| Noter le visa | N7.6 | Note la date du visa du bordereau : la vente devient une exportation exonérée. | `bordereaux_detaxe`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | `territoires-et-ventes-hors-de-france.md:101`, `territoires-et-ventes-hors-de-france.md:106` |
| Noter l’annulation | N7.6 | Note l’annulation du bordereau. | `bordereaux_detaxe` | `territoires-et-ventes-hors-de-france.md:109` |
| Rembourser | E23.1, N7.6 | Enregistre le remboursement de la TVA au voyageur, opération de caisse liée au ticket et au bordereau. | `paiements`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements` | `paiements-et-avoirs.md:66` |
| Émettre l’avoir et la facture | N7.7 | Émet l’avoir sans retour en stock et la facture à la TVA française au même prix TTC. | `avoirs`, `lignes_avoir`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_avoirs_ouverts`, `paiement_allocations`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `factures`, `lignes_facture`, `totaux_factures_jour`, `etats_preuve_facture`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements` | `territoires-et-ventes-hors-de-france.md:86`, `paiements-et-avoirs.md:67` |
| Redéposer sous le même numéro | N9.7 | Redépose la facture sous son numéro, avec les données de transmission corrigées. | `transmissions_pdp`, `evenements_transmission_pdp`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | `facture-electronique.md:110`, `facture-electronique.md:116` |
| Supprimer (brouillon) | E12.6, E6.3, F12.9, WC4 | Supprime en entier la facture brouillon et ses lignes. | `factures`, `lignes_facture` | `documents-de-vente.md:25` |
| Créer le modèle | N6.14 | Enregistre un modèle de facture répétée et ses lignes. | `modeles_repetes`, `lignes_modele_repete` | `documents-de-vente.md:117`, `documents-de-vente.md:118` |
| Relancer la transmission | E9.3 | Redépose tout de suite une facture qu’un incident a arrêtée, sous la même référence. | `transmissions_pdp`, `evenements_transmission_pdp`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | `facture-electronique.md:111` |
| Enregistrer (facture répétée) | N6.14 | Enregistre les changements d’un modèle répété, qui vaudront pour ses prochains brouillons. | `modeles_repetes`, `lignes_modele_repete` | documents-de-vente.md:118, demandes-repetees.md:33 |
| Émettre | E6.3, E6.9 | Émet la facture, numérotée et signée, avec son jeton : elle ne change plus. | `factures`, `lignes_facture`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `etats_preuve_facture`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `periodes_taxe_sejour`, `contrats_depot`, `factures_achat`, `lignes_achat`, `taux_factures_achat`, `totaux_achats_jour`, `recus_paiement` | documents-de-vente.md:25, demandes-repetees.md:26 |
| Émettre et encaisser | E6.3, E6.9 | Émet la facture puis enregistre son paiement dans la même fenêtre, avec son reçu. | `factures`, `lignes_facture`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `etats_preuve_facture`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `periodes_taxe_sejour`, `contrats_depot`, `factures_achat`, `lignes_achat`, `taux_factures_achat`, `totaux_achats_jour`, `recus_paiement`, `paiements`, `paiement_allocations`, `lignes_recu_paiement`, `totaux_encaissements_jour`, `liens_paiement`, `chantiers` | documents-de-vente.md:25, demandes-repetees.md:26 |
| Émettre la facture (réservation non honorée) | E8.3 | Émet la facture de la réservation non honorée, sans taxe de séjour. | `factures`, `lignes_facture`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `etats_preuve_facture`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `periodes_taxe_sejour`, `contrats_depot`, `factures_achat`, `lignes_achat`, `taux_factures_achat`, `totaux_achats_jour`, `recus_paiement` | hebergement-chantiers-location.md:60, hebergement-chantiers-location.md:61 |
| Enregistrer le brouillon | E6.9 | Enregistre la facture en brouillon, sans numéro. | `factures`, `lignes_facture` | documents-de-vente.md:25 |

### Sans effet

- Ajouter un produit
- Ajouter un service
- Télécharger le PDF
- Déplacer
- Supprimer
- Encaisser Restant dû : 156,40 €. Un encaissement fait après l’émission donne un reçu de p…
- Copier le lien
- Noter le remboursement
- Payer 295,10 € en ligne
- Envoyer par e-mail Le document part par e-mail, PDF en pièce jointe ; s’il ne part pas, v…
- Relancer Le client reçoit par e-mail, avec la facture, un rappel de ce qu’il reste à paye…
- Ajouter un débours
- Encaisser Restant dû : 54,00 €. Un encaissement fait après l’émission donne un reçu de pa…
- Encaisser Ce devis a été signé hors de l’établissement le 01/12 : la loi interdit de rece…
- Imprimer un bon de livraison
- Ajouter une nuitée
- Imprimer
- Noter une preuve
- Télécharger le modèle de déclaration
- Télécharger (PDF)
- Noter le bordereau
- Rembourser la détaxe
- Régulariser la vente
- Modifier
- Facturer la réservation non honorée

## Tâches

- `preparations_modele_repete` : la tâche planifiée qui, toutes les heures, prépare les brouillons des modèles répétés de chaque établissement (`documents-de-vente.md:119`).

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

## Tables

- `bordereaux_detaxe` : bordereau de détaxe d'un ou de plusieurs tickets, avec son visa et la régularisation de TVA, ou son annulation, chacun écrit une seule fois.
- `etats_preuve_facture` : état des preuves d'une facture exonérée, à part de la facture, qui ne change plus.
- `factures` : ticket ou facture de l'établissement, du brouillon à l'émission, avec l'identité, les mentions et les totaux que l'émission fige.
- `lignes_facture` : ligne d'un ticket ou d'une facture, calculée une seule fois, en centimes, et reprise telle quelle par les avoirs, les totaux, les clôtures et la TVA.
- `lignes_modele_repete` : ligne d'un modèle répété, au prix de la fiche ou au prix fixé.
- `modeles_repetes` : modèle d'une facture qui revient, qui prépare un brouillon à chaque date prévue.
- `preparations_modele_repete` : préparation du brouillon d'un modèle répété pour une date prévue ; la facture la désigne, et un brouillon supprimé ne se prépare plus.
- `preuves_operation` : preuve d'export ou de livraison d'une facture exonérée, ou annulation d'une preuve notée par erreur.
- `sequences_documents` : dernier numéro donné de chaque série de numérotation de l'établissement, année par année, sans trou.
- `tickets_bordereau_detaxe` : ticket que désigne un bordereau de détaxe, dans un seul bordereau non annulé.
- `totaux_clients_jour` : ventes à un client en un jour, avoirs déduits, écrites à l'émission.
- `totaux_produits_jour` : ventes d'un produit en un jour, avoirs déduits, écrites à l'émission.
- `totaux_ventes_jour` : ventes d'un vendeur en un jour, avoirs déduits, écrites dans la transaction qui émet chaque ticket, facture et avoir.
- `totaux_ventes_taux_jour` : bases et TVA des ventes d'un jour par territoire, taux et nature, avoirs déduits, avec les encaissements des services ; le prorata de déduction s'y lit.

## Lot

- L21, L98, L99, L22, L30, L32, L43, L45, L82, L97, L24, L27, L95, L31, L39

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/ventes-hors-de-france`, `commun/versions-des-regles-fiscales`, `commun/demandes-repetees`, `commun/encaissements`, `commun/journee-de-caisse`, `commun/hebergement`, `commun/chantiers`, `commun/stock`, `commun/lien-de-paiement`, `commun/a-faire`, `commun/lecture-seule-et-fermeture`, `commun/facture-electronique`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
documents-de-vente.md:25
documents-de-vente.md:26
documents-de-vente.md:44
documents-de-vente.md:45
documents-de-vente.md:46
documents-de-vente.md:47
documents-de-vente.md:48
documents-de-vente.md:49
documents-de-vente.md:50
documents-de-vente.md:51
documents-de-vente.md:116
documents-de-vente.md:117
documents-de-vente.md:118
documents-de-vente.md:119
documents-de-vente.md:120
documents-de-vente.md:121
documents-de-vente.md:122
documents-de-vente.md:123
documents-de-vente.md:124
documents-de-vente.md:125
documents-de-vente.md:126
documents-de-vente.md:127
documents-de-vente.md:128
documents-de-vente.md:130
hebergement-chantiers-location.md:60
hebergement-chantiers-location.md:61
hebergement-chantiers-location.md:62
hebergement-chantiers-location.md:63
hebergement-chantiers-location.md:64
lois-a-relire.md:66
lois-a-relire.md:70
