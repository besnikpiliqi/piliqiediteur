---
paths:
  - "app/Domain/Comptabilite/**/Lettrage*"
  - "app/Filament/Societe/**/Lettrage*"
  - "tests/**/Lettrage*"
  - "database/migrations/*_create_lettrages_table.php"
  - "database/migrations/*_create_lignes_a_lettrer_table.php"
  - "database/migrations/*_create_lignes_lettrage_table.php"
---

# Lettrage

Lettrage des comptes de tiers de la société : lettrer, lettrage partiel, écart, délettrer, tout lettré, lecture seule ; ses règles (comptabilite-cloture-banque-et-tresorerie.md:41-46, « Rapprochement et lettrage ») sont dans commun/banque-et-rapprochement.

## Boutons qui l’ouvrent

- « Lettrage » (entrée de menu) : Propriétaire et administrateur de tous les établissements, gestes pour qui tient la comptabilité de la société (« Tenue dans PILIQI »)
- « Lettrage (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI ») » (onglet du dossier) : Équipe du dossier qui tient la comptabilité de la société

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Lettrer | F16.23, N11.17, N11.6 | Réunit les lignes choisies d’un compte et d’un compte auxiliaire en un lettrage, total ou partiel. | `lettrages`, `lignes_lettrage`, `lignes_a_lettrer` | comptabilite-cloture-banque-et-tresorerie.md:43, comptabilite-cloture-banque-et-tresorerie.md:44 |
| Délettrer | F16.23, N11.17, N11.6 | Annule un lettrage par un nouveau, qui garde l’historique, et remet ses lignes à lettrer. | `lettrages`, `lignes_a_lettrer` | comptabilite-cloture-banque-et-tresorerie.md:43 |

### Sans effet

- Proposer

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| F16.23 | `images-module-16/F16.23-lettrage-partiel` | Lettrage ; Compte de tiers ; Lignes non lettrées ; Lignes lettrées |
| N11.17 | `images-module-11/N11.17-page-lettrage-menu-entrepreneur-individuel-bnc-m` | Lettrage ; Compte de tiers ; Lignes non lettrées ; Lignes lettrées |
| N11.6 | `images-module-11/N11.6-lettrage`, `images-module-11/N11.6-lettrage-delettrer`, `images-module-11/N11.6-lettrage-ecart`, `images-module-1d/images-module-11-N11.6-lettrage-lecture-seule`, `images-module-11/N11.6-lettrage-tout-lettre`, `images-module-1c/images-module-11-N11.6-lettrage-lecture-seule` | Lettrage ; Compte de tiers ; Lignes non lettrées ; Lignes lettrées |

## Boutons qui ouvrent

- « i » (F16.23)

## Mène à


## Tables

- `lettrages` : un lettrage de lignes d'un même compte et d'un même compte auxiliaire, ou le délettrage qui l'annule.
- `lignes_a_lettrer` : chaque ligne validée d'un compte lettrable qu'aucun lettrage total ne solde, avec ce qu'il en reste.
- `lignes_lettrage` : une ligne d'écriture réunie par un lettrage, avec le montant qu'il en solde.

## Lot

- L102

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/ecritures-comptables`, `commun/banque-et-rapprochement`, `commun/plan-de-comptes-et-editions`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
