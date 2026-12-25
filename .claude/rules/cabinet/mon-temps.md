---
paths:
  - "app/Filament/Cabinet/Pages/MonTemps*"
  - "app/Domain/Production/**/Temps*"
  - "tests/Feature/Production/Temps*"
  - "tests/Browser/Cabinet/MonTemps*"
  - "database/migrations/*_create_temps_passes_table.php"
  - "database/migrations/*_create_totaux_temps_jour_table.php"
---

# Mon temps

Saisie du temps passé par semaine, sa correction et son retrait en ajout seul.

## Boutons qui l’ouvrent

- « Mon temps » (entrée de menu) : Chaque compte du cabinet qui saisit son temps passé, pour ses seuls dossiers

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Ajouter le temps | N17.4, R17.1 | Ajoute une saisie de temps et met à jour le total du jour. | `temps_passes`, `totaux_temps_jour` | EQC43 |
| Enregistrer la correction | N17.4 | Corrige la saisie, l’ancienne valeur restant. | `temps_passes`, `totaux_temps_jour` | EQC43 |
| Retirer la saisie | N17.4 | Marque la saisie « Retirée », sans l’effacer. | `temps_passes`, `totaux_temps_jour` | EQC43 |

### Sans effet

- Corriger
- Retirer

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N17.4 | `images-module-17/N17.4-correction-saisie-temps-ligne-semaine-edition`, `images-module-17/N17.4-mon-temps-corrigee-retiree-facturee`, `images-module-17/N17.4-mon-temps-duree-refusee`, `images-module-17/N17.4-mon-temps-saisie-et-semaine`, `images-module-17/N17.4-retrait-saisie-temps-confirmation` | Mon temps ; Saisir un temps ; Ma semaine · 29/11 au 03/12/2027 |
| R17.1 | `images-module-17/R17.1-mon-temps-proprietaire-du-cabinet`, `images-module-17/R17.1-mon-temps-proprietaire-du-cabinet-apres` | Mon temps ; Saisir un temps ; Ma semaine · 29/11 au 03/12/2027 |

## Mène à

- `societe/charges` : « Corriger »

## Tables

- `temps_passes` : un temps passé qu'un membre saisit sur un dossier ; une correction est une nouvelle ligne, un retrait marque la sienne.
- `totaux_temps_jour` : minutes saisies par un membre sur une mission d'un dossier un jour, tenues dans la transaction de chaque saisie, correction ou retrait d'un temps passé, et recomptées chaque nuit.

## Lot

- L69

## Fichiers communs

- `commun/a-faire`, `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
