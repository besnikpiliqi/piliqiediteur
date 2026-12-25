---
paths:
  - "app/Domain/TableauDeBord/**/RecettesSociete*"
  - "app/Domain/Facturation/**/RecetteMarquee*"
  - "app/Filament/Societe/**/Recettes*"
  - "tests/**/RecettesSociete*"
---

# Recettes

Recettes encaissées de la société : documents payés et opérations de banque, recette marquée à la main, mention que la liste ne remplace pas le livre-journal des recettes et des dépenses ; lecture des encaissements dans la répartition des encaissements.

## Boutons qui l’ouvrent

- « Recettes » (entrée de menu) : Propriétaire et chaque administrateur, de tous les établissements ou d’une sélection, sur les établissements de sa portée ; route `/societe/{uuid}/finances/recettes`

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Marquer | N10.6 | Marque une opération de la banque comme recette sans document de PILIQI, avec son origine. | `operations_bancaires` | CCB36, ISS39 |

### Sans effet

- Importer un relevé
- Marquer comme recette

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N10.6 | `images-module-10/N10.6-recettes-aucune-recette`, `images-module-10/N10.6-recettes-documents-et-banque`, `images-module-10/N10.6-recettes-marquer-une-recette`, `images-module-10/N10.6-recettes-recette-marquee`, `images-module-1d/images-module-10-N10.6-recettes-sans-banque`, `images-module-1c/images-module-10-N10.6-recettes-sans-banque`, `images-module-1c/images-module-10-N10.6-ventes-portee-limitee` | Recettes ; Encaissements des documents ; Recettes arrivées par la banque, sans document de PILIQI ; Ventes ; Documents |

## Mène à

- `etablissement/avoirs` : « AV-MTR-2027-000036 »
- `etablissement/caisse` : « TK-MTR-2027-008136 », « TK-PAR-2027-009431 », « TK-VIN-2027-004802 »
- `etablissement/factures` : « FAC-MTR-2027-000396 », « FAC-PAR-2027-000321 », « FAC-VIN-2027-000058 », « TK-MTR-2027-008136 », « TK-VIN-2027-004802 »
- `societe/banque` : « Importer un relevé »

## Tables

- Aucune à elle.

## Lot

- L36

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/calcul-des-ventes`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
