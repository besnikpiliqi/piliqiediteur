---
paths:
  - "app/**"
  - "config/database.php"
  - "database/**"
  - "tests/**"
---

# Tables de la base · commun

Règles au commit : `84734c3d`.

Conventions de la base : plan de chaque table, niveaux, clés et unicités, colonnes et contraintes, index. La sécurité de la base (sécurité au niveau des lignes, rôles et droits, déclencheurs, création des tables, tests de chaque table, modèles) suit dans `commun/securite-de-la-base`, qui cite les mêmes annexes. Annexes : `tables-de-la-base.donnees.md` (forme), `tables-de-la-base.donnees-2.md` (fonctions, verrous, essais), `tables-de-la-base.donnees-3.md` (formes proposées, contrôles). Les noms de la base et leurs points ouverts sont tenus ici.

## 1. Boutons

Aucun.

## 2. Règles

### Le plan de chaque table

- Chaque table est décrite en entier dans le fichier de sa partie (`organisation-du-travail.md`, « Plan de PILIQI par partie ») : comment la créer, ses colonnes, ses clés, ses unicités, ses contraintes, ses index, sa sécurité et ses droits. Le code la crée telle quelle, sans rien inventer.
- Le plan part des tables qui existent déjà dans PILIQI : les migrations du code (`database/migrations`) et les tables du cahier de la base (`cahier/2`). Chacune y est gardée, changée (ce qui change est dit), nouvelle (sa source est citée) ou retirée (pourquoi). Là où une table du cahier contredit ces règles, la règle prime (`nouveau-piliqi.md`).
- La fiche de création d'une table dit, dans cet ordre (précisée par Claude) :
  - son nom, son niveau, sa partie propriétaire, la migration existante qu'elle reprend ou « nouvelle », et son rang de création ;
  - chaque colonne : nom, type PostgreSQL, nul ou non, défaut, contrainte de contrôle, sens, règle qui la fixe, et si un formulaire la remplit ou si seule une action l'écrit ;
  - sa clé primaire, son uuid, ses unicités, ses clés étrangères composées ;
  - ses contraintes de contrôle et ses déclencheurs, chacun nommé avec ce qu'il refuse ;
  - ses index, chacun avec ses colonnes, sa sorte (B-tree, partiel, trigrammes) et l'écran, la recherche ou la clé qui le justifie ;
  - ses politiques de sécurité au niveau des lignes, rôle par rôle, les fonctions de la base qui la lisent, la verrouillent ou l'effacent hors contexte, et les droits des trois rôles sur elle ;
  - ce qui ne change plus après l'enregistrement, sa conservation et ses effacements ;
  - son modèle, son trait d'isolation, ses contrôles de `app:verifier-isolation` (requêtes SQL qui doivent rendre zéro ligne) et ses tests.
- Chaque nom de contrainte, d'index, de déclencheur et de politique est donné par la fiche et tient en 63 octets, la limite de PostgreSQL (décision de Claude).

### Niveaux

- Chaque table a un niveau, et un seul (précisée par Claude) :
  - Site : référentiel public commun (`outillage.md`), sans société ni sécurité au niveau des lignes ; le rôle de PILIQI n'y a que la lecture, plus l'ajout si une commande de l'éditeur l'écrit ;
  - Éditeur : table de l'espace de l'éditeur, sans société en propre ; sécurité au niveau des lignes activée et forcée, ouverte au seul contexte de cet espace ; une société s'y cite par sa clé ; `app:verifier-isolation` les compte à part ;
  - Technique : table du cadre Laravel (files, sessions, cache), sans société ni sécurité au niveau des lignes ; une charge de tâche n'y porte aucune donnée d'une personne, seulement des uuid et des `id` ; `failed_jobs` ne garde de l'exception que sa classe et sa trace, sans son message, qui peut citer des valeurs ; le rôle de PILIQI y lit, ajoute, modifie et supprime ; Laravel ne les vide pas seul : une tâche planifiée efface `failed_jobs` 30 jours après l'échec, `job_batches` et les lignes échues du cache (`conservation-et-effacements.md`), Laravel les sessions échues ;
  - Racine : `societes`, `etablissements` et `liens_cabinet`, chacune avec son modèle de politiques : une société se lit dans son contexte ; un établissement dans les seuls établissements lisibles ; un lien par sa société cliente et par son cabinet ;
  - Société : `societe_id` jamais nul, modèle `BelongsToSociete`, filtré par `SocieteScope` ;
  - Société et établissement : table de la société dont une ligne peut viser un de ses établissements (`etablissement_id` nul pour toute la société), tenu par (societe_id, etablissement_id) → etablissements (societe_id, id) ; elle se lit dans les seuls établissements lisibles, ses lignes sans établissement seulement dans l'espace de la société, et s'écrit dans les établissements où écrire ;
  - Établissement : `etablissement_id` et `societe_id` jamais nuls, tenus par la clé (societe_id, etablissement_id) → etablissements (societe_id, id) ; modèle `BelongsToEtablissement`, filtré par `EtablissementScope` ;
  - Lien : table de la société cliente, avec son `societe_id` et `lien_id`, et `cabinet_id` quand le cabinet y écrit ;
  - Lien et établissement : la même, avec `etablissement_id`, lue seulement dans les établissements que le lien ou la déclaration ouvre ;
  - Cabinet : table de société dont la société est le cabinet ; elle porte `type_societe`, fixé à 'cabinet' par une contrainte nommée, et la clé (societe_id, type_societe) → societes (id, type), vers l'unicité (id, type) de `societes`, qui refuse sa ligne dans une société qui n'est pas un cabinet ; un déclencheur nommé de `societes` refuse tout changement de `type` (`cabinets.md`).
- Aucune table n'est sans portée : une table de lignes porte sa société, et son établissement pour une donnée d'un établissement, avec sa sécurité au niveau des lignes.

### Clés et unicités

- Clé primaire : `id bigint GENERATED ALWAYS AS IDENTITY` (`$table->id()->generatedAs()->always()` ; `$table->id()` seul crée un `bigserial`, qui demanderait au rôle de PILIQI un droit sur sa séquence) ; `jobs` et `failed_jobs` de même ; `sessions`, `cache`, `cache_locks` et `job_batches` gardent la clé texte que Laravel écrit (décision de Claude).
- Une table d'une société porte l'unicité (societe_id, id), et toute référence vers une table de la même société est une clé composée (societe_id, x_id) → (societe_id, id), un fournisseur compris, même depuis une table d'un établissement.
- Une table d'un établissement porte l'unicité (etablissement_id, id), et toute référence vers une table d'un établissement est une clé composée (etablissement_id, x_id) → (etablissement_id, id).
- Une table d'un dossier du cabinet vise ses voisines du même dossier par (societe_id, dossier_id, x_id) → (societe_id, dossier_id, id) (`isolation-et-lectures.md`).
- Tables d'un lien, suivant `isolation-et-lectures.md` (« Une ligne qui cite deux sociétés ») (précisée par Claude) :
  - `liens_cabinet` porte les unicités (societe_id, id), (societe_id, id, cabinet_id) et (cabinet_id, id, societe_id), cette dernière pour son index mené par le cabinet ;
  - une ligne de la société cliente vise son lien par (societe_id, lien_id) → liens_cabinet (societe_id, id) et, quand le cabinet l'écrit, par (societe_id, lien_id, cabinet_id) → liens_cabinet (societe_id, id, cabinet_id) ; elle a deux colonnes d'auteur, `auteur_id` (compte de sa société, par (societe_id, auteur_id) → users (societe_id, id)) et `auteur_cabinet_id` (par (cabinet_id, auteur_cabinet_id) → users (societe_id, id)), une contrainte nommée en exigeant exactement une ;
  - elle vise une ligne d'un établissement du client par (societe_id, etablissement_id) → etablissements (societe_id, id), puis (etablissement_id, x_id) ;
  - elle vise une ligne du cabinet par (cabinet_id, lien_id, x_id) → (societe_id, lien_id, id), unicité que porte la table du cabinet ;
  - aucune table du cabinet n'a de clé vers une table d'un établissement ; une ligne du cabinet que le client écrit porte `client_societe_id`, vise son lien par (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id) et a deux colonnes d'auteur, `auteur_id` (compte du cabinet) et `auteur_client_id` (par (client_societe_id, auteur_client_id) → users (societe_id, id)), une contrainte en exigeant exactement une.
- Dans une clé composée, une colonne de portée qui peut être nulle (`cabinet_id`, `client_societe_id`) a une contrainte nommée qui l'exige dès qu'une autre colonne de cette clé, qu'aucune autre clé ne tient, est remplie (l'auteur de l'autre société, une ligne de l'autre société ; jamais `lien_id`, tenu par (societe_id, lien_id)) : PostgreSQL ne vérifie pas une clé dont une colonne est nulle (décision de Claude).
- Une clé simple vers `users` n'est permise que gardée par un déclencheur nommé qui refuse tout compte d'une autre société.
- PostgreSQL n'applique pas la sécurité au niveau des lignes quand il vérifie une clé étrangère : seule la clé composée empêche une ligne de viser une ligne d'un autre établissement ou d'une autre société.
- Rien ne disparaît : toutes les clés sont en `ON DELETE RESTRICT`, aucune en cascade. Une action qui supprime un brouillon supprime ses lignes, puis le brouillon, dans la même transaction. Seuls s'effacent les éléments de la liste fermée de `conservation-et-effacements.md`.
- Pas de lien polymorphe (`morphs`) : une colonne par sorte de ligne visée, chacune avec sa clé composée, et une contrainte qui en exige une seule. Seule `notifications`, de niveau Société et établissement, garde la forme de Laravel : `id uuid` donné par Laravel, unicité (societe_id, id), `notifiable_type` fixé à 'utilisateur' par une contrainte nommée, compte visé par (societe_id, notifiable_id) → users (societe_id, id), `data` en `jsonb` limité aux clés que sa fiche déclare (des uuid seulement), instants en `timestamptz` ; un canal de PILIQI y écrit la société et l'établissement (décision de Claude).
- Les unicités métier sont limitées à l'établissement ou à la société ; celles voulues dans tout le logiciel sont celles de `isolation-et-lectures.md`.
- Chaque ligne qu'un écran, une adresse, un geste, un fichier ou un message désigne a une colonne `uuid` (précisée par Claude) :
  - type `uuid`, `NOT NULL DEFAULT uuidv7()`, rangée dans le temps, qui donne des index plus petits et plus rapides ; le modèle la remplit avant l'écriture par `HasUuids`, `uniqueIds()` rendant `['uuid']` ; elle n'est jamais reçue d'un formulaire ;
  - son unicité est (etablissement_id, uuid) ou (societe_id, uuid), (uuid) pour une table sans société ; une table lue par un lien secret avant tout contexte a en plus un index (uuid), lu par sa fonction ;
  - un uuid mal formé rend « Page introuvable. » (404), sans requête : par la liaison de route (`getRouteKeyName()` rendant `uuid`), et ailleurs (geste Livewire, Filament) par un contrôle de sa forme (`Str::isUuid`) avant toute requête ;
  - PILIQI route par l'uuid ; `id` et chaque colonne `*_id` sont dans `$hidden`.
- Le secret d'un lien, d'un témoin ou d'un jeton de connexion d'une table d'une société ou d'un établissement ne porte aucune unicité, ni son empreinte, et se compare à son empreinte en temps constant ; seule une table d'aucune société garde l'unicité de son jeton. Le jeton d'une demande répétée (`demandes-repetees.md`) n'est pas un secret : il porte l'unicité (etablissement_id, jeton) ou (societe_id, jeton) de la table qui garde la demande (décision de Claude).
- L'identifiant de connexion a une contrainte `UNIQUE` et un contrôle « exactement 8 chiffres ». Un compte ne se supprime jamais : à l'effacement de sa société, il se vide (`donnees-personnelles.md`), son identifiant restant, jamais redonné. Au tirage, PILIQI écrit par `INSERT … ON CONFLICT (identifiant) DO NOTHING` et tire un autre numéro tant qu'aucune ligne n'est écrite, sans erreur à l'écran (précisée par Claude).
- L'adresse de connexion d'un propriétaire a une unicité partielle (`CREATE UNIQUE INDEX … WHERE`) des seuls propriétaires, et la base ne l'accepte qu'en minuscules, sans espaces.
- Aucun écran ne dit à un tiers qu'un identifiant ou une adresse existe déjà (`isolation-et-lectures.md`).

### Colonnes et contraintes

- Types (précisée par Claude) :
  - montants : `bigint` en centimes entiers ;
  - coût moyen et coût unitaire du stock : `bigint` en dix-millièmes d'euro ;
  - taux de TVA, remises et escomptes : `smallint` en centièmes de point (2000 = 20 %) ;
  - autres parts et pourcentages : `integer` dans l'unité entière que dit la fiche, jamais `numeric` ni `float` ;
  - quantités : `integer`, entières ; durées : `integer` en minutes ; poids : `integer` en centigrammes ;
  - instants : `timestamptz`, en UTC, `created_at` et `updated_at` compris, `NOT NULL` (`timestampTz('created_at')` et `timestampTz('updated_at')`, jamais `timestamps()`, qui crée un instant sans fuseau, ni `timestampsTz()`, qui les crée nuls), la fiche disant leur précision ; jour du calendrier d'un établissement : `date` ;
  - oui ou non : `boolean NOT NULL` ;
  - textes : `text`, avec une contrainte nommée de longueur ; états, sortes et modes : `text`, avec leur liste dans une contrainte nommée ;
  - empreintes SHA-256 : `char(64)` en hexadécimal ; empreinte d'un mot de passe et valeur chiffrée par Laravel : `text` ;
  - données structurées : `jsonb` ; message reçu gardé tel quel : `text`.
- Une colonne est `NOT NULL`, sauf quand son absence a un sens que la fiche dit.
- Chaque colonne a sa contrainte de contrôle nommée là où une valeur peut être fausse :
  - montants (signe, plafond) ;
  - états, sortes et modes, dont la liste des valeurs permises ;
  - taux permis ;
  - dates et périodes cohérentes ;
  - forme d'un SIREN, d'un SIRET, d'un code et des quatre derniers caractères d'un IBAN (l'IBAN se garde chiffré, `developpement.md`).
- Une contrainte de contrôle ne lit ni l'heure, ni le fuseau, ni une autre ligne : ce qui en dépend se garde par un déclencheur nommé (décision de Claude).
- Ce que la loi exige sur un document, ce qu'un calcul additionne et ce que lit la facture électronique vont dans des colonnes typées, jamais dans du JSON :
  - nom, adresse, SIREN et numéro de TVA du client figés à l'émission ;
  - une ligne par taux de TVA, que la CA3 additionne.
- Le JSON ne garde que ce qu'une règle dit de garder d'un message reçu, jamais le corps d'une notification de Stripe ou du prestataire d'encaissement (`emails-audit-fichiers.md`), et les anciennes valeurs du journal d'audit ; il ne cite une ligne que par son uuid, sous une clé que la fiche déclare.
- Une colonne secrète (mot de passe, jeton, empreinte) ne sort jamais de la base et est dans `$hidden`.

### Index

- Chaque index d'une table d'un établissement commence par l'établissement, puis les filtres, puis le tri, par exemple factures (établissement, statut, date, id) ; d'une table d'une société, par la société. Seuls font exception, chacun nommé par la fiche : les unicités voulues dans tout le logiciel ; l'index (uuid) d'une table lue par un lien secret ; l'index d'une tâche qui parcourt toutes les sociétés et ceux de l'espace de l'éditeur (`vitesse-et-tables-de-totaux.md`), lus par leurs seules fonctions ; l'index (société, filtres, tri) d'une table d'un établissement qu'une liste de l'espace de la société lit sur plusieurs établissements, la requête nommant la société, la portée du compte restant filtrée par la sécurité au niveau des lignes.
- Chaque clé étrangère a son index, sauf si un autre index commence par ses colonnes : PostgreSQL ne le crée pas tout seul.
- Toutes les pages s'affichent vite : chaque liste, chaque tri proposé, chaque filtre, chaque recherche, chaque compteur et chaque fiche ouverte de chaque écran (factures, devis, clients, produits, et tous les autres, de chaque espace) se lit par un index, dans l'ordre de l'index, sans jamais lire toute une table ni trier en mémoire ; la fiche de chaque table nomme, pour chaque écran qui la lit, l'index qu'il utilise (`vitesse-et-tables-de-totaux.md`).
- Les listes à statut (factures dues, brouillons, lignes en attente) ont un index partiel des seules lignes de ce statut.
- La liste « mes ventes » a l'index (établissement, vendeur, date).
- Sous la sécurité au niveau des lignes, un index ne sert qu'aux comparaisons `=`, `<`, `<=`, `>`, `>=`, `BETWEEN`, `IN`, `IS NULL` et `(date, id) < (x, y)` d'une colonne à une valeur du même type (bigint, integer, smallint, text, uuid, date, timestamptz, boolean) : jamais entre deux types (un instant et une date), ni sur `numeric` ou `jsonb`, ni après une conversion ou une fonction (`whereDate`, `whereYear`, `lower()`, `sans_casse_ni_accents()`), ni `LIKE`, `ILIKE`, les opérateurs JSON et la recherche plein texte, que PostgreSQL ne juge pas étanches (décision de Claude). Donc :
  - une recherche sans casse ni accents (nom, numéro, référence) lit une colonne générée stockée (`GENERATED ALWAYS AS (sans_casse_ni_accents(nom)) STORED`, `COLLATE "C"`), par égalité, ou par bornes (au moins le début cherché, avant ce début dont le dernier caractère est augmenté) pour le début du texte, sur un index B-tree (établissement ou société, colonne) ;
  - une recherche « contient », dont le début d'un autre mot, à partir de 3 caractères, passe par la fonction de la base faite pour elle : elle prend l'établissement ou la société dans le contexte, en `bigint` comparé par `=`, jamais dans ses paramètres ; elle lit l'index par trigrammes (`pg_trgm`, l'établissement ou la société en tête par `btree_gin`) dans une sous-requête `MATERIALIZED`, sa limite posée hors d'elle, et rend des `id`, relus sous la sécurité au niveau des lignes ; sur plusieurs établissements, elle lit un index mené par la société.
- Le journal d'audit et le journal des événements se lisent sur un index B-tree (société ou établissement, instant) ; la tâche d'effacement les lit par sa fonction.
- Une longue liste avance « après la dernière ligne vue », jamais par un décalage qui relit les pages d'avant ; son nombre total se lit dans une table de totaux ou se compte sur un index. Là où l'écran accepté montre des numéros de page, l'écran prime.
- Chaque requête d'une page pose `statement_timeout` à 5 secondes, avec `lock_timeout` et `idle_in_transaction_session_timeout` aux valeurs de la configuration : au-delà, la base l'arrête, et les autres utilisateurs ne sont jamais bloqués ; une tâche pose la limite que dit sa fiche (précisée par Claude).
- Preuve dans la CI :
  - un test « vitesse » remplit une base de grande taille (un million de documents, dont 300 000 dans un seul établissement) ;
  - sous le rôle de PILIQI, avec un contexte posé, il vérifie, pour chaque écran de chaque partie, que chaque liste, tri, filtre, recherche et compteur utilise un index et répond en moins de 50 millisecondes, le plan d'une fonction de la base lu de l'intérieur (`auto_explain`, `log_nested_statements`).
- En production, toute requête lente prévient l'éditeur.
- Pas de découpage des tables par année (partitionnement) avant des dizaines de millions de lignes.

## 3. Écrans

Aucun.

## 4. Données

### Tables de la partie

Aucune.

### Tables d'autres parties

#### Tables lues

Par les fonctions communes seules (annexe 2).

#### Tables écrites

Aucune.

### Noms partagés

- `piliqi_migrations` · rôle · fourni
- `piliqi_app` · rôle · fourni
- `piliqi_controle` · rôle · fourni
- `ReglesDIsolation` · registre · fourni
- `poser_le_contexte` · fonction de la base · fourni
- `retirer_le_contexte` · fonction de la base · fourni
- `ContexteDeLaBase::dansLaTransaction` · action · fourni
- `sans_casse_ni_accents` · fonction de la base · fourni
- `forme_compacte` · fonction de la base · fourni
- `garde_ajout_seul` · fonction de la base · fourni
- `garde_colonnes_figees` · fonction de la base · fourni
- `fuseau_du_territoire` · fonction de la base · fourni
- `jour_de_l_etablissement` · fonction de la base · fourni
- `garde_auteur_de_l_etablissement` · fonction de la base · fourni
- `verrouiller_proprietaire_de_la_societe` · fonction de la base · fourni
- `garde_auteur_avec_expert_comptable` · fonction de la base · fourni
- `EnregistrerJeton` · action · pris à commun/demandes-repetees
- `InscrireAuJournal` · action · pris à commun/emails-audit-et-fichiers
- `verrouiller_lien_du_cabinet` · fonction de la base · pris à societe/cabinet-comptable

### Champs des écrans

Aucun.

## 5. Droits

Aucun geste : commun sans bouton.

## 6. Code repris

Dans l'annexe 2.

## 7. Tests

Dans les annexes 2 et 3.

## 8. Lot

Lot de la partie : aucun. Lot de socle : L03 (L04 pour ce qui lit `users`, L50 pour ce qui lit `comptes_expert_comptable`).

### Noms pris et leur lot

- `EnregistrerJeton` · L08 · une seule table.
- `InscrireAuJournal` · L05 · tête verrouillée.
- `verrouiller_lien_du_cabinet` · L48 · L49 et L50 la complètent.

## 9. Points ouverts

1. Question : « fuseau » : outillage.md:44 réserve le fuseau à `Calendrier` ; section 2, « Colonnes et contraintes » confie au déclencheur ce qui en dépend (date d'un document, journée de caisse). Recommandation : garder `fuseau_du_territoire` (liste de outillage.md:46) et `jour_de_l_etablissement`, un test comparant, pour chaque territoire et chaque bascule, le jour de la base à celui de `Calendrier` ; `now()` de la base ne suit pas l'heure figée de PHP : ces tests passent par faketime (L89). Option (a), appliquée en attendant : ainsi.
2. Question : « recherche » : sous une politique qui lit le contexte, `LIKE` n'est jamais une condition d'index (essai T04), alors que section 2, « Index » veut l'index par trigrammes et `commun/securite-de-la-base.md`, « Sécurité au niveau des lignes » des politiques limitées. Recommandation : admettre la seule politique `<t>_fn_recherche_lecture … USING (true)`, sa fonction filtrant par le contexte en `bigint` ; V02 refuse `USING (true)` et `WITH CHECK (true)` sous tout autre nom ; la fiche d'une telle table dit que chaque autre fonction du rôle des migrations y filtre elle-même par le contexte, les politiques permissives s'additionnant. Option (a), appliquée en attendant : ainsi, V02 écrit et essayé (faute posée trouvée).
3. Question : « trois rôles » : cahier/5 § 2.3 garde un seul rôle propriétaire jusqu'à L87, contre `commun/securite-de-la-base.md`, « Rôles et droits de la base » et `commun/securite-de-la-base.md`, « Rôles et droits de la base ». Recommandation : la règle prime ; L03 crée les trois rôles et la CI s'y connecte. Option (a), appliquée en attendant : ainsi.
4. Trou : « société où écrire » : `commun/securite-de-la-base.md`, « Sécurité au niveau des lignes » ne nomme pas la société où écrire ; l'ouverture de l'éditeur (`commun/securite-de-la-base.md`, « Rôles et droits de la base ») et un compte qui n'écrit que dans ses établissements lisent la société sans l'écrire. Recommandation : ajouter le réglage `piliqi.societe_ecriture` à la règle. Option (a), appliquée en attendant : huit réglages.
5. Demande de changement : « `sans_casse_ni_accents` » : elle naît en L06 (cahier/2/0-reglages-et-fonctions-de-la-base.md:35), contre `commun/securite-de-la-base.md`, « Création des tables ». Recommandation : sa migration devient une des premières (`0000_00_00_000002`), en L03, `RechercheSansAccents` restant en L06. Option (a), appliquée en attendant : L03.
6. Trou : « fonctions communes au cahier/5 » : cahier/5 ne nomme les fonctions communes ni à L03, ni à L04, ni à L50 (`commun/securite-de-la-base.md`, « Création des tables »). Recommandation : les y ajouter, avec le tableau des noms de l'annexe 2. Option (a), appliquée en attendant : l'annexe 2 fait foi.
7. Question : « `type_activite` » : section 2, « Niveaux » nomme `type` la colonne de `societes` que vise une table du cabinet ; cahier/2 a `type_activite`. Recommandation : societe/identite fixe le nom ; l'essai suit le cahier. Option (a), appliquée en attendant : `type_activite`.
8. Demande de changement : « `EnregistrerJeton` » (critique B1) : une seule table `actions_traitees`, niveau Société et établissement, unicité (societe_id, jeton) (section 2, « Clés et unicités »), `actions_traitees_de_la_societe` retirée du découpage ; `resultat_type` et `resultat_id` (cahier/2/actions_traitees.md:26, contre section 2, « Clés et unicités ») remplacés par `resultat_uuid` ; `user_id` par `auteur_id` et `auteur_cabinet_id`, avec `cabinet_id` et `lien_id` (d'où le paramètre `$lien`) ; une ligne du jeton hors de la lecture du contexte (autre établissement, ou « Toute la société » vue d'un panneau, essai T06) reçoit le refus de demandes-repetees.md:36, sans rien révéler ; après `23505`, la relecture se fait dans une nouvelle transaction. Recommandation : commun/demandes-repetees le fixe ainsi. Option (a), appliquée en attendant : forme de l'essai.
9. Demande de changement : « `journal_audit` » : la table garde `cible_type` et `cible_id` (cahier/2/journal_audit.md:30), contre section 2, « Clés et unicités » et section 2, « Colonnes et contraintes » ; ses chaînes vont par catégorie (cahier/2/tetes_journal_audit.md:31) ; une entrée de l'éditeur ou du système n'a aucun compte, `<t>_un_auteur` y dit donc « au plus un », `origine` (cahier/2/journal_audit.md:26) expliquant l'absence ; l'empreinte du contenu se garde à part (`commun/securite-de-la-base.md`, « Rôles et droits de la base » ; essai : `empreinte_contenu`). Recommandation : `cible_sorte` et `cible_uuid` ; commun/emails-audit-et-fichiers dit si la catégorie reste dans la chaîne (l'essai : une chaîne par établissement et une pour la société). Option (a), appliquée en attendant : forme de l'essai, catégorie au choix du propriétaire.
10. Demande de changement : « verrouiller_lien_du_cabinet » (critique B8) : forme de l'annexe 3, qui verrouille le lien, puis le compte, et relit le statut du compte ; `lien_actif_du_cabinet_pour_les_charges` s'y fond (`commun/securite-de-la-base.md`, « Rôles et droits de la base »). Recommandation : societe/cabinet-comptable la fixe en L48, L49 et L50 la remplaçant sans changer sa signature. Option (a), appliquée en attendant : signature de l'essai, au registre.
11. Question : « comptes lisibles d'un panneau » : `users` est de niveau Société, lisible dans tout panneau de sa société (section 2, « Niveaux »). Recommandation : les écrans d'un panneau ne lisent les comptes que par leur affectation à l'établissement. Option (a), appliquée en attendant : ainsi, à la fiche de `users` (societe/comptes).
12. Trou : « création d'un établissement » : l'essai refuse au rôle de PILIQI l'ajout dans `etablissements` ; `commun/securite-de-la-base.md`, « Sécurité au niveau des lignes » ne fait passer par une fonction que la création d'une société. Recommandation : societe/etablissements crée un établissement par sa fonction de la base. Option (a), appliquée en attendant : ainsi.
13. Question : « deux ventes du propriétaire » : deux ventes du propriétaire qui tiennent le verrou partagé de la société et demanderaient ensuite `FOR UPDATE` sur elle s'interbloqueraient (comptes-et-equipe.md:103). Recommandation : aucun geste ne change la ligne de la société après le verrou partagé. Option (a), appliquée en attendant : étape 3 de l'annexe 2, « Vente du propriétaire contre transmission de la propriété ».
14. Demande de changement : « signatures du registre » : une partie qui prend un nom recopie la signature fixée ; factures garde l'ancienne signature de `garde_auteur_de_l_etablissement`, d'avant la relecture du statut, et `EnregistrerJeton` et `InscrireAuJournal`, encore demandés, gardent au registre la signature de l'annexe 2, que charges et factures recopient, avec la relecture après les contrôles d'une demande neuve (demandes-repetees.md:35). Recommandation : le réalignement de factures recopie la signature de `tables-de-la-base.noms.tsv` ; commun/demandes-repetees et commun/emails-audit-et-fichiers fixent les deux autres telles qu'au registre. Option (a), appliquée en attendant : la fusion dit le conflit de factures.
15. Question : « garde de l'expert-comptable déclaré » : comptes-et-equipe.md:58 donne à l'expert-comptable déclaré « Charges : voir, ajouter, saisir et valider », et cabinets.md:61 refuse ses écritures dans une table d'un établissement du client ; la garde de L04, faute d'affectation, le refuserait partout. Recommandation : une seconde garde, `garde_auteur_avec_expert_comptable` (L50), sur les tables Société et établissement qu'il écrit (charges), la garde de L04 restant aux tables d'un établissement (essais T19, T20, C9). Option (a), appliquée en attendant : ainsi.
16. Trou : « portée du niveau Société et établissement » : section 2, « Niveaux » ne nomme pas son modèle, section 2, « Niveaux » met `BelongsToSociete` au niveau Société et section 2, « Niveaux » `BelongsToEtablissement` au niveau Établissement ; sous `BelongsToSociete`, dans le panneau d'un établissement, la première barrière de Laravel ne filtre pas par l'établissement, seule la sécurité des lignes le fait. Recommandation : `BelongsToSociete` et une portée de plus, qui suit la politique de lecture : dans le panneau d'un établissement, `etablissement_id` égal à l'établissement actif ; dans l'espace de la société, `etablissement_id` nul ou parmi les établissements lisibles. Option (a), appliquée en attendant : ainsi (annexe 1, « Modèles »).
17. Question : « instants et charges des tables techniques » : section 2, « Colonnes et contraintes » veut des instants `timestamptz` et section 2, « Colonnes et contraintes » des textes à longueur contrainte, alors que section 2, « Niveaux » et section 2, « Clés et unicités » gardent les tables de Laravel telles qu'il les écrit, en secondes depuis 1970 et en charges sérialisées de longueur libre ; un `integer` y déborde le 19 janvier 2038. Recommandation : ces secondes en `bigint` borné `>= 0`, `failed_jobs.failed_at` en `timestamptz(0)` sans heure par défaut, les charges sérialisées en `text` sans longueur maximale, chaque autre texte avec sa longueur nommée. Option (a), appliquée en attendant : ainsi (annexe 1, « Tables techniques de Laravel », essai T21).
18. Trou : « formes de `migrations` et `password_reset_tokens` » : section 2, « Niveaux » range au niveau Technique les tables du cadre Laravel, et le découpage (`decoupage/autres.json`, « tables_techniques ») donne la forme de `migrations` à commun/outillage et celle de `password_reset_tokens` à acces/connexion ; dans la forme que Laravel crée seul, `migrations.id` est un `serial` sans identité (`migrate:install`, et de nouveau après `migrate:fresh`), contre section 2, « Clés et unicités », et `password_reset_tokens` a sa clé sur `email`, que section 2, « Clés et unicités » ne compte pas parmi les clés texte, et un `created_at` sans fuseau et nul, contre section 2, « Colonnes et contraintes ». Recommandation : commun/outillage écrit la forme de `migrations` et la façon de la créer avant que Laravel ne la crée seul ; acces/connexion écrit celle de `password_reset_tokens` : `id bigint GENERATED ALWAYS AS IDENTITY`, `email` dans une unicité, `created_at` en `timestamptz(0) NOT NULL` sans heure par défaut, ses textes à longueur nommée (section 2, « Colonnes et contraintes ») ; V01 les excepte (liste Technique de `ReglesDIsolation`), V08 et V09 refusent leur forme de Laravel (essai du socle, section 9). Option (a), appliquée en attendant : ainsi (annexe 3, V01 et V09).
19. Question : « clés primaires de cahier/2 » : section 2, « Clés et unicités » veut pour clé primaire `id bigint GENERATED ALWAYS AS IDENTITY`, hors les quatre clés texte de Laravel, et section 2, « Clés et unicités » ne laisse son `id uuid` qu'à `notifications` ; cahier/2 donne pourtant à 23 tables qui se créent une clé composée, une clé texte ou une clé sur une autre colonne, que V09 refuse (« clé primaire hors de la seule colonne id ») : etablissement/equipe-de-l-etablissement, `autorisations_affectations` et `referentiel_autorisations_etablissement` ; etablissement/les-caisses, `clotures_caisse_personnelles_factures`, `clotures_caisse_personnelles_paiements` et `clotures_caisse_personnelles_rachats` ; etablissement/caisse-securisee, `traces_evenements` ; societe/comptes, `autorisations_societe` et `referentiel_autorisations_societe` ; societe/cabinet-comptable, `autorisations_cabinet`, `etablissements_cabinet`, `partages_dossier`, `referentiel_autorisations_cabinet` et `referentiel_partages_dossier` ; societe/grand-livre-et-balance, `pcg_comptes` ; societe/parametres-fiscaux, `taux_tva_territoires` ; cabinet/conseil-et-is, `cases_formulaires`, `correspondances_liasse` et `formulaires_fiscaux` ; commun/emails-audit-et-fichiers, `traces_audit` ; commun/veille-et-mises-a-jour, `versions_des_regles` ; editeur/attestations, `modeles_attestation_editeur` ; editeur/journal-de-l-editeur, `tetes_journal_editeur` ; site-public/sous-traitance, `sous_traitants_ulterieurs` (`conventions_collectives` et `parametres_paie`, retirées du découpage, ne se créent pas). Recommandation : la règle prime ; chaque partie propriétaire donne à sa table `id bigint GENERATED ALWAYS AS IDENTITY` pour clé primaire et fait de la clé du cahier une unicité nommée, précédée de `societe_id` ou `etablissement_id` pour une table d'une société ou d'un établissement (section 2, « Clés et unicités »). Option (a), appliquée en attendant : ainsi ; l'essai du socle le fait déjà pour `autorisations_cabinet` et `etablissements_cabinet`.
20. Question : « `sessions_editeur` » : cahier/2 range au niveau Technique (section 2, « Niveaux ») `sessions_editeur`, la table des sessions que Laravel écrit pour la garde `editeur` (editeur/connexion, L84), avec l'`id` texte que Laravel donne et relit, qui ne peut pas devenir un `bigint` ; section 2, « Clés et unicités » ne la compte pas parmi les clés texte, et V09 la refuserait (« id hors bigint »). Recommandation : l'ajouter à `sessions`, `cache`, `cache_locks` et `job_batches` dans section 2, « Clés et unicités » ; le découpage l'ajoute alors aux `tables_techniques`, et editeur/connexion l'inscrit dans `ReglesDIsolation` parmi les tables Technique, que V01 reçoit, et parmi les clés texte, que V09 reçoit. Option (a), appliquée en attendant : editeur/connexion écrit sa fiche sous la forme de `sessions` (annexe 1) et renvoie à ce point ; V01, V09, l'essai du socle et l'annexe 3 restent tels quels : la table ne naît qu'en L84, et la réponse est attendue avant ce lot.
