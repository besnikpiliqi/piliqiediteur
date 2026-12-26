---
paths:
  - "app/Filament/Cabinet/**/Dossier/Controles*"
  - "app/Domain/Production/**/Revision*"
  - "app/Domain/Production/**/FeuilleMaitresse*"
  - "app/Domain/Production/**/Cloture*"
  - "tests/Feature/Production/Revision*"
  - "tests/Feature/Production/Cloture*"
  - "tests/Browser/Cabinet/Controles*"
  - "database/migrations/*_create_controles_revision_table.php"
  - "database/migrations/*_create_feuilles_travail_table.php"
  - "database/migrations/*_create_points_en_suspens_table.php"
  - "database/migrations/*_create_revisions_cycle_table.php"
  - "database/migrations/*_create_visas_revision_table.php"
---

# Contrôles

Contrôles et révision du dossier : contrôles calculés, cycles, seuil de signification, feuilles maîtresses, visas, et étapes de la clôture de l'exercice.

## Boutons qui l’ouvrent

- « Contrôles » (onglet du dossier) : L'équipe du dossier (signataire, chef de mission, collaborateur comptable, assistant, consultation) et le propriétaire du cabinet, chacun selon ce que son rôle ouvre ; visas selon le niveau de chaque rôle ; chez l’expert-comptable déclaré, le comptable et ses membres, sans cycles ni visas

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Relancer les contrôles | N17.1, R17.2 | Recalcule les contrôles et garde leurs résultats avec la date du calcul : ceux de la société pour les deux comptables, ceux de la révision pour le cabinet lié seulement. | `controles_societe`, `controles_revision`, `revisions_cycle` | comptabilite-cloture-banque-et-tresorerie.md:47, methodes-du-cabinet.md:35, cabinets.md:83 |
| Valider | N17.1 | Valide un travail d’inventaire proposé, par son écriture. | `travaux_inventaire`, `annuites_amortissement`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | comptabilite-cloture-banque-et-tresorerie.md:30, comptabilite-cloture-banque-et-tresorerie.md:33 |
| Viser au niveau 3 | N17.1, N17.15 | Le signataire vise toute la révision de l’exercice. | `visas_revision` | methodes-du-cabinet.md:49, methodes-du-cabinet.md:51 |
| Arrêter les comptes | N17.1 | Fige les comptes annuels de l’exercice. | `comptes_annuels`, `valeurs_declaration` | comptabilite-cloture-banque-et-tresorerie.md:15 |
| Clôturer l’exercice 2027 | N17.1 | Ouvre la confirmation de la clôture définitive, qui clôt l’exercice et génère les à-nouveaux. | `exercices`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour` | comptabilite-cloture-banque-et-tresorerie.md:29, equipe-du-cabinet.md:29 |
| Clôturer l’exercice | N17.1 | Clôt définitivement l’exercice, avec la double authentification, et génère les à-nouveaux. | `exercices`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour` | comptabilite-cloture-banque-et-tresorerie.md:29, comptabilite-cloture-banque-et-tresorerie.md:46, methodes-du-cabinet.md:54 |
| Viser au niveau 1 | N17.13 | Le collaborateur comptable vise la feuille maîtresse, figée dans une version. | `visas_revision`, `revisions_cycle` | methodes-du-cabinet.md:49, methodes-du-cabinet.md:51, methodes-du-cabinet.md:37 |
| Enregistrer la justification | N17.13 | Enregistre la justification d’une ligne de la feuille, avec ses pièces jointes. | `feuilles_travail`, `pieces_dossier`, `place_documents` | methodes-du-cabinet.md:44, methodes-du-cabinet.md:46, place-des-documents.md:25 |
| Rouvrir la feuille | N17.13 | Rouvre la feuille visée, avec un motif écrit : ses visas cessent de compter. | `visas_revision` | methodes-du-cabinet.md:53 |
| Viser aux niveaux 1 et 2 | N17.13 | Le chef de mission vise aux deux niveaux quand le dossier n’a pas de collaborateur comptable. | `visas_revision`, `revisions_cycle` | methodes-du-cabinet.md:49, methodes-du-cabinet.md:50, methodes-du-cabinet.md:37 |
| Enregistrer la conclusion | N17.13 | Enregistre la conclusion de la feuille maîtresse. | `revisions_cycle` | methodes-du-cabinet.md:46 |
| Fixer le seuil | N17.14, N17.15, R17.2 | Fixe le seuil de signification de l’exercice, avec sa base et son calcul. | `feuilles_travail` | methodes-du-cabinet.md:39, methodes-du-cabinet.md:40 |
| Poser la question au client | N17.14, N17.15, R17.2 | Pose au client la question d’une ligne : la ligne passe « Point en suspens ». | `points_en_suspens`, `questions_dossier` | methodes-du-cabinet.md:44, methodes-du-cabinet.md:46, echanges-cabinet-client.md:17 |
| Viser la révision au niveau 3 | N17.15 | Le signataire vise toute la révision, avec sa note de synthèse. | `visas_revision` | methodes-du-cabinet.md:49 |
| Viser au niveau 2 | N17.13 | Le chef de mission vise la feuille maîtresse au niveau 2. | `visas_revision` | methodes-du-cabinet.md:49, methodes-du-cabinet.md:51 |
| Faite | N17.13 | Marque une diligence « Faite ». | `feuilles_travail` | methodes-du-cabinet.md:46 |
| Sans objet | N17.13 | Marque une diligence « Sans objet », avec un motif. | `feuilles_travail` | methodes-du-cabinet.md:46 |
| Expliquer | N17.13 | Enregistre l’explication d’un contrôle en anomalie. | `controles_revision` | methodes-du-cabinet.md:46 |
| Ajouter le travail | N17.1 | Ajoute un travail d’inventaire que PILIQI ne propose pas, avec son écriture au brouillard. | `travaux_inventaire`, `ecritures`, `lignes_ecriture` | comptabilite-cloture-banque-et-tresorerie.md:30 |
| Marquer sans objet | N17.1 | Marque « Sans objet », avec un motif écrit, un travail d’inventaire que PILIQI ne calcule pas. | `travaux_inventaire` | comptabilite-cloture-banque-et-tresorerie.md:30 |
| Reprendre | N17.1 | Reprend un travail marqué « Sans objet », jusqu’à l’arrêté des comptes. | `travaux_inventaire` | comptabilite-cloture-banque-et-tresorerie.md:30 |
| Préparer la liasse | N17.1 | Prépare la liasse fiscale depuis la balance de clôture, les comptes une fois arrêtés, puis ouvre sa page dans « Conseil et IS » (N17.2). | `comptes_annuels`, `valeurs_declaration` | comptabilite-cloture-banque-et-tresorerie.md:21 |

### Sans effet

- Corriger
- Poser une question
- Justifier
- Rouvrir
- Changer la conclusion
- Ajouter un travail

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| F16.17 | `images-module-17/F17.7-F16.17-controles-ecart-du-rapprochement` | SAS Lebrun Mobile ; Achats et fournisseurs ; Trésorerie ; Stock et occasions |
| N13.4 | `images-module-17/F17.7-N13.4-comptabilite-tenue-par-le-cabinet-controles` | SAS Lebrun Mobile ; Achats et fournisseurs ; Trésorerie ; Stock et occasions |
| N17.1 | `images-module-1d/images-module-17-N17.1-cloture-comptes-arretes-preparer-la-liasse`, `images-module-17/N17.1-cloture-etape-1-controles-bloquants`, `images-module-17/N17.1-cloture-etape-2-rapprochements-et-lettrages`, `images-module-1d/images-module-17-N17.1-cloture-etape-3-ajouter-sans-objet-reprendre`, `images-module-17/N17.1-cloture-etape-3-inventaire-et-extournes`, `images-module-17/N17.1-cloture-etape-4-revision-visee`, `images-module-17/N17.1-cloture-etape-5-comptes-arretes`, `images-module-17/N17.1-cloture-etape-5-revision-sans-objet`, `images-module-17/N17.1-cloture-etape-6-cloture-definitive`, `images-module-17/N17.1-cloture-exercice-clos`, `images-module-1d/images-module-17-N17.1-cloture-fenetre-ajouter-un-travail`, `images-module-17/N17.1-cloture-role-refuse`, `images-module-17/N17.1-cloture-sans-signataire`, `images-module-17/N17.1-cloture-societe-suspendue` | SAS Atelier Morel ; Clôture de l’exercice 2027 ; Les six étapes ; 4 · Comptes arrêtés ; 1 · Contrôles bloquants ; 2 · Rapprochements et lettrages au dernier jour ; Confirmation écrite ; 3 · Travaux d… |
| N17.13 | `images-module-17/N17.13-fenetre-justifier-une-ligne`, `images-module-17/N17.13-fenetre-justifier-une-ligne-apres`, `images-module-17/N17.13-fenetre-justifier-une-ligne-refus`, `images-module-17/N17.13-fenetre-justifier-une-ligne-remplie`, `images-module-17/N17.13-fenetre-rouvrir-la-feuille`, `images-module-17/N17.13-fenetre-rouvrir-la-feuille-apres`, `images-module-17/N17.13-fenetre-rouvrir-la-feuille-refus-attestation`, `images-module-17/N17.13-fenetre-rouvrir-la-feuille-remplie`, `images-module-17/N17.13-fenetre-viser-la-feuille`, `images-module-17/N17.13-fenetre-viser-la-feuille-apres`, `images-module-17/N17.13-fenetre-viser-la-feuille-niveau-2`, `images-module-17/N17.13-fenetre-viser-la-feuille-refus-version`, `images-module-17/N17.13-fenetre-viser-la-feuille-sans-titulaire`, `images-module-17/N17.13-feuille-maitresse-d-un-cycle`, `images-module-17/N17.13-feuille-maitresse-d-un-cycle-a-revoir`, `images-module-17/N17.13-feuille-maitresse-d-un-cycle-exercice-clos`, `images-module-17/N17.13-feuille-maitresse-d-un-cycle-prete`, `images-module-17/N17.13-feuille-maitresse-d-un-cycle-refus-role`, `images-module-17/N17.13-feuille-maitresse-d-un-cycle-sans-objet`, `images-module-17/N17.13-feuille-maitresse-d-un-cycle-visee-niveau-1`, `images-module-17/N17.13-feuille-maitresse-d-un-cycle-visee-niveau-2` | SAS Atelier Morel ; Feuille maîtresse · Trésorerie ; Lignes du cycle ; Contrôles du cycle ; Diligences du programme ; Points en suspens ; Conclusion ; Visas et versions |
| N17.14 | `images-module-17/N17.14-fenetre-seuil-de-signification`, `images-module-17/N17.14-fenetre-seuil-de-signification-apres`, `images-module-17/N17.14-fenetre-seuil-de-signification-autre-montant`, `images-module-17/N17.14-fenetre-seuil-de-signification-refus`, `images-module-17/N17.14-fenetre-seuil-de-signification-sans-reglage` | SAS Atelier Morel ; Révision · cycles de l’exercice 2027 ; Revue analytique ; Points en suspens ; Supervision |
| N17.15 | `images-module-17/N17.15-fenetre-viser-la-revision-niveau-3`, `images-module-17/N17.15-fenetre-viser-la-revision-niveau-3-apres`, `images-module-17/N17.15-fenetre-viser-la-revision-niveau-3-refus-feuilles`, `images-module-17/N17.15-fenetre-viser-la-revision-niveau-3-refus-signataire`, `images-module-17/N17.15-revision-de-l-exercice-visee-niveau-3` | SAS Atelier Morel ; Clôture de l’exercice 2027 ; Les six étapes ; 5 · Révision visée ; Révision · cycles de l’exercice 2027 ; Revue analytique ; Points en suspens ; Supervision |
| R17.2 | `images-module-17/R17.2-controles`, `images-module-17/R17.2-controles-assistante-lecture`, `images-module-17/R17.2-controles-collaboratrice-comptable`, `images-module-17/R17.2-controles-dossier-bnc`, `images-module-17/R17.2-controles-exercice-clos`, `images-module-17/R17.2-revision-cycles-et-visas` | SAS Atelier Morel ; Achats et fournisseurs ; Trésorerie ; Ventes et clients ; Immobilisations, personnel et écritures ; État : TVA et IS ; Clôture de l’exercice 2027 ; Dr A. K., médecin |

## Boutons qui ouvrent

- « Synthèse » (F16.17)
- « Fiche » (F16.17)
- « Pièces » (F16.17)
- « Contrôles » (F16.17)
- « Conseil et IS » (F16.17)
- « Mission » (F16.17)
- « Échanges » (F16.17)
- « Étape suivante » (N17.1) : N17.1 · Clôture · étape 6, clôture définitive
- « Étape précédente » (N17.1) : N17.1 · Clôture · étape 1, contrôles bloquants
- « Sans objet » (N17.1)
- « Expliquer » (N17.13)
- « Voir la question » (N17.13)
- « Faite » (N17.13)
- « Voir cette version » (N17.13)
- « Ouvrir la feuille » (N17.14) : N17.13 · Feuille maîtresse · Trésorerie · PILIQI

## Mène à

- `cabinet/banque` : « Banque », « Corriger »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/declaration` : « Déclaration 2035 »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Poser la question au client », « Voir la question », « Échanges »
- `cabinet/ecritures` : « Corriger », « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/juridique` : « Juridique »
- `cabinet/mission` : « Mission »
- `cabinet/paie-et-dsn` : « Conseil et IS », « Paie et DSN »
- `cabinet/pieces` : « Pièces »
- `cabinet/recettes-et-depenses` : « Corriger », « Recettes et dépenses »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Corriger », « Poser une question », « Ventes et achats »
- `societe/charges` : « Charges », « Corriger »
- `societe/tva` : « TVA »

## Tables

- `controles_revision` : le résultat de chaque contrôle de PILIQI sur la feuille maîtresse de son cycle, avec la date de son calcul et l'explication d'une anomalie.
- `feuilles_travail` : ce que l'équipe écrit dans la révision d'un exercice, une ligne par geste, la dernière valant : seuil de signification de l'exercice, justification d'un compte, marque d'une diligence.
- `points_en_suspens` : une question du dossier posée au client depuis une ligne d'une feuille maîtresse ; la ligne est « Point en suspens » tant que cette question est ouverte, ce qui se lit sur elle.
- `revisions_cycle` : la feuille maîtresse d'un cycle dans la révision d'un exercice d'un dossier : la version du réglage qu'elle suit et sa conclusion ; ses soldes se lisent chez le client, son état se calcule à la lecture.
- `visas_revision` : les visas de la révision d'un exercice, chacun avec la version figée de ce qu'il vise : une feuille maîtresse aux niveaux 1 et 2, toute la révision au niveau 3.

## Lot

- L62, L63, L64

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/cloture-et-comptes-annuels`, `commun/comptabilite-du-dossier`, `commun/conservation`, `commun/controles-comptables`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/ecritures-comptables`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/methodes-du-cabinet`, `commun/organisation`, `commun/outillage`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
methodes-du-cabinet.md:38
methodes-du-cabinet.md:39
methodes-du-cabinet.md:40
methodes-du-cabinet.md:41
methodes-du-cabinet.md:42
methodes-du-cabinet.md:43
methodes-du-cabinet.md:44
methodes-du-cabinet.md:45
methodes-du-cabinet.md:46
methodes-du-cabinet.md:47
methodes-du-cabinet.md:48
methodes-du-cabinet.md:49
methodes-du-cabinet.md:50
methodes-du-cabinet.md:51
methodes-du-cabinet.md:52
methodes-du-cabinet.md:53
methodes-du-cabinet.md:54
methodes-du-cabinet.md:55
