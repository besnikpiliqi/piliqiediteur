---
paths:
  - "app/Domain/TableauDeBord/**/VentesSociete*"
  - "app/Filament/Societe/**/VentesSociete*"
  - "tests/**/VentesSociete*"
---

# Ventes

Ventes de la société, établissement par établissement (factures, avoirs, tickets et caisses), lues sans jamais ouvrir un établissement : liste des documents par période, totaux lus dans les tables de totaux, portée limitée d'un administrateur.

## Boutons qui l’ouvrent

- « Ventes » (entrée de menu) : Propriétaire et chaque administrateur, de tous les établissements ou d’une sélection, sur les établissements de sa portée ; route `/societe/{uuid}/ventes`

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E6.12 | `images-module-1d/images-module-06-E6.12-ventes-de-la-societe-par-etablissement` | Ventes ; Ventes hors taxes de novembre 2027 par nature ; Dernières ventes ; Z de caisse de novembre |
| E9.3 | `images-module-1d/images-module-09-E9.3-ventes-de-la-societe-transmission` | Ventes ; Factures à traiter dans la transmission ; Ventes hors taxes de novembre 2027 par nature ; Z de caisse de novembre |
| F6.3 | `images-module-1d/images-module-06-F6.3-ventes-de-la-societe` | Ventes ; Ventes hors taxes de novembre 2027 par nature ; Z de caisse de novembre |
| N10.6 | `images-module-10/N10.6-ventes-aucun-document`, `images-module-10/N10.6-ventes-documents`, `images-module-1d/images-module-10-N10.6-ventes-portee-limitee` | Ventes ; Documents |

## Mène à

- `etablissement/avoirs` : « AV-MTR-2027-000036 »
- `etablissement/caisse` : « TK-MTR-2027-008136 », « TK-PAR-2027-009431 », « TK-VIN-2027-004802 »
- `etablissement/factures` : « FAC-MTR-2027-000396 », « FAC-PAR-2027-000321 », « FAC-VIN-2027-000058 »

## Tables

- Aucune à elle.

## Lot

- L36

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/calcul-des-ventes`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
