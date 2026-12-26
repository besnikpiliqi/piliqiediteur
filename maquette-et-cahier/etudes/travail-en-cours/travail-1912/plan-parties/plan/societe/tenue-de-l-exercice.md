---
paths:
  - "app/Domain/Comptabilite/**/TenueDeLExercice*"
  - "app/Domain/Comptabilite/**/PeriodeComptable*"
  - "app/Domain/Comptabilite/**/ImportEcritures*"
  - "app/Filament/Societe/**/TenueDeLExercice*"
  - "app/Filament/Societe/**/BilanDOuverture*"
  - "tests/**/TenueDeLExercice*"
  - "tests/**/BilanDOuverture*"
  - "app/Filament/Cabinet/**/Dossier/BilanDOuverture*"
  - "app/Domain/Production/**/BilanDOuverture*"
  - "tests/Feature/Production/BilanDOuverture*"
  - "tests/Browser/Cabinet/BilanDOuverture*"
  - "app/Domain/Comptabilite/**/SyntheseComptabilite*"
  - "app/Domain/Comptabilite/**/Documentation*"
  - "app/Filament/Societe/**/Comptabilite/Synthese*"
  - "app/Filament/Societe/**/ComptabiliteSociete*"
  - "tests/**/ComptabiliteSociete*"
  - "database/migrations/*_create_bilans_ouverture_table.php"
  - "database/migrations/*_create_comptes_table.php"
  - "database/migrations/*_create_designations_comptes_table.php"
  - "database/migrations/*_create_documentation_comptable_table.php"
  - "database/migrations/*_create_exercices_table.php"
  - "database/migrations/*_create_journaux_table.php"
  - "database/migrations/*_create_tiers_table.php"
  - "database/migrations/*_create_totaux_micro_jour_table.php"
---

# Tenue de l’exercice

Tenue de chaque exercice (dans PILIQI, par mon expert-comptable, hors de PILIQI), changement et reprise, conditions de la fonction « Comptabilité », bilan d'ouverture importé et validé (règles dans commun/cloture-et-comptes-annuels), sortie du régime micro.

## Boutons qui l’ouvrent

- « Tenue de l’exercice » (entrée de menu) : Propriétaire, qui choisit la tenue de chaque exercice avec « Comptabilité » ; administrateur de tous les établissements en lecture
- « Bilan d’ouverture » (page hors menu) : Qui tient la comptabilité de la société
- « Bilan d’ouverture (dossier en « Tenue dans PILIQI ») » (page hors menu) : Équipe du dossier du cabinet lié qui tient la comptabilité de la société
- « Préparer le bilan d’ouverture » (étape) : Équipe du dossier selon son rôle ; validation par le chef de mission ou le signataire
- « Cadre rouge d’une ouverture : Tenue de l’exercice » (page hors menu) : Opérateur de l’éditeur qui a pris l’ouverture, en lecture seule, 24 heures au plus (la page s’ouvre depuis editeur/ouvertures, où sont les écrans N25.11-cadre-rouge-*)

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Choisir cette tenue | C11.5, N11.1 | Enregistre qui tient l’exercice : dans PILIQI, par le comptable, ou hors de PILIQI. | `exercices` | comptabilite.md:15, comptabilite.md:16, comptabilite.md:17, comptabilite.md:18, comptabilite.md:20 |
| Reprendre l’exercice dans PILIQI | N11.1 | Repasse l’exercice « Tenue dans PILIQI ». | `exercices` | comptabilite.md:15, comptabilite.md:16 |
| Recommencer | N11.14, R9.4 | Efface le bilan d’ouverture en brouillon pour le reprendre. | `bilans_ouverture`, `ecritures`, `lignes_ecriture`, `immobilisations` | comptabilite-cloture-banque-et-tresorerie.md:25, comptabilite-cloture-banque-et-tresorerie.md:26 |
| Valider le bilan d’ouverture | N11.14, R9.4 | Valide le bilan équilibré et écrit ses à-nouveaux au journal `AN`, en ouvrant les subdivisions inconnues. | `bilans_ouverture`, `comptes`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | comptabilite-cloture-banque-et-tresorerie.md:26, comptabilite-cloture-banque-et-tresorerie.md:27, comptabilite-cloture-banque-et-tresorerie.md:60 |
| Choisir un fichier | N11.14 | Importe le FEC ou la balance de l’exercice précédent dans le bilan d’ouverture en brouillon. | `imports_ecritures`, `fichiers_en_controle_societe`, `bilans_ouverture`, `ecritures`, `lignes_ecriture` | comptabilite-cloture-banque-et-tresorerie.md:25 |
| Enregistrer le brouillon (bilan d’ouverture) | N11.14 | Enregistre au brouillon les lignes saisies ou corrigées et chaque fiche d’immobilisation. | `bilans_ouverture`, `ecritures`, `lignes_ecriture`, `immobilisations` | comptabilite-cloture-banque-et-tresorerie.md:25, comptabilite-cloture-banque-et-tresorerie.md:28 |

### Sans effet

- Changer la tenue
- Exporter au format du FEC
- Télécharger la description (PDF)
- Ajouter cette fonction
- Changer vos fonctions et vos options
- Ajouter une ligne

## Tâches

- `comptes` : une subdivision naît des boutons qui en ouvrent une (`societe/ecritures`, `societe/grand-livre-et-balance`, `societe/tenue-de-l-exercice`), et un compte de PILIQI dès qu’une écriture, une subdivision ou une désignation l’emploie. (comptabilite-cloture-banque-et-tresorerie.md:55)
- `designations_comptes` : « Désigner » (`societe/grand-livre-et-balance`) ajoute la désignation datée. (comptabilite-cloture-banque-et-tresorerie.md:59)
- `journaux` : écrit par les actions qui passent des écritures (`societe/ecritures` et les écritures générées), qui numérotent chaque journal sans trou. (comptabilite.md:32)
- `tiers` : écrit par les actions qui passent une écriture sur un compte auxiliaire (`societe/ecritures` et les écritures générées), un par fournisseur ou par client. (comptabilite.md:46)
- `documentation_comptable` : PILIQI garde, pour chaque exercice, une version datée de sa description à chaque changement de ses règles de génération. (comptabilite.md:77)
- `totaux_micro_jour` : écrits dans la transaction de chaque document émis et de chaque encaissement d’une entreprise individuelle. (regime-micro-et-reel.md:14, regime-micro-et-reel.md:15, regime-micro-et-reel.md:16)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C11.5 | `images-module-11/C11.5-exercice-en-cours-a-l-arrivee` | Tenue de l’exercice ; Exercice 2027 ; Mois de l’exercice 2027 |
| C22 | `images-module-1d/images-module-24-C22-comptabilite-apres-retrait` | Comptabilité ; Exercice en cours ; Exercices et mois tenus |
| E16.1 | `images-module-1d/images-module-16-E16.1-comptabilite-apres-retrait-de-la-declaration`, `images-module-1d/images-module-16-E16.1-comptabilite-expert-comptable-declare` | Comptabilité ; Tenue de l’exercice ; Chiffre d’affaires par mois ; Compte de résultat simplifié au 31/12 ; Clients en retard de paiement ; Dernières écritures ; Compte de résultat simplifié au 30/11 |
| N11.1 | `images-module-11/N11.1-changer-la-tenue`, `images-module-11/N11.1-conditions-manquantes`, `images-module-11/N11.1-exercice-clos`, `images-module-1d/images-module-11-N11.1-lecture-seule`, `images-module-11/N11.1-lien-termine`, `images-module-11/N11.1-reprendre-l-exercice`, `images-module-11/N11.1-societe-suspendue`, `images-module-11/N11.1-tenue-dans-piliqi`, `images-module-11/N11.1-tenue-hors-de-piliqi`, `images-module-11/N11.1-tenue-par-mon-cabinet`, `images-module-11/N11.1-tenue-sortie-du-micro`, `images-module-1c/images-module-11-N11.1-lecture-seule` | Tenue de l’exercice ; Exercice 2027 ; Exercice 2028 ; Mois de l’exercice 2027 ; Documentation |
| N11.14 | `images-module-11/N11.14-bilan-d-ouverture-apercu`, `images-module-11/N11.14-bilan-d-ouverture-apres-le-micro`, `images-module-11/N11.14-bilan-d-ouverture-compte-inconnu`, `images-module-11/N11.14-bilan-d-ouverture-deja-importe`, `images-module-11/N11.14-bilan-d-ouverture-ecart`, `images-module-1d/images-module-11-N11.14-bilan-d-ouverture-saisi-a-la-main`, `images-module-11/N11.14-bilan-d-ouverture-sans`, `images-module-11/N11.14-bilan-d-ouverture-valide`, `images-module-11/N11.14-bilan-d-ouverture-valider`, `images-module-11/N11.14-bilan-d-ouverture-vide` | Bilan d’ouverture ; Source du bilan d’ouverture ; source ; Fichier ; Aperçu des comptes ; Contrôle d’équilibre ; Bilan d’ouverture du 01/01/2028 ; Lignes du bilan |
| N11.17 | `images-module-11/N11.17-page-tenue-exercice-menu-entrepreneur-individuel` | Tenue de l’exercice ; Exercice 2027 ; Exercice 2028 ; Mois de l’exercice 2027 ; Documentation |
| R9.4 | `images-module-09/R9.4-bilan-d-ouverture-du-dossier`, `images-module-09/R9.4-bilan-d-ouverture-du-dossier-apres` | SARL Boulangerie des Quais ; Bilan d’ouverture ; Source du bilan d’ouverture ; Fichier ; Aperçu des comptes ; Contrôle d’équilibre ; Écriture d’à-nouveaux ; Détail |

## Boutons qui ouvrent

- « i » (C11.5)
- « Grand livre » (C22)
- « Balance » (C22)
- « Écritures » (C22)
- « Ouvrir ma comptabilité » (E16.1) : N11.1 · Tenue de l’exercice
- « Voir le tableau » (E16.1)
- « 31/12 BQ01 Salaires de décembre (virements) Comptabilisée 3 280,99 € » (E16.1)
- « 31/12 OD Paie de décembre 2027 · journal de paie du prestataire (2 salariés) Comptabilisé… » (E16.1)
- « 31/12 CA-ESP-NTE Clôture du jour du 31/12/2027 · Nantes · Talensac Clôture du jour · pièc… » (E16.1)
- « 29/12 BQ01 Remise carte bancaire des clôtures du 27 et du 28/12 Comptabilisée 2 140,80 € » (E16.1)
- « 28/12 CA-ESP-NTE Paiement du rachat n° 2027-851 en espèces · Console PlayStation 5 · 825… » (E16.1)
- « 28/12 AC-NTE Rachat à un particulier · livre de police n° 2027-851 · Console PlayStation… » (E16.1)
- « 15/12 BQ01 Prélèvement à la source de novembre (DSN) Comptabilisée 73,01 € » (E16.1)
- « 30/11 BQ01 Salaires de novembre (virements) Comptabilisée 3 280,99 € » (E16.1)
- « 30/11 OD Paie de novembre 2027 · journal de paie du prestataire (2 salariés) Comptabilisé… » (E16.1)
- « 25/11 BQ01 Prélèvement honoraires Cabinet Exemple Comptabilisée 780,00 € » (E16.1)
- « 22/11 BQ01 Remise carte bancaire de la clôture du 21/11/2027 · Z-NTE-2027-000276 Comptabi… » (E16.1)
- « 21/11 BQ01 Paiement du rachat n° 2027-826 · Ordinateur MacBook Air M1 · 256 Go Comptabili… » (E16.1)
- « 21/11 AC-NTE Rachat à un particulier · livre de police n° 2027-826 · Ordinateur MacBook A… » (E16.1)
- « 21/11 AC-NTE Facture d’achat du dépôt-vente · objet vendu le 21/11/2027 · somme due au dé… » (E16.1)
- « 21/11 CA-ESP-NTE Clôture du jour du 21/11/2027 · Nantes · Talensac Clôture du jour · pièc… » (E16.1)
- « 19/11 BQ01 Paiement du rachat n° 2027-825 · Tablette iPad Air (4e génération) · 64 Go Com… » (E16.1)
- « 19/11 AC-NTE Rachat à un particulier · livre de police n° 2027-825 · Tablette iPad Air (4… » (E16.1)
- « 18/11 CH Cabinet Exemple · Honoraires de novembre (forfait mensuel) Facture électronique… » (E16.1)
- « 17/11 CA-ESP-NTE Paiement du rachat n° 2027-824 en espèces · Smartphone Galaxy S21 · 128… » (E16.1)
- « 17/11 AC-NTE Rachat à un particulier · livre de police n° 2027-824 · Smartphone Galaxy S2… » (E16.1)
- « 15/11 BQ01 Prélèvement à la source d’octobre (DSN) Comptabilisée 73,01 € » (E16.1)
- « Mise en place » (R9.4)
- « Fiche du dossier » (R9.4)
- « Lettre de mission » (R9.4)

## Mène à

- `cabinet/dossiers` : « Dossiers »
- `societe/abonnement` : « Changer vos fonctions et vos options »
- `societe/fichier-des-ecritures` : « Télécharger la description (PDF) »
- `societe/fonctions-et-options` : « Ajouter cette fonction »
- `societe/livres-du-micro-entrepreneur` : « Livre des recettes »

## Tables

- `bilans_ouverture` : le bilan d'ouverture d'un exercice tenu dans PILIQI qu'aucune clôture de PILIQI n'ouvre, dont la validation donne l'écriture d'à-nouveaux.
- `comptes` : les comptes que visent les écritures de la société : ses subdivisions, et chaque compte de PILIQI dès qu'une écriture, une subdivision ou une désignation l'emploie.
- `designations_comptes` : le compte que prennent, à partir d'une date, les écritures générées d'un compte de PILIQI.
- `documentation_comptable` : la description de la comptabilité tenue par PILIQI, dans chaque version qui vaut pour un exercice de la société.
- `exercices` : un exercice de la société, ses dates, qui le tient et sa clôture.
- `journaux` : un journal de la société, d'un établissement ou d'un compte bancaire ; son verrou garde la suite des numéros de ses écritures.
- `tiers` : un compte auxiliaire de la société : un client d'un établissement, un fournisseur, avec ou sans fiche, les rachats et dépôts de particuliers d'un établissement, ou un tiers repris ou ouvert par qui tient la comptabilité.
- `totaux_micro_jour` : cumuls d'un jour des ventes et des recettes d'une entreprise individuelle, au régime micro comme au réel, que l'année civile additionne et compare aux plafonds du régime micro.

## Lot

- L102, L104, L105, L53, L52

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/ecritures-comptables`, `commun/cloture-et-comptes-annuels`, `commun/cabinet-hors-des-etablissements`, `commun/plan-de-comptes-et-editions`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`, `commun/cabinets-et-liens`, `commun/comptabilite-du-dossier`, `commun/dossiers-du-cabinet`, `commun/equipe-du-cabinet`, `commun/fichier-des-ecritures`, `commun/ouvertures-de-l-editeur`

## Règles

<!-- RÈGLES -->
comptabilite.md:12
comptabilite.md:13
comptabilite.md:15
comptabilite.md:16
comptabilite.md:17
comptabilite.md:18
comptabilite.md:19
comptabilite.md:20
comptabilite.md:21
comptabilite.md:22
comptabilite.md:23
comptabilite.md:77
comptabilite.md:78
lois-a-relire.md:196
