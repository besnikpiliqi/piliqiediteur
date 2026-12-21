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
- Le plan part des tables qui existent déjà dans PILIQI : les migrations du code (`database/migrations`) et les tables du cahier de la base (`cahier/2`). Chacune y est gardée, changée (ce qui change est dit), nouvelle (sa source est citée) ou retirée (pourquoi).
- La fiche de création d'une table dit, dans cet ordre (précisée par Claude) :
  - son nom, son niveau, sa partie propriétaire, la migration existante qu'elle reprend ou « nouvelle », et son rang de création ;
  - chaque colonne : nom, type PostgreSQL, nul ou non, défaut, contrainte de contrôle, sens, règle qui la fixe, et si un formulaire la remplit ou si seule une action l'écrit ;
  - sa clé primaire, son uuid, ses unicités, ses clés étrangères composées ;
  - ses contraintes de contrôle et ses déclencheurs, chacun nommé avec ce qu'il refuse ;
  - ses index, chacun avec ses colonnes, sa sorte (B-tree, partiel, trigrammes, BRIN) et l'écran, la recherche ou la clé qui le justifie ;
  - sa politique de sécurité au niveau des lignes et les droits du rôle de PILIQI sur elle ;
  - ce qui ne change plus après l'enregistrement, sa conservation et ses effacements ;
  - son modèle, son trait d'isolation, ses contrôles de `app:verifier-isolation` (requêtes SQL qui doivent rendre zéro ligne) et ses tests.

## Niveaux

- Chaque table a un niveau, et un seul :
  - Site : référentiel commun, sans société, sans scope ;
  - Technique : table du cadre Laravel ;
  - Racine : `societes`, sans scope ;
  - Société : `societe_id` jamais nul, modèle `BelongsToSociete`, filtré par `SocieteScope` ;
  - Établissement : `etablissement_id` jamais nul, modèle `BelongsToEtablissement`, filtré par `EtablissementScope` ;
  - Lien : table de la société cliente, avec son `societe_id` et `lien_id`, et `cabinet_id` quand le cabinet y écrit ;
  - Lien et établissement : la même, avec `etablissement_id`, lue seulement dans les établissements que le lien ou la déclaration ouvre ;
  - Cabinet : table de société dont la société est le cabinet ;
  - Dérivée : sans portée, lue par sa ligne parente, seulement pour une table existante qui l'a déjà ; toute nouvelle table d'un établissement porte son propre `etablissement_id`, même une table de lignes.

## Clés et unicités

- Une table d'une société porte l'unicité (societe_id, id), et toute référence vers une table de la même société est une clé composée (societe_id, x_id) → (societe_id, id), un fournisseur compris, même depuis une table d'un établissement.
- Une table d'un établissement porte l'unicité (etablissement_id, id), et toute référence vers une table d'un établissement est une clé composée (etablissement_id, x_id) → (etablissement_id, id). Une ligne qui vise aussi une fiche de la société porte `societe_id` et la clé (societe_id, etablissement_id) → etablissements (societe_id, id).
- Une table d'un lien vise son lien par (societe_id, lien_id) → liens_cabinet (societe_id, id) ; quand le cabinet y écrit, aussi par (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id), et ses comptes par (cabinet_id, user_id) → users (societe_id, id). Une ligne d'un établissement du client s'y vise par (societe_id, etablissement_id) → etablissements (societe_id, id), puis (etablissement_id, x_id).
- Aucune table du cabinet n'a de clé vers une table d'un établissement : une ligne de la société cliente se vise par le pont (client_societe_id, lien_id) → liens_cabinet (societe_id, id) et (societe_id, lien_id) → liens_cabinet (cabinet_id, id), puis (client_societe_id, x_id). Le cabinet et l'expert-comptable déclaré n'écrivent dans aucune table d'un établissement : la base le refuse.
- Une clé simple vers `users` n'est permise que gardée par un déclencheur nommé qui refuse tout compte d'une autre société.
- PostgreSQL n'applique pas la sécurité au niveau des lignes quand il vérifie une clé étrangère : seule la clé composée empêche une ligne de viser une ligne d'un autre établissement ou d'une autre société.
- Rien ne disparaît : toutes les clés sont en `ON DELETE RESTRICT`, aucune en cascade. Une action qui supprime un brouillon supprime ses lignes, puis le brouillon, dans la même transaction. Seuls s'effacent les éléments de la liste fermée de `conservation-et-effacements.md`.
- Pas de lien polymorphe (`morphs`) : une colonne par sorte de ligne visée, chacune avec sa clé composée, et une contrainte qui en exige une seule.
- Les unicités métier sont limitées à l'établissement ou à la société ; celles voulues dans tout le logiciel sont celles de `isolation-et-lectures.md`.
- Chaque ligne qu'un écran, une adresse, un geste, un fichier ou un message désigne a une colonne `uuid` unique, rangée dans le temps (`uuidv7()` de PostgreSQL 18), qui donne des index plus petits et plus rapides ; `id` et chaque colonne `*_id` sont dans `$hidden`, et PILIQI route par l'uuid.
- Le secret d'un lien, d'un témoin ou d'un jeton d'une table d'une société ou d'un établissement ne porte aucune unicité, ni son empreinte, et se compare à son empreinte en temps constant ; seule une table d'aucune société garde l'unicité de son jeton.
- L'identifiant de connexion a une contrainte `UNIQUE` et un contrôle « exactement 8 chiffres » ; un compte ne se supprime jamais, donc un identifiant n'est jamais redonné. Si la base refuse un doublon au tirage, PILIQI tire un autre numéro, sans erreur à l'écran.
- L'adresse de connexion d'un propriétaire a une contrainte `UNIQUE`, et la base ne l'accepte qu'en minuscules, sans espaces.
- Aucun écran ne dit à un tiers qu'un identifiant ou une adresse existe déjà (`isolation-et-lectures.md`).

## Colonnes et contraintes

- Types (précisée par Claude) :
  - montants : `bigint` en centimes entiers ;
  - coût moyen et coût unitaire du stock : `bigint` en dix-millièmes d'euro ;
  - taux de TVA, remises et escomptes : `smallint` en centièmes de point (2000 = 20 %) ;
  - instants : `timestamptz`, en UTC ; jour du calendrier d'un établissement : `date`.
- Une colonne est `NOT NULL`, sauf quand son absence a un sens que la fiche dit.
- Chaque colonne a sa contrainte de contrôle nommée là où une valeur peut être fausse :
  - montants (signe, plafond) ;
  - états, sortes et modes, dont la liste des valeurs permises ;
  - taux permis ;
  - dates et périodes cohérentes ;
  - forme d'un SIREN, d'un SIRET, d'un IBAN ou d'un code.
- Ce que la loi exige sur un document, ce qu'un calcul additionne et ce que lit la facture électronique vont dans des colonnes typées, jamais dans du JSON :
  - nom, adresse, SIREN et numéro de TVA du client figés à l'émission ;
  - une ligne par taux de TVA, que la CA3 additionne.
- Le JSON ne garde qu'un message reçu tel quel ou les anciennes valeurs du journal d'audit ; il ne cite une ligne que par son uuid, sous une clé que la fiche déclare.
- Une colonne secrète (mot de passe, jeton, empreinte) ne sort jamais de la base et est dans `$hidden`.

## Index

- Chaque index d'une table d'un établissement commence par l'établissement, puis les filtres, puis le tri, par exemple factures (établissement, statut, date, id) ; d'une table d'une société, par la société.
- Chaque clé étrangère a son index, sauf si un autre index commence par ses colonnes : PostgreSQL ne le crée pas tout seul.
- Chaque liste et chaque recherche d'un écran a son index, que la fiche de la table nomme avec l'écran (`vitesse-et-tables-de-totaux.md`).
- Les listes à statut (factures dues, brouillons, lignes en attente) ont un index partiel des seules lignes de ce statut.
- La liste « mes ventes » a l'index (établissement, vendeur, date).
- Une recherche « contient » (nom, numéro, référence) a un index par trigrammes (`pg_trgm`), l'établissement ou la société en tête (`btree_gin`) (précisée par Claude).
- Le journal d'audit et le journal des événements, qui ne font que grandir, ont un index BRIN par date.
- Une longue liste avance « après la dernière ligne vue », jamais par un décalage qui relit les pages d'avant ; son nombre total se lit dans une table de totaux ou se compte sur un index. Là où l'écran accepté montre des numéros de page, l'écran prime.
- Une requête d'un écran ne dure jamais plus de 5 secondes : au-delà, la base l'arrête, et les autres utilisateurs ne sont jamais bloqués.
- Preuve dans la CI :
  - un test « vitesse » remplit une base de grande taille (un million de documents, dont 300 000 dans un seul établissement) ;
  - il vérifie que chaque liste et chaque recherche utilise un index et répond en moins de 50 millisecondes.
- En production, toute requête lente prévient l'éditeur.
- Pas de découpage des tables par année (partitionnement) avant des dizaines de millions de lignes.

## Sécurité au niveau des lignes

- Troisième barrière, après le filtre de Laravel et les clés composées : PostgreSQL refuse de montrer ou d'écrire une ligne d'un autre établissement ou d'une autre société, même à une requête que le code n'a pas filtrée.
- Chaque table d'un établissement, d'une société, d'un lien ou du cabinet, et `societes`, a la sécurité au niveau des lignes activée et forcée (`ENABLE` et `FORCE ROW LEVEL SECURITY`), dans sa migration de création, avec une politique qui vaut pour la lecture comme pour l'écriture (`USING` et `WITH CHECK`).
- Le contexte de la connexion :
  - au début de chaque page, tâche en file, commande et tâche planifiée, PILIQI dit à la base la société active, l'établissement actif et la liste des établissements permis à la personne ;
  - cette liste couvre la portée d'un administrateur, les établissements qu'un lien ouvre au cabinet ou que la déclaration ouvre à l'expert-comptable déclaré, et ceux d'un client lié pour un membre de son dossier ;
  - à la fin, PILIQI efface le contexte, même après une erreur ;
  - sans contexte, la base ne rend aucune ligne ;
  - une politique lit le contexte par `NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint`, jamais par `current_setting(…)::bigint`, qui plante quand la valeur est vide.
- Façon de poser le contexte (décision de Claude) :
  - `set_config(…, false)` sur la connexion au début de la page ou de la tâche, `RESET` à sa fin ;
  - un travailleur de file le pose et l'efface à chaque tâche ;
  - aucune connexion n'est partagée entre deux pages par un regroupeur de connexions en mode transaction ;
  - un test prouve que deux pages de deux sociétés sur la même connexion ne se voient jamais.
- Les lectures permises hors de l'établissement ou de la société (`isolation-et-lectures.md`, `isolation-cabinets.md`, `isolation-espace-de-la-societe.md`) passent par une politique ou une fonction de la base faite pour chacune, nommée d'après sa règle et testée, jamais en coupant la sécurité au niveau des lignes.
- La sécurité au niveau des lignes se pose de la même façon pour toutes les tables, jamais dans les déclencheurs des documents émis.
- Le contrôle de chaque nuit (`app:verifier-isolation`) vérifie que chaque table qui doit l'avoir a sa sécurité au niveau des lignes activée et forcée, avec sa politique.

## Rôles et droits de la base

- Trois rôles PostgreSQL (rôles fixés par l'éditeur, création précisée par Claude) :
  - celui des migrations, propriétaire des tables ;
  - celui de PILIQI, qui n'est pas propriétaire et n'a jamais `BYPASSRLS` ;
  - celui du contrôle de l'isolation, en lecture seule (`SELECT` seulement, `BYPASSRLS`), utilisé par cette seule commande, jamais par une page ni par une tâche qui écrit.
- Les trois rôles se créent par le script d'installation de la base, le même en développement, en CI et en production (décision de Claude).
- Le rôle de PILIQI ne peut ni créer, ni modifier, ni supprimer une table, ni la vider d'un coup (`TRUNCATE`).
- Le journal d'audit, le journal des événements, le registre signé de la caisse et toute table que ses règles disent « en ajout seul » n'accordent au rôle de PILIQI que la lecture et l'ajout, ni modification ni suppression, même par erreur du code.
- Un effacement de la liste fermée dans une de ces tables passe par une fonction de la base faite pour lui, propriété du rôle des migrations, qui n'efface que ce que la liste permet et que seule la tâche d'effacement appelle (décision de Claude).
- Les procédures de l'éditeur (`editeur:*`) posent le contexte d'une société à la fois.

## Déclencheurs

- Ce que les règles disent figé après l'enregistrement est gardé par un déclencheur nommé, qui refuse sa modification et sa suppression.
- Chaque migration retire dans `down()` ses déclencheurs et leurs fonctions SQL.

## Création des tables

- Chaque table est créée par sa migration de création (`developpement.md`), qui fait dans cet ordre : la table et ses colonnes, ses contraintes, ses clés, ses index, sa sécurité au niveau des lignes et sa politique, les droits du rôle de PILIQI, ses déclencheurs ; `down()` défait tout.
- Ordre de création (décision de Claude) :
  - une table se crée après les tables que ses clés visent ;
  - quand deux tables se visent l'une l'autre, la seconde créée ajoute, dans sa propre migration, la clé de la première vers elle, et les deux fiches le disent.
- Les premières migrations créent les extensions (`pg_trgm`, `btree_gin`), le fuseau par défaut, les fonctions des recherches et celles du contexte de la sécurité au niveau des lignes.
- Le lot qui crée ou change une table tient à jour `app:verifier-isolation` et les tests de la table.

## Tests de chaque table

- Chaque contrainte refuse ce qu'elle doit refuser : unicité (aussi en accès simultanés, groupe `concurrence`), clé composée vers une ligne d'un autre établissement ou d'une autre société, contrôle, déclencheur.
- Sécurité au niveau des lignes :
  - sans contexte, aucune ligne ;
  - avec l'établissement A, jamais une ligne de B ;
  - une écriture dans B est refusée ;
  - chaque lecture permise hors portée rend ce qu'elle permet et rien de plus ;
  - une table nouvelle sans sécurité au niveau des lignes fait échouer un test.
- Droits : le rôle de PILIQI ne peut ni modifier ni supprimer une ligne d'une table en ajout seul, ni créer, modifier, vider ou supprimer une table.
- Chaque liste et chaque recherche d'un écran utilise son index (test « vitesse »).

## Modèles

- Une écriture ne reçoit que les champs validés : `FormRequest` et `validated()` pour les adresses, schéma du formulaire dans Filament ; jamais `$request->all()`.
- Chaque modèle liste ses champs permis (`$fillable`), jamais « tout permis ». La société, l'établissement, le rôle, le propriétaire, le statut, le numéro et les montants enregistrés ne sont jamais remplissables : seule l'action qui en a le droit les écrit.
- En développement et en test, Laravel est en mode strict : un champ ignoré ou un oubli lève une erreur.
- Livewire : toute valeur gardée dans la page (identifiant, montant) est verrouillée (`#[Locked]`), sinon le navigateur peut la changer, et chaque geste revérifie les droits.
- La CI refuse ces formes interdites.
