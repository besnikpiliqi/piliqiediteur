---
paths:
  - "app/Domain/Comptabilite/**/SyntheseComptabilite*"
  - "app/Domain/Comptabilite/**/Documentation*"
  - "app/Filament/Societe/**/Comptabilite/Synthese*"
  - "app/Filament/Societe/**/ComptabiliteSociete*"
  - "tests/**/ComptabiliteSociete*"
  - "database/migrations/*_create_comptes_table.php"
  - "database/migrations/*_create_designations_comptes_table.php"
  - "database/migrations/*_create_documentation_comptable_table.php"
  - "database/migrations/*_create_journaux_table.php"
  - "database/migrations/*_create_tiers_table.php"
---

# Comptabilité

Page « Comptabilité » (093) : tenue de chaque exercice (dans PILIQI, par le cabinet, hors de PILIQI), FEC remis, chiffre d'affaires, résultat provisoire, trésorerie, clients et fournisseurs lus dans les soldes, dernières écritures du cabinet, téléchargement de la documentation « Comptabilité tenue par PILIQI · description » (comptabilite.md:77).

## Boutons qui l’ouvrent

- « Comptabilité (« Mon expert-comptable ») » (sous-menu) : Propriétaire ; administrateur de tous les établissements en lecture seule
- « Cadre rouge d’une ouverture : Comptabilité » (page hors menu) : Opérateur de l’éditeur qui a pris l’ouverture, en lecture seule, 24 heures au plus (la page s’ouvre depuis editeur/ouvertures, où sont les écrans N25.11-cadre-rouge-*)

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Tâches

- `comptes` : une subdivision naît des boutons qui en ouvrent une (`societe/ecritures`, `societe/grand-livre-et-balance`, `societe/tenue-de-l-exercice`), et un compte de PILIQI dès qu’une écriture, une subdivision ou une désignation l’emploie. (comptabilite-cloture-banque-et-tresorerie.md:55)
- `designations_comptes` : « Désigner » (`societe/grand-livre-et-balance`) ajoute la désignation datée. (comptabilite-cloture-banque-et-tresorerie.md:59)
- `journaux` : écrit par les actions qui passent des écritures (`societe/ecritures` et les écritures générées), qui numérotent chaque journal sans trou. (comptabilite.md:32)
- `tiers` : écrit par les actions qui passent une écriture sur un compte auxiliaire (`societe/ecritures` et les écritures générées), un par fournisseur ou par client. (comptabilite.md:46)
- `documentation_comptable` : PILIQI garde, pour chaque exercice, une version datée de sa description à chaque changement de ses règles de génération. (comptabilite.md:77)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E11.6 | `images-module-11/E11.6-comptabilite-tenue-dans-piliqi`, `images-module-11/E11.6-comptabilite-tenue-hors-de-piliqi` | Comptabilité ; Tenue de l’exercice ; Chiffre d’affaires par mois ; Compte de résultat simplifié au 30/11 ; Clients en retard de paiement ; Dernières écritures de la société |
| E14.4 | `images-module-14/E14.4-comptabilite-lecture-seule` | Comptabilité ; Chiffre d’affaires par mois ; Compte de résultat simplifié au 30/11 ; Clients en retard de paiement ; Dernières écritures du cabinet |
| E16.1 | `images-module-16/E16.1-comptabilite-fec-remis`, `images-module-16/E16.1-comptabilite-fin-du-lien`, `images-module-16/E16.1-comptabilite-tenue-dans-piliqi`, `images-module-16/E16.1-comptabilite-tenue-par-mon-cabinet` | Comptabilité ; FEC remis ; Chiffre d’affaires par mois ; Compte de résultat simplifié au 30/11 ; Clients en retard de paiement ; Dernières écritures du cabinet ; Fin du lien ; Tenue de l’exercice |

## Boutons qui ouvrent


## Mène à


## Tables

- `comptes` : les comptes que visent les écritures de la société : ses subdivisions, et chaque compte de PILIQI dès qu'une écriture, une subdivision ou une désignation l'emploie.
- `designations_comptes` : le compte que prennent, à partir d'une date, les écritures générées d'un compte de PILIQI.
- `documentation_comptable` : la description de la comptabilité tenue par PILIQI, dans chaque version qui vaut pour un exercice de la société.
- `journaux` : un journal de la société, d'un établissement ou d'un compte bancaire ; son verrou garde la suite des numéros de ses écritures.
- `tiers` : un compte auxiliaire de la société : un client d'un établissement, un fournisseur, avec ou sans fiche, les rachats et dépôts de particuliers d'un établissement, ou un tiers repris ou ouvert par qui tient la comptabilité.

## Lot

- L52, L102

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/isolation-cabinets`, `commun/ecritures-comptables`, `commun/cabinet-hors-des-etablissements`, `commun/fichier-des-ecritures`, `commun/ouvertures-de-l-editeur`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
comptabilite.md:77
