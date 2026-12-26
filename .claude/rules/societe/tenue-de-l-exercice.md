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
| Choisir cette tenue | C11.5, N11.1 | Enregistre qui tient l’exercice : dans PILIQI, par le comptable, ou hors de PILIQI. | `exercices` | CPT15, CPT16, CPT17, CPT18, CPT20 |
| Reprendre l’exercice dans PILIQI | N11.1 | Repasse l’exercice « Tenue dans PILIQI ». | `exercices` | CPT15, CPT16 |
| Recommencer | N11.14, R9.4 | Efface le bilan d’ouverture en brouillon pour le reprendre. | `bilans_ouverture`, `ecritures`, `lignes_ecriture`, `immobilisations` | CCB25, CCB26 |
| Valider le bilan d’ouverture | N11.14, R9.4 | Valide le bilan équilibré et écrit ses à-nouveaux au journal `AN`, en ouvrant les subdivisions inconnues. | `bilans_ouverture`, `comptes`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | CCB26, CCB27, CCB60 |
| Choisir un fichier | N11.14 | Importe le FEC ou la balance de l’exercice précédent dans le bilan d’ouverture en brouillon. | `imports_ecritures`, `fichiers_en_controle_societe`, `bilans_ouverture`, `ecritures`, `lignes_ecriture` | CCB25 |
| Enregistrer le brouillon (bilan d’ouverture) | N11.14 | Enregistre au brouillon les lignes saisies ou corrigées et chaque fiche d’immobilisation. | `bilans_ouverture`, `ecritures`, `lignes_ecriture`, `immobilisations` | CCB25, CCB28 |

### Sans effet

- Changer la tenue
- Exporter au format du FEC
- Télécharger la description (PDF)
- Ajouter cette fonction
- Changer vos fonctions et vos options
- Ajouter une ligne

## Tâches

- `comptes` : une subdivision naît des boutons qui en ouvrent une (`societe/ecritures`, `societe/grand-livre-et-balance`, `societe/tenue-de-l-exercice`), et un compte de PILIQI dès qu’une écriture, une subdivision ou une désignation l’emploie. (CCB55)
- `designations_comptes` : « Désigner » (`societe/grand-livre-et-balance`) ajoute la désignation datée. (CCB59)
- `journaux` : écrit par les actions qui passent des écritures (`societe/ecritures` et les écritures générées), qui numérotent chaque journal sans trou. (CPT32)
- `tiers` : écrit par les actions qui passent une écriture sur un compte auxiliaire (`societe/ecritures` et les écritures générées), un par fournisseur ou par client. (CPT46)
- `documentation_comptable` : PILIQI garde, pour chaque exercice, une version datée de sa description à chaque changement de ses règles de génération. (CPT77)
- `totaux_micro_jour` : écrits dans la transaction de chaque document émis et de chaque encaissement d’une entreprise individuelle. (RMR14, RMR15, RMR16)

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

### Comptabilité de la société

- [CPT12] Avec la fonction « Comptabilité » (voir « Abonnements, forfait et fonctions »), PILIQI tient toute la comptabilité générale de la société, avec ou sans comptable, hors l'entreprise individuelle au régime micro (voir « Régime micro et régime réel ») : plan de comptes, journaux par établissement, écritures générées depuis chaque document et écritures saisies, pièces justificatives, lettrage, rapprochement bancaire, grand livre, balance, immobilisations et amortissements, charges et produits constatés d'avance, provisions, stocks de clôture, TVA, clôture de l'exercice et à-nouveaux, comptes annuels et liasse fiscale, fichier des écritures comptables (FEC) conforme et son contrôle, piste d'audit fiable, conservation (décision de Claude, option recommandée ; régime micro : décision de l'éditeur).
  - [CPT13] Tenue sans la fonction : sans « Comptabilité », chaque exercice est « Tenue hors de PILIQI » (ci-dessous, « Tenue hors de PILIQI ») : les écritures générées se font toujours et s'exportent au format du FEC ; « TVA en temps réel », la CA3 notée, « Charges » et « Trésorerie » marchent sans elle, chacune avec sa fonction ; l'entreprise individuelle au régime micro garde ses livres du micro-entrepreneur (voir « Régime micro et régime réel ») (décision de Claude, option recommandée ; régime micro : décision de l'éditeur). Sans « Comptabilité », l'export se télécharge par le propriétaire et, avec « Votre comptable », par le cabinet lié ou l'expert-comptable déclaré, avec la double authentification, et s'inscrit au journal d'audit de la société ; rien ne se fige ni ne se clôture, et les « À faire » de la comptabilité n'existent pas (ci-dessous, « Tenue hors de PILIQI ») (décision de Claude, option recommandée).
- [CPT15] Tenue de chaque exercice : avec « Comptabilité », le propriétaire choisit, depuis l'espace de sa société, la tenue de chaque exercice ; dans un cabinet d'expertise comptable, qui n'a ni cabinet lié ni expert-comptable déclaré, il la tient seul, sans « Tenue par mon expert-comptable » (décision de Claude, option recommandée) :
  - [CPT16] « Tenue dans PILIQI », par défaut, hors l'exercice déjà commencé à l'arrivée de la société, « Tenue hors de PILIQI » tant que le propriétaire n'en choisit pas une autre ; tenu dans PILIQI, cet exercice reprend d'abord, en plus du bilan d'ouverture, les charges et les produits d'avant l'arrivée, saisis en une écriture d'après la balance de l'ancien logiciel (décision de Claude, option recommandée) ; un exercice « tenu dans PILIQI » est en « Tenue dans PILIQI » ou en « Tenue par mon expert-comptable » (précisée par Claude) ;
  - [CPT17] « Tenue par mon expert-comptable », avec un cabinet lié ou un expert-comptable déclaré qui a les accès de la règle ci-dessous (« L'expert-comptable de la société ») : ce seul comptable saisit, valide et clôture l'exercice, dans les tables de la société ; le propriétaire n'y saisit ni n'y clôture rien ; son FEC est celui de la société, que ce comptable produit ; à la fin du lien ou de la déclaration, ou au retrait de l'un de ces accès après une confirmation qui le dit, l'exercice encore ouvert passe « Tenue dans PILIQI » et un exercice clos garde sa tenue, son FEC manquant se produisant par le propriétaire, sans qu'aucune écriture ne bouge (fin du lien : précisée par Claude) ;
  - [CPT18] « Tenue hors de PILIQI » : PILIQI ne produit aucun FEC de cet exercice et ne saisit ni ne clôture rien ; il exporte ses écritures de gestion au format du FEC, sans le nom légal d'un FEC, pour le comptable de la société. Dans tout exercice « Tenue hors de PILIQI », avec comme sans « Comptabilité », personne ne tient la comptabilité dans PILIQI : les gestes et les « À faire » de « qui tient la comptabilité » (ci-dessous, « Tiennent la comptabilité d'un exercice ») n'existent pas, dont ceux des mois à figer et de `4711`, hors ceux de la banque, qui vont à qui voit la banque de la société (décision de Claude, option recommandée).
- [CPT19] Tiennent la comptabilité d'un exercice (saisir, valider, extourner, lettrer, affecter la banque, figer un mois, faire l'inventaire, estimer l'impôt sur les sociétés, arrêter les comptes, clôturer, produire le FEC), « qui tient la comptabilité » des règles qui suivent, en « Tenue dans PILIQI » le propriétaire, l'administrateur coché « Tenir la comptabilité » pour ce que dit CEQ109, et l'expert-comptable de la société, déclaré ou cabinet lié, en « Tenue par mon expert-comptable » ce seul comptable, avec la double authentification pour la clôture et le FEC, la clôture du propriétaire attendant que son cabinet lié ait terminé quand il présente les comptes (MET54) ; tout autre administrateur de tous les établissements la lit ; jamais un responsable, un vendeur, un observateur ni un administrateur d'une sélection d'établissements ; avec un expert-comptable déclaré actif ou un cabinet lié qui la tient, les entrées de l'« À faire » de la comptabilité vont à lui, et le propriétaire les a dans « À surveiller ».
  - [CPT20] L'expert-comptable de la société, déclaré ou cabinet lié, n'ouvre la comptabilité de la société, n'en lit aucune écriture et n'en produit aucun FEC que quand la déclaration ou le lien lui ouvre ce que demande la « Tenue par mon expert-comptable » : tous les établissements, présents et futurs, les cases des factures, des paiements, des avoirs, des clôtures de caisse, des factures d'achat, des avoirs fournisseur et des charges, et la banque en lecture seule ; sinon la page dit au propriétaire quels accès manquent (décision de Claude).
  - [CPT21] Dans le cabinet lié, depuis le dossier de ce client, ces gestes suivent les rôles du dossier (« Cabinets d'expertise comptable ») : l'assistant saisit au brouillard ; le collaborateur comptable saisit, valide, extourne, lettre et affecte la banque ; le chef de mission fige les mois, valide les travaux d'inventaire et produit le FEC ; le signataire arrête les comptes et clôture l'exercice ; la consultation lit ; sans signataire valable, ni validation, ni clôture, ni FEC (décision de Claude) ; chez l'expert-comptable déclaré, le comptable fait tous ces gestes et chacun de ses membres ceux de son rôle, sans signataire (décision de l'éditeur).
  - [CPT22] Rien de la comptabilité de la société (écriture, solde, total) ne se montre dans le panneau d'un établissement (décision de Claude).
  - [CPT23] La page « Pièces » de la comptabilité ne montre, à qui la tient, que les pièces qui attendent un geste : factures électroniques reçues pas encore importées (frais, matières premières), écarts de comptage des caisses (CPT59) et, avec un expert-comptable, justificatifs déposés et pièces des partages que son rôle lit ; chacune devient une charge ou, quand elle ne porte aucune TVA à déduire, la pièce d'une écriture saisie ou d'une opération de banque, ou se classe avec un motif écrit, ou fait une question à la société, geste du seul comptable ; aucune ne devient une facture d'achat ; les documents de PILIQI, qui ont déjà leur écriture générée, n'y sont pas, une ligne disant « [n] documents de PILIQI comptabilisés d'eux-mêmes ce mois », lue dans `totaux_pieces_jour` ; c'est la même page dans l'espace de la société, pour le propriétaire qui tient la comptabilité (décision de l'éditeur), et dans le dossier, pour l'expert-comptable déclaré et pour le cabinet lié (décision de Claude, option recommandée).
- [CPT77] Documentation (décision de Claude) : « Comptabilité tenue par PILIQI · description » (plan de comptes, journaux, schéma de chaque écriture générée, numérotation, validation, périodes, clôture, à-nouveaux, contenu du FEC, conservation), rédigée par PILIQI, datée, une version par changement de ses règles de génération, la page disant celle de chaque exercice ; elle se télécharge depuis la comptabilité de la société et se garde aussi longtemps que les documents qu'elle décrit (PCG, art. 1011-2 ; LPF, L. 13, IV).
- [CPT78] Régime micro et régime réel d'une entreprise individuelle (livres du micro-entrepreneur, exercice, cumuls et plafonds, alertes, passage au régime réel et sa date d'effet, déclaration contrôlée, retour au micro) : voir « Régime micro et régime réel ».

### Lois à relire avant leur lot · Comptabilité de la société (lot à créer au plan)

- [LOI196] **S067** · Code de commerce, L. 123-12, L. 123-19, L. 123-25 à L. 123-28, R. 123-203, R. 123-204 et R. 123-208 (Légifrance) : comptabilité après le régime micro, allègements du régime réel simplifié, annexe ; PCG (règlement ANC n° 2014-03) : compte de l'écart du bilan d'ouverture d'une entreprise individuelle (`101` ou `108`) ; BOI-BIC-AMT-10-30-30-10, § 470, appliqué au passage du micro au réel en BIC. Règles : « Comptabilité de la société : clôture, banque et trésorerie », « une entreprise individuelle qui quitte le régime micro en a toujours un » et « Il prépare, en PDF et en tableur » ; « Régime micro et régime réel », « Régime réel, ce qui se tient dès cette date ». Aussi : CGI, art. 286, II, 1 (Légifrance), lu par le BOFiP seulement : registre des achats de biens et de services en franchise en base (QW15-20, « E-mails, journal d'audit, téléchargements, fichiers reçus », « Le livre des recettes porte »).
