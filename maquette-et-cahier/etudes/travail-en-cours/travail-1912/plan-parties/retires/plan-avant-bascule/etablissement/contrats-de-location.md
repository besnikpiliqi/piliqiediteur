---
paths:
  - "app/Domain/Facturation/**/*{Location,DepotGarantie}*"
  - "app/Filament/App/**/*{Location,DepotGarantie}*"
  - "app/Policies/*{Location,DepotGarantie}*"
  - "tests/**/*{Location,DepotGarantie}*"
  - "database/migrations/*_create_contrats_location_table.php"
---

# Contrats de location

Contrats de location d’un établissement « Location » : contrat et son PDF, loyers préparés en brouillon, dépôts de garantie reçus, gardés ou rendus, reçu d’indemnité.

## Boutons qui l’ouvrent

- « Contrats de location » (entrée de menu) : Menus de la maquette : responsable. Accès : établissement qui a coché « Location » ; selon les autorisations d’établissement cochées (`comptes-et-equipe.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Clore le contrat | C8.1, N8.8, N8.9 | La confirmation clôt le contrat. | `contrats_location` | `hebergement-chantiers-location.md:113`, `tableau-de-bord.md:41` |
| Rendre | C8.1, N8.8, N8.9 | Note le dépôt rendu au client, dans son mode. | `paiements`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `contrats_location`, `totaux_encaissements_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements` | `paiements-et-avoirs.md:82`, `paiements-et-avoirs.md:83` |
| Émettre la sélection (1) | N8.7 | Émet chaque facture de loyer cochée, numérotée et signée. | `factures`, `lignes_facture`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `recus_paiement` | `hebergement-chantiers-location.md:115` |
| Enregistrer le brouillon | N8.8 | Enregistre le contrat en brouillon, sans numéro. | `contrats_location` | `hebergement-chantiers-location.md:113` |
| Garder | C8.1, N8.9 | Garde une part du dépôt, avec son motif : indemnité avec son reçu pour un dommage, ou paiement d’une facture restée due. | `paiements`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `paiement_allocations`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `contrats_location`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `liens_paiement`, `totaux_micro_jour` | `paiements-et-avoirs.md:84`, `paiements-et-avoirs.md:85`, `paiements-et-avoirs.md:86` |
| Recevoir | N8.9 | Note le dépôt de garantie reçu et, pour la part taxable, un acompte du contrat avec son reçu. | `paiements`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `contrats_location`, `totaux_encaissements_jour`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `totaux_ventes_taux_jour`, `factures`, `lignes_facture`, `paiement_allocations`, `transmissions_pdp` | `paiements-et-avoirs.md:83`, `hebergement-chantiers-location.md:109` |
| Envoyer | N8.8 | Envoie au client le contrat et son lien de réponse. | `contrats_location`, `envois_documents` | hebergement-chantiers-location.md:114 |
| Noter la signature | N8.8 | Note le jour de la signature sur papier : le contrat devient signé et prend son numéro de la série « CTR ». | `contrats_location`, `sequences_documents` | hebergement-chantiers-location.md:113, hebergement-chantiers-location.md:114 |

### Sans effet

- Recevoir le dépôt
- Garder une part
- Exporter la liste
- Noter la signature sur papier

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C8.1 | `images-module-08/C8.1-garder-une-part-perte-ou-destruction`, `images-module-08/C8.1-garder-une-part-remise-en-etat` | Contrat CTR-LOR-2027-000012 ; Contrat ; Dépôt de garantie ; Factures du contrat |
| N8.7 | `images-module-08/N8.7-contrats-de-location`, `images-module-08/N8.7-contrats-de-location-depot-a-rendre`, `images-module-08/N8.7-contrats-de-location-lecture-seule`, `images-module-08/N8.7-contrats-de-location-vide`, `images-module-08/N8.7-liste-emettre-brouillons-factures-etablissement`, `images-module-08/N8.7-liste-emettre-brouillons-factures-etablissement-apres` | Contrats de location ; À émettre |
| N8.8 | `images-module-08/N8.8-apercu-pdf-contrat-location`, `images-module-08/N8.8-contrat-de-location`, `images-module-08/N8.8-contrat-de-location-depot-a-rendre`, `images-module-08/N8.8-contrat-de-location-lecture-seule`, `images-module-1d/images-module-08-N8.8-contrat-envoyer-le-lien`, `images-module-1d/images-module-08-N8.8-contrat-noter-la-signature-sur-papier`, `images-module-08/N8.8-nouveau-contrat`, `images-module-08/N8.8-nouveau-contrat-moyen-de-transport-refus` | Contrat CTR-LOR-2027-000014 ; Contrat ; Dépôt de garantie ; Factures du contrat ; Contrat CTR-LOR-2027-000012 ; Contrat (brouillon) ; Nouveau contrat ; Le contrat |
| N8.9 | `images-module-08/N8.9-garder-une-part-au-dela-du-reste`, `images-module-08/N8.9-garder-une-part-dommage`, `images-module-08/N8.9-garder-une-part-facture-due`, `images-module-08/N8.9-recevoir-un-depot`, `images-module-08/N8.9-recevoir-un-depot-au-dela-du-prix`, `images-module-08/N8.9-recevoir-un-depot-caisse-fermee`, `images-module-08/N8.9-rendre-le-depot`, `images-module-08/N8.9-rendre-le-depot-au-dela-du-reste`, `images-module-08/N8.9-rendre-le-depot-lecture-seule` | Contrat CTR-LOR-2027-000012 ; Contrat ; Dépôt de garantie ; Factures du contrat ; Contrat CTR-LOR-2027-000011 |

## Boutons qui ouvrent

- « Contrats de location » (C8.1) : N8.7 · Contrats de location
- « Contrat (PDF) » (C8.1) : N8.8 · Aperçu du PDF · contrat de location · PILIQI
- « Ouvrir la liste « À émettre » » (C8.1) : N8.7 · Contrats de location · à émettre · PILIQI
- « À émettre (1) » (N8.7) : N8.7 · Contrats de location · à émettre · PILIQI
- « Nouveau contrat » (N8.7) : N8.8 · Nouveau contrat de location
- « Autres gestes » (N8.7)
- « Aperçu » (N8.8) : N8.8 · Aperçu du PDF · contrat de location · PILIQI
- « i » (N8.9)

## Mène à


## Tables

- `contrats_location` : contrat de location d'un bien à un client, de son brouillon à sa clôture, avec le dépôt de garantie encore détenu.

## Lot

- L33

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/ventes-hors-de-france`, `commun/versions-des-regles-fiscales`, `commun/demandes-repetees`, `commun/encaissements`, `commun/journee-de-caisse`, `commun/lecture-seule-et-fermeture`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
hebergement-chantiers-location.md:101
hebergement-chantiers-location.md:102
hebergement-chantiers-location.md:103
hebergement-chantiers-location.md:104
hebergement-chantiers-location.md:105
hebergement-chantiers-location.md:106
hebergement-chantiers-location.md:107
hebergement-chantiers-location.md:108
hebergement-chantiers-location.md:109
hebergement-chantiers-location.md:110
hebergement-chantiers-location.md:111
hebergement-chantiers-location.md:112
hebergement-chantiers-location.md:113
hebergement-chantiers-location.md:114
hebergement-chantiers-location.md:115
paiements-et-avoirs.md:81
paiements-et-avoirs.md:82
paiements-et-avoirs.md:83
paiements-et-avoirs.md:84
paiements-et-avoirs.md:85
paiements-et-avoirs.md:86
paiements-et-avoirs.md:87
paiements-et-avoirs.md:88
paiements-et-avoirs.md:89
paiements-et-avoirs.md:90
