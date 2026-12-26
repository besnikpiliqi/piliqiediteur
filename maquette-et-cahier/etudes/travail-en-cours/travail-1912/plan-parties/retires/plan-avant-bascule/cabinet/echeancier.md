---
paths:
  - "app/Filament/Cabinet/Pages/Echeancier*"
  - "app/Domain/Production/**/Echeance*"
  - "tests/Feature/Production/Echeance*"
  - "tests/Browser/Cabinet/Echeancier*"
  - "database/migrations/*_create_transmissions_edi_table.php"
---

# Échéancier

Échéances fiscales et juridiques de chaque dossier, déclarations complémentaires détectées, leurs états (à faire, faite, sans objet) et leur passage dans l'« À faire » ; la société lit les siennes dans « Impôts et taxes ».

## Boutons qui l’ouvrent

- « Échéancier » (entrée de menu) : Tout compte du cabinet : le propriétaire et chaque membre, selon ses rôles ; chacun pour les dossiers où il a un rôle

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

### Sans effet

- Donner mon accord
- Poser une question
- Indiquer mon crédit de TVA

## Tâches

- `transmissions_edi` : écrite par la télétransmission de la CA3 (« Télétransmettre », onglet « TVA ») et par les retours du partenaire EDI.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E3.13 | `images-module-03/E3.13-echeancier-sans-jour-de-depot` | Échéancier ; Décembre 2027 ; Janvier 2028 ; Mai 2028 ; Juin 2028 |
| F3.15 | `images-module-03/F3.15-echeancier-vers-le` | Échéancier ; Décembre 2027 ; Janvier 2028 ; Mai 2028 ; Juin 2028 |
| R17.5 | `images-module-26b/F26.22-R17.5-echeancier-chef-de-mission`, `images-module-17/R17.5-echeancier-chef-de-mission`, `images-module-17/R17.5-echeancier-dates-2028-a-confirmer`, `images-module-17/R17.5-echeancier-etats-et-natures`, `images-module-17/R17.5-echeancier-gestionnaire-de-paie`, `images-module-17/R17.5-echeancier-juriste` | Échéancier ; Mes échéances |

## Boutons qui ouvrent

- « Toutes 53 » (E3.13)
- « Social 6 » (E3.13)
- « Fiscal 37 » (E3.13)
- « Juridique 6 » (E3.13)
- « Local 1 » (E3.13)
- « Ventes 3 » (E3.13)
- « Toutes 52 » (F3.15)
- « Fiscal 36 » (F3.15)
- « Toutes 10 » (R17.5)
- « Fiscal 10 » (R17.5)
- « Vingt jours précédents » (R17.5) : R17.5 · Échéancier · chef de mission
- « Vingt jours suivants » (R17.5) : R17.5 · Échéancier · chef de mission
- « Social 8 » (R17.5)
- « Juridique 3 » (R17.5)

## Mène à

- `cabinet/controles` : « Ouvrir le dossier »
- `cabinet/declaration` : « Ouvrir le dossier »
- `cabinet/echanges` : « Ouvrir le dossier »
- `cabinet/fiche` : « Ouvrir le dossier »
- `cabinet/juridique` : « Ouvrir le dossier »
- `cabinet/paie-et-dsn` : « Ouvrir le dossier »
- `cabinet/synthese` : « Ouvrir le dossier »
- `societe/tva` : « Ouvrir le dossier »

## Tables

- `transmissions_edi` : chaque télétransmission d'une déclaration de TVA d'un client par le partenaire EDI, au titre du mandat du signataire, et son compte rendu, accusé ou rejet ; la déclaration est une ligne de la société.

## Lot

- L60, L66, L69, L77

## Fichiers communs

- `commun/a-faire`, `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/versions-des-regles-fiscales`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
production-comptable-du-cabinet.md:31
production-comptable-du-cabinet.md:32
production-comptable-du-cabinet.md:33
production-comptable-du-cabinet.md:34
