---
paths:
  - "app/Filament/Cabinet/**/Dossier/Pieces*"
  - "app/Domain/Production/**/Piece*"
  - "app/Domain/Production/**/Proposition*"
  - "tests/Feature/Production/Piece*"
  - "tests/Browser/Cabinet/Pieces*"
  - "database/migrations/*_create_pieces_dossier_table.php"
---

# Pièces

Pièces du dossier : collecte des pièces du client et propositions d'écriture de la comptabilité « Tenue par mon expert-comptable ».

## Boutons qui l’ouvrent

- « Pièces » (onglet du dossier) : L'équipe du dossier (signataire, chef de mission, collaborateur comptable, assistant, consultation) et le propriétaire du cabinet, chacun selon ce que son rôle ouvre ; chez l’expert-comptable déclaré, le comptable et ses membres quand il tient la comptabilité

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Importer en charge | N16.3, R16.3 | Crée la charge de la pièce avec ses lignes et son écriture proposée. | `charges`, `pieces_de_charge`, `lignes_de_charge`, `pieces_deposees`, `transmissions_pdp` | comptabilite.md:23, facture-electronique.md:45 |
| Classer sans écriture | N16.3, R16.3 | Classe la pièce sans écriture, avec un motif écrit. | `pieces_deposees`, `transmissions_pdp` | comptabilite.md:23 |
| Joindre la pièce | N16.3 | Joint la pièce à l’écriture ou à l’opération de banque choisie. | `ecritures`, `operations_bancaires`, `pieces_deposees` | comptabilite.md:23, comptabilite-cloture-banque-et-tresorerie.md:36 |
| Valider l’écriture | N16.3, R16.3 | Valide l’écriture proposée de la pièce. | `ecritures`, `lignes_ecriture`, `pieces_deposees`, `soldes_comptes_jour`, `lignes_a_lettrer` | comptabilite.md:23, comptabilite.md:28 |
| Valider les 12 propositions prêtes | N16.3, R16.3 | Valide d’un geste les écritures proposées des pièces prêtes. | `ecritures`, `lignes_ecriture`, `pieces_deposees`, `soldes_comptes_jour`, `lignes_a_lettrer` | comptabilite.md:23, comptabilite.md:28 |

### Sans effet

- Joindre à une écriture
- Joindre à une opération bancaire
- Poser une question
- Rapprocher aussi l’opération bancaire

## Tâches

- `pieces_dossier` : écrite par l’identification du client, le dépôt d’une lettre papier (« Mission »), le dépôt d’une pièce du foyer fiscal, la justification d’une feuille (« Contrôles ») et « Ajouter les honoraires ».

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N16.3 | `images-module-16/N16.3-choix-ecriture-laquelle-joindre-piece-cote-cabin`, `images-module-16/N16.3-choix-ecriture-laquelle-joindre-piece-cote-cabin-apres`, `images-module-16/N16.3-choix-operation-bancaire-laquelle-joindre-piece`, `images-module-16/N16.3-choix-operation-bancaire-laquelle-joindre-piece-apres`, `images-module-16/N16.3-frais-importes-charge-depuis-piece-cote-cabinet`, `images-module-16/N16.3-liste-apres-validation-lot-propositions-pretes`, `images-module-16/N16.3-piece-classee-sans-ecriture-motif-demande-cote-c`, `images-module-16/N16.3-piece-classee-sans-ecriture-motif-demande-cote-c-apres`, `images-module-16/N16.3-piece-rejetee-avec-son-motif-onglet-rejetees` | SARL Troc Multimédia ; Pièces du mois ; Pièces à traiter ; Pièce sélectionnée ; Proposition d’écriture · journal CH (charges) ; SAS Atelier Morel ; Pièces ; Écriture proposée · journal des charges (C… |
| R16.3 | `images-module-16/R16.3-pieces-assistante`, `images-module-16/R16.3-pieces-sans-signataire`, `images-module-16/R16.3-pieces-tenue-dans-piliqi`, `images-module-16/R16.3-pieces-tenue-par-mon-cabinet` | SAS Atelier Morel ; Pièces ; Pièce sélectionnée ; Écriture proposée · journal des charges (CH) ; SAS Maison Ferrand ; SARL Troc Multimédia ; Pièces du mois ; Pièces à traiter |

## Boutons qui ouvrent

- « Pièces » (N16.3)
- « Ventes et achats » (N16.3)
- « Charges » (N16.3)
- « TVA » (N16.3)
- « Contrôles » (N16.3)
- « Mission » (N16.3)
- « Échanges » (N16.3)
- « À traiter 4 » (N16.3)
- « Classées 6 » (N16.3)
- « Toutes 10 » (N16.3)
- « Comptabilisées 0 » (N16.3)
- « Comptes » (R16.3)
- « À traiter 7 » (R16.3)
- « Classées 0 » (R16.3)
- « Toutes 7 » (R16.3)

## Mène à

- `cabinet/banque` : « Banque », « Rapprocher aussi l’opération bancaire »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Poser une question », « Échanges »
- `cabinet/ecritures` : « Valider l’écriture », « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/mission` : « Mission »
- `cabinet/paie-et-dsn` : « Conseil et IS », « Paie et DSN »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « Charges »
- `societe/tva` : « TVA »

## Tables

- `pieces_dossier` : un fichier du cabinet dans un dossier ou dans le foyer fiscal qui lui est rattaché : élément de vigilance, ancienne lettre de mission papier, pièce jointe d'une feuille maîtresse, accord d'honoraires, paiement sous mandat, document d'un foyer ; les pièces du client restent des lignes de la société.

## Lot

- L49, L56

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/comptabilite-du-dossier`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/ecritures-comptables`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/facture-electronique`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
