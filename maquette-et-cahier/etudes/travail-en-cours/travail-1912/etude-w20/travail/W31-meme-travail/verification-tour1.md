# W31 — Vérification adverse, tour 1

Relu : `releve.tsv`, `conception.md`, `questions.md`, la copie `w31/regles-copie/`, comparée ligne à ligne à `regles-w30-fusion`, le plan des tables et les fiches du cahier. Il n'y a pas de `reponses-tour*.md`.

**Verdict : ok = false.** Il y a 9 défauts bloquants et 12 non bloquants.

## Ce qui passe

- Citations exactes :
  - chaque extrait de `releve.tsv` se retrouve, à son numéro, dans `regles-w30-fusion`, hors les 3 ajouts de fin de fichier ;
  - 229 lignes sont listées en (f), et la copie en change exactement 229, ni plus ni moins.
- Aucune insertion au milieu d'un fichier : les 3 ajouts sont en fin de `cabinets-suite.md` et de `tables-de-la-base-suite.md`, et l'indentation de chaque ligne changée est gardée.
- Tailles : tous les fichiers changés restent sous 40 000 caractères (compte en UTF-8 ; `cabinets.md` 39 544, `vitesse-et-tables-de-totaux.md` 39 096, `lois-a-relire.md` 39 669).
- La « Tenue par mon cabinet » a disparu de toutes les règles. Elle devient « Tenue par mon expert-comptable », ouverte aux deux comptables, simple état de l'exercice (`comptabilite.md` l. 16 à 19).
- Aucune règle ne parle encore d'une « comptabilité du dossier », d'une « copie de travail », d'une « vue miroir » ni de « Mon cabinet ».
- Les 12 tables retirées ne sont plus nommées dans les règles, hors la liste « Retirées » de `tables-de-la-base-suite.md` l. 27.
- Rattachement : la même ligne de `liens_cabinet` continue, sans copie et sans écriture déplacée.
- La copie des échanges à la fin du lien est retirée à bon droit : la société garde les originaux.
- `valeurs_declaration` suit sa CA3 au niveau Société, ce qui est cohérent.
- Le compte 291 − 12 = 279 est juste, mais il change avec le défaut B3.

## Défauts bloquants

### B1. Des tables gardées au cabinet ont encore des clés vers des tables passées à la société

- **Où** : `releve.tsv`, lignes « table revisions_cycle », « table points_en_suspens », « table plaquettes » et « table transmissions_edi », toutes notées « Rien » ; `conception.md` (d).
- **Le fait** : dans les fiches du cahier :
  - `revisions_cycle.exercice_id`, `points_en_suspens.exercice_id`, `points_en_suspens.reporte_vers_exercice_id` et `plaquettes.exercice_id` visent `exercices_dossier` ;
  - `transmissions_edi.declaration_id` vise `declarations_fiscales`.

  Ces deux tables passent à la société cliente. Une clé (societe_id du cabinet, …) ne peut plus les atteindre.
- **Correction** :
  - Pour `revisions_cycle`, `points_en_suspens` et `plaquettes`, remplacer « Rien ; … » par : « Retirer la clé vers `exercices_dossier` (pour `points_en_suspens`, les deux clés) ; l'exercice se vise par sa date de clôture, copiée, sans clé vers la société (`isolation-cabinets.md` l. 30). »
  - Pour `transmissions_edi` : « Retirer la clé vers `declarations_fiscales` ; la CA3 se vise par le lien et son uuid, sans clé vers la société (`isolation-cabinets.md` l. 73 nouvelle). »

### B2. `controles_revision` part à la société alors que c'est un outil de la révision

- **Où** : `releve.tsv`, ligne « table controles_revision » ; `conception.md` (d), liste des 22 tables passées au niveau Société ; `tables-de-la-base-suite.md` l. 27 nouvelle, « contrôles ».
- **Le fait** :
  - Chaque ligne est le résultat d'un contrôle d'un cycle de révision : `revision_cycle_id` n'est jamais vide et vise `revisions_cycle`, outil interne du cabinet.
  - La consigne range « révision : contrôles » parmi les outils internes.
  - La page « Contrôles » de la société se calcule sur ses soldes, « sans cycles ni visas » (`comptabilite-cloture-banque-et-tresorerie.md` l. 47 nouvelle) : elle n'a pas besoin de cette table.
- **Correction** :
  - Dans le relevé, classer `controles_revision` en « outil interne du cabinet » : « Rien : résultat d'un contrôle d'un cycle de révision ; la page « Contrôles » de la société se calcule sur ses soldes, sans table. »
  - En (d), la retirer des tables passées au niveau Société (21 au lieu de 22) et l'ajouter aux tables gardées.
  - Dans `tables-de-la-base-suite.md` l. 27 nouvelle, retirer « , contrôles » de « (…, immobilisations, contrôles) ».

### B3. `pieces_dossier` est retirée, mais d'autres tables la visent encore

- **Où** : `releve.tsv`, ligne « table pieces_dossier » ; `conception.md` (d) et (h).
- **Le fait** :
  - Deux tables gardées la visent par une clé : `feuilles_travail.piece_dossier_id` et `chronologies_controle.piece_dossier_id`.
  - Trois tables passées à la société la visent aussi : `ecritures`, `immobilisations` et `travaux_inventaire`.
  - Aucune table du plan ne tient plus les fichiers du cabinet lui-même :
    - les « fichiers que son équipe dépose dans ses dossiers » (`place-des-documents.md` l. 25, laissé tel quel) ;
    - les justificatifs des feuilles de travail ;
    - les pièces du foyer fiscal (`missions-du-cabinet.md` l. 47).
- **Correction** :
  - Pour `feuilles_travail` et `chronologies_controle`, retirer `piece_dossier_id` et sa clé : une pièce de la société se cite par son uuid, sans clé.
  - Pour `ecritures`, `immobilisations` et `travaux_inventaire`, nommer en (d) la table de la société que vise la pièce d'une écriture : le document de PILIQI, la charge, la pièce déposée, ou la table des pièces internes que le relevé D demande d'ajouter.
  - Garder `pieces_dossier`, réduite aux fichiers propres du cabinet, comme outil interne, sans la file de pré-comptabilisation ni clé vers la société. Le compte devient 280. Si aucun de ces fichiers ne reste, retirer plutôt « et les fichiers que son équipe dépose dans ses dossiers » de `place-des-documents.md` l. 25.

### B4. Un cabinet au lien terminé pourrait encore lire la comptabilité de son ancien client

- **Où** : `tables-de-la-base-suite.md` l. 27 nouvelle ; `conception.md` (b), « Isolation ».
- **Le fait** :
  - La phrase « PILIQI dit aussi à la base ses liens terminés, pour ces seules tables » suit une liste qui comprend la comptabilité.
  - La politique ouvre ensuite « à un cabinet [les] lignes de ses liens terminés, quel qu'en soit l'auteur ». Or chaque écriture d'un compte du cabinet porte son `lien_id` (`isolation-cabinets.md` l. 30).
  - Elle ouvre aussi le suivi des pièces, alors que `isolation-cabinets.md` l. 31 nouvelle et les « Tests du même travail » ne laissent au cabinet que les échanges.
- **Correction** :
  - Dans `tables-de-la-base-suite.md` l. 27, « pour ces seules tables » → « pour les seules tables des échanges que lit `isolation-cabinets.md` l. 31 (fils, messages, demandes de documents, questions, dépôts qui y répondent, pièces jointes, lectures des fils) ».
  - « sur les lignes de ses liens terminés » → « sur les lignes de ces tables de ses liens terminés ».
  - Même chose en (b).
  - Changer à sa place `tables-de-la-base.md` l. 125 : « ses liens actifs et leurs sociétés clientes » → « ses liens actifs et leurs sociétés clientes et, pour les seules tables des échanges, ses liens terminés ».

### B5. Des tables du cabinet qui touchent le travail chez le client ne sont pas classées

- **Où** : `releve.tsv` et `conception.md` (d), où ces tables n'apparaissent pas.
- **Le fait** :
  - Sans classement : `operations_juridiques`, `formalites`, `travaux_conseil`, `paiements_sous_mandat`, `foyers_fiscaux` et `membres_foyer`.
  - Absentes aussi de la liste des tables gardées : `dossiers_cabinet`, `equipes_dossier`, `missions_dossier`, `honoraires_dossier`, `honoraires_a_facturer`, `temps_passes`, `totaux_temps_jour`, `vigilances_lcbft`, `beneficiaires_effectifs`, `invitations_cabinet` et `invitations_cabinet_etablissements`.
  - Une table non classée peut être une différence cachée.
  - `travaux_conseil` garde un statut « publie », alors que la note de conseil devient une pièce jointe d'un échange (`missions-du-cabinet.md` l. 48 nouvelle).
  - Une formalité notée dans `formalites` reste au cabinet : la société la perd au départ de son comptable, et le comptable suivant ne la voit pas.
- **Correction** :
  - Ajouter au relevé et à (d), en « outil interne du cabinet » :
    - `operations_juridiques` : préparation d'un acte ; la décision signée est une ligne de `decisions_associes` ;
    - `paiements_sous_mandat` : acte du cabinet au titre du mandat de sa lettre de mission ;
    - `foyers_fiscaux` et `membres_foyer` : dossier du cabinet, jamais donnée de la société (`missions-du-cabinet.md` l. 46) ;
    - les tables d'équipe, de temps, d'honoraires, de vigilance, de dossiers et d'invitations.
  - `travaux_conseil` : outil interne. Retirer « publie » de `statut` et la colonne `publie_le`, puisque la note remise est une pièce jointe d'un échange.
  - `formalites` : la passer au niveau Société, comme `decisions_associes`, sans `dossier_id` ni `operation_id`. Elle se note avec son récépissé par le propriétaire ou par le comptable qui a le partage « juridique » (`missions-du-cabinet.md` l. 36).

### B6. Les échanges gardés après l'effacement de la société contredisent la liste fermée des effacements

- **Où** :
  - `echanges-cabinet-client.md` l. 27 nouvelle : « même après l'effacement de la société » ;
  - `donnees-personnelles.md` l. 49 nouvelle : « l'effacement d'une société laisse, jusqu'à leur terme, les échanges d'un lien terminé avec un cabinet… ».
- **Le fait** :
  - `conservation-et-effacements.md` l. 52 dit qu'après l'export, les données s'effacent sur l'instruction de la société et que « PILIQI ne garde que ses propres pièces ».
  - `donnees-personnelles.md` l. 49 dit elle-même que la société effacée est « vidée de tout ».
  - Garder des lignes de la société contre son instruction d'effacement, pour un tiers, demande une base légale que rien ne cite (RGPD, art. 28, § 3, g).
  - C'est aussi une clause ajoutée.
- **Correction (on retire)** :
  - Dans `echanges-cabinet-client.md` l. 27 nouvelle, retirer « , même après l'effacement de la société ».
  - Dans `donnees-personnelles.md` l. 49 nouvelle, retirer « ; l'effacement d'une société laisse, jusqu'à leur terme, les échanges d'un lien terminé avec un cabinet, que ce cabinet lit encore (voir « Échanges entre le comptable et la société ») (échanges gardés : décision de Claude) ».
  - L'ancien cabinet lit alors les échanges de son lien jusqu'à leur terme ou jusqu'à l'effacement de la société, comme toute donnée de la société.

### B7. Q2 : la copie remplace une règle de l'éditeur par une recommandation

- **Où** : `connexion-et-securite.md` l. 33 (sans marque) et l. 34 ; `cabinets.md` l. 15 nouvelle ; `questions.md`, « La copie applique déjà l'option a » ; `conception.md` (c), « Ce qui n'est plus une différence : … la double authentification ».
- **Le fait** : `organisation-du-travail.md` l. 65 dit qu'une recommandation ne remplace jamais une décision de l'éditeur déjà écrite. La consigne « mêmes droits » ne parle pas de la double authentification.
- **Correction** :
  - Rendre leur texte de `regles-w30-fusion` à `connexion-et-securite.md` l. 33 et l. 34.
  - Dans `cabinets.md` l. 15, remplacer « La double authentification est obligatoire pour l'un et l'autre (voir « Connexion et sécurité des comptes ») (décision de Claude, option recommandée). » par la phrase de `regles-w30-fusion` : « La double authentification reste offerte dans les deux cas : obligatoire pour tout compte d'un cabinet, proposée au compte de l'expert-comptable déclaré, exigée de l'un comme de l'autre pour clôturer un exercice et produire le FEC (voir « Connexion et sécurité des comptes ») (décision de Claude, option recommandée). »
  - Dans `questions.md`, Q2 : « La copie garde le texte de l'éditeur tant qu'il n'a pas répondu. »
  - En (c), ranger la double authentification sous « en attente de Q2 », et non sous « n'est plus une différence ».

### B8. La liste (c) admet deux différences de plus que les deux sortes permises

- **Où** :
  - `conception.md` (c), point 2 (« l'attestation et la plaquette ») et point 4 (validation de la société) ;
  - `cabinets.md` l. 16 nouvelle.
- **Le fait** :
  - Seules deux sortes de différences sont permises : la télétransmission de la CA3 et les outils internes du cabinet.
  - L'attestation a sa source (ordonnance n° 45-2138, art. 3, I, et 20), mais elle conclut la révision, qui est un outil interne. La plaquette n'a pas de source propre.
  - Le point 4 n'est une différence ni de travail ni de vue.
  - `cabinets.md` l. 16 nouvelle dit aussi que la société ne voit « jamais » la lettre de mission, alors qu'elle la signe et la garde (`isolation-cabinets.md` l. 60).
- **Correction** :
  - Dans `cabinets.md` l. 16 nouvelle, « , l'attestation et la plaquette que signe un expert-comptable inscrit et vérifié, et les outils internes du cabinet (équipe et rôles du dossier, temps passé, honoraires et lettre de mission, vigilance, méthodes, révision et visas, échéancier de ses dossiers, accueil), que la société ne voit jamais » → « et les outils internes du cabinet (équipe et rôles du dossier, temps passé, honoraires, vigilance, méthodes, révision et visas, avec l'attestation et la plaquette qu'il signe, échéancier de ses dossiers, accueil), que la société ne voit pas, hors ce qu'il lui remet et la lettre de mission qu'elle signe ».
  - En (c), fondre le point 2 dans le point 3, à la ligne « la révision et les visas », et retirer le point 4.

### B9. Le suivi des pièces veut « une ligne par pièce », mais ses clés gardent une ligne par lien

- **Où** :
  - `releve.tsv`, ligne « table suivis_pieces_cabinet » ;
  - `cabinet-hors-des-etablissements.md` l. 35 nouvelle (« le comptable suivant les reprend tels qu'ils sont ») ;
  - `vitesse-et-tables-de-totaux.md` l. 38 nouvelle (index sans lien).
- **Le fait** :
  - La fiche garde l'unicité `suivis_pieces_cabinet_une_par_piece` avec `lien_id`, et la clé (cabinet_id, lien_id).
  - Le comptable suivant ne peut donc pas changer une ligne née sous le lien d'avant.
  - S'il en crée une seconde pour la même pièce, le nouvel index sans lien la compte deux fois.
  - Rien ne dit comment une ligne change de lien.
- **Correction** : dans le relevé, compléter : « l'unicité `suivis_pieces_cabinet_une_par_piece` perd `lien_id` ; la ligne prend le `lien_id` et le `cabinet_id` du comptable qui la change en dernier, ses colonnes d'auteur disant qui l'a traitée ; l'index devient (etablissement_id, jour_piece, statut). »

## Défauts non bloquants

### N1. `missions-du-cabinet.md` contredit encore ses lignes nouvelles

- **Où** : l. 34 et l. 50.
- **Le fait** :
  - l. 34 garde « le projet que prépare le cabinet est sa production, remis en copie », contre la nouvelle l. 18 (pièce jointe d'un échange) ;
  - l. 50 garde « qui ont la mission juridique », alors que la nouvelle l. 15 ouvre l'onglet selon le partage, et non plus selon la lettre de mission.
- **Correction** :
  - l. 34 : « le projet que prépare le cabinet est sa production, remis en copie. » → « le projet que prépare le comptable se remet comme pièce jointe d'un échange. »
  - l. 50 : « de tous les dossiers qui ont la mission juridique, en lecture, pour un client lié sous le partage « juridique » » → « de tous les dossiers dont le client accorde le partage « juridique », en lecture ».

### N2. `lois-a-relire-suite.md` l. 27 (W30-11) parle encore des écritures du dossier

- **Le fait** : la ligne dit encore « dix ans des écritures et pièces d'un dossier au lien terminé ». La ligne est absente du relevé.
- **Correction** : « dix ans des écritures et pièces d'un dossier au lien terminé » → « dix ans de la révision et des livrables d'un dossier au lien terminé ».

### N3. `isolation-cabinets.md` l. 48 ne suit pas la nouvelle `cabinets.md` l. 76

- **Le fait** : l. 48 « refuse de déclarer un cabinet vérifié », alors que la nouvelle `cabinets.md` l. 76 dit « vérifié et actif ».
- **Correction** : « qui refuse de déclarer un cabinet vérifié » → « qui refuse de déclarer un cabinet vérifié et actif ».

### N4. La règle des exercices clos n'est plus dite qu'à un seul endroit

- **Le fait** :
  - La nouvelle `cabinet-hors-des-etablissements.md` l. 35 a perdu « hors celles des exercices clos à sa naissance, qui se lisent « Traitée », sans auteur, avec « Avant votre lien » ».
  - La nouvelle `vitesse-et-tables-de-totaux.md` l. 38 compte encore ces pièces « Traitée ».
- **Correction** : dans la nouvelle `cabinet-hors-des-etablissements.md` l. 35, après « avec son auteur », remettre « ; une pièce d'un exercice clos à la naissance du premier lien ou de la première déclaration de la société se lit « Traitée », sans auteur, avec « Avant votre lien » ».

### N5. Des marques tombent au milieu d'une phrase

- **Où et correction** : mettre la marque à la fin de la proposition qu'elle couvre.
  - `cabinets-suite.md` l. 65 : « rattachement quand (décision de Claude) le cabinet » ;
  - `declaration-de-tva.md` l. 40 : « l'accord (décision de Claude) donné tombe » → « l'accord donné tombe (décision de Claude) » ;
  - `declaration-de-tva.md` l. 47 : « aux échanges : (décision de Claude) leur changement » ;
  - `vitesse-et-tables-de-totaux.md` l. 38 : « comptant (décision de Claude) toutes ses pièces ».

### N6. Des raisons du relevé sont copiées d'une ligne à l'autre et ne disent pas la vraie raison

- **Le fait** :
  - Les 14 lignes « différence admise » portent toutes « Télétransmission… ou acte qu'un seul expert-comptable inscrit signe ». Pour `charges-et-tva.md` l. 17 et l. 94, la vraie raison est le signataire valable, donc l'équipe et les rôles du dossier.
  - Les 14 lignes « outil interne du cabinet » portent toutes « garde ce qu'elle copie (soldes d'un visa) ». C'est faux pour `modeles_ecriture`, `regles_affectation`, `lettres_mission`, `taches_dossier` et `correspondances_liasse_cabinet`.
- **Correction** : écrire la raison propre de chaque ligne.

### N7. Le relevé oublie des lignes qui nomment l'expert-comptable déclaré ou le lien terminé

- **Le fait** : ces lignes sont justes, mais absentes du relevé :
  - `guichet-unique-oss.md` l. 69 ;
  - `ecrans.md` l. 92 et 99 ;
  - `integrations-et-paiement-en-ligne.md` l. 23 et 54 ;
  - `abonnements.md` l. 32, 38 et 98 ;
  - `administration-de-l-editeur.md` l. 60 ;
  - `societe-et-etablissements.md` l. 76 ;
  - `prix-et-tva-des-achats.md` l. 26 ;
  - `caisse-et-clotures.md` l. 88 ;
  - `cabinets-suite.md` l. 37 ;
  - `tables-de-la-base-suite.md` l. 17, 20, 24 et 26 ;
  - `isolation-cabinets.md` l. 77 et 81.
- **Correction** : les ajouter au relevé, en « juste ».

### N8. La section (g) de la conception est incomplète

- **Le fait** :
  - `cabinet/controles` y est compté parmi les écrans communs, alors qu'il tient la révision.
  - `cabinet/fiche` reste au cabinet, alors que ses tables, les exercices et les réglages fiscaux, partent.
  - Rien n'est dit des onglets « Paie et DSN » et « Juridique ».
- **Correction** :
  - « `cabinet/controles` : la clôture devient `societe/cloture-de-l-exercice`, la révision reste au cabinet » ;
  - « `cabinet/fiche` : la tenue et les réglages fiscaux se lisent sur les pages de la société » ;
  - « « Paie et DSN » et « Juridique » du dossier sont les écrans « Rémunérations » et « Associés et dividendes » de la société ».

### N9. Q1 n'est plus utile

- **Le fait** : la consigne de l'éditeur (« il fait les mêmes choses », « la société voit pareil avec ou sans ») tranche déjà la question. `abonnements-formules.md` l. 22 promet déjà « la CA3 et ses lignes préparées ».
- **Correction** : retirer Q1 de `questions.md` et noter ses lignes « [sans marque] (consigne de l'éditeur) » au lieu de « voir Q1 ».

### N10. Deux formes de clé pour le lien entre un dépôt et sa demande

- **Le fait** :
  - Le relevé (`demandes_documents.md` l. 4) garde l'unicité (societe_id, lien_id, id) « pour les dépôts ».
  - La conception et les règles nouvelles (`isolation-et-lectures.md` l. 46, `vitesse-et-tables-de-totaux.md` l. 44 et 46, `tables-de-la-base-suite.md` l. 27) visent la demande par (societe_id, demande_id).
- **Correction** : partout, « un dépôt vise sa demande par (societe_id, lien_id, demande_id) → demandes_documents (societe_id, lien_id, id) ». Le dépôt porte alors le lien de sa demande, et l'ancien cabinet ne lit par son lien que les dépôts de ce lien.

### N11. Les fils ouverts à la fin du lien

- **Le fait** :
  - La conception dit que seules les demandes et les questions ouvertes se ferment à la fin.
  - La base refuse pourtant toute ligne nouvelle sur un lien terminé (relevé, `fils_declaration.md` l. 52).
- **Correction** : dans `cabinets-suite.md` l. 69 nouvelle, « seules se ferment les demandes et les questions ouvertes » → « seuls se ferment les fils, les demandes et les questions ouverts ».

### N12. Le compte des tables est à refaire

- **Le fait** : le compte de (d), 279, ne tient ni de B2 ni de B3.
- **Correction** : le refaire après ces corrections. Avec `pieces_dossier` gardée réduite, il est de 280.
