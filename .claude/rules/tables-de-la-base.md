---
paths:
  - "app/**"
  - "config/database.php"
  - "database/**"
  - "tests/**"
---
# Tables de la base

Suite de « Développement » (`developpement.md`). Décisions de l'éditeur sur les tables de la base : comment chacune se crée, ses clés, ses unicités, ses contraintes, ses index, sa sécurité et les droits de PILIQI sur elle. Elles s'appliquent à toutes les tables ; une nouvelle décision de ce thème s'écrit ici, à la place de celle qu'elle change.

## Le plan de chaque table

- Chaque table est décrite en entier dans le fichier de sa partie (`organisation-du-travail.md`, « Plan de PILIQI par partie ») : comment la créer, ses colonnes, ses clés, ses unicités, ses contraintes, ses index, sa sécurité et ses droits. Le code la crée telle quelle, sans rien inventer.
- Le plan part des tables qui existent déjà dans PILIQI : les migrations du code (`database/migrations`) et les tables du cahier de la base (`cahier/2`). Chacune y est gardée, changée (ce qui change est dit), nouvelle (sa source est citée) ou retirée (pourquoi). Là où une table du cahier contredit ces règles, la règle prime (`nouveau-piliqi.md`).
- La fiche de création d'une table dit, dans cet ordre (précisée par Claude) :
  - son nom, son niveau, sa partie propriétaire, la migration existante qu'elle reprend ou « nouvelle », et son rang de création ;
  - chaque colonne : nom, type PostgreSQL, nul ou non, défaut, contrainte de contrôle, sens, règle qui la fixe, et si un formulaire la remplit ou si seule une action l'écrit ;
  - sa clé primaire, son uuid, ses unicités, ses clés étrangères composées ;
  - ses contraintes de contrôle et ses déclencheurs, chacun nommé avec ce qu'il refuse ;
  - ses index, chacun avec ses colonnes, sa sorte (B-tree, partiel, trigrammes) et l'écran, la recherche ou la clé qui le justifie ;
  - ses politiques de sécurité au niveau des lignes et les droits du rôle de PILIQI sur elle ;
  - ce qui ne change plus après l'enregistrement, sa conservation et ses effacements ;
  - son modèle, son trait d'isolation, ses contrôles de `app:verifier-isolation` (requêtes SQL qui doivent rendre zéro ligne) et ses tests.
- Chaque nom de contrainte, d'index, de déclencheur et de politique est donné par la fiche et tient en 63 octets, la limite de PostgreSQL (décision de Claude).

## Niveaux

- Chaque table a un niveau, et un seul (précisée par Claude) :
  - Site : référentiel public commun (`outillage.md`), sans société ni sécurité au niveau des lignes ; le rôle de PILIQI n'y a que la lecture, plus l'ajout si une commande de l'éditeur l'écrit ;
  - Éditeur : table de l'espace de l'éditeur, sans société en propre ; sécurité au niveau des lignes activée et forcée, ouverte au seul contexte de cet espace ; une société s'y cite par sa clé ; `app:verifier-isolation` les compte à part ;
  - Technique : table du cadre Laravel (files, sessions, cache), sans société ni sécurité au niveau des lignes ; une charge de tâche n'y porte aucune donnée d'une personne, seulement des uuid et des `id` ; le rôle de PILIQI y lit, ajoute, modifie et supprime ; Laravel les vide à leur terme, `failed_jobs` 30 jours après l'échec (`conservation-et-effacements.md`) ;
  - Racine : `societes` ;
  - Société : `societe_id` jamais nul, modèle `BelongsToSociete`, filtré par `SocieteScope` ;
  - Établissement : `etablissement_id` et `societe_id` jamais nuls, tenus par la clé (societe_id, etablissement_id) → etablissements (societe_id, id) ; modèle `BelongsToEtablissement`, filtré par `EtablissementScope` ;
  - Lien : table de la société cliente, avec son `societe_id` et `lien_id`, et `cabinet_id` quand le cabinet y écrit ;
  - Lien et établissement : la même, avec `etablissement_id`, lue seulement dans les établissements que le lien ou la déclaration ouvre ;
  - Cabinet : table de société dont la société est le cabinet ; elle porte `type_societe`, fixé à 'cabinet' par une contrainte nommée, et la clé (societe_id, type_societe) → societes (id, type), qui refuse sa ligne dans une société qui n'est pas un cabinet.
- Aucune table n'est sans portée : une table de lignes porte sa société, et son établissement pour une donnée d'un établissement, avec sa sécurité au niveau des lignes.

## Clés et unicités

- Clé primaire : `id bigint GENERATED ALWAYS AS IDENTITY`, jamais `bigserial`, qui demanderait au rôle de PILIQI un droit sur sa séquence (décision de Claude).
- Une table d'une société porte l'unicité (societe_id, id), et toute référence vers une table de la même société est une clé composée (societe_id, x_id) → (societe_id, id), un fournisseur compris, même depuis une table d'un établissement.
- Une table d'un établissement porte l'unicité (etablissement_id, id), et toute référence vers une table d'un établissement est une clé composée (etablissement_id, x_id) → (etablissement_id, id).
- Une table d'un dossier du cabinet vise ses voisines du même dossier par (societe_id, dossier_id, x_id) → (societe_id, dossier_id, id) (`isolation-et-lectures.md`).
- Une table d'un lien suit `isolation-et-lectures.md` (« Une ligne qui cite deux sociétés ») : `liens_cabinet` porte les unicités (societe_id, id, cabinet_id) et (cabinet_id, id, societe_id) ; une ligne de la société cliente vise son lien par (societe_id, lien_id) → liens_cabinet (societe_id, id) et, quand le cabinet l'écrit, par (societe_id, lien_id, cabinet_id) → liens_cabinet (societe_id, id, cabinet_id), son auteur par (cabinet_id, user_id) → users (societe_id, id) ; une ligne d'un établissement du client s'y vise par (societe_id, etablissement_id) → etablissements (societe_id, id), puis (etablissement_id, x_id).
- Aucune table du cabinet n'a de clé vers une table d'un établissement : une ligne du cabinet que le client écrit porte `client_societe_id`, vise son lien par (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id) et son auteur par (client_societe_id, user_id) → users (societe_id, id).
- Dans une clé composée, une colonne de portée qui peut être nulle (`cabinet_id`, `client_societe_id`) a une contrainte nommée qui l'exige dès que la colonne visée est remplie : PostgreSQL ne vérifie pas une clé dont une colonne est nulle (décision de Claude).
- Une clé simple vers `users` n'est permise que gardée par un déclencheur nommé qui refuse tout compte d'une autre société.
- PostgreSQL n'applique pas la sécurité au niveau des lignes quand il vérifie une clé étrangère : seule la clé composée empêche une ligne de viser une ligne d'un autre établissement ou d'une autre société.
- Rien ne disparaît : toutes les clés sont en `ON DELETE RESTRICT`, aucune en cascade. Une action qui supprime un brouillon supprime ses lignes, puis le brouillon, dans la même transaction. Seuls s'effacent les éléments de la liste fermée de `conservation-et-effacements.md`.
- Pas de lien polymorphe (`morphs`) : une colonne par sorte de ligne visée, chacune avec sa clé composée, et une contrainte qui en exige une seule. Seule `notifications`, table de Laravel, garde `notifiable_type`, fixé à 'utilisateur' par une contrainte nommée, et vise son compte par (societe_id, notifiable_id) → users (societe_id, id) (décision de Claude).
- Les unicités métier sont limitées à l'établissement ou à la société ; celles voulues dans tout le logiciel sont celles de `isolation-et-lectures.md`.
- Chaque ligne qu'un écran, une adresse, un geste, un fichier ou un message désigne a une colonne `uuid` (précisée par Claude) :
  - type `uuid`, `NOT NULL DEFAULT uuidv7()`, rangée dans le temps, qui donne des index plus petits et plus rapides ; le modèle la remplit avant l'écriture par `HasUuids`, `uniqueIds()` rendant `['uuid']` ; elle n'est jamais reçue d'un formulaire ;
  - son unicité est (etablissement_id, uuid) ou (societe_id, uuid), (uuid) pour une table sans société ; une table lue par un lien secret avant tout contexte a en plus un index (uuid), lu par sa fonction ;
  - un uuid mal formé rend « Page introuvable. » (404), sans requête ;
  - PILIQI route par l'uuid ; `id` et chaque colonne `*_id` sont dans `$hidden`.
- Le secret d'un lien, d'un témoin ou d'un jeton d'une table d'une société ou d'un établissement ne porte aucune unicité, ni son empreinte, et se compare à son empreinte en temps constant ; seule une table d'aucune société garde l'unicité de son jeton.
- L'identifiant de connexion a une contrainte `UNIQUE` et un contrôle « exactement 8 chiffres ». Un compte ne se supprime jamais : à l'effacement de sa société, il se vide (`donnees-personnelles.md`), son identifiant restant, jamais redonné. Au tirage, PILIQI écrit par `INSERT … ON CONFLICT (identifiant) DO NOTHING` et tire un autre numéro tant qu'aucune ligne n'est écrite, sans erreur à l'écran (précisée par Claude).
- L'adresse de connexion d'un propriétaire a une unicité partielle (`CREATE UNIQUE INDEX … WHERE`) des seuls propriétaires, et la base ne l'accepte qu'en minuscules, sans espaces.
- Aucun écran ne dit à un tiers qu'un identifiant ou une adresse existe déjà (`isolation-et-lectures.md`).

## Colonnes et contraintes

- Types (précisée par Claude) :
  - montants : `bigint` en centimes entiers ;
  - coût moyen et coût unitaire du stock : `bigint` en dix-millièmes d'euro ;
  - taux de TVA, remises et escomptes : `smallint` en centièmes de point (2000 = 20 %) ;
  - autres parts et pourcentages : `integer` dans l'unité entière que dit la fiche, jamais `numeric` ni `float` ;
  - quantités : `integer`, entières ; durées : `integer` en minutes ; poids : `integer` en centigrammes ;
  - instants, `created_at` et `updated_at` compris : `timestamptz`, en UTC (`timestampsTz()`, jamais `timestamps()`, qui crée un instant sans fuseau) ; jour du calendrier d'un établissement : `date` ;
  - textes : `text`, avec une contrainte nommée de longueur ; états, sortes et modes : `text`, avec leur liste dans une contrainte nommée ;
  - empreintes SHA-256 : `char(64)` en hexadécimal ; empreinte d'un mot de passe : `text` ;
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

## Index

- Chaque index d'une table d'un établissement commence par l'établissement, puis les filtres, puis le tri, par exemple factures (établissement, statut, date, id) ; d'une table d'une société, par la société. Seuls font exception, chacun nommé par la fiche : les unicités voulues dans tout le logiciel, l'index (uuid) d'une table lue par un lien secret et l'index d'une tâche qui parcourt toutes les sociétés, lu par sa seule fonction.
- Chaque clé étrangère a son index, sauf si un autre index commence par ses colonnes : PostgreSQL ne le crée pas tout seul.
- Toutes les pages s'affichent vite : chaque liste, chaque tri proposé, chaque filtre, chaque recherche, chaque compteur et chaque fiche ouverte de chaque écran (factures, devis, clients, produits, et tous les autres, de chaque espace) se lit par un index, dans l'ordre de l'index, sans jamais lire toute une table ni trier en mémoire ; la fiche de chaque table nomme, pour chaque écran qui la lit, l'index qu'il utilise (`vitesse-et-tables-de-totaux.md`).
- Les listes à statut (factures dues, brouillons, lignes en attente) ont un index partiel des seules lignes de ce statut.
- La liste « mes ventes » a l'index (établissement, vendeur, date).
- Sous la sécurité au niveau des lignes, un index ne sert qu'aux conditions `=`, `<`, `>`, `BETWEEN` et `IN` sur des colonnes : `LIKE`, `ILIKE`, `lower()`, `sans_casse_ni_accents()`, les opérateurs JSON et la recherche plein texte n'en utilisent aucun, car PostgreSQL ne les juge pas étanches (décision de Claude). Donc :
  - une recherche sans casse ni accents (nom, numéro, référence) lit une colonne générée stockée (`GENERATED ALWAYS AS (sans_casse_ni_accents(nom)) STORED`, `COLLATE "C"`), par égalité, ou par bornes pour un début de mot, sur un index B-tree (établissement ou société, colonne) ;
  - une recherche « contient », à partir de 3 caractères, passe par la fonction de la base faite pour elle, qui prend l'établissement ou la société dans le contexte, jamais dans ses paramètres, lit seule l'index par trigrammes (`pg_trgm`, l'établissement ou la société en tête par `btree_gin`) et rend des `id`, relus sous la sécurité au niveau des lignes.
- Le journal d'audit et le journal des événements se lisent sur un index B-tree (société ou établissement, instant) ; la tâche d'effacement les lit par sa fonction.
- Une longue liste avance « après la dernière ligne vue », jamais par un décalage qui relit les pages d'avant ; son nombre total se lit dans une table de totaux ou se compte sur un index. Là où l'écran accepté montre des numéros de page, l'écran prime.
- Chaque requête d'une page pose `statement_timeout` à 5 secondes, avec `lock_timeout` et `idle_in_transaction_session_timeout` aux valeurs de la configuration : au-delà, la base l'arrête, et les autres utilisateurs ne sont jamais bloqués ; une tâche pose la limite que dit sa fiche (précisée par Claude).
- Preuve dans la CI :
  - un test « vitesse » remplit une base de grande taille (un million de documents, dont 300 000 dans un seul établissement) ;
  - sous le rôle de PILIQI, avec un contexte posé, il vérifie, pour chaque écran de chaque partie, que chaque liste, tri, filtre, recherche et compteur utilise un index et répond en moins de 50 millisecondes.
- En production, toute requête lente prévient l'éditeur.
- Pas de découpage des tables par année (partitionnement) avant des dizaines de millions de lignes.

## Sécurité au niveau des lignes

- Troisième barrière, après le filtre de Laravel et les clés composées : PostgreSQL refuse de montrer ou d'écrire une ligne d'un autre établissement ou d'une autre société, même à une requête que le code n'a pas filtrée.
- Chaque table d'un établissement, d'une société, d'un lien, du cabinet et de l'éditeur, et `societes`, a la sécurité au niveau des lignes activée et forcée (`ENABLE` et `FORCE ROW LEVEL SECURITY`), dans sa migration de création, avec (précisée par Claude) :
  - une politique de lecture (`FOR SELECT`) sur les établissements, ou la société, lisibles du contexte ;
  - des politiques d'écriture (`FOR INSERT`, `FOR UPDATE`, `FOR DELETE`, `USING` et `WITH CHECK`) sur les établissements, ou la société, où écrire ; une politique sans `FOR` vaudrait pour la lecture comme pour l'écriture, et n'est jamais permise.
- Les politiques de chaque niveau (Établissement, Société, Lien, Lien et établissement, Cabinet, Éditeur, `societes`) ont un modèle unique, écrit dans le fichier commun de la base du plan, que chaque fiche reprend sans le changer (décision de Claude).
- Le contexte de la connexion :
  - au début de chaque page, appel Livewire, téléchargement, tâche en file, commande et tâche planifiée, PILIQI dit à la base la société active, l'établissement actif, les établissements lisibles, les établissements où écrire et, dans l'espace d'un cabinet, ses liens actifs et leurs sociétés clientes ;
  - dans le panneau d'un établissement, les deux listes ne contiennent que lui ; dans l'espace de la société, elles couvrent la portée du compte ;
  - un compte du cabinet ou de l'expert-comptable déclaré n'a aucun établissement où écrire : seules les actions que nomme `isolation-cabinets.md` écrivent chez le client, depuis son contexte ;
  - à la fin, PILIQI efface le contexte, même après une erreur ;
  - sans contexte, la base ne rend aucune ligne ;
  - une politique lit le contexte par `NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint`, jamais par `current_setting(…)::bigint`, qui plante quand la valeur est vide.
- Façon de poser le contexte (décision de Claude) :
  - le contexte d'une requête se pose par `set_config(…, false)` hors de toute transaction, avant l'authentification, se repose à chaque reconnexion à la base (événement `ConnectionEstablished`) et se retire par `RESET` à la fin ;
  - un geste qui écrit dans une autre société ou un autre établissement change le contexte dans sa transaction par `set_config(…, true)`, qui revient de lui-même à celui de la requête à la fin de la transaction, même annulée ; jamais `set_config(…, false)` dans une transaction, dont l'annulation remettrait le contexte d'avant ;
  - en file, le contexte voyage dans la charge de la tâche (`Queue::createPayloadUsing`) ; il se pose à `JobProcessing`, avant que Laravel relise les modèles de la tâche, et s'efface à `JobProcessed`, `JobFailed` et `JobExceptionOccurred` ;
  - aucune connexion n'est partagée entre deux pages par un regroupeur de connexions en mode transaction ;
  - un test prouve que deux pages de deux sociétés sur la même connexion ne se voient jamais.
- Une lecture permise hors de l'établissement ou de la société (`isolation-et-lectures.md`, `isolation-cabinets.md`, `isolation-espace-de-la-societe.md`) passe par une fonction de la base faite pour elle, nommée d'après sa règle et testée (décision de Claude) :
  - `SECURITY DEFINER`, propriété du rôle des migrations, avec `SET search_path = pg_catalog, public, pg_temp` et des noms qualifiés ;
  - elle lit par une politique `FOR SELECT TO <rôle des migrations> USING (true)` posée sur chaque table qu'elle lit, et filtre elle-même ses lignes et ses colonnes ;
  - jamais par une politique de plus pour le rôle de PILIQI, qui s'ajouterait à toutes ses requêtes sur la table, ni en coupant la sécurité au niveau des lignes.
- Passent de même par une fonction : le compte que désigne un identifiant ou une session avant le contexte, la création d'une société, le contrôle d'une unicité voulue dans tout le logiciel, et la liste des sociétés ou des établissements qu'une tâche doit traiter ; la tâche pose ensuite le contexte de chacun, un à la fois (décision de Claude).
- La sécurité au niveau des lignes se pose de la même façon pour toutes les tables, jamais dans les déclencheurs des documents émis.
- Le contrôle de chaque nuit (`app:verifier-isolation`) vérifie (précisée par Claude) :
  - que chaque table qui doit l'avoir a sa sécurité au niveau des lignes activée et forcée, avec ses politiques, et aucune politique sans `FOR` ;
  - que le rôle de PILIQI n'est ni propriétaire, ni superutilisateur, ni `BYPASSRLS` ;
  - que `PUBLIC` n'a le droit d'exécuter aucune fonction `SECURITY DEFINER`.

## Rôles et droits de la base

- Trois rôles PostgreSQL (rôles fixés par l'éditeur, création précisée par Claude) :
  - celui des migrations, propriétaire des tables et des fonctions ;
  - celui de PILIQI, qui n'est pas propriétaire et n'a jamais `BYPASSRLS` ;
  - celui du contrôle de l'isolation, en lecture seule (`SELECT` seulement, `BYPASSRLS`), utilisé par cette seule commande, qui écrit son alerte par la connexion de PILIQI, et par la sauvegarde logique (`pg_dump`), jamais par une page ni par une tâche qui écrit.
- Les trois rôles se créent par le script d'installation de la base, le même en développement, en CI et en production (décision de Claude).
- Le rôle de PILIQI ne peut ni créer, ni modifier, ni supprimer une table, ni la vider d'un coup (`TRUNCATE`).
- Le rôle de PILIQI n'a la suppression que sur les tables dont la fiche dit ce qui s'y supprime : brouillons et leurs lignes, tables techniques (décision de Claude).
- Le journal d'audit, le journal des événements, le registre signé de la caisse et toute table que ses règles disent « en ajout seul » n'accordent au rôle de PILIQI que la lecture et l'ajout, ni modification ni suppression, même par erreur du code.
- Verrous (décision de Claude) :
  - verrouiller une ligne (`FOR UPDATE`, `FOR SHARE`) demande le droit de la modifier : une table en ajout seul ne se verrouille jamais, sa chaîne se verrouille sur une ligne de tête, dans une table à part que sa fiche nomme ;
  - une ligne de sa propre portée qu'un geste verrouille passe la politique de modification du compte, et le rôle de PILIQI a le droit de modifier sa table ;
  - une ligne d'une autre portée qu'un geste doit verrouiller (la ligne du lien, `isolation-et-lectures.md`) se verrouille par une fonction de la base faite pour cela, qui vérifie l'état et le droit du compte.
- Chaque fonction de la base : `REVOKE EXECUTE … FROM PUBLIC`, puis le droit de l'exécuter au seul rôle qui l'appelle (décision de Claude).
- Un effacement de la liste fermée dans une table en ajout seul ou figée passe par une fonction de la base faite pour lui (décision de Claude) :
  - `SECURITY DEFINER`, propriété du rôle des migrations, `SET search_path = pg_catalog, public, pg_temp`, des noms qualifiés, le droit de l'exécuter donné au seul rôle de PILIQI ;
  - elle vérifie elle-même l'échéance et le contexte, et n'efface que ce que la liste permet, par une politique `FOR UPDATE` ou `FOR DELETE` du rôle des migrations limitée au contexte ;
  - le déclencheur qui fige la table laisse passer cette seule fonction (`current_user` est le rôle des migrations), jamais un réglage de la connexion ;
  - dans une table chaînée, la ligne effacée garde son rang et son empreinte, et la chaîne reste vérifiable.
- Les procédures de l'éditeur (`editeur:*`) posent le contexte d'une société à la fois.

## Déclencheurs

- Ce que les règles disent figé après l'enregistrement est gardé par un déclencheur nommé, qui refuse sa modification et sa suppression.
- Chaque fonction se crée par `CREATE OR REPLACE FUNCTION`, chaque extension par `CREATE EXTENSION IF NOT EXISTS` : `migrate:fresh` ne retire que les tables (décision de Claude).
- Une fonction de déclencheur commune à plusieurs tables naît dans les premières migrations, et seule sa migration la retire ; le `down()` d'une table ne retire que ses déclencheurs et ses fonctions propres.

## Création des tables

- Chaque table est créée par sa migration de création (`developpement.md`), qui fait dans cet ordre : la table et ses colonnes, ses contraintes, ses clés, ses index, sa sécurité au niveau des lignes et ses politiques, les droits du rôle de PILIQI, ses déclencheurs ; `down()` défait tout.
- Ordre de création (décision de Claude) :
  - une table se crée après les tables que ses clés visent ;
  - dans un cycle de clés (deux tables ou plus qui se visent en boucle), la dernière table créée du cycle ajoute, dans sa migration, les clés des tables du cycle déjà créées vers elle, et les retire dans son `down()` : c'est la seule migration qui touche une autre table ;
  - la fiche dit, pour chaque clé d'un cycle, si sa colonne est nulle ou si la clé est `DEFERRABLE INITIALLY DEFERRED`.
- Les premières migrations créent les extensions (`pg_trgm`, `btree_gin`), le fuseau par défaut, les fonctions des recherches, celles du contexte de la sécurité au niveau des lignes et les fonctions de déclencheur communes.
- Le lot qui crée ou change une table tient à jour `app:verifier-isolation` et les tests de la table.

## Tests de chaque table

- Les tests, la CI et le poste de l'éditeur se connectent avec le rôle de PILIQI ; les migrations passent par une connexion à part, au rôle des migrations, et le contrôle de la nuit par la sienne (décision de Claude).
- Les fabriques écrivent dans le contexte de la ligne qu'elles créent ; aucun test ne coupe la sécurité au niveau des lignes ni n'écrit par un rôle qui la contourne. Un test qui ouvre une seconde connexion (groupe `concurrence`) enregistre ses données hors de la transaction du test, et la base se remet à zéro après lui par la connexion des migrations.
- Chaque contrainte refuse ce qu'elle doit refuser : unicité (aussi en accès simultanés, groupe `concurrence`), clé composée vers une ligne d'un autre établissement ou d'une autre société, contrôle, déclencheur.
- Sécurité au niveau des lignes :
  - sans contexte, aucune ligne ;
  - avec l'établissement A, jamais une ligne de B ;
  - une écriture dans B est refusée ;
  - un compte du cabinet ou de l'expert-comptable déclaré ne peut écrire dans aucune table d'un établissement de son client ;
  - chaque lecture permise hors portée rend ce qu'elle permet et rien de plus ;
  - une table nouvelle sans sécurité au niveau des lignes fait échouer un test.
- Droits : le rôle de PILIQI ne peut ni modifier ni supprimer une ligne d'une table en ajout seul, ni créer, modifier, vider ou supprimer une table.
- Chaque liste, tri, filtre, recherche et compteur de chaque écran utilise son index (test « vitesse »).

## Modèles

- Une écriture ne reçoit que les champs validés : `FormRequest` et `validated()` pour les adresses, schéma du formulaire dans Filament ; jamais `$request->all()`.
- Chaque modèle liste ses champs permis (`$fillable`), jamais « tout permis ». La société, l'établissement, le rôle, le propriétaire, le statut, le numéro, l'uuid et les montants enregistrés ne sont jamais remplissables : seule l'action qui en a le droit les écrit.
- En développement et en test, Laravel est en mode strict : un champ ignoré ou un oubli lève une erreur.
- Livewire : une propriété publique ne garde jamais un modèle, une collection de modèles ni un `id`, que Livewire enverrait au navigateur, seulement un uuid verrouillé (`#[Locked]`) ; toute autre valeur gardée dans la page (montant) est aussi verrouillée ; chaque geste relit la fiche par son uuid dans sa portée et revérifie les droits (précisée par Claude).
- Filament désigne chaque ligne, action et sélection par son uuid (`getTableRecordKey`, `resolveTableRecord`), jamais par son `id` (décision de Claude).
- Un test lit le HTML de chaque écran et refuse tout `id` interne.
- La CI refuse ces formes interdites.
