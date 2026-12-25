---
paths:
  - "app/Domain/TableauDeBord/**/AchatsEtDepenses*"
  - "app/Filament/Societe/**/AchatsEtDepenses*"
  - "tests/**/AchatsEtDepenses*"
---

# Achats et dépenses

Achats et dépenses de la société réunis : factures d'achat de chaque établissement, charges et notes de frais, avec leur origine (saisie, facture électronique reçue, cabinet), lus sans ouvrir les établissements.

## Boutons qui l’ouvrent

- « Achats et dépenses » (entrée de menu) : Propriétaire et chaque administrateur, de tous les établissements ou d’une sélection, sur les établissements de sa portée ; route `/societe/{uuid}/achats-et-depenses`

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

### Sans effet

- Ajouter une charge

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E10.6 | `images-module-1d/images-module-10-E10.6-achats-et-depenses-charges`, `images-module-1d/images-module-10-E10.6-achats-et-depenses-sans-cabinet` | Achats et dépenses ; Factures et justificatifs |
| E5.13 | `images-module-1d/images-module-05-E5.13-achats-et-depenses-factures-d-achat` | Achats et dépenses ; Factures et justificatifs |
| E9.7 | `images-module-1d/images-module-09-E9.7-achats-et-depenses-origine` | Achats et dépenses ; Factures et justificatifs |

## Mène à

- `etablissement/factures-d-achat` : « Voir »
- `societe/charges` : « Ajouter une charge »
- `societe/tableau-de-bord` : « Achats à vérifier (4) »

## Tables

- Aucune à elle.

## Lot

- L36

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/calcul-des-ventes`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
