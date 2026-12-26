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

Se lit avec `etablissement/factures.ecrans`.

Factures et tickets faits hors de la caisse (route `factures`) : création, émission et encaissement, échéance, facture à un professionnel ou à une entité publique, factures répétées et « À émettre », ticket transformé en facture, bon de livraison, réservation non honorée, fiche d’une facture, son lien de paiement et ses envois. Elle est propriétaire des séries de numéros des documents (`sequences_documents`).

## Boutons qui l’ouvrent

- « Factures » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : qui peut vendre dans l’établissement : responsable, vendeur, propriétaire d’office, dans chaque établissement de sa société, administrateur ou observateur seulement avec les autorisations de vente cochées (« Comptes et équipe », `tableau-de-bord…

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Créer | C8.2, E12.6, E21.4, E4.10, E4.4, E6.15, E6.9, E7.8, E8.3, E9.5, F12.9, F6.7, F7.1, F7.2, N7.14 | Enregistre la facture en brouillon, sans numéro. | `factures`, `lignes_facture`, `sejours` | `DOC25` |
| Créer & Ajouter un autre | C8.2, E12.6, E21.4, E4.10, E4.4, E6.15, E6.9, E7.8, E8.3, E9.5, F12.9, F6.7, F7.1, F7.2, N7.14 | Enregistre la facture en brouillon et rouvre un formulaire vide. | `factures`, `lignes_facture`, `sejours` | `DOC25` |
| Annuler et refaire | C9.1, E9.3 | La confirmation émet un avoir interne qui annule la facture et prépare un nouveau brouillon qui la reprend. | `avoirs`, `lignes_avoir`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_avoirs_ouverts`, `paiement_allocations`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `factures`, `lignes_facture`, `totaux_pieces_jour`, `periodes_taxe_sejour`, `sejours` | `FEL110` |
| Encaisser | C9.1, E12.6, E23.1, E23.2, E23.3, E6.3, E7.6, E8.4, E9.3, F6.16, F9.1, N23.1, N23.3, N7.3, N9.7 | Enregistre le paiement de la facture, en un ou plusieurs modes, avec son reçu. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers` | `PAI19`, `DOC106` |
| Envoyer par e-mail | C9.1, E12.6, E23.1, E23.2, E23.3, E6.3, E7.6, E8.4, E9.3, F6.10, F6.16, F7.7, F9.1, N23.1, N23.13, N23.3, N6.1, N7.14, N7.3, N7.4, N7.7, N9.7 | Envoie la facture au client, avec le lien de paiement quand il est joint. | `envois_documents`, `liens_paiement` | `EAF26`, `IPL34` |
| Contre-passer | C9.1, E23.1, E23.2, E23.3, E6.3, E7.6, E8.4, E9.3, F6.16, N23.1, N23.13, N6.1, N7.3, N9.7 | Enregistre le paiement opposé, avec son motif, et remet dû ce qu’il réglait. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_avoirs_ouverts`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers`, `avoirs` | `PAI53`, `PAI54` |
| Retirer le lien | E23.1 | Retire le lien de paiement et fait expirer ses passages ouverts. | `liens_paiement`, `paiements_en_ligne` | `IPL34`, `IPL39` |
| Créer un nouveau lien | E23.1 | Retire le lien ouvert et en crée un nouveau. | `liens_paiement`, `paiements_en_ligne` | `IPL35` |
| Créer le lien | E23.1 | Crée le lien de paiement de la facture. | `liens_paiement` | `IPL33`, `IPL34` |
| Relancer | E23.3, E6.3, E9.3, N23.3, N9.7 | Envoie la relance de la facture, avec le lien de paiement quand il est joint. | `envois_documents`, `liens_paiement` | `EAF18`, `IPL34` |
| Transformer en facture | E6.3, N6.1 | La confirmation annule le ticket par un avoir et émet la facture au nom du client, les paiements reportés sur elle. | `avoirs`, `lignes_avoir`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_avoirs_ouverts`, `paiement_allocations`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `factures`, `lignes_facture`, `totaux_factures_jour`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `periodes_taxe_sejour` | `DOC122` |
| Encaisser la retenue | E8.4 | La fenêtre enregistre l’encaissement de la retenue de garantie, imputé sur sa facture de situation. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers` | `PAI78`, `PAI79` |
| Signaler un départ sans paiement | E8.4 | Note sur le séjour le départ sans paiement et prépare l’avis au maire et la demande d’exonération. | `sejours` | `HCL49` |
| Retransmettre | E9.3, N9.7 | Retransmet la facture sans la changer, après la correction de l’annuaire par le client. | `transmissions_pdp`, `evenements_transmission_pdp`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | `FEL114`, `FEL116` |
| Redéposer | E9.3, N9.7 | Redépose la facture après correction des seules données de transmission. | `transmissions_pdp`, `evenements_transmission_pdp`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | `FEL110`, `FEL116` |
| Suspendre | N6.14 | Suspend le modèle répété : il ne prépare plus de brouillon tant qu’il n’est pas repris. | `modeles_repetes` | `DOC118` |
| Arrêter | N6.14 | La confirmation arrête le modèle répété. | `modeles_repetes` | `DOC118` |
| Reprendre | N6.14 | Reprend le modèle répété suspendu. | `modeles_repetes` | `DOC118` |
| Émettre la sélection | N6.15 | Émet chaque brouillon coché, numéroté et signé, chacun avec son jeton. | `factures`, `lignes_facture`, `sejours`, `lignes_sejour`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `etats_preuve_facture`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `periodes_taxe_sejour`, `contrats_depot`, `factures_achat`, `lignes_achat`, `taux_factures_achat`, `totaux_achats_jour`, `recus_paiement` | `DOC121` |
| Annuler la preuve | N7.4 | Annule la preuve par une annulation tracée, avec son motif, et recalcule l’état des preuves de la facture. | `preuves_operation`, `etats_preuve_facture` | `TER83` |
| Noter (preuve) | N7.4, N7.6 | Note une preuve de l’opération, avec sa pièce, et recalcule l’état des preuves de la facture. | `preuves_operation`, `etats_preuve_facture`, `pieces_fiche_stock`, `fichiers_en_controle` | `TER91`, `TER96` |
| Noter (bordereau) | N7.4, N7.6 | Note le bordereau de détaxe et les tickets qu’il désigne, son total figé. | `bordereaux_detaxe`, `tickets_bordereau_detaxe` | `TER103` |
| Noter le visa | N7.6 | Note la date du visa du bordereau : la vente devient une exportation exonérée. | `bordereaux_detaxe`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | `TER101`, `TER106` |
| Noter l’annulation | N7.6 | Note l’annulation du bordereau. | `bordereaux_detaxe` | `TER109` |
| Rembourser | N7.6 | Enregistre le remboursement de la TVA au voyageur, opération de caisse liée au ticket et au bordereau. | `paiements`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements` | `PAI66` |
| Émettre l’avoir et la facture | N7.7 | Émet l’avoir sans retour en stock et la facture à la TVA française au même prix TTC. | `avoirs`, `lignes_avoir`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_avoirs_ouverts`, `paiement_allocations`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `factures`, `lignes_facture`, `totaux_factures_jour`, `etats_preuve_facture`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements` | `TER86`, `PAI67` |
| Redéposer sous le même numéro | N9.7 | Redépose la facture sous son numéro, avec les données de transmission corrigées. | `transmissions_pdp`, `evenements_transmission_pdp`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | `FEL110`, `FEL116` |
| Supprimer (brouillon) | E12.6, E6.3, F12.9, WC4 | Supprime en entier la facture brouillon et ses lignes. | `factures`, `lignes_facture`, `sejours` | `DOC25` |
| Créer le modèle | N6.14 | Enregistre un modèle de facture répétée et ses lignes. | `modeles_repetes`, `lignes_modele_repete` | `DOC117`, `DOC118` |
| Relancer la transmission | E9.3 | Redépose tout de suite une facture qu’un incident a arrêtée, sous la même référence. | `transmissions_pdp`, `evenements_transmission_pdp`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | `FEL111` |
| Enregistrer (facture répétée) | N6.14 | Enregistre les changements d’un modèle répété, qui vaudront pour ses prochains brouillons. | `modeles_repetes`, `lignes_modele_repete` | DOC118, DRE33 |
| Émettre | E6.3, E6.9 | Émet la facture, numérotée et signée, avec son jeton : elle ne change plus. | `factures`, `lignes_facture`, `sejours`, `lignes_sejour`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `etats_preuve_facture`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `periodes_taxe_sejour`, `contrats_depot`, `factures_achat`, `lignes_achat`, `taux_factures_achat`, `totaux_achats_jour`, `recus_paiement` | DOC25, DRE26 |
| Émettre et encaisser | E6.3, E6.9 | Émet la facture puis enregistre son paiement dans la même fenêtre, avec son reçu. | `factures`, `lignes_facture`, `sejours`, `lignes_sejour`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `etats_preuve_facture`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `periodes_taxe_sejour`, `contrats_depot`, `factures_achat`, `lignes_achat`, `taux_factures_achat`, `totaux_achats_jour`, `recus_paiement`, `paiements`, `paiement_allocations`, `lignes_recu_paiement`, `totaux_encaissements_jour`, `liens_paiement`, `chantiers` | DOC25, DRE26 |
| Émettre la facture (réservation non honorée) | E8.3 | Émet la facture de la réservation non honorée, sans taxe de séjour. | `factures`, `lignes_facture`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `etats_preuve_facture`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `periodes_taxe_sejour`, `contrats_depot`, `factures_achat`, `lignes_achat`, `taux_factures_achat`, `totaux_achats_jour`, `recus_paiement` | HCL60, HCL61 |
| Enregistrer le brouillon | E6.9 | Enregistre la facture en brouillon, sans numéro. | `factures`, `lignes_facture`, `sejours` | DOC25 |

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
- Rembourser (trop-perçu d’un paiement en ligne)
- Régulariser la vente
- Modifier
- Facturer la réservation non honorée

## Tâches

- `preparations_modele_repete` : la tâche planifiée qui, toutes les heures, prépare les brouillons des modèles répétés de chaque établissement (`DOC119`).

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

### Documents de vente

- Documents de vente (DOC16) :
  - [DOC25] Une facture brouillon n'a pas de numéro : elle est numérotée à son émission. Un brouillon se modifie, et se supprime en entier, avec ses lignes et son séjour, d'un seul geste.
    - [DOC26] Un brouillon n'est pas une vente : il ne compte ni dans les tuiles « Ventes », ni dans un total, ni dans un graphique ; il ne se compte que dans « À émettre » et, comme tout brouillon, dans les lignes d'attente du tableau de bord (« Vendeurs et tableau de bord », « un brouillon (facture, devis, facture d'achat ») (décision de Claude, option recommandée).
  - [DOC44] Facture à un professionnel :
    - [DOC45] Elle exige l'identité légale complète de la société : raison sociale, forme juridique, SIREN, immatriculation (RCS, RM ou mention de dispense), adresse du siège ou, pour un entrepreneur individuel, de l'entreprise, n° de TVA hors franchise et hors de Saint-Martin, de Saint-Barthélemy et de Saint-Pierre-et-Miquelon, et capital social pour toute société commerciale (SARL, EURL, SAS, SASU, SA, SCA, SE, SNC, SCS et leurs variantes), ainsi que le SIRET et l'adresse de l'établissement. Les tickets restent possibles.
    - [DOC46] Elle porte les mentions réglables : pénalités de 3 fois le taux d'intérêt légal, indemnité forfaitaire de 40 €, pas d'escompte.
    - [DOC47] Facture à une entité publique (statut de la fiche du client) (décision de Claude) :
      - [DOC48] Elle porte le SIRET de l'entité et, quand l'entité les a communiqués, le « N° d'engagement, de bon de commande ou référence du contrat » et le code du service chargé du paiement, repris de la fiche et modifiables jusqu'à l'émission ; vides, l'émission avertit sans bloquer : « L'acheteur public vous a-t-il donné un n° d'engagement ou un code service ? Sa plateforme peut refuser une facture qui ne les porte pas. » (code de la commande publique, D. 2192-2, 4° et 5°) (décision de Claude).
      - [DOC49] Elle imprime toujours la date de la livraison ou de la prestation, même quand c'est le jour de l'émission (D. 2192-2, 6°) (décision de Claude).
      - [DOC50] PILIQI propose pour délai 30 jours (R. 2192-10), que la fiche du client peut allonger : 50 jours pour un établissement public de santé (R. 2192-10), 60 jours pour une entreprise publique (R. 2192-11) (décision de Claude).
      - [DOC51] Sa relance ne parle ni de pénalités ni de l'indemnité forfaitaire (décision de Claude).
  - [DOC116] Factures répétées : un modèle répété prépare, à chaque date prévue, le brouillon d'une facture qui revient (abonnement, entretien, forfait), que l'établissement relit puis émet ; aucune facture ne s'émet d'elle-même ; une période échue finit la veille de sa date prévue et se facture dès sa fin, sans être une facture périodique (CGI, art. 289, I, 3, relu avec le CIBS au lot qui le code ; BOI-TVA-DECLA-30-20-10-40, § 10 et 70) (décision de Claude, option recommandée).
    - [DOC117] Le modèle est une donnée de l'établissement (`BelongsToEtablissement`), désignée par son uuid et contrôlée par `app:verifier-isolation` : un client identifié de l'établissement, jamais le client comptoir, visé par (etablissement_id, client_id) ; ses lignes, chaque produit, article fabriqué ou service visé par sa clé composée (etablissement_id, …) ; son rythme (mois, trimestre, semestre, année), son jour (du 1 au 28, ou le dernier du mois), sa première date et sa fin (aucune, une date ou un nombre de factures) ; la période de la prestation qu'il propose, à échoir, qui commence à la date prévue, ou échue, qui finit la veille, imprimée « du … au … » (décision de Claude, option recommandée).
    - [DOC118] Le crée et le modifie qui peut émettre une facture dans l'établissement ; un prix de ligne différent de sa fiche, ou une remise, ne s'y fixe qu'avec l'autorisation « accorder des remises et fixer le prix d'un service » et garde son auteur ; sans prix fixé, chaque ligne prend le prix de sa fiche le jour du brouillon ; il se suspend, reprend ou s'arrête, et ne se supprime jamais ; un vendeur ne voit que ses modèles, sauf avec « voir celles de toute l'équipe » (décision de Claude, option recommandée).
    - [DOC119] Une tâche planifiée, toutes les heures comme les tâches du calendrier des établissements (voir « Outillage », « Planificateur »), depuis le contexte de chaque établissement et filtrée par lui, lit les modèles actifs sur un index partiel (etablissement_id, prochaine_date) et prépare le brouillon de chaque date prévue venue au calendrier de son territoire, jours manqués compris ; chaque préparation se garde, en ajout seul, unique par (etablissement_id, modele_repete_id, date prévue), et un brouillon supprimé ne se prépare plus ; elle relit le client et chaque fiche avant d'écrire, et ne prépare rien dans une société non validée ou en lecture seule, ni dans un établissement fermé (décision de Claude, option recommandée).
    - [DOC120] Un modèle dont le client est archivé, anonymisé ou en « Utilisation limitée », dont une fiche est archivée ou retirée de la vente, ou dont l'auteur ne peut plus émettre de facture dans l'établissement, ne prépare rien : l'« À faire » de l'établissement dit « Modèle répété à revoir », et qui le modifie en devient l'auteur (voir « Vendeurs et tableau de bord ») (décision de Claude, option recommandée).
    - [DOC121] Le brouillon, au nom de l'auteur du modèle, se relit, se modifie, se supprime et s'émet comme tout brouillon, calculé une seule fois à son émission ; la liste « À émettre » de l'établissement réunit tout brouillon de facture de l'établissement que le compte lit, préparé par un modèle, par un contrat de location ou saisi à la main, et en émet d'un geste un ou plusieurs choisis, chacun avec son jeton, comme les loyers d'un contrat (voir « Hébergement, chantiers et location », « Contrat de location ») ; un brouillon qui porte un prix fixé sur le modèle ne s'émet que par un compte qui a l'autorisation des remises, ce que la liste dit aux autres ; l'envoi au client se fait comme pour toute facture, jamais de lui-même (décision de Claude, option recommandée).
  - [DOC122] Transformer un ticket en facture (décision de Claude) :
    - [DOC123] Un ticket entièrement payé, retrouvé par son numéro, se transforme en facture d'un seul geste, où l'on ne saisit que le client, sans rien changer à ses lignes : dans la même transaction signée, PILIQI émet un avoir d'annulation total du ticket, jamais remis au client, puis une facture aux mêmes lignes, prix, taux et totaux, payée en entier par le crédit de cet avoir (« Payée par l'avoir n° … (annulation du ticket n° …) ») ; le ticket reste tel qu'il a été signé.
    - [DOC124] La facture est émise le jour du geste et porte la date du ticket comme date de la livraison ou de la prestation.
    - [DOC125] L'avoir d'annulation et la facture comptent pour la TVA dans la même période, où ils s'annulent : leurs biens à la date du ticket, leur part de services le jour du geste, par la répartition des encaissements ; la transformation ne change la TVA d'aucune période et ne donne aucun message de retard.
    - [DOC126] Dans l'e-reporting, l'avoir d'annulation entre dans les données du jour du geste, et la facture suit le circuit de son client, comme toute facture : une même vente n'y compte jamais deux fois.
    - [DOC127] Le geste est refusé pour un ticket qui reste dû, déjà transformé, repris en tout ou en partie par un avoir, ou qui porte un bordereau de détaxe ; il exige les autorisations de créer un avoir et d'émettre une facture, et porte son jeton.
    - [DOC128] Pour un client professionnel, à qui la société doit une facture, la facture suit le circuit de tout client professionnel (voir « Facture électronique (SUPER PDP) »).
  - [DOC130] Bon de livraison : depuis une facture émise ou un devis accepté qui porte des biens, « Imprimer un bon de livraison » imprime par le navigateur, sans appel au serveur, l'établissement, le client et son adresse de livraison, à défaut son adresse, le numéro et la date du document d'origine, ses lignes de produits et d'articles fabriqués avec leurs quantités, sans prix, chaque quantité modifiable à l'écran jusqu'à celle du document, jamais au-delà, et la place de la date de réception, du nom et de la signature du client ; il n'a ni numéro ni valeur de facture, rien ne s'en garde et l'exemplaire signé reste sur papier ; l'aide, qui cite ses articles comme toute aide (voir plus haut), rappelle que la facture d'une livraison s'émet dès qu'elle est faite (CGI, art. 289, I, 3) et que le stock sort à l'émission de la facture (décision de Claude, option recommandée).

### Hébergement, chantiers et location

- [HCL60] Réservation non honorée (établissement « Hébergement » ou « Restauration », décision de Claude) : la somme que garde l'établissement quand le client ne vient pas ou annule hors du délai de sa réservation est le prix de la prestation réservée, jamais une indemnité (BOI-TVA-BASE-10-10-50, § 260).
  - [HCL61] « Facturer la réservation non honorée », depuis un devis, un acompte ou sans eux, émet une facture de nature « Réservation non honorée » : une ligne par prestation réservée, au prix que garde l'établissement, au plus celui de la réservation, au taux de l'hébergement ou de la restauration « Sur place » du territoire ; elle imprime « Réservation du … au … non honorée ».
  - [HCL62] Ses acomptes s'y déduisent comme sur toute facture finale ; un acompte en trop donne un avoir d'acompte (voir « Prix et TVA des ventes », « Acomptes »).
  - [HCL63] Elle ne porte aucune ligne « Taxe de séjour », et aucun séjour n'entre à l'état.
  - [HCL64] PILIQI ne reçoit pas d'arrhes (voir « Documents de vente », « Acomptes ») : l'aide des acomptes le dit.

### Lois à relire avant leur lot · [LOI66] L21 · Factures et clôture du jour

- [LOI70] **S030** · Code de la commande publique, D. 2192-2, R. 2192-10 et R. 2192-11 : mentions d'une facture à une entité publique, délais de paiement de 30, 50 et 60 jours. Règle : « Documents de vente », « Facture à une entité publique (statut ». Aussi L39.
