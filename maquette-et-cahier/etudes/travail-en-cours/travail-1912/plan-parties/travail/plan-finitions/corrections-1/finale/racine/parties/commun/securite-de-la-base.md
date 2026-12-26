---
paths:
  - "app/**"
  - "config/database.php"
  - "database/**"
  - "tests/**"
---

# Sécurité de la base · commun

Règles au commit : `84734c3d`.

Sécurité de la base : sécurité au niveau des lignes, rôles et droits de la base, déclencheurs, création des tables, tests de chaque table, modèles, tables de l'abonnement. Le plan de chaque table, ses niveaux, ses clés, ses colonnes et ses index sont dans `commun/tables-de-la-base`. Les formes, les fonctions, les verrous, les essais et les requêtes de la vérification de chaque nuit sont dans les annexes de `commun/tables-de-la-base` (`tables-de-la-base.donnees.md`, `tables-de-la-base.donnees-2.md`, `tables-de-la-base.donnees-3.md`), que ce fichier suit sans les recopier ; ses noms et ses points ouverts y sont tenus aussi.

## 1. Boutons

Aucun.

## 2. Règles

### Sécurité au niveau des lignes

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
  - les lectures de l'espace de l'éditeur hors d'une ouverture (recherche d'une société, sa fiche, statistiques), chacune ne rendant que les colonnes et les nombres que permet `administration-de-l-editeur.md` ;
  - une ligne d'une table de l'éditeur née hors de son espace (demande de récupération ou de transfert forcé, opposition, demande d'ouverture, choix du départ, alerte), qu'elle seule écrit, ne rendant que son uuid ; ce qu'une société lit d'une table de l'éditeur (ses ouvertures, l'état d'une procédure qui la vise), filtré par la société du contexte.
- La sécurité au niveau des lignes se pose de la même façon pour toutes les tables, jamais dans les déclencheurs des documents émis.
- Le contrôle de chaque nuit (`app:verifier-isolation`) vérifie (précisée par Claude) :
  - que chaque table qui doit l'avoir a sa sécurité au niveau des lignes activée et forcée, avec ses politiques, et aucune politique sans `FOR` ;
  - que le rôle de PILIQI n'est ni propriétaire, ni superutilisateur, ni `BYPASSRLS`, ni membre d'un autre rôle, et que le rôle des migrations n'est ni superutilisateur ni `BYPASSRLS` ;
  - que `PUBLIC` n'a le droit d'exécuter aucune fonction, droits par défaut compris (`acldefault`).

### Rôles et droits de la base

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

### Déclencheurs

- Ce que les règles disent figé après l'enregistrement est gardé par un déclencheur nommé, qui refuse sa modification et sa suppression :
  - sa fonction est ordinaire (`SECURITY INVOKER`, jamais `SECURITY DEFINER`, qui laisserait tout passer) et laisse passer le seul rôle des migrations (`current_user`), jamais un réglage de la connexion ;
  - elle compare l'ancienne et la nouvelle ligne colonne par colonne, sans jamais une colonne générée, nulle dans la nouvelle ligne avant l'écriture (décision de Claude).
- Chaque fonction se crée par `CREATE OR REPLACE FUNCTION`, chaque extension par `CREATE EXTENSION IF NOT EXISTS` : `migrate:fresh` ne retire que les tables et ce qui en dépend ; une migration qui change la signature ou le type rendu d'une fonction retire d'abord l'ancienne (`DROP FUNCTION IF EXISTS` avec sa signature) (décision de Claude).
- Une fonction de déclencheur commune à plusieurs tables naît dans les premières migrations, et seule sa migration la retire ; le `down()` d'une table ne retire que ses déclencheurs et ses fonctions propres.

### Création des tables

- Chaque table est créée par sa migration de création (`developpement.md`), qui fait dans cet ordre : la table et ses colonnes, ses contraintes, ses clés, ses index, sa sécurité au niveau des lignes et ses politiques, les droits des rôles, ses déclencheurs ; `down()` défait tout.
- Ordre de création (décision de Claude) :
  - une table se crée après les tables que ses clés visent ;
  - dans un cycle de clés (deux tables ou plus qui se visent en boucle), la dernière table créée du cycle ajoute, dans sa migration, les clés des tables du cycle déjà créées vers elle, et les retire dans son `down()` : c'est la seule migration qui touche une autre table ;
  - la fiche dit, pour chaque clé d'un cycle, si sa colonne est nulle ou si la clé est `DEFERRABLE INITIALLY DEFERRED`.
- Les premières migrations créent les extensions (`pg_trgm`, `btree_gin`), le fuseau par défaut et les fonctions qui ne lisent aucune table (`sans_casse_ni_accents`, contexte, déclencheurs communs) ; une fonction qui lit une table naît dans la migration de cette table, ou après.
- Le lot qui crée ou change une table tient à jour `app:verifier-isolation` et les tests de la table.

### Tests de chaque table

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

### Modèles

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

### Tables de l'abonnement

- Abonnement (chaque case dans une table : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : le forfait et ce qu'il comprend, le plafond, la remise à l'année, chaque fonction, chaque option et la place comprise sont des lignes de tables, jamais des valeurs écrites dans le code : `tarifs_abonnement` et `tarifs_fonctions`, tables du site (ci-dessus, « Niveaux »), datées, figées et sans suppression, où seul l'éditeur ajoute un prix daté et que PILIQI lit seulement ; `tarifs_propres`, le forfait propre d'une société, `reglages_abonnement` et `fonctions_societe`, tables de la société (`BelongsToSociete`), et la place utilisée, une ligne par société dans `place_documents` (`BelongsToSociete`), mise à jour dans la transaction de chaque dépôt compté et de chaque effacement qui retire un fichier compté (voir « Vitesse et tables de totaux », « `place_documents` (table de la société »), chacune avec ses clés composées, ses unicités, sa sécurité au niveau des lignes et ses tests, les tables datées avec leur refus des chevauchements ; leurs fiches s'écrivent au lot du plan qui les crée (voir « Abonnements · forfait et fonctions », « Fonctions prises et garde commune »).

## 3. Écrans

Aucun.

## 4. Données

### Tables de la partie

Aucune.

### Tables d'autres parties

#### Tables lues

Par les fonctions communes seules (annexe 2 de `commun/tables-de-la-base`).

#### Tables écrites

Aucune.

### Noms partagés

Aucun : les noms de la base sont tenus par `commun/tables-de-la-base`.

### Champs des écrans

Aucun.

## 5. Droits

Aucun geste : commun sans bouton.

## 6. Code repris

Dans l'annexe 2 de `commun/tables-de-la-base`.

## 7. Tests

Dans les annexes 2 et 3 de `commun/tables-de-la-base`.

## 8. Lot

Lot de la partie : aucun. Lot de socle : celui de `commun/tables-de-la-base` (L03, L04 et L50).

## 9. Points ouverts

Aucun. Les points ouverts de la base, sécurité comprise, sont dans la section 9 de `commun/tables-de-la-base`.
