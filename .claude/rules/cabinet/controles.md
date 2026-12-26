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
| Relancer les contrôles | N17.1, R17.2 | Recalcule les contrôles et garde leurs résultats avec la date du calcul : ceux de la société pour les deux comptables, ceux de la révision pour le cabinet lié seulement. | `controles_societe`, `controles_revision`, `revisions_cycle` | CCB47, MET35, CAB83 |
| Valider | N17.1 | Valide un travail d’inventaire proposé, par son écriture. | `travaux_inventaire`, `annuites_amortissement`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | CCB30, CCB33 |
| Viser au niveau 3 | N17.1, N17.15 | Le signataire vise toute la révision de l’exercice. | `visas_revision` | MET49, MET51 |
| Arrêter les comptes | N17.1 | Fige les comptes annuels de l’exercice. | `comptes_annuels`, `valeurs_declaration` | CCB15 |
| Clôturer l’exercice 2027 | N17.1 | Ouvre la confirmation de la clôture définitive, qui clôt l’exercice et génère les à-nouveaux ; refusé tant qu’un mois n’est pas figé, qu’une écriture est au brouillard ou que `4711` n’est pas soldé. | `exercices`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour` | CCB29, EQC29 |
| Clôturer l’exercice | N17.1 | Clôt définitivement l’exercice, avec la double authentification, et génère les à-nouveaux ; refusé tant qu’un mois n’est pas figé, qu’une écriture est au brouillard ou que `4711` n’est pas soldé. | `exercices`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour` | CCB29, CCB46, MET54 |
| Viser au niveau 1 | N17.13 | Le collaborateur comptable vise la feuille maîtresse, figée dans une version. | `visas_revision`, `revisions_cycle` | MET49, MET51, MET37 |
| Enregistrer la justification | N17.13 | Enregistre la justification d’une ligne de la feuille, avec ses pièces jointes. | `feuilles_travail`, `pieces_dossier`, `place_documents` | MET44, MET46, PLD25 |
| Rouvrir la feuille | N17.13 | Rouvre la feuille visée, avec un motif écrit : ses visas cessent de compter. | `visas_revision` | MET53 |
| Viser aux niveaux 1 et 2 | N17.13 | Le chef de mission vise aux deux niveaux quand le dossier n’a pas de collaborateur comptable. | `visas_revision`, `revisions_cycle` | MET49, MET50, MET37 |
| Enregistrer la conclusion | N17.13 | Enregistre la conclusion de la feuille maîtresse. | `revisions_cycle` | MET46 |
| Fixer le seuil | N17.14, N17.15, R17.2 | Fixe le seuil de signification de l’exercice, avec sa base et son calcul. | `feuilles_travail` | MET39, MET40 |
| Poser la question au client | N17.14, N17.15, R17.2 | Pose au client la question d’une ligne : la ligne passe « Point en suspens ». | `points_en_suspens`, `questions_dossier` | MET44, MET46, ECH17 |
| Viser la révision au niveau 3 | N17.15 | Le signataire vise toute la révision, avec sa note de synthèse. | `visas_revision` | MET49 |
| Viser au niveau 2 | N17.13 | Le chef de mission vise la feuille maîtresse au niveau 2. | `visas_revision` | MET49, MET51 |
| Faite | N17.13 | Marque une diligence « Faite ». | `feuilles_travail` | MET46 |
| Sans objet | N17.13 | Marque une diligence « Sans objet », avec un motif. | `feuilles_travail` | MET46 |
| Expliquer | N17.13 | Enregistre l’explication d’un contrôle en anomalie. | `controles_revision` | MET46 |
| Ajouter le travail | N17.1 | Ajoute un travail d’inventaire que PILIQI ne propose pas, avec son écriture au brouillard. | `travaux_inventaire`, `ecritures`, `lignes_ecriture` | CCB30 |
| Marquer sans objet | N17.1 | Marque « Sans objet », avec un motif écrit, un travail d’inventaire que PILIQI ne calcule pas. | `travaux_inventaire` | CCB30 |
| Reprendre | N17.1 | Reprend un travail marqué « Sans objet », jusqu’à l’arrêté des comptes. | `travaux_inventaire` | CCB30 |
| Préparer la liasse | N17.1 | Prépare la liasse fiscale depuis la balance de clôture, les comptes une fois arrêtés, puis ouvre sa page dans « Conseil et IS » (N17.2). | `comptes_annuels`, `valeurs_declaration` | CCB21 |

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
| R17.2 | `images-module-17/R17.2-controles`, `images-module-17/R17.2-controles-assistante-lecture`, `images-module-17/R17.2-controles-collaboratrice-comptable`, `images-module-17/R17.2-controles-dossier-bnc`, `images-module-17/R17.2-controles-exercice-clos`, `images-module-17/R17.2-revision-cycles-et-visas` | SAS Atelier Morel ; Achats et fournisseurs ; Trésorerie ; Ventes et clients ; Immobilisations, personnel et écritures ; État : TVA et IS ; Clôture de l’exercice 2027 ; EI A. K., professeur de musique |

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

### Méthodes du cabinet

- [MET38] Seuil de signification d'un exercice :
  - [MET39] Facultatif, il se fixe par le chef de mission ou le signataire, dans « Contrôles » du dossier, en centimes : la fenêtre montre chaque base cochée par le cabinet, lue dans les comptes de l'exercice comme pour la catégorie des comptes annuels, son pourcentage et son produit au centime le plus proche, une perte prise sans son signe, une base nulle n'en donnant aucun, et propose le plus petit ; un autre montant demande un motif écrit ; il se garde daté, en ajout seul, avec sa base et son calcul, sans jamais se recalculer (décision de Claude, d'après la pratique des cabinets et NP 2300, § 11).
  - [MET40] Il ne change plus dès qu'une feuille de l'exercice est visée au niveau 2 : « Le seuil ne change plus : une feuille est visée au niveau 2. Rouvrez-la d'abord. » ; sans seuil, aucun montant ne met une ligne « Sous le seuil » (décision de Claude, d'après la pratique des cabinets et NP 2300, § 11).
- [MET41] Feuille maîtresse d'un cycle :
  - [MET42] Chaque cycle d'un exercice révisé a sa feuille maîtresse, page du dossier ouverte depuis la révision de « Contrôles » : une ligne par compte du cycle qui a un solde à la clôture de l'exercice ou du précédent, avec ces deux soldes (le précédent vide pour un premier exercice), la variation en euros et en pourcentage, son état et sa justification ; puis les contrôles du cycle, les diligences de son programme, ses points en suspens, sa conclusion et ses visas (décision de Claude, d'après la pratique des cabinets et NP 2300, A9).
  - [MET43] Tant qu'un visa ne la fige pas, ses soldes se lisent à l'ouverture de la page, écritures validées seules, dans les soldes de la société, par le lien actif (décision de Claude, d'après la pratique des cabinets et NP 2300, § 13).
  - [MET44] État d'une ligne : un compte des classes 1 à 5 est « À justifier » quand son solde dépasse le seuil de signification, ou n'est pas nul sans seuil ; un compte des classes 6 et 7, quand sa variation dépasse le pourcentage de la revue analytique, un solde précédent nul le dépassant toujours, et le seuil de signification s'il est fixé ; sinon « Sous le seuil » ; une justification écrite (2 000 caractères au plus), avec des pièces jointes ou des renvois facultatifs (état de rapprochement arrêté, balance âgée, contrôle), la rend « Justifiée » ; une question du dossier ouverte sur elle la rend « Point en suspens » jusqu'à sa clôture (décision de Claude, d'après la pratique des cabinets et NP 2300, § 13 à 15).
  - [MET45] La revue analytique de l'exercice réunit les lignes des classes 6 et 7 de toutes ses feuilles, avec leur état et leur justification, qui s'écrit sur l'une ou sur l'autre (décision de Claude, d'après la pratique des cabinets et NP 2300, A7).
  - [MET46] Un contrôle du cycle en anomalie s'explique par écrit sur la feuille ; une diligence se marque « Faite » ou « Sans objet » avec un motif ; ces gestes, la justification d'une ligne, la question au client et la conclusion (2 000 caractères au plus) se font par le collaborateur comptable, le chef de mission et le signataire, chacun avec son jeton et à l'historique du dossier (décision de Claude, d'après la pratique des cabinets et NP 2300, A8).
  - [MET47] Une feuille sans aucune ligne est « Sans objet » et ne se vise pas (décision de Claude, d'après la pratique des cabinets et NP 2300, A9).
- [MET48] Visas de la révision :
  - [MET49] Niveau 1, par le collaborateur comptable, quand aucune ligne n'est « À justifier » ni « Point en suspens », chaque contrôle en anomalie expliqué, chaque diligence faite ou sans objet et la conclusion écrite, sinon : « Cette feuille ne se vise pas encore : [ce qui manque]. » ; niveau 2, par le chef de mission, après le niveau 1 ; niveau 3, par le signataire, sur toute la révision de l'exercice, quand chaque feuille qui n'est pas « Sans objet » est visée au niveau 2, avec sa note de synthèse (8 000 caractères au plus), exigée (décision de Claude, d'après la pratique des cabinets et NP 2300, A9).
  - [MET50] Un niveau se vise par le titulaire de son rôle dans le dossier ; sans titulaire, par le rôle au-dessus, la feuille le disant : « Visée aux niveaux 1 et 2 par [nom] : le dossier n'a pas de collaborateur comptable. » (décision de Claude, option recommandée, d'après la pratique des cabinets et NP 2300, A8).
  - [MET51] Chaque visa porte son jeton unique et s'inscrit au journal d'audit du cabinet et à l'historique du dossier ; il fige la feuille dans une version en ajout seul, qui garde chaque ligne (compte, intitulé, soldes en centimes, variation, état, justification et renvois), les contrôles et la date de leur calcul, les diligences, les points, la conclusion, le seuil et la version du réglage, avec l'auteur, le niveau et l'instant du visa ; une version ne change plus (décision de Claude, d'après la pratique des cabinets et NP 2300, A8).
  - [MET52] Une feuille visée dont un solde lu diffère de sa dernière version, ou dont un compte nouveau a un solde, est « À revoir » : ses visas restent à son historique sans plus compter, le visa de niveau 3 de l'exercice tombe (« La révision n'est plus visée au niveau 3 : la feuille [cycle] est à revoir. ») et elle se vise de nouveau depuis le niveau 1 ; cet état se lit à l'ouverture de la révision, jamais à chaque écriture (décision de Claude, d'après la pratique des cabinets et NP 2300, A8).
  - [MET53] Le chef de mission ou le signataire rouvre une feuille visée avec un motif écrit, aux mêmes effets ; rien ne se rouvre après la signature de l'attestation de l'exercice : « L'attestation est signée : la révision de [exercice] ne se rouvre plus. » ; un exercice clos garde sa révision en lecture seule (décision de Claude, d'après la pratique des cabinets et NP 2300, A8).
  - [MET54] Quand la lettre de mission signée du dossier prévoit la présentation des comptes, la clôture définitive de l'exercice attend la révision visée au niveau 3, que le signataire ou le propriétaire de la société la fasse (décision de l'éditeur) : le signataire lit « La clôture attend la révision visée au niveau 3. », le propriétaire « La clôture attend que votre comptable ait terminé. », sans rien apprendre de la révision ; ailleurs, sans comptable, avec un expert-comptable déclaré et après la fin du lien, la révision ne bloque rien (décision de Claude, d'après la pratique des cabinets et NP 2300, § 16).
  - [MET55] La société ne lit rien de la révision, outil interne du cabinet, sa clôture disant seulement qu'elle attend le comptable (MET54) ; une question que la révision pose au client passe par les échanges (voir « Échanges entre le comptable et la société »).
