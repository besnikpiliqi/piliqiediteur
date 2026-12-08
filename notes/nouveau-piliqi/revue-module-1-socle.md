# Revue indépendante du socle du module 1 de la maquette (tête bdef59b3)

## Résumé

1. Rien de bloquant : aucune fuite d'isolation, et aucun écart trouvé entre le moteur et PostgreSQL 18 sur les 19 tables (ordre des vérifications, NULL, MATCH SIMPLE, tout ou rien, compteurs, numérotation), à la lecture et par mutations, sans PostgreSQL.
2. Tests de la base : 2006 sur 2006 verts. `outils/verifier.py` : C0 à C15 passent, avec trois notes (C6, C8 et C11 attendent `cahier/6` et le rebranchement des écrans).
3. Important : une société suspendue, résiliée ou révoquée modifie encore ses établissements (paramètres, activités, « Je vends moi-même ici »), alors que la règle la met en lecture seule.
4. Important : l'adresse, le code postal et la ville d'un établissement se modifient, même par un responsable, contre la décision du 08/12/2026 (adresse du répertoire Sirene, en lecture seule). `cahier/2` ne garde pas non plus le code de la commune.
5. Important : 130 règles des 19 tables n'ont pas de message, et C6 ne les contrôle pas tant que `cahier/6` n'existe pas. Un SIRET libéré mais encore réservé montre déjà la phrase générique, qui ne dit pas pourquoi le geste est refusé.
6. Important : le contrôle C9 ne voit pas les écouteurs posés sur `document`. Deux d'entre eux écrivent un brouillon de vente sans marque (`app-vente.js`).
7. Important, côté tests : sur 22 mutations ciblées, 4 survivent. L'une est équivalente (M20). Les trois autres montrent des trous : les trois cases du propriétaire refusées au responsable, la portée d'un administrateur de sélection (le monde des tests ne lui donne aucune case de société), et la détection d'un trou du journal IndexedDB. Pour chacune, le test proposé a été écrit et essayé : il passe sur l'original et tue le mutant.
8. Mineur : le SIRET du siège de La Poste est refusé ; un jeton rejoué rend l'identifiant à qui n'a plus le droit de le voir ; aucune liste de valeurs ne borne les statuts ; le plan et le catalogue des gestes diffèrent.
9. Points connus : le NOT NULL après les déclencheurs est conforme à PostgreSQL (seul le texte du plan, 1.4, est faux) ; les clés simples vers `users` et le trou du déclencheur d'articles ne sont atteints par aucun geste. Les décomptes mesurés diffèrent de ceux de la commande : 10 « figée » sans colonne, 86 déclencheurs nommés et 9 de famille non codés, 9 clés en cascade.

## Méthode

- Copie de travail lue sans rien y modifier. `git status` n'y montre que deux dossiers non suivis que cette revue n'a pas créés : `en-cours/images-module-1/` et `en-cours/images-module-1-premiere-proposition/`.
- Tests : `node --test 'tests/base/*.test.js'` donne 2006 réussis et 0 échec, en 11,9 s. `python3 -I outils/verifier.py` sort avec le code 0.
- Chaque constat ci-dessous a été reproduit par un script. Les scripts sont dans `/tmp/claude-0/s/776445562285/scratchpad/revue-module-1/` (`verif1.js` à `verif6.js`) et se lancent depuis `maquette-et-cahier/maquette` avec `node <script>`.
- Mutations : 22 mutations ciblées ont tourné sur une copie, `git worktree add --detach` dans le scratchpad. Le script est `mutations.js` et le résultat `mutations.txt`. À chaque mutation, toute la suite de tests a tourné. Les tests proposés pour les trois survivants sont dans `zz-revue.test.js`, essayés par `mutations2.js` sur l'original et sur chaque mutant. `mutations.js` et `mutations2.js` ont besoin de la copie `revue-module-1/wt`, retirée depuis (`git worktree remove`) : pour les relancer, il faut d'abord la recréer sur bdef59b3. `verif5.js` prend en argument le chemin du dossier `tests/base/`.

## Constats importants

### I1. Une société qui n'est plus active écrit encore dans ses établissements

- Fichiers : `demo/base/gestes/m01.js:1216-1268` (`etablissement.modifier`, contrôle à 1243), `:1270` (`etablissement.activites`, contrôle à 1283) et `:1317` (`etablissement.proprietaire_vend`, contrôle à 1331). Ces trois gestes n'appellent que `verifierEtablissementOuvert` (`:112`), qui ne lit que le statut de l'établissement. `verifierLaSocieteActive` (`:1071`) ne sert qu'à `etablissement.creer` (`:1101`) et à `etablissement.rouvrir` (`:1389`).
- Règle : `societe-et-etablissements.md:18-20` : « Société ou établissement suspendu, fermé, résilié ou révoqué : lecture seule (consultation et téléchargements) » ; « une société suspendue ou résiliée met tous ses établissements en lecture seule ; son espace d'administration reste consultable et son équipe gérable ».
- Scénario (`verif1.js`, `verif6.js`) : on passe `societes.statut` de A à `suspendue`, valeur que les tests emploient eux-mêmes (`gestes.test.js`, scénario « réouverture : société qui n'est plus active »). Ensuite, P@societe renomme A1 : permis. P@societe décoche des activités de A1 : permis, et 3 autorisations sont retirées. P@A1 coche « Je vends moi-même ici » : permis. Avec `resiliee` et `revoquee`, le résultat est le même.
- Correction : appeler `verifierLaSocieteActive` dans ces trois gestes, avant toute écriture. Les gestes de l'équipe restent permis, car l'équipe reste gérable : `compte.*`, `autorisations.cocher`, `administrateur.*`.
- À trancher par l'éditeur : `etablissement.fermer` passe aussi dans une société suspendue, résiliée ou révoquée (`verif6.js`), alors que `rouvrir` y est refusé. Les règles ne disent pas si une société en lecture seule peut fermer un établissement.
- Tests à ajouter : dans `gestes.test.js`, pour chacun des trois statuts et chacun des trois gestes, un refus `refus.societe.pas_active` qui ne change rien aux tables. Il faut aussi le cas permis de part et d'autre : `compte.suspendre` d'un vendeur reste permis dans une société suspendue.

### I2. L'adresse de l'établissement se modifie, et sa commune ne se garde pas

- Fichiers : `m01.js:1155-1160`. `CHAMPS_DU_PANNEAU` contient `adresse`, `complement_adresse`, `code_postal`, `code_commune` et `ville`. Tout compte qui a « Paramètres de l'établissement » peut donc les modifier : le responsable a cette case sans la cocher, et un vendeur peut l'avoir si elle lui est cochée. Dans l'espace de la société, `CHAMPS_DE_LA_SOCIETE` les donne aussi au propriétaire et à l'administrateur.
- Règle : `societe-et-etablissements.md:40` (décision du 08/12/2026) : « Son adresse, sa commune et son territoire sont ceux du répertoire Sirene, montrés en lecture seule à la création comme sur sa fiche, hors un établissement en diffusion partielle, dont l'adresse se tape. » La ligne 88 ajoute qu'un déménagement passe par un changement de SIRET, contrôlé au répertoire.
- Scénario (`verif1.js`) : R@A1 envoie `etablissement.modifier` avec une adresse, `ville: 'Lyon'` et `code_postal: '69001'`. Le geste est permis, et les champs `adresse`, `code_postal` et `ville` sont changés.
- Les tests figent la mauvaise règle. L'exemple de la matrice est `ville: 'Lyon'` (`tests/base/gestes.test.js:94`), et des scénarios permettent l'adresse (`:556-558`).
- Écarts liés, vérifiés :
  - `cahier/2` (table `etablissements`, colonnes 410-455) n'a pas de colonne `code_commune`, alors que la règle (lignes 40 et 119) lit le territoire à la commune et la montre sur la fiche. Le geste reçoit `code_commune`, s'en sert pour le territoire, puis l'écarte sans rien dire (`m01.js:1245`).
  - Aucune colonne ne marque la « diffusion partielle », la seule exception de la règle : elle ne peut pas s'exprimer dans la base.
  - `etablissement.creer` (`m01.js:1111`, `territoireDe`, `:997-1033`) accepte une commune et un code postal qui ne vont pas ensemble. Avec la commune 97801 et le code postal 75001, l'établissement est créé avec le territoire `saint_martin` (`verif3.js`).
- Correction :
  - Dans `cahier/2`, ajouter `code_commune varchar(5)` et une marque de la diffusion partielle (par exemple `adresse_saisie boolean`).
  - Retirer l'adresse, le code postal, la commune et la ville de `CHAMPS_DU_PANNEAU` et de `CHAMPS_DE_LA_SOCIETE`, sauf pour un établissement en diffusion partielle.
  - À la création, garder `code_commune` et refuser une commune et un code postal qui ne vont pas ensemble.
- Tests à ajouter : R@A1, puis P@societe, modifient `ville`, et le geste est refusé ; un établissement en diffusion partielle accepte la modification ; une création avec une commune et un code postal de territoires différents est refusée. L'exemple de la matrice passe à `email`.

### I3. Des règles de la base atteignables sans message : la phrase générique s'affiche

- Fichiers : `demo/base/serveur.js:96-101`. Une `RefusBase` dont la clé manque au catalogue devient `refus.base.structure`, dont le texte est « Cette opération n'a pas pu être enregistrée. Rien n'a été modifié. » (`demo/messages-fr.json:55`). `outils/verifier.py:278-289` (C6) ne contrôle les règles sans message qu'une fois `cahier/6` écrit, et ne fait jusque-là qu'une note.
- Mesure : 130 des règles des 19 tables n'ont pas de clé `refus.<table>.<règle>` (unicités, clés, contrôles, déclencheurs ; liste obtenue par la page chargée dans Node). Aucune case de `tests/base/attendus/gestes.json` n'attend `refus.base.structure`.
- Scénario atteint (`verif3.js`) : P@societe crée A3 avec un SIRET valide. On pose ensuite `siret_libere_le` sur A3, comme le fera un déménagement. Recréer un établissement avec ce SIRET passe l'unicité de la table `etablissements`, parce que le SIRET y est libéré. L'insertion bute ensuite sur `sirets_etablissements_siret_reserve` et l'écran montre la phrase générique, qui ne dit pas pourquoi. Aucun geste du module 1 ne libère encore un SIRET : le refus n'est atteint qu'avec cette écriture directe, mais il le sera au module du déménagement et à la clôture d'une inscription.
- Règle : `ecrans.md` et les rappels de `CLAUDE.md` : « Une erreur métier s'affiche partout en alerte claire, en français, qui dit pourquoi le geste est refusé ».
- Correction : écrire `cahier/6` maintenant, pour que C6 et C11 contrôlent vraiment, ou à défaut une liste des règles « structure » dans `verifier.py`. Pour chaque règle qu'un geste peut atteindre, contrôler avant l'écriture ou donner un message. Pour `sirets_etablissements_siret_reserve`, l'éditeur doit trancher le texte, parce que le SIRET réservé ne fait pas partie des quatre exceptions du protocole qui peuvent se révéler à un tiers. Le message ne doit pas dire qu'une autre société a réservé ce SIRET, mais il peut le dire quand c'est la société elle-même.
- Test à ajouter : le scénario ci-dessus dans `gestes.test.js`, avec la clé décidée.

### I4. C9 ne voit pas deux gestionnaires qui écrivent

- Fichiers : `demo/app-vente.js:263-268`. L'écouteur `document.addEventListener('drop', …)` appelle `avecLaVente(…)` et réordonne `B.L`, le brouillon de vente gardé dans `S`. `demo/app-vente.js:287-295` : l'écouteur `keydown` de la douchette appelle `avecLaVente(…)` et ajoute une ligne. Les deux écrivent ce que `A.pvmove` (`:255`) écrit marqué `ecrit('transition.md', …)`, mais ils ne portent aucune marque. `outils/verifier.py:337-375` (`DEFINITION_DE_REGISTRE`) ne lit que les registres `A`, `F`, `I` et `CH`.
- Effet : quand le module 12 rebranchera `md`, ces deux chemins garderont leur écriture dans `S` sans que C8 ni C9 le signale.
- Correction : passer ces écouteurs par un gestionnaire marqué du registre (par exemple `A.pvglisse = ecrit('transition.md', …)`, appelé par l'écouteur). Étendre aussi C9 : un `addEventListener` des `app-*.js` ne reçoit qu'une fonction marquée, ou ne fait qu'appeler un registre.
- Décompte, mineur : C9 voit 570 définitions de premier niveau (309 `ecrit`, 260 `affichage`, 1 alias), plus 30 définitions indentées, toutes marquées. `en-cours/MODULE-1.md:36` annonce 563 (301 `ecrit`, 262 `affichage`), et le plan 597. Il faut mettre les nombres à jour.

### I5. Les tests qui passent même avec du code faux (mutations)

| Mutation | Résultat |
|---|---|
| M01 unicité : NULL non distincts | tuée (884 échecs) |
| M02 clé étrangère : MATCH SIMPLE remplacé | tuée (885) |
| M03 contrôle : NULL refusé | tuée (4) |
| M04 ligne visée supprimable | tuée (5) |
| M05 session : `numero_des_sessions` ignoré | tuée (24) |
| M06 session : établissement ouvrable non vérifié | tuée (3) |
| M07 jeton : empreinte non comparée | tuée (2) |
| M08 jeton : auteur non comparé | tuée (1) |
| M09 identifiants de tous les membres au responsable | tuée (3) |
| M10 journal d'audit ouvert à tout compte de l'espace de la société | tuée (9) |
| **M11 cases du propriétaire données au responsable** (`autorisations.js:76`) | **survit** |
| **M12 portée de l'administrateur ignorée** (`autorisations.js:111`) | **survit** |
| M13 un administrateur gère vendeurs et observateurs | tuée (33) |
| M14 agir sur son propre compte | tuée (18) |
| M15 responsable au-delà de ses cases (création) | tuée (1) |
| M16 déclencheur d'articles neutralisé | tuée (4) |
| **M17 trou du journal IndexedDB non détecté** (`persistance.js:216`) | **survit** |
| M18 expiration stricte (`<` au lieu de `<=`) | tuée (7) |
| M19 JSON canonique sans tri des clés | tuée (2) |
| M20 espace non vérifié avant la transaction | survit, **équivalente** : `executer` revérifie l'espace dans la transaction (`serveur.js:147`), et aucun geste du module 1 n'a d'`avant` |
| M21 réouverture sans contrôle de la société | tuée (1) |
| M22 modification d'un établissement fermé | tuée (1) |

- **M11.** Aucun test ne vérifie qu'un responsable n'a pas « Documents : télécharger », « Tableau de bord : voir les graphiques » ni « Charges : ajouter » tant que le propriétaire ne les lui a pas cochées (`comptes-et-equipe.md:55`). Le responsable du monde, respA1, a déjà `documents.telecharger`, et les deux autres cases sont refusées au vendeur par un autre chemin.
  - Tests à ajouter : un test unitaire de `__base.droits.dans` pour un responsable sans case, qui ne doit avoir aucune des trois cases ; puis un responsable sans `documents.telecharger` qui veut la cocher à un vendeur, refusé avec `refus.autorisations.au_dela_des_siennes`. Les deux tuent le mutant, car `casesDuResponsable` passe par `droits.dans` (`m01.js:154-156`). Le test unitaire a été essayé : il passe sur l'original et échoue sur le mutant (`zz-revue.test.js`, test 2).
- **M12.** Dans le monde des tests, l'administrateur d'une sélection (`adminSelA`, `tests/base/contexte.js:113`, affecté à A1 seulement en `:141`) n'a aucune autorisation de société. La branche « dans sa portée » de `droits.peut` ne tourne donc jamais. Aujourd'hui, `Lire` cache A2 et ses comptes : les gestes rendent « Page introuvable » (`verif5.js`, mutant et original identiques). La portée ne tient que par cette seule couche, et `Autorisations.peut` des écrans se tromperait (vrai hors de la portée) sans que rien le voie.
  - Correction des données des tests : donner à adminSelA `societe.acces.redonner` et `societe.responsables.nommer`.
  - Tests à ajouter : `droits.peut(…, 'societe.acces.redonner', A2)` vaut faux et vaut vrai pour A1. C'est la seule assertion qui tue le mutant, ce qui a été essayé (`zz-revue.test.js`, test 3). Le geste « redonner l'accès à vendA2 » est refusé (« Page introuvable ») sur l'original comme sur le mutant, puisque `Lire` le refuse avant : ce test-là ne suffit pas seul.
- **M17.** Le test « le journal garde les mille dernières transactions » (`tests/base/persistance.test.js:177-196`) passe aussi sur le mutant. Il alterne suspension et réactivation d'obsA1, qui écrivent toutes la même chaîne du journal d'audit. La raison exacte de cette survie n'a pas été vérifiée : vraisemblablement, l'application de l'entrée 2 échoue et l'onglet relit tout. Le test ne prouve donc pas la détection du trou.
  - Essai (`zz-revue.test.js`, test 1) : P@societe crée un vendeur dans A2, puis fait 1000 bascules d'obsA1 dans A1, qui ne touchent aucune des lignes de la création. L'onglet en retard fait ensuite un geste. Sur le mutant, ce geste réussit, mais le compte créé manque à l'onglet en retard : la perte est silencieuse, et l'onglet écrit à partir d'un état faux. Sur l'original, l'onglet relit tout, voit le compte, et sa photo égale celle d'un rechargement.
  - Test à ajouter : celui-ci, dans `persistance.test.js`.

## Constats mineurs

### m1. Le SIRET du siège de La Poste est refusé

- Fichier : `demo/base/numeros.js:38-46`. Tout SIRET qui commence par 356000000 passe par la somme des chiffres. Le siège, 35600000000048, passe la clé de Luhn mais sa somme vaut 26, et il est refusé (`siretValide('35600000000048')` vaut faux).
- PILIQI d'aujourd'hui l'exclut de l'exception (`app/Domain/Tenancy/Services/IdentifiantsInsee.php:10-22`, « hors son siège 35600000000048 »).
- Correction : `if (siret.startsWith(SIREN_DE_LA_POSTE) && siret !== '35600000000048')`.
- Test à ajouter : le siège est valide ; 35600000000049 ne l'est pas ; un établissement de La Poste dont la somme des chiffres est un multiple de 5 est valide.
- Source : celle de PILIQI. Je ne l'ai pas revérifiée sur le site de l'INSEE.

### m2. Un jeton rejoué rend l'identifiant à un compte qui n'a plus le droit de le voir

- Fichiers : `demo/base/serveur.js:165-171`. Un rejeu appelle `rejouer` sans revérifier l'autorité, parce que `compte.creer` contrôle l'autorité dans son action. `demo/base/gestes/m01.js:350-355`.
- Scénario (`verif4.js`) : R@A1 crée un vendeur avec le jeton J. Le propriétaire rétrograde ensuite respA1 en vendeur. Ses sessions restent ouvertes, ce qui est conforme. Une nouvelle création par respA1 est refusée, mais le rejeu de J réussit : il rend l'identifiant et la confirmation « c'est aussi son premier mot de passe ».
- Règle : `comptes-et-equipe.md:20`. L'identifiant ne se montre qu'à la personne, au propriétaire et au responsable de son établissement.
- Effet limité : l'auteur connaissait déjà l'identifiant. Mais le principe veut qu'un rejeu ne passe pas outre l'autorisation.
- Correction : au rejeu, revérifier l'autorité de l'action (une fonction `autoriser` commune à `action` et à `rejouer`), ou lire l'identifiant par `outils.lire`, qui applique la politique de lecture.
- Test à ajouter : le scénario ci-dessus dans `jetons.test.js`, refusé ou sans identifiant.

### m3. Aucune liste ne borne les statuts

- `cahier/2:334` (`societes.statut`), `:438-439` (`etablissements.statut` et `motif_fermeture`) et `:500` (`users.statut`) n'ont aucune contrainte qui liste leurs valeurs. La base, comme PostgreSQL, accepte `statut = 'nimporte'` dans les trois tables, et `motif_fermeture = 'nimporte'` (essayé par une écriture directe).
- Ce n'est pas un écart entre la maquette et PostgreSQL. C'est un manque de `cahier/2`, qui borne les statuts des tables suivantes (`*_statut_connu`, par exemple `cahier/2:1824`).
- Correction : ajouter `societes_statut_connu` (`active`, `suspendue`, `resiliee`, `revoquee`), `etablissements_statut_connu`, `etablissements_motif_fermeture_connu`, `users_statut_connu` (`actif`, `suspendu`, `retire`), avec leurs cas dans `tests/base/cas/`.

### m4. Le plan et le catalogue des gestes diffèrent

- Le plan (`PLAN-BASE-DANS-LE-NAVIGATEUR.md:1012`) liste `etablissement.suspendre`, que le catalogue n'a pas. Le catalogue a `compte.garder_nomination`, que la liste du plan n'a pas.
- Selon `societe-et-etablissements.md:21`, la suspension d'un établissement est « décidée par l'éditeur », dont l'administration n'existe pas encore dans la maquette. C'est donc le plan qu'il faut corriger : retirer `etablissement.suspendre` du module 1 et le reporter au module de l'éditeur, puis ajouter `compte.garder_nomination`.

### m5. C7 n'interdit pas aux écrans les stockages de la base

- `outils/verifier.py:293-319` interdit `moteur`, `SCHEMA.tables`, `tx.` et `__base` dans les `app-*.js`, mais pas `sessionStorage`, `indexedDB`, `Session.brancherStockage` ni `Persistance`. Aucun écran ne s'en sert aujourd'hui.
- Correction préventive : ajouter ces noms à la liste de C7, pour que la plume de la session et la base restent hors de portée des écrans rebranchés.

## Points connus, jugés

- **NOT NULL vérifié après les déclencheurs** (`moteur.js:636-650`). C'est l'ordre de PostgreSQL : les déclencheurs BEFORE ROW, puis le NOT NULL, puis les CHECK par ordre alphabétique. Ce n'est pas un défaut. Seul le texte du plan (1.4, étape 2) est à corriger. Le NOT NULL lève une `ErreurTechnique`, donc la phrase générique, et aucun geste du module 1 ne l'atteint.
- **Clés simples vers `users`** : `actions_traitees.user_id`, `actions_traitees_de_la_societe.user_id`, `periodes_activite.ouverte_par` et `fermee_par`, `journal_audit.auteur_id`. La maquette et PostgreSQL acceptent tous deux un compte d'une autre société : il n'y a pas d'écart. Aucun geste n'est atteint, car toutes les écritures prennent le compte de la session (`m01.js:1084`, `:1366`, `gestes.js:242`, `serveur.js:184`). Gravité : mineure. `actions_traitees_de_la_societe` a déjà `societe_id` et doit passer à `(societe_id, user_id) → users (societe_id, id)` (`CLAUDE.md`, point 2). Pour `actions_traitees` et `periodes_activite`, il faut ajouter `societe_id` ou écrire dans `cahier/2` pourquoi la clé reste simple. `journal_audit.auteur_id` reste simple, comme `cahier/2` le documente (compte d'un cabinet).
- **`autorisations_d_articles_seulement_avec_des_articles`** ne surveille pas un changement de `affectations.etablissement_id`. Confirmé (`verif2.js`) : l'affectation d'adminSelA, avec `livre_police.inscrire`, a été déplacée de A1 vers A2, qui n'a ni « Revente d'articles » ni « Objets d'occasion », et la base l'a accepté. Aucun geste ne modifie `etablissement_id` : les changements de portée suppriment puis insèrent. Gravité : mineure. La correction la plus simple est un déclencheur « figée » sur `affectations.etablissement_id`, conforme à « un compte de membre ne quitte jamais son établissement », plutôt que d'étendre le déclencheur d'articles.
- **Déclencheurs non codés et cascades** (tables pas encore en service ; mesuré sur `SCHEMA` avec `DECLENCHEURS.resoudre`) :
  - 10 « figée » sans colonne : `attestations_signee_figee`, `bulletins_paie_valide_fige`, `charges_validee_figee`, `clotures_exercice_dossier_close_figee`, `declarations_fiscales_transmise_figee`, `ecritures_validee_figee`, `factures_achat_fournisseur_fige`, `lettres_mission_signee_figee`, `livres_police_ouverture_figee`, `periodes_comptables_cloture_definitive_figee`. Leur nom désigne un état, par exemple `validee`, et non une colonne.
  - 86 déclencheurs nommés non codés et 9 de famille non codée (`garde*`).
  - 9 clés en cascade, et non 8 : `evenements_transmission_pdp`, `lignes_achat`, `lignes_avoir`, `lignes_avoir_fournisseur`, `lignes_devis`, `lignes_facture`, `lignes_inventaire_ouverture`, `taux_avoirs_fournisseur`, `taux_factures_achat`.
  - Rien de grave aujourd'hui : C4, par le démarrage du moteur, et C5 les arrêteront à l'entrée en service de leur table. Les nombres diffèrent de ceux de la commande (7, 45 et 8).
- **Numéro d'enregistrement d'un meublé** (`char(13)`, `^[0-9]{13}$`). Les règles le réservent à Saint-Barthélemy et à Saint-Pierre-et-Miquelon (`documents-de-vente.md:123`, `territoires-et-ventes-hors-de-france.md:39`), dont les communes (97701, 97501 et 97502) sont numériques : la Corse n'est pas concernée. Aucune contrainte ne lie toutefois la colonne au territoire. Si PILIQI l'étend un jour à la métropole, un numéro corse (2A ou 2B) serait refusé. Gravité : mineure.
- **Classement `ecrit` statique** : voir I4, avec le trou de C9 et les décomptes.

## Le moteur face à PostgreSQL 18 : vérifié conforme

- Ordre à l'écriture : déclencheurs BEFORE dans l'ordre alphabétique, NOT NULL, CHECK dans l'ordre alphabétique (la logique à trois valeurs ne refuse que faux), unicités, clés étrangères.
- NULL distincts dans les unicités, prédicats partiels, MATCH SIMPLE. Le moteur ne vérifie la clé sortante d'une modification que si la clé change, et refuse la suppression d'une ligne visée.
- Transaction en échec après toute erreur, sans point de sauvegarde. Compteurs d'identité qui avancent même après une annulation, ce qu'un test couvre (`moteur.test.js:519`). Séquences de documents sans trou.
- Aucun prédicat des 19 tables ne compare du texte avec `<` ou `>` : l'écart de collation (comparaison par point de code) n'est pas atteignable au module 1.
- Les mutations M01 à M04 et M18 sont toutes tuées.
- SHA-256 et HMAC sont écrits à la main et suivent FIPS 180-4 et la RFC 2104 à la lecture. Le JSON canonique est testé par M19. Aucune lecture du hasard ni de l'heure réelle dans `base/`, `fictif/` ni `demonstration.js` (recherche de `Math.random`, `Date.now` et `new Date()` sans argument ; les tests chargent la page avec ces appels interdits). Les écrans pas encore rebranchés ne lisent pas l'heure réelle non plus.
- Session falsifiée dans `sessionStorage` : la maquette ne peut pas l'empêcher. Le plan le renvoie déjà à « Ce que la maquette ne prouve pas » (`PLAN-BASE-DANS-LE-NAVIGATEUR.md:838`, « sécurité du serveur (… sessions …) »), donc aucun constat de plus.

## Non vérifié

- Aucun PostgreSQL 18 n'a tourné : la conformité vient de la lecture et de la documentation de PostgreSQL, pas d'un essai.
- La moitié « navigateur » de `run-all.sh` n'a pas tourné (Playwright, `tests/*.js`), ni la reconstruction complète de la page (`build.py`). Seul `verifier.py` a tourné.
- Les sources de droit et de l'INSEE n'ont pas été revérifiées en ligne : l'exception du siège de La Poste, le format à 13 chiffres du numéro de meublé, et l'affirmation que les SIREN de `numeros-fictifs.json` ne sont portés par aucune entreprise.
- `Onglets` : à `onmessage` et à `visibilitychange`, `rattraper()` est appelé sans `catch` (`base/onglets.js:93` et `:103`). Un échec du rattrapage laisserait une promesse rejetée sans traitement. Ce chemin n'a pas été provoqué.
