---
paths:
  - "app/Filament/Cabinet/Pages/JournalDesDossiers*"
  - "app/Domain/Cabinets/**/JournalDesDossiers*"
  - "tests/Feature/Cabinets/JournalDesDossiers*"
  - "tests/Browser/Cabinet/JournalDesDossiers*"
---

# Journal des dossiers

Historique des dossiers où le compte a un rôle, par période et par dossier, 50 lignes par page.

## Boutons qui l’ouvrent

- « Journal des dossiers » (entrée de menu) : Tout compte du cabinet : le propriétaire et chaque membre, selon ses rôles ; chacun pour les seuls dossiers où il a un rôle (le propriétaire : tous)

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N16.1 | `images-module-16/N16.1-journal-dossiers-vu-ib-ines-b` | Journal des dossiers ; Actions |
| N16.3 | `images-module-16/N16.3-journal-dossiers-vu-sv-sarah-v` | Journal des dossiers ; Actions |
| R16.7 | `images-module-26b/F26.22-R16.7-journal-des-dossiers-membre`, `images-module-16/R16.7-journal-des-dossiers-periode-vide`, `images-module-16/R16.7-journal-des-dossiers-proprietaire` | Journal des dossiers ; Actions |

## Boutons qui ouvrent

- « Page suivante » (R16.7)

## Mène à

- `cabinet/banque` : « Ouvrir »
- `cabinet/comptes` : « Ouvrir »
- `cabinet/echanges` : « Ouvrir »
- `cabinet/ecritures` : « Ouvrir »
- `cabinet/inviter-le-client` : « Ouvrir »
- `cabinet/methodes-du-cabinet` : « Ouvrir »
- `cabinet/mission` : « Ouvrir »
- `cabinet/paie-et-dsn` : « Ouvrir »
- `cabinet/pieces` : « Ouvrir »
- `cabinet/ventes-et-achats` : « Ouvrir »
- `societe/tva` : « Ouvrir »

## Tables

- Aucune à elle.

## Lot

- L51

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/vitesse-et-tables-de-totaux`, `commun/fichiers-recus-et-place`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
