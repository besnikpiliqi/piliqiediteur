# W30 · lot 2 · relecture adverse : exactitude et mots de l'éditeur

Relecture sans correction de `proposition.json` (84 entrées : 73 remplacements sur place, 9 ajouts en fin de fichier, 2 fichiers nouveaux), de `proposition.md`, de `questions-lot2.md` et de `plan-lot2.json`, comparés à trois sources :
- les règles au commit 348f0bf0 (copie `regles-w30`) ;
- le fichier de décision de l'éditeur (`../../W28-abonnement/decision-editeur-23-12-gratuit-et-commission.md`) ;
- `../decisions-de-claude.md`.

## Verdict

Un défaut bloquant (défaut 1) et six défauts non bloquants. La proposition ne s'applique pas telle quelle.

## 1. Contrôles de controle.py refaits par un script à part

Je n'ai pas lancé `outils/controle.py` : j'ai écrit mon propre script, `verif-w30-lot2/verif.py` (python3 -I), avec ses propres expressions.

- **Résultat :** aucune erreur, aucune note.

**Contrôles refaits sur chaque entrée :**
- clés, types et nom de fichier ;
- raison non vide ;
- questions citées existantes, chacune avec son option a « recommandée » ;
- ni adresse e-mail ni identifiant de modèle d'IA ;
- « avant » relu mot pour mot sur la ligne, préfixe gardé ;
- aucune date de décision, aucun code d'étude, aucune citation de l'éditeur ;
- marques cohérentes avec la raison ;
- « fin » d'une seule ligne, jamais dans `lois-a-relire.md` ;
- fichiers nouveaux absents avant, avec leur en-tête `paths` et la même clé que leur fichier de base.

**Contrôles ajoutés à ceux de controle.py :**
- citations de l'éditeur cherchées sur tous les passages entre guillemets du fichier de décision ;
- codes DROIT-a à DROIT-e ;
- chaque nouveau renvoi « voir « X » » ou « X », « Y » doit tomber sur un titre ou une phrase existante.

**État final :**
- Tailles :
  - `cabinets.md` : 39 950 ;
  - `abonnements.md` : 38 412 ;
  - `abonnements-formules.md` : 37 519 ;
  - `facture-electronique.md` : 36 214 ;
  - `ecrans.md` : 35 662 ;
  - `emails-audit-fichiers.md` : 34 139 ;
  - `isolation-cabinets.md` : 32 580 ;
  - `equipe-du-cabinet.md` : 29 432 ;
  - `cabinets-suite.md` : 13 288 ;
  - `tables-de-la-base-suite.md` : 7 035 ;
  - `lois-a-relire-suite.md` : 7 801 ;
  - `CLAUDE.md` : 24 187.

  Tous les fichiers restent sous 40 000, et les fichiers presque pleins n'ont pas bougé.
- Il ne reste nulle part :
  - le dossier non lié ;
  - le téléphone saisi ;
  - « Inviter sur PILIQI » et « Nouveau dossier » ;
  - la lettre « signée hors de PILIQI » ;
  - les « mois offerts » ;
  - « Je vends/facture moi-même ici ».
- Les renvois anciens et nouveaux se lisent tous.
- Les entrées des lois ne sont ni perdues ni doublées, et `lois-a-relire.md` ne grandit pas.
- Les fichiers nouveaux sont au tableau de CLAUDE.md.
- La phrase « au début de chaque lot » nomme `lois-a-relire-suite.md`.

## 2. Relecture entrée par entrée et couverture

### Mots de l'éditeur

Les mots de l'éditeur sont écrits sans changement de sens. Ils sont marqués comme siens : sans marque, ou avec « (décision de l'éditeur) » quand une marque de Claude suit dans la ligne. Cela vaut pour :
- le cabinet ne travaille et ne facture qu'avec ses clients liés ;
- rien ne naît pour un client hors de PILIQI : ni dossier, ni fiche, ni facture, ni provision (facture d'acompte) ;
- le cabinet se fait payer hors de PILIQI, PILIQI notant seulement le paiement ;
- aucun moyen de paiement pour lui ;
- les « trois mois offerts » sont retirés.

### Marque « éditeur » des entrées 45, 47 et 52

Ces entrées portent la marque de l'éditeur sur les deux états du dossier (« lié » ou « au lien terminé »), la lecture seule, la garde dix ans et « sans plus aucune facture ».

- **Contre :** `decisions-de-claude.md` range Q9 (lecture seule, dix ans) parmi les options à marquer « option recommandée ».
- **Pour :** chaque morceau vient d'une règle sans marque ou de la décision du 23/12 :
  - les deux états, de l'ancienne l. 61 de `equipe-du-cabinet.md` ;
  - la lecture, de l'ancienne l. 72 ;
  - les dix ans, de la l. 74 ;
  - « aucune facture », de la décision du 23/12.
- Le détail est marqué « option recommandée ». La marque se défend : non bloquant, rien à corriger.

### Règles du lot 1

Aucune n'est défaite : commission, « Paiement par lien » au forfait, gratuité, place des dépôts du cabinet, ligne sans prix.
- Le point af28 est traité.
- Les lignes du lot 1 retouchées (af29, cb35, ab78) gardent leur part et leurs marques.

### Décisions de Claude

Les décisions suivantes sont écrites avec leur marque :
- K1 à K7 ;
- E1 dans sa version stricte, E3, E4 et K5 ;
- Q8 à Q11 ;
- PO6 à PO15, dont :
  - PO8 : un relevé seulement sans partage de la banque ;
  - PO9 : le foyer garde sa propre équipe ;
  - PO11 : une ligne sans prix, sans écran « Votre abonnement commence » ;
- N1 à N10.

Exceptions : défauts 2, 4 et 5 ci-dessous (C12, C9, C10).

### C1 à C23 de `critique-cabinet.md`, options a, lus une à une

| Point | Ce qui est écrit |
|---|---|
| C1 | Travail sur les relevés, sans règle à écrire. |
| C2 | Rappel dans CLAUDE.md (entrée 36) et première puce de `cabinets-suite.md`. |
| C3 | Fiche « Depuis un dossier » seulement ; `catalogue.md`, entrées 70 à 72. |
| C4 | Garde sur toute nouvelle facture, quel que soit son chemin, même message. |
| C5 | Déclencheur du dossier au lien terminé, dans `tables-de-la-base-suite.md`. |
| C6 | Crédit imputé sur une facture due, sinon remboursé, avec son « À faire ». |
| C7 | « À faire » à deux choix ; la note reste possible plus tard ; les revues s'arrêtent (l. 76). |
| C8 | Mois figés d'eux-mêmes, FEC et export, échéances arrêtées (production, l. 31 et 33). |
| C9 | Écrit, sauf le délai de l'ancienne vigilance (défaut 4). |
| C10 | Changement d'établissement refusé ; le cas de l'établissement fermé manque (défaut 5). |
| C11 | Écrit avec E3 (l. 69). |
| C12 | Commission dite à côté de « gratuit » ; une phrase du § 4.3 perdue (défaut 2). |
| C13 | Plus aucun reste. |
| C14 | Règle déjà à la l. 100 de `cabinets.md` ; « Nouveau devis » ôté des écrans du cabinet. |
| C15 | `lois-a-relire-suite.md` et tableau de CLAUDE.md. |
| C16 | Rattachement du foyer et son changement, propre équipe (`missions-du-cabinet.md`, l. 46). |
| C17 | Exception de `isolation-et-lectures.md`, l. 83, gardée avec ses limites ; refus unique. |
| C18 | Clause « client particulier » gardée (B6 laissée, justifiée). |
| C19 | Invitation devenue demande de rattachement (`cabinets-suite.md`). |
| C20 | Entrées des lois sur des textes officiels seulement. |
| C21 | Écrans dans `nouveau-piliqi.md` ; tables dans `tables-de-la-base-suite.md`. |
| C22 | Lignes de W29 non défaites. |
| C23 | Vigilance du premier contact avec sa date réelle ; aide de « Inviter un client » (l. 30 et suite). |

### Couverture du relevé, comparée mécaniquement

J'ai comparé chaque entrée « à changer », « à compléter » ou « à retirer » de `releve-regles-cabinet.md` (80 entrées) à `couverture-lot2.tsv` et `couverture-lot1.tsv`.
- Les A et les B sont couverts par une entrée du lot 2. Trois sont laissés, avec une justification qui tient :
  - A51 : le refus de la mission reste (K2) ;
  - B6 : C18, option a ;
  - B9 : tranché par W29.
- Les C1 à C34 du relevé sont tous dans le lot 1.

### Autres vérifications

- **Prix :** aucun prix n'est inventé ; le texte de l'invitation lit « [prix] » à l'affichage.
- **Base :** `type_societe = 'cabinet'` est conforme à `tables-de-la-base.md`.
- **Lignes non touchées :** j'ai relu, dans le texte final, 250 caractères autour de chacune des 244 mentions de fin du lien, invitation, provision, honoraires, foyer, lettre de mission ou naissance d'un dossier. J'ai lu en entier celles qui portent un mot à risque : non lié, création d'un dossier, hors de PILIQI, particulier, résiliation, sans lien, import, « Nouveau client », lettre signée. Aucune ne contredit le lot 2, hors les défauts ci-dessous.

## 3. Défauts

### Défaut 1 (bloquant) · Contradiction entre `cabinets.md` l. 31 et l. 35 et `cabinets-suite.md` (entrées 4, 6 et 13)

**Ce qui se contredit :**
- La l. 31 finale est sans marque, donc une règle de l'éditeur. Elle dit d'un cabinet qui n'est pas « vérifié à l'Ordre et actif » : « son propriétaire peut seulement mettre fin à ses liens et retirer ses invitations et demandes de lien encore ouvertes ».
- La l. 35 et la puce « Restent permis… » de `cabinets-suite.md` (« y compris au cabinet radié de l'Ordre ou qui n'est plus vérifié ») permettent à ce même cabinet, sous une marque de Claude :
  - l'avoir, le paiement noté, le lien de paiement et la relance sur une facture déjà émise ;
  - la note de la répartition d'une provision et l'avoir d'acompte ;
  - l'imputation et le remboursement noté d'un crédit.

**Pourquoi c'est bloquant :**
- La raison de l'entrée 6 reconnaît que ces mots, à la l. 35, « auraient refusé les gestes ». Les mêmes mots restent à la l. 31.
- La règle sans marque prime sur la marque de Claude : le code refuserait ces gestes au cabinet radié. L'« À faire » de sa provision ou de son crédit, qui naît (société non en lecture seule), ne pourrait alors jamais se fermer.

**Correction :**
- À la l. 31, écrire « …encore ouvertes, hors ses factures (voir plus bas). » (+35 caractères).
- Gagner la place à la l. 34 (défaut 3) : « ; son départ : voir `cabinets-suite.md` (départ : décision de Claude, option recommandée). » (−16).
- `cabinets.md` passe alors à 39 969 caractères.

### Défaut 2 · Texte d'information de l'invitation · `cabinets-suite.md`, « Invitation d'un client », 5e puce (entrée 13)

- C12 demande d'écrire le texte du § 4.3 de l'étude de déontologie.
- Le texte écrit perd la phrase « Votre abonnement lui permet de suivre votre dossier dans ce logiciel sans frais pour lui ».
- C'est elle qui dit au client l'intérêt du cabinet : la parade du risque R1, « le principal ».
- L'ajout de la commission et des prix lus à l'affichage est juste.
- **Correction :** remettre la phrase, avec [Cabinet] et sans prix, entre la première phrase et « Vous payez votre abonnement… ».

### Défaut 3 · Portée de la marque · `cabinets.md`, l. 34 (entrée 5)

- La ligne garde deux règles de l'éditeur :
  - la révocation ou la radiation finissent les liens ;
  - la suspension suspend seulement l'accès.
- Elle ajoute le départ, puis se termine par une seule marque « (décision de Claude, option recommandée) ». Cette marque peut se lire comme couvrant toute la ligne : une réponse de l'éditeur à E4 ferait alors récrire ses propres règles.
- La part « résiliation » de l'ancienne règle de l'éditeur est remplacée par l'option a d'E4. La tâche le commande et E4 dit l'ancienne règle, mais c'est le cas que vise `organisation-du-travail.md` (« Une recommandation ne remplace jamais une décision de l'éditeur déjà écrite »).
- **Correction :** borner la marque : « (départ : décision de Claude, option recommandée) ». La forme courte est donnée au défaut 1.

### Défaut 4 · C9 incomplet · `equipe-du-cabinet.md`, l. 61 (entrée 47)

- L'option a de C9 dit : « l'ancienne vigilance garde son propre délai ».
- La ligne écrit la reliaison, l'équipe recomposée et l'identification refaite, mais pas ce délai.
- La l. 76 ne dit pas non plus si les cinq ans de l'ancienne relation courent encore quand le dossier redevient « lié ». Le code pourrait garder sans fin la vigilance d'une relation finie.
- **Correction :** ajouter à la l. 61 « la vigilance de l'ancienne relation gardant son propre délai ».

### Défaut 5 · C10, établissement de facturation fermé · `cabinets-suite.md`, puce « Restent permis… », et `equipe-du-cabinet.md`, l. 72 (entrées 13 et 52)

- C10 a demandait de relire la règle d'un établissement fermé. `societe-et-etablissements.md`, l. 18, la donne : lecture seule, aucune vente.
- Les gestes permis après la fin du lien (avoir, paiement noté, avoir d'acompte, remboursement noté) sont écrits « tant que sa société n'est pas en lecture seule ». Le cas de l'établissement de facturation fermé n'est pas dit, et ces gestes y sont refusés.
- Conséquence : l'« À faire » de la provision ou du crédit d'un tel dossier ne peut jamais se fermer.
- **Correction :** écrire « tant que sa société et l'établissement de la facture ne sont pas en lecture seule ». Dire ce que devient alors l'« À faire » : il se ferme, le reste se réglant hors de PILIQI, comme au départ du cabinet.

### Défaut 6 · Chiffre et mise en page

- La raison de l'entrée 13 donne « 39 836 caractères après le lot » pour `cabinets.md`. Le calcul donne 39 950, comme le dit `proposition.md`.
- Deux titres ajoutés en fin de fichier suivent une ligne de liste sans ligne vide :
  - `### Cabinet : …` dans `lois-a-relire-suite.md` (entrée 37) ;
  - `## Décisions de l'éditeur (suite)` dans `donnees-personnelles.md` (entrée 66).
- **Correction :** corriger le chiffre de la raison. Ajouter une ligne vide avant chaque titre si l'outil d'application l'accepte, sinon laisser.

## 4. Points vérifiés et laissés

- **QW30-9** (foyer fiscal rattaché) reprend Q10, option a. Sa question dit bien la décision de l'éditeur qu'elle touche : le dirigeant n'est pas une société sur PILIQI. L'option a est écrite avec sa marque.
- **QW30-10** (fiche et facture tapée sans lettre signée) ne remplace aucune règle de l'éditeur : les lignes touchées portaient déjà une marque de Claude.
- **E1** n'a pas d'option « recommandée ». C'est voulu : la version écrite est la stricte, qui suit la décision de l'éditeur, et l'option a, qui la changerait, n'est pas écrite.
- **Moment de la fin** (« Causes de la fin d'un lien », 1re puce) : « chacune le jour où elle prend effet, dans la transaction de la tâche qui l'applique » se rattache au dernier groupe (résiliation, résolution, fin par l'éditeur), comme le confirme « comme le retrait de la fonction ». Pas de défaut.
- **Cause de `cabinets.md`, l. 57**, absente de « Causes de la fin d'un lien » : une autre personne saisit le code du courrier d'une société non validée. Elle reste écrite à la l. 57 avec son effet. Rien n'est perdu ; on peut l'ajouter à la liste et au test « chaque cause » quand le fichier sera retouché.
- **W30-11** (`lois-a-relire-suite.md`) porte « version en vigueur au 24/12/2026 ». C'est une date de version d'une loi, comme à la l. 203 de `lois-a-relire.md`, et non une date de décision.
