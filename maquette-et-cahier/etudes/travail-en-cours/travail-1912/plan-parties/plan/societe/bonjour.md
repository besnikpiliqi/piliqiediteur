---
paths:
  - "app/Domain/TableauDeBord/**/BonjourExpertComptable*"
  - "app/Filament/Societe/**/Bonjour*"
  - "tests/**/BonjourExpertComptable*"
---

# Bonjour (expert-comptable déclaré)

Page d'arrivée de l'expert-comptable déclaré : son « À faire » (pièces à traiter du mois, réponses reçues, charges à valider, crédit de TVA de départ et CA3 à vérifier) et les pages qu'il ouvre selon sa déclaration et ses partages (Échanges, Pièces, Impôts et taxes, Rémunérations) ; les règles de son compte (cabinets.md:79-84) sont dans commun/cabinets-et-liens.

## Boutons qui l’ouvrent

- « Bonjour » (entrée de menu) : expert-comptable déclaré seul : sa page d’arrivée dans l’espace de la société

## Ce que chaque bouton enregistre

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Droit | Refus et cas limites |
| --- | --- | --- | --- | --- | --- |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N11.1 | `images-module-11/N11.1-accueil-societe-vu-expert-comptable-declare-c-ma` | MOBILE EXPRESS ; Bonjour C. Martin ; À faire ; Factures à encaisser ; Part des pièces traitées |
| N14.3 | `images-module-14/N14.3-bonjour-expert-comptable-rien-a-faire`, `images-module-14/N14.3-bonjour-expert-comptable` | Bonjour Jean ; À faire ; Factures à encaisser ; Part des pièces traitées |

## Mène à

- `cabinet/ventes-et-achats` : « Lire la réponse », « Ouvrir le suivi »
- `societe/charges` : « Ouvrir les charges »
- `societe/tva` : « Ouvrir la TVA »

## Tables

- Aucune à elle.
- Lit aussi : À DIRE

## Tests propres

- À DIRE

## Lot

- L50

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/cabinets-et-liens`, `commun/cabinet-hors-des-etablissements`, `commun/a-faire`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
