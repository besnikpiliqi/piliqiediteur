---
paths:
  - "app/Domain/Comptabilite/**/PieceAComptabiliser*"
  - "app/Filament/Societe/**/Pieces*"
  - "tests/**/PiecesSociete*"
  - "tests/Browser/Societe/Pieces*"
---

# Pièces

Pièces de la comptabilité qui attendent un geste du propriétaire qui la tient : factures électroniques reçues pas encore importées, écarts de comptage des caisses et, avec un expert-comptable, justificatifs déposés ; l'onglet « Pièces » du dossier est à cabinet/pieces.

## Boutons qui l’ouvrent

- « Pièces » (entrée de menu) : Propriétaire et administrateur coché « Tenir la comptabilité », qui tiennent la comptabilité de la société (« Tenue dans PILIQI »)

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Créer une charge | N11.22 | Crée la charge de la pièce avec ses lignes et son écriture. | `charges`, `pieces_de_charge`, `lignes_de_charge`, `pieces_deposees`, `transmissions_pdp` | CPT23, FEL45 |
| Joindre la pièce | N11.22 | Joint la pièce à l’écriture ou à l’opération de banque choisie. | `ecritures`, `operations_bancaires`, `pieces_deposees` | CPT23, CCB36 |
| Classer sans écriture | N11.22 | Classe la pièce sans écriture, avec un motif écrit. | `pieces_deposees`, `transmissions_pdp` | CPT23 |
| Enregistrer au brouillard | N11.22 | Enregistre l’écriture de l’écart de comptage, sa pièce le comptage. | `ecritures`, `lignes_ecriture` | CPT59, CPT27 |

### Sans effet

- Joindre à une écriture
- Joindre à une opération de banque
- Saisir l’écriture
- Voir les écritures

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N11.22 | `images-module-1d/images-module-11-N11.22-pieces-de-la-comptabilite`, `images-module-1d/images-module-11-N11.22-fenetre-joindre-a-une-ecriture`, `images-module-1d/images-module-11-N11.22-fenetre-joindre-a-une-operation`, `images-module-1d/images-module-11-N11.22-fenetre-classer-sans-ecriture` | Pièces ; Pièces du mois ; Pièces à traiter ; Pièce sélectionnée ; Écriture de la charge ; Joindre à une écriture ; Joindre à une opération bancaire ; Classer sans écriture |

## Boutons qui ouvrent

- « À traiter 4 » (N11.22)
- « Classées 6 » (N11.22)
- « Toutes 10 » (N11.22)
- « Joindre à une écriture » (N11.22) : N11.22 · Joindre à une écriture
- « Joindre à une opération de banque » (N11.22) : N11.22 · Joindre à une opération bancaire
- « Classer sans écriture » (N11.22) : N11.22 · Classer sans écriture

## Mène à

- `societe/charges` : « Créer une charge »
- `societe/ecritures` : « Voir les écritures », « Saisir l’écriture »

## Tables

- Aucune à elle.

## Lot

- L102

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/ecritures-comptables`, `commun/banque-et-rapprochement`, `commun/facture-electronique`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
