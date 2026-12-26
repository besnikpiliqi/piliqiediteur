---
paths:
  - "app/Filament/Cabinet/**/Dossier/ConseilEtIs*"
  - "app/Domain/Conseil/**/EstimationIs*"
  - "app/Domain/Conseil/**/NoteDeConseil*"
  - "app/Domain/Conseil/**/Plaquette*"
  - "app/Domain/Production/**/Liasse*"
  - "app/Domain/Production/**/Livrable*"
  - "tests/Feature/Conseil/EstimationIs*"
  - "tests/Feature/Conseil/NoteDeConseil*"
  - "tests/Feature/Conseil/Plaquette*"
  - "tests/Browser/Cabinet/ConseilEtIs*"
  - "database/migrations/*_create_attestations_table.php"
  - "database/migrations/*_create_cases_formulaires_table.php"
  - "database/migrations/*_create_formulaires_fiscaux_table.php"
  - "database/migrations/*_create_plaquettes_table.php"
  - "database/migrations/*_create_travaux_conseil_table.php"
---

# Conseil et IS

Estimation de l'impôt sur les sociétés et de ses acomptes, liasse et dépôt noté, livrables de fin d'exercice (plaquette, attestation), notes de conseil.

## Boutons qui l’ouvrent

- « Conseil et IS » (onglet du dossier) : Équipe du dossier dont la lettre de mission prévoit le conseil ; remise par le chef de mission ou le signataire ; chez l’expert-comptable déclaré, sans lettre de mission

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer le dépôt | N17.2 | Note le dépôt de la liasse fait hors de PILIQI : l’échéance passe « faite ». | `echeances`, `fichiers_en_controle_societe` | comptabilite-cloture-banque-et-tresorerie.md:23, production-comptable-du-cabinet.md:39 |
| Signer l’attestation | N17.3 | Le signataire signe l’attestation de présentation, avec la double authentification. | `attestations` | production-comptable-du-cabinet.md:36, equipe-du-cabinet.md:28 |
| Enregistrer la composition | N17.3 | Enregistre la composition de la plaquette de l’exercice. | `plaquettes` | production-comptable-du-cabinet.md:37 |
| Enregistrer l’estimation | N18.1, R18.1 | Enregistre l’estimation de l’impôt sur les sociétés et de ses acomptes. | `estimations_is` | missions-du-cabinet.md:43, missions-du-cabinet.md:45 |
| Enregistrer les notes | N18.1 | Enregistre les notes de conseil du dossier. | `travaux_conseil` | missions-du-cabinet.md:48 |
| Remettre 3 livrables | N17.3 | Remet au client les livrables cochés, qui se copient dans sa société. | `plaquettes`, `attestations`, `documents_remis` | production-comptable-du-cabinet.md:37, isolation-cabinets.md:69 |
| Remettre au client | N17.3, N18.1, R18.1 | Remet un livrable au client : il est copié dans sa société, avec sa date de remise. | `plaquettes`, `attestations`, `documents_remis` | missions-du-cabinet.md:43, production-comptable-du-cabinet.md:37 |

### Sans effet

- Noter le dépôt
- Préparer une nouvelle estimation
- Télécharger le PDF
- Composer
- Modifier les notes

## Tâches

- `cases_formulaires` : référentiel daté du site, écrit par aucun écran : il se met à jour au déploiement.
- `formulaires_fiscaux` : référentiel daté du site, écrit par aucun écran : il se met à jour au déploiement.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N17.2 | `images-module-17/N17.2-liasse-deposee-et-notee`, `images-module-17/N17.2-liasse-preparee`, `images-module-17/N17.2-noter-le-depot-de-la-liasse` | SAS Atelier Morel ; Liasse fiscale 2027 ; Les imprimés de la liasse 2026 ; Dépôt ; Les imprimés de la liasse 2027 ; Relevés remis au client |
| N17.3 | `images-module-17/N17.3-attestation-refusee`, `images-module-17/N17.3-fenetre-composer-la-plaquette`, `images-module-17/N17.3-livrables-composer-et-attestation`, `images-module-17/N17.3-livrables-remis-et-remplaces`, `images-module-17/N17.3-remettre-au-client` | SAS Atelier Morel ; Livrables de l’exercice 2027 ; Attestation de présentation ; Ce qui se compose, se signe et se remet ; Livrables remis ; Ce qui se remet |
| N18.1 | `images-module-18/N18.1-notes-conseil-cours-modification`, `images-module-18/N18.1-notes-conseil-cours-modification-apres` | SAS Atelier Morel ; Estimation de l’impôt sur les sociétés 2027iL’estimation est un travail du comptable : PILIQI n’en calcule aucune pour l ; Notes de conseiliLe conseil est une estimation : elle es… |
| R18.1 | `images-module-18/R18.1-conseil-et-is-dispense-du-4e-acompte`, `images-module-18/R18.1-conseil-et-is-estimation-preparee`, `images-module-18/R18.1-conseil-et-is-estimation-remise`, `images-module-18/R18.1-conseil-et-is-hotel-des-tilleuls-collaboratrice`, `images-module-18/R18.1-conseil-et-is-taux-normal-conditions-non-cochees`, `images-module-18/R18.1-onglets-lettre-de-mission-sans-conseil`, `images-module-18/R18.1-onglets-sans-mission-conseil-0702-claire-d`, `images-module-18/R18.1-onglets-sans-mission-conseil-0702-ines-b`, `images-module-18/R18.1-onglets-sans-role-page-introuvable`, `images-module-18/R18.1-onglets-societe-suspendue` | SAS Lebrun Mobile ; Estimation de l’impôt sur les sociétés 2027iL’estimation est un travail du comptable : PILIQI n’en calcule aucune pour l ; Notes de conseiliLe conseil est une estimation : elle es… |

## Boutons qui ouvrent

- « Conseil et IS » (N17.2)
- « Page précédente » (N17.3)
- « Page suivante » (N17.3)
- « i » (N18.1)

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Échanges »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/juridique` : « Juridique »
- `cabinet/mission` : « Mission »
- `cabinet/paie-et-dsn` : « Paie et DSN »
- `cabinet/pieces` : « Pièces »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « Charges »
- `societe/ecritures` : « Écritures »
- `societe/tva` : « TVA »

## Tables

- `attestations` : l'attestation de présentation des comptes d'un exercice, ou une attestation particulière, que le signataire signe seul et que le cabinet remet au client, qui en reçoit la copie dans `documents_remis`.
- `cases_formulaires` : la table datée des cases de chaque formulaire : son libellé, et ce qui la remplit, dont les comptes qu'elle range.
- `formulaires_fiscaux` : la liste des formulaires et des modèles de chaque millésime dont PILIQI remplit les cases : CA3, CA12A, comptes annuels et liasse fiscale.
- `plaquettes` : la plaquette d'un exercice, composée par l'équipe du dossier depuis les comptes arrêtés et l'attestation, « Projet » tant que celle-ci n'est pas signée, puis remise au client, qui en reçoit la copie dans `documents_remis`.
- `travaux_conseil` : une note de conseil du cabinet dans un dossier ; elle se remet au client comme pièce jointe d'un échange.

## Lot

- L66, L67, L68, L73, L75, L77

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/calcul-des-ventes`, `commun/cloture-et-comptes-annuels`, `commun/comptabilite-du-dossier`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/ecritures-comptables`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/versions-des-regles-fiscales`, `commun/double-authentification`, `commun/tresorerie-et-impots`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
missions-du-cabinet.md:43
missions-du-cabinet.md:44
missions-du-cabinet.md:45
missions-du-cabinet.md:48
