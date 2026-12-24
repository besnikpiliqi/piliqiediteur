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
  - ses politiques de sécurité au niveau des lignes, rôle par rôle, les fonctions de la base qui la lisent, la verrouillent ou l'effacent hors contexte, et les droits des trois rôles sur elle ;
  - ce qui ne change plus après l'enregistrement, sa conservation et ses effacements ;
  - son modèle, son trait d'isolation, ses contrôles de `app:verifier-isolation` (requêtes SQL qui doivent rendre zéro ligne) et ses tests.
- Chaque nom de contrainte, d'index, de déclencheur et de politique est donné par la fiche et tient en 63 octets, la limite de PostgreSQL (décision de Claude).

## Niveaux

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

## Clés et unicités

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

## Colonnes et contraintes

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

## Index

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

## Sécurité au niveau des lignes

- Troisième barrière, après le filtre de Laravel et les clés composées : PostgreSQL refuse de montrer ou d'écrire une ligne d'un autre établissement ou d'une autre société, même à une requête que le code n'a pas filtrée.
- Chaque table de tous les niveaux, hors Site et Technique, a la sécurité au niveau des lignes activée et forcée (`ENABLE` et `FORCE ROW LEVEL SECURITY`), dans sa migration de création, avec (précisée par Claude) :
  - une politique de lecture (`FOR SELECT`) sur les établissements, ou la société, lisibles du contexte ;
  - des politiques d'écriture (`FOR INSERT`, `FOR UPDATE`, `FOR DELETE`, `USING` et `WITH CHECK`) sur les établissements, ou la société, où écrire ; une politique sans `FOR` vaudrait pour la lecture comme pour l'écriture, et n'est jamais permise ;
  - chaque politique nomme son rôle (`TO` le rôle de PILIQI, ou le rôle des migrations pour ses fonctions).
- Les politiques de chaque niveau ont un modèle unique, écrit dans le fichier commun de la base du plan, que chaque fiche reprend sans le changer ; s'y ajoutent seulement les politiques du rôle des migrations que demandent les fonctions qui lisent, verrouillent, créent ou effacent dans la table, chacune nommée par la fiche (décision de Claude).
- Le contexte de la connexion :
  - au début de chaque page, appel Livewire, téléchargement, tâche en file, commande et tâche planifiée, PILIQI dit à la base la société active, l'établissement actif, les établissements lisibles, les établissements où écrire, toujours aussi lisibles (Eloquent écrit par `INSERT … RETURNING`, que la politique de lecture doit laisser passer), et, dans l'espace d'un cabinet, ses liens actifs et leurs sociétés clientes ;
  - dans le panneau d'un établissement, les deux listes ne contiennent que lui ; dans l'espace de la société, elles couvrent la portée du compte ;
  - un compte du cabinet ou de l'expert-comptable déclaré n'a aucun établissement où écrire : seules les actions que nomme `isolation-cabinets.md` écrivent chez le client, depuis son contexte ;
  - à la fin, PILIQI efface le contexte, même après une erreur ; sans contexte, la base ne rend aucune ligne ;
  - une politique lit une valeur par `NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint`, une liste par `= ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_lisibles', true), ''), ',')::bigint[])`, jamais par `current_setting(…)::bigint`, qui plante quand la valeur est vide.
- Une modification ou une suppression que la politique refuse touche zéro ligne, sans erreur (`save()` rend `true`) : l'action relit sa fiche dans sa portée avant d'écrire, et le test d'une écriture refusée vérifie que la ligne n'a pas changé.
- Façon de poser le contexte (décision de Claude) :
  - le contexte d'une requête se pose par `set_config(…, false)` hors de toute transaction, avant l'authentification, se repose à chaque reconnexion à la base (événement `ConnectionEstablished`) et se retire par `RESET piliqi.…`, réglage par réglage, jamais `RESET ALL`, qui remettrait le fuseau, le chemin de recherche et les délais ; la base n'a pas de connexion de lecture séparée, où le contexte ne serait pas posé ;
  - un geste qui écrit dans une autre société ou un autre établissement change le contexte dans sa transaction par `set_config(…, true)` et remet lui-même, dans un `finally` de cette transaction, les valeurs lues avant : dans une transaction imbriquée (point de sauvegarde, toujours le cas dans un test), la fin de la sienne ne remet rien ; jamais `set_config(…, false)` dans une transaction, dont l'annulation remettrait le contexte d'avant ;
  - en file, le contexte voyage dans la charge de la tâche (`Queue::createPayloadUsing`) ; il se pose à `JobProcessing`, avant que Laravel relise les modèles de la tâche, en gardant celui d'avant, que remet `JobAttempted`, dernier événement de la tâche : vide dans un travailleur, celui de la page pour une tâche `sync` ; une tâche lancée avant tout contexte (entrée « Connexion », avis d'un prestataire) porte dans sa charge la société et l'établissement où elle écrit, trouvés par la fonction qui désigne le compte ;
  - aucune connexion n'est partagée entre deux pages par un regroupeur de connexions en mode transaction ;
  - un test prouve que deux pages de deux sociétés sur la même connexion ne se voient jamais.
- Une lecture permise qui sort des établissements lisibles du contexte ou de sa société (`isolation-et-lectures.md`, `isolation-cabinets.md`, `isolation-espace-de-la-societe.md`) passe par une fonction de la base faite pour elle, nommée d'après sa règle et testée ; une lecture de l'espace de la société limitée aux établissements lisibles du compte est une requête ordinaire, filtrée par la société et soumise à la sécurité au niveau des lignes (décision de Claude). Une telle fonction :
  - est `SECURITY DEFINER`, propriété du rôle des migrations, avec `SET search_path = pg_catalog, public, pg_temp` et des noms qualifiés ;
  - filtre elle-même ses lignes et ses colonnes ;
  - n'est jamais remplacée par une politique de plus pour le rôle de PILIQI, qui s'ajouterait à toutes ses requêtes sur la table, ni par une sécurité coupée.
- Sous la sécurité forcée, chaque fonction du rôle des migrations a, sur chaque table qu'elle touche, une politique de ce rôle pour chaque commande qu'elle fait, limitée aux lignes que sa règle permet : `FOR SELECT` pour lire, et aussi pour un `UPDATE` ou un `DELETE` par `WHERE` ; `FOR SELECT` et `FOR UPDATE` (`WITH CHECK (false)` si elle n'écrit pas) pour verrouiller ; `FOR INSERT` pour créer ; sans elles, PostgreSQL ne rend, ne verrouille ni ne change aucune ligne, sans erreur (décision de Claude).
- Passent de même par une fonction (décision de Claude) :
  - le compte que désigne un identifiant ou une session avant le contexte, et ce qui fait son contexte (société, établissements lisibles et où écrire, liens actifs) ;
  - la création d'une société ; le contrôle d'une unicité voulue dans tout le logiciel ;
  - la liste des sociétés ou des établissements qu'une tâche doit traiter, la tâche posant ensuite le contexte de chacun, un à la fois ;
  - les lectures de l'espace de l'éditeur hors d'une ouverture (recherche d'une société, sa fiche, statistiques, onglet « Commissions » de « Factures de PILIQI »), chacune ne rendant que les colonnes et les nombres que permet `administration-de-l-editeur.md` ;
  - une ligne d'une table de l'éditeur née hors de son espace (demande de récupération ou de transfert forcé, opposition, demande d'ouverture, choix du départ, alerte), qu'elle seule écrit, ne rendant que son uuid, et, pour une alerte de la commission d'un paiement en ligne, celui de l'alerte de même nature et de même référence qui existe déjà, ouverte ou fermée, la même fonction fermant l'alerte d'un trop retenu dans la transaction qui fait passer son en-tête à « rendu », et seulement l'alerte de cette nature dont la référence est l'uuid d'un en-tête de la société du contexte, lu par elle dans la transaction, sous son verrou, à l'état « rendu », et refusant toute autre fermeture, refus testé pour l'en-tête d'une autre société et pour un en-tête qui n'est pas « rendu » ; cette fermeture ne se demande que pour un en-tête qui a son entrée, un en-tête sans entrée passant à « rendu » sans elle ni refus, testé ; en concurrence (groupe `concurrence`), deux notes du même en-tête approuvées en même temps, la note qui dépasse le reste refusée, ou une note et un remboursement de PILIQI noté qui soldent ensemble le reste, ferment son entrée une seule fois, sans interblocage ; un `fr_` de PILIQI pas encore noté qui dépasse le reste de son en-tête, jamais noté, a son alerte, écrite une seule fois, sa référence étant ce `fr_` (QW30-5), testé : le `fr_` d'une tentative en erreur 500, vu après le virement du reste, après une tentative qui l'a soldé ou, d'un centime au-delà du reste, après une note partielle, par la notification puis par le rapprochement, jamais noté, une seule alerte, aucune somme changée (voir « Administration de l'éditeur », « Lectures permises hors portée ») (alerte de la commission : décision de Claude, option recommandée) ; ce qu'une société lit d'une table de l'éditeur (ses ouvertures, l'état d'une procédure qui la vise), filtré par la société du contexte.
- La sécurité au niveau des lignes se pose de la même façon pour toutes les tables, jamais dans les déclencheurs des documents émis.
- Le contrôle de chaque nuit (`app:verifier-isolation`) vérifie (précisée par Claude) :
  - que chaque table qui doit l'avoir a sa sécurité au niveau des lignes activée et forcée, avec ses politiques, et aucune politique sans `FOR` ;
  - que le rôle de PILIQI n'est ni propriétaire, ni superutilisateur, ni `BYPASSRLS`, ni membre d'un autre rôle, et que le rôle des migrations n'est ni superutilisateur ni `BYPASSRLS` ;
  - que `PUBLIC` n'a le droit d'exécuter aucune fonction, droits par défaut compris (`acldefault`).

## Rôles et droits de la base

- Trois rôles PostgreSQL (rôles fixés par l'éditeur, création précisée par Claude) :
  - celui des migrations, propriétaire des tables et des fonctions ;
  - celui de PILIQI, qui n'est pas propriétaire et n'a jamais `BYPASSRLS` ;
  - celui du contrôle de l'isolation, en lecture seule (`SELECT` sur chaque table et sur sa séquence d'identité, rien d'autre ; `BYPASSRLS`), utilisé par cette seule commande, qui écrit son alerte par la connexion de PILIQI, et par la sauvegarde logique (`pg_dump`), jamais par une page ni par une tâche qui écrit.
- Les trois rôles se créent par le script d'installation de la base, le même en développement, en CI et en production (décision de Claude).
- Le rôle de PILIQI ne peut ni créer, ni modifier, ni supprimer une table, même temporaire (`REVOKE TEMPORARY ON DATABASE … FROM PUBLIC`), ni la vider d'un coup (`TRUNCATE`).
- Le rôle de PILIQI n'a la suppression que sur les tables dont la fiche dit ce qui s'y supprime : brouillons et leurs lignes, tables techniques, et chaque ligne que la liste fermée de `conservation-et-effacements.md` supprime, la fiche citant l'entrée de la liste ; une entrée qui garde la ligne la vide (décision de Claude).
- Le journal d'audit, le journal des événements, le registre signé de la caisse et toute table que ses règles disent « en ajout seul » n'accordent au rôle de PILIQI que la lecture et l'ajout, ni modification ni suppression, même par erreur du code. Une correction ou un retrait (« Retirée le », « Retiré ») s'y écrit par une ligne ajoutée qui vise la ligne d'origine, jamais par une modification (décision de Claude).
- Verrous (décision de Claude) :
  - verrouiller une ligne (`FOR UPDATE`, `FOR SHARE`) demande le droit de la modifier : une table en ajout seul ne se verrouille jamais, sa chaîne se verrouille sur une ligne de tête, dans une table à part que sa fiche nomme ;
  - une ligne de sa propre portée qu'un geste verrouille passe la politique de modification du compte, et le rôle de PILIQI a le droit de modifier sa table ;
  - une ligne d'une autre portée qu'un geste doit verrouiller (la ligne du lien, `isolation-et-lectures.md`) se verrouille par une fonction de la base faite pour cela, qui vérifie l'état et le droit du compte, avec les politiques `FOR SELECT` et `FOR UPDATE` du rôle des migrations limitées à ce qu'elle verrouille ; le verrou dure jusqu'à la fin de la transaction du geste.
- Chaque fonction de la base naît sans droit pour `PUBLIC` (`ALTER DEFAULT PRIVILEGES FOR ROLE <rôle des migrations> REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC`, puis `REVOKE` à chaque création) ; le droit de l'exécuter va au seul rôle qui l'appelle, au rôle de PILIQI pour une fonction d'une colonne générée, d'une politique ou d'une contrainte, à personne pour une fonction de déclencheur (décision de Claude).
- La tâche unique des effacements (`donnees-personnelles.md`) efface dans une table en ajout seul ou figée par une fonction de la base faite pour cette table (décision de Claude) :
  - `SECURITY DEFINER`, propriété du rôle des migrations, `SET search_path = pg_catalog, public, pg_temp`, des noms qualifiés, le droit de l'exécuter donné au seul rôle de PILIQI ;
  - elle vérifie elle-même l'échéance et le contexte, et n'efface que ce que la liste permet, par des politiques du rôle des migrations limitées au contexte : `FOR SELECT` et `FOR UPDATE` pour vider une ligne, `FOR SELECT` et `FOR DELETE` pour la supprimer ;
  - aucune autre fonction du rôle des migrations n'a de politique de modification ou de suppression sur une table figée ou en ajout seul ;
  - dans une table chaînée, chaque ligne garde à part l'empreinte de son contenu, et son empreinte de chaîne couvre l'empreinte de chaîne de la ligne d'avant et cette empreinte de contenu ; un effacement remplace le contenu sans toucher au rang ni aux deux empreintes ; la chaîne se vérifie sur toutes les lignes, le contenu sur les lignes non effacées ; aucune ligne d'une table chaînée ne se supprime.
- Un geste de l'éditeur sur une société (procédure `editeur:*`, récupération, transfert forcé, suspension) pose le contexte de cette société, une à la fois, avec tous ses établissements lisibles et où écrire, et n'écrit que les tables que sa fiche nomme ; une ouverture pose le contexte de la société avec ses établissements lisibles et aucun où écrire (décision de Claude).

## Déclencheurs

- Ce que les règles disent figé après l'enregistrement est gardé par un déclencheur nommé, qui refuse sa modification et sa suppression :
  - sa fonction est ordinaire (`SECURITY INVOKER`, jamais `SECURITY DEFINER`, qui laisserait tout passer) et laisse passer le seul rôle des migrations (`current_user`), jamais un réglage de la connexion ;
  - elle compare l'ancienne et la nouvelle ligne colonne par colonne, sans jamais une colonne générée, nulle dans la nouvelle ligne avant l'écriture (décision de Claude).
- Chaque fonction se crée par `CREATE OR REPLACE FUNCTION`, chaque extension par `CREATE EXTENSION IF NOT EXISTS` : `migrate:fresh` ne retire que les tables et ce qui en dépend ; une migration qui change la signature ou le type rendu d'une fonction retire d'abord l'ancienne (`DROP FUNCTION IF EXISTS` avec sa signature) (décision de Claude).
- Une fonction de déclencheur commune à plusieurs tables naît dans les premières migrations, et seule sa migration la retire ; le `down()` d'une table ne retire que ses déclencheurs et ses fonctions propres.

## Création des tables

- Chaque table est créée par sa migration de création (`developpement.md`), qui fait dans cet ordre : la table et ses colonnes, ses contraintes, ses clés, ses index, sa sécurité au niveau des lignes et ses politiques, les droits des rôles, ses déclencheurs ; `down()` défait tout.
- Ordre de création (décision de Claude) :
  - une table se crée après les tables que ses clés visent ;
  - dans un cycle de clés (deux tables ou plus qui se visent en boucle), la dernière table créée du cycle ajoute, dans sa migration, les clés des tables du cycle déjà créées vers elle, et les retire dans son `down()` : c'est la seule migration qui touche une autre table ;
  - la fiche dit, pour chaque clé d'un cycle, si sa colonne est nulle ou si la clé est `DEFERRABLE INITIALLY DEFERRED`.
- Les premières migrations créent les extensions (`pg_trgm`, `btree_gin`), le fuseau par défaut et les fonctions qui ne lisent aucune table (`sans_casse_ni_accents`, contexte, déclencheurs communs) ; une fonction qui lit une table naît dans la migration de cette table, ou après.
- Le lot qui crée ou change une table tient à jour `app:verifier-isolation` et les tests de la table.

## Tests de chaque table

- Les tests, la CI et le poste de l'éditeur se connectent avec le rôle de PILIQI ; les migrations passent par une connexion à part, au rôle des migrations, et le contrôle de la nuit par la sienne (décision de Claude).
- Les fabriques écrivent dans le contexte de la ligne qu'elles créent ; aucun test ne coupe la sécurité au niveau des lignes ni n'écrit par un rôle qui la contourne. Un test qui ouvre une seconde connexion (groupe `concurrence`) enregistre ses données hors de la transaction du test, et la base se remet à zéro après lui par la connexion des migrations.
- Chaque contrainte refuse ce qu'elle doit refuser : unicité (aussi en accès simultanés, groupe `concurrence`), clé composée vers une ligne d'un autre établissement ou d'une autre société, contrôle, déclencheur.
- Sécurité au niveau des lignes :
  - sans contexte, aucune ligne ;
  - avec l'établissement A, jamais une ligne de B ;
  - une écriture dans B est refusée, la ligne restant telle quelle ;
  - un compte du cabinet ou de l'expert-comptable déclaré n'écrit dans une table d'un établissement de son client que par les actions de `isolation-cabinets.md`, depuis le contexte du client ; toute autre écriture est refusée ;
  - chaque lecture permise hors portée rend ce qu'elle permet et rien de plus ;
  - après un geste qui change de contexte, validé ou annulé, dans une transaction externe, le contexte d'avant revient ;
  - une table nouvelle sans sécurité au niveau des lignes fait échouer un test.
- Fonctions : chaque effacement change les lignes attendues, et elles seules ; aucune fonction du rôle des migrations autre que celles des effacements n'écrit dans une table figée ou en ajout seul.
- Droits : le rôle de PILIQI ne peut ni modifier ni supprimer une ligne d'une table en ajout seul, ni créer, modifier, vider ou supprimer une table.
- Chaque liste, tri, filtre, recherche et compteur de chaque écran utilise son index (test « vitesse »).

## Modèles

- Une écriture ne reçoit que les champs validés : `FormRequest` et `validated()` pour les adresses, schéma du formulaire dans Filament ; jamais `$request->all()`.
- Chaque modèle liste ses champs permis (`$fillable`), jamais « tout permis ». La société, l'établissement, le rôle, le propriétaire, le statut, le numéro, l'uuid et les montants enregistrés ne sont jamais remplissables : seule l'action qui en a le droit les écrit.
- En développement et en test, Laravel est en mode strict : un champ ignoré ou un oubli lève une erreur.
- Livewire : un synthétiseur de modèle de PILIQI remplace celui de Livewire pour tout modèle et toute collection de modèles gardés dans une page : il n'envoie au navigateur que l'uuid, jamais l'`id`, et relit la fiche par cet uuid dans sa portée ; toute autre valeur gardée dans la page (uuid seul, montant) est verrouillée (`#[Locked]`) ; chaque geste revérifie les droits (décision de Claude).
- Filament désigne chaque ligne, action et sélection par son uuid, jamais par son `id` (décision de Claude) :
  - chaque ressource route par l'uuid (`$recordRouteKeyName = 'uuid'`) ;
  - `getTableRecordKey`, `resolveTableRecord` et la sélection groupée (`getSelectedTableRecords`, `getAllSelectableTableRecordKeys`, `getGroupedSelectableTableRecordKeys`) rendent et relisent l'uuid, sans quoi Filament relit la sélection par `whereKey`, qui change un uuid en entier et touche d'autres lignes ;
  - chaque option d'une sélection de relation a l'uuid pour valeur ;
  - le test de chaque action groupée vérifie les lignes touchées ;
  - ces points se revérifient dans la version de Filament que fixe le premier lot du code.
- Un test lit le HTML de chaque écran et refuse tout `id` interne.
- La CI refuse ces formes interdites.
## Tables de l'abonnement
- Abonnement (chaque case dans une table : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : le forfait et ce qu'il comprend, le plafond, la remise à l'année, chaque fonction, chaque option et la place comprise sont des lignes de tables, jamais des valeurs écrites dans le code : `tarifs_abonnement` et `tarifs_fonctions`, tables du site (ci-dessus, « Niveaux »), datées, figées et sans suppression, où seul l'éditeur ajoute un prix daté et que PILIQI lit seulement ; `tarifs_propres`, le forfait propre d'une société, `reglages_abonnement` et `fonctions_societe`, tables de la société (`BelongsToSociete`), et la place utilisée, une ligne par société dans `place_documents` (`BelongsToSociete`), mise à jour dans la transaction de chaque dépôt compté et de chaque effacement qui retire un fichier compté (voir « Vitesse et tables de totaux », « `place_documents` (table de la société »), chacune avec ses clés composées, ses unicités, sa sécurité au niveau des lignes et ses tests, les tables datées avec leur refus des chevauchements ; leurs fiches s'écrivent au lot du plan qui les crée (voir « Abonnements · forfait et fonctions », « Fonctions prises et garde commune ») ; la commission HT de chaque paiement en ligne est une ligne datée de `tarifs_abonnement`, ou de `tarifs_propres` pour une société ; `commissions_paiement_en_ligne` (table de l'établissement), `commissions_mois`, `trop_retenus_commissions` et `trop_retenus_mouvements` (tables de la société) ont leur fiche de création dans « Commission du paiement en ligne », « Tables de la commission », « Tables du trop retenu » et « Base des tables de la commission » ; la ligne d'abonnement d'un cabinet d'expertise comptable n'a ni prix ni moyen de paiement, ce que la base garantit ; la politique de lecture de `place_documents` du rôle de PILIQI exige aussi un contexte qui n'est pas posé par le geste d'un compte d'un cabinet, de sorte qu'un envoi du cabinet lié, fait dans le contexte de la société cliente, ne la lise jamais, la fonction qui ajoute un envoi relisant elle-même le lien actif et le cabinet actif, sans politique nouvelle du rôle de PILIQI.
