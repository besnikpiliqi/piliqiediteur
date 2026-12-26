---
paths:
  - "database/**"
---

# Tables de la base · commun · forme des conventions

Chaque fiche de table d'une partie reprend ces formes mot pour mot, en remplaçant `<t>` par le nom de sa table ; elle cite ce fichier, sans les réécrire. Toutes ont passé l'essai du socle (`travail/plan-socle/essai-socle.sql`, PostgreSQL 18, grappe jetable : 162 vérifications, aucune erreur ; détail dans `tables-de-la-base.donnees-2.md`).

## Contexte de la connexion

### Les huit réglages, liste fermée

Aucune politique, aucune fonction ne lit un autre réglage `piliqi.*` (contrôle V03). Une valeur vide veut dire « aucun ».

- `piliqi.societe_id` (S) : la société active, celle dont on lit les lignes ; dans l'espace d'un cabinet, le cabinet.
- `piliqi.societe_ecriture` (SE) : la société où écrire une ligne de la société (tables Société, Racine, et lignes « Toute la société ») ; vide quand le compte ne peut écrire aucune ligne de la société (ouverture par l'éditeur, compte d'un cabinet ou de l'expert-comptable déclaré hors des actions qui écrivent chez le client, tables-de-la-base.md:127) ; nouveau réglage (point 6 de `tables-de-la-base.donnees-2.md`).
- `piliqi.etablissement_id` (EA) : l'établissement du panneau ; vide dans l'espace de la société, du cabinet ou de l'éditeur.
- `piliqi.etablissements_lisibles` (L) : les établissements lisibles, `id` séparés par des virgules.
- `piliqi.etablissements_ecriture` (E) : les établissements où écrire, toujours aussi dans L (sans quoi `INSERT … RETURNING` d'Eloquent est refusé : essai T03).
- `piliqi.liens_actifs` (LA) : dans l'espace d'un cabinet, ses liens actifs.
- `piliqi.societes_clientes` (SC) : les sociétés clientes de ces liens.
- `piliqi.operateur_id` (OP) : l'opérateur de l'éditeur, dans l'espace de l'éditeur seulement.

### Lecture d'un réglage dans une politique ou une fonction

Toujours sous `NULLIF(…, '')` et avec le second argument `true` (tables-de-la-base.md:129) ; sans lui, la lecture plante hors contexte, et une valeur vide convertie sans `NULLIF` plante aussi (essai T01) :

```sql
-- une valeur (S, SE, EA, OP)
NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
-- une liste (L, E, LA, SC)
string_to_array(NULLIF(current_setting('piliqi.etablissements_lisibles', true), ''), ',')::bigint[]
```

Dans les modèles qui suivent, `S`, `SE`, `EA`, `OP`, `L`, `E`, `LA` et `SC` désignent ces expressions, écrites en entier dans chaque migration.

### Pose et retrait

- Page, appel Livewire, téléchargement, commande, tâche : `ContexteActif` (aujourd'hui `TenantContext`) appelle `poser_le_contexte(…, false)` hors de toute transaction, avant l'authentification, et le repose à chaque reconnexion (`ConnectionEstablished`) (tables-de-la-base.md:132).
- Fin de la requête, même après une erreur : `retirer_le_contexte()`, qui fait `RESET` réglage par réglage, jamais `RESET ALL` : le fuseau UTC et `statement_timeout` restent (essai T12).
- Geste qui écrit dans une autre portée (cabinet chez son client, éditeur dans une société) : `ContexteDeLaBase::dansLaTransaction`, qui lit les huit réglages, pose ceux du geste par `poser_le_contexte(…, true)` et remet les valeurs lues dans un `finally`, car la fin d'un point de sauvegarde ne les remet pas (tables-de-la-base.md:133, essai T11).
- Deux pages de deux sociétés sur la même connexion ne se voient jamais : essai C6.

## Modèle des politiques de chaque niveau

Le modèle unique de tables-de-la-base.md:123. Chaque politique : une seule commande (`FOR SELECT`, `FOR INSERT`, `FOR UPDATE`, `FOR DELETE`), un seul rôle (`TO piliqi_app`, ou `TO piliqi_migrations` pour une fonction), permissive, nommée `<t>_lecture`, `<t>_ajout`, `<t>_modification`, `<t>_suppression` (contrôle V02). Une table n'a que les politiques des commandes que le rôle de PILIQI a le droit de faire sur elle, et chacun de ces droits a sa politique (contrôle V12).

```sql
ALTER TABLE <t> ENABLE ROW LEVEL SECURITY;
ALTER TABLE <t> FORCE ROW LEVEL SECURITY;

-- Site et Technique : aucune sécurité au niveau des lignes ; Site : GRANT SELECT seul (INSERT si une commande de l'éditeur l'écrit).

-- Éditeur
CREATE POLICY <t>_lecture ON <t> FOR SELECT TO piliqi_app USING (OP IS NOT NULL);
CREATE POLICY <t>_ajout ON <t> FOR INSERT TO piliqi_app WITH CHECK (OP IS NOT NULL);

-- Racine : societes
CREATE POLICY societes_lecture ON societes FOR SELECT TO piliqi_app USING (id = S);
CREATE POLICY societes_modification ON societes FOR UPDATE TO piliqi_app USING (id = SE) WITH CHECK (id = SE);
-- Racine : etablissements (création par sa fonction seule, jamais d'ajout par PILIQI : point 14 de l'annexe 2)
CREATE POLICY etablissements_lecture ON etablissements FOR SELECT TO piliqi_app USING (societe_id = S AND id = ANY (L));
CREATE POLICY etablissements_modification ON etablissements FOR UPDATE TO piliqi_app
  USING (societe_id = S AND id = ANY (E)) WITH CHECK (societe_id = S AND id = ANY (E));
-- Racine : liens_cabinet (la société cliente et son cabinet)
CREATE POLICY liens_cabinet_lecture ON liens_cabinet FOR SELECT TO piliqi_app USING (societe_id = S OR cabinet_id = S);
CREATE POLICY liens_cabinet_ajout ON liens_cabinet FOR INSERT TO piliqi_app WITH CHECK (societe_id = SE);
CREATE POLICY liens_cabinet_modification ON liens_cabinet FOR UPDATE TO piliqi_app
  USING (societe_id = SE OR cabinet_id = SE) WITH CHECK (societe_id = SE OR cabinet_id = SE);

-- Société, et Cabinet (la société est le cabinet)
CREATE POLICY <t>_lecture ON <t> FOR SELECT TO piliqi_app USING (societe_id = S);
CREATE POLICY <t>_ajout ON <t> FOR INSERT TO piliqi_app WITH CHECK (societe_id = SE);
CREATE POLICY <t>_modification ON <t> FOR UPDATE TO piliqi_app USING (societe_id = SE) WITH CHECK (societe_id = SE);
CREATE POLICY <t>_suppression ON <t> FOR DELETE TO piliqi_app USING (societe_id = SE);

-- Société et établissement (etablissement_id nul : « Toute la société », lue et écrite dans l'espace de la société seul)
CREATE POLICY <t>_lecture ON <t> FOR SELECT TO piliqi_app
  USING (societe_id = S AND (etablissement_id = ANY (L) OR (etablissement_id IS NULL AND EA IS NULL)));
CREATE POLICY <t>_ajout ON <t> FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = S AND (etablissement_id = ANY (E) OR (etablissement_id IS NULL AND EA IS NULL AND societe_id = SE)));
-- <t>_modification : USING et WITH CHECK de la même condition que <t>_ajout ; <t>_suppression : USING de même

-- Établissement
CREATE POLICY <t>_lecture ON <t> FOR SELECT TO piliqi_app USING (societe_id = S AND etablissement_id = ANY (L));
CREATE POLICY <t>_ajout ON <t> FOR INSERT TO piliqi_app WITH CHECK (societe_id = S AND etablissement_id = ANY (E));
CREATE POLICY <t>_modification ON <t> FOR UPDATE TO piliqi_app
  USING (societe_id = S AND etablissement_id = ANY (E)) WITH CHECK (societe_id = S AND etablissement_id = ANY (E));
CREATE POLICY <t>_suppression ON <t> FOR DELETE TO piliqi_app USING (societe_id = S AND etablissement_id = ANY (E));

-- Lien : la société cliente lit et écrit ; le cabinet lit par ses liens actifs, et n'écrit chez le client que dans le
-- contexte du client, posé dans la transaction de son geste après verrouiller_lien_du_cabinet
CREATE POLICY <t>_lecture ON <t> FOR SELECT TO piliqi_app USING (societe_id = S OR (lien_id = ANY (LA) AND societe_id = ANY (SC)));
CREATE POLICY <t>_ajout ON <t> FOR INSERT TO piliqi_app WITH CHECK (societe_id = SE);
CREATE POLICY <t>_modification ON <t> FOR UPDATE TO piliqi_app USING (societe_id = SE) WITH CHECK (societe_id = SE);

-- Lien et établissement : les politiques du niveau Établissement ; le cabinet les lit dans le contexte du client, ses
-- établissements lisibles étant ceux que rend verrouiller_lien_du_cabinet (essais T09 et T10)

-- Cabinet écrite aussi par la société cliente (client_societe_id)
CREATE POLICY <t>_lecture ON <t> FOR SELECT TO piliqi_app USING (societe_id = S OR client_societe_id = S);
CREATE POLICY <t>_ajout ON <t> FOR INSERT TO piliqi_app WITH CHECK (societe_id = SE OR client_societe_id = SE);
```

### Politiques d'une fonction du rôle des migrations

Une fonction `SECURITY DEFINER` passe sous la sécurité forcée : elle a, sur chaque table qu'elle touche, une politique de son rôle par commande, limitée à ce que sa règle permet (tables-de-la-base.md:141), nommée `<t>_fn_<sujet>_<commande>` :

```sql
CREATE POLICY <t>_fn_<sujet>_lecture ON <t> FOR SELECT TO piliqi_migrations USING (<condition sur le contexte>);
-- verrou d'une ligne (FOR SHARE ou FOR UPDATE) sans jamais la modifier :
CREATE POLICY <t>_fn_<sujet>_verrou ON <t> FOR UPDATE TO piliqi_migrations USING (<condition>) WITH CHECK (false);
-- effacement : <t>_fn_effacement_lecture et <t>_fn_effacement_modification (ou _suppression), limitées au contexte
```

Seule exception, la recherche « contient » : `<t>_fn_recherche_lecture … USING (true)`, la fonction filtrant elle-même par l'établissement ou la société du contexte en `bigint` comparé par `=` (point 3 de la section 9 du fichier principal).

## Rôles de la base et leurs droits

### Script d'installation (superutilisateur, le même partout)

```sql
CREATE ROLE piliqi_migrations LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOREPLICATION NOBYPASSRLS;
CREATE ROLE piliqi_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOREPLICATION NOBYPASSRLS;
CREATE ROLE piliqi_controle LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOREPLICATION BYPASSRLS;
CREATE DATABASE piliqi OWNER piliqi_migrations TEMPLATE template0 ENCODING 'UTF8'
  LOCALE_PROVIDER builtin BUILTIN_LOCALE 'C.UTF-8';
-- dans la base :
REVOKE ALL ON DATABASE piliqi FROM PUBLIC;          -- ni CONNECT ni TEMPORARY pour PUBLIC
GRANT CONNECT ON DATABASE piliqi TO piliqi_migrations, piliqi_app, piliqi_controle;
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT USAGE ON SCHEMA public TO piliqi_app, piliqi_controle;
ALTER DEFAULT PRIVILEGES FOR ROLE piliqi_migrations REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;   -- sans IN SCHEMA
ALTER DEFAULT PRIVILEGES FOR ROLE piliqi_migrations GRANT SELECT ON TABLES TO piliqi_controle;
ALTER DEFAULT PRIVILEGES FOR ROLE piliqi_migrations GRANT SELECT ON SEQUENCES TO piliqi_controle;
```

`lower()` et les comparaisons suivent la collation `builtin` `C.UTF-8` (essai T00) ; les colonnes de recherche sont en `COLLATE "C"`.

### Droits de chaque table

- Rôle des migrations : propriétaire de la base, des tables et des fonctions ; ni superutilisateur ni `BYPASSRLS` : ses fonctions passent par leurs politiques `_fn_`.
- Rôle de PILIQI : propriétaire de rien, membre d'aucun rôle (contrôle V04) ; sur chaque table, `REVOKE ALL ON <t> FROM PUBLIC`, puis `GRANT SELECT`, `GRANT INSERT` si une action ajoute, `GRANT UPDATE (<colonnes>)` sur les seules colonnes qu'une action change, `GRANT DELETE` seulement là où la fiche dit ce qui se supprime (tables-de-la-base.md:162) ; jamais `TRUNCATE`, `REFERENCES`, `TRIGGER`, ni droit sur une séquence (identité `GENERATED ALWAYS`) (contrôle V06).
- Table en ajout seul (journal d'audit, journal des événements, registre signé, tête exceptée) : `GRANT SELECT, INSERT` seuls, et ses déclencheurs `_ajout_seul` ; elle ne se verrouille jamais, sa chaîne se verrouille sur sa ligne de tête (tables-de-la-base.md:165, essai T15).
- Rôle du contrôle : `SELECT` sur chaque table et séquence par les droits par défaut, aucun `EXECUTE`, rien d'autre (essai V00).
- Fonction : née sans droit pour `PUBLIC` (droits par défaut, puis `REVOKE EXECUTE … FROM PUBLIC` à chaque création) ; `GRANT EXECUTE … TO piliqi_app` pour une fonction qu'il appelle (lecture hors portée, verrou, effacement, contexte) et pour la fonction d'une colonne générée, qu'il exécute en écrivant la ligne ; une fonction de déclencheur n'a aucun droit `EXECUTE` (contrôle V11).
- Extensions `pg_trgm` et `btree_gin` : créées par le rôle des migrations (extensions de confiance), leurs fonctions appartiennent au superutilisateur d'amorçage, avec `EXECUTE` à `PUBLIC`, que lui seul peut retirer ; ce retrait laisse passer la recherche par l'index par trigrammes (essai T04). Point 4 de `tables-de-la-base.donnees-2.md`.

## Clés, unicités et colonnes

### Identité et uuid

```sql
id bigint GENERATED ALWAYS AS IDENTITY,
uuid uuid NOT NULL DEFAULT uuidv7(),                                   -- une ligne qu'un écran désigne
CONSTRAINT <t>_pkey PRIMARY KEY (id),
CONSTRAINT <t>_etablissement_id_uuid_unique UNIQUE (etablissement_id, uuid),   -- (societe_id, uuid) pour une table de société
CONSTRAINT <t>_etablissement_id_id_unique UNIQUE (etablissement_id, id),       -- (societe_id, id) pour une table de société
```

`UNIQUE (uuid)` seul pour une table sans société (Racine `societes`, Éditeur) ; un index `<t>_uuid_idx` en plus pour une table lue par un lien secret avant tout contexte (`liens_cabinet`) (contrôle V09).

### Clés étrangères

Toutes en `ON DELETE RESTRICT`, composées, chacune avec son index, sauf si un autre index commence par ses colonnes (contrôle V07, V13) ; une table d'un établissement en vise une autre par (etablissement_id, …) → (etablissement_id, id), sans `societe_id` (essai T18) :

```sql
-- vers l'établissement de la ligne (Établissement, Société et établissement, Lien et établissement)
CONSTRAINT <t>_societe_id_etablissement_id_fk FOREIGN KEY (societe_id, etablissement_id)
  REFERENCES etablissements (societe_id, id) ON DELETE RESTRICT,
-- vers une autre table d'un établissement
CONSTRAINT <t>_etablissement_id_<x>_id_fk FOREIGN KEY (etablissement_id, <x>_id) REFERENCES <x> (etablissement_id, id) ON DELETE RESTRICT,
-- vers une table de la société (un fournisseur, un compte), même depuis une table d'un établissement
CONSTRAINT <t>_societe_id_<x>_id_fk FOREIGN KEY (societe_id, <x>_id) REFERENCES <x> (societe_id, id) ON DELETE RESTRICT,
CREATE INDEX <t>_societe_id_<x>_id_idx ON <t> (societe_id, <x>_id);
```

Une clé simple vers `users` n'existe pas : un compte se vise par (societe_id, auteur_id) → users (societe_id, id), et `garde_auteur_de_l_etablissement` vérifie en plus son affectation (essais T02, T05, T14). La sécurité au niveau des lignes ne s'applique pas à la vérification d'une clé (tables-de-la-base.md:56) : seule la clé composée tient la portée.

### Colonnes d'auteur

- Table d'une société ou d'un établissement : `auteur_id bigint NOT NULL`, clé (societe_id, auteur_id) → users (societe_id, id).
- Table d'un lien, écrite par la société cliente et par son cabinet (tables-de-la-base.md:50) :

```sql
cabinet_id bigint NULL, auteur_id bigint NULL, auteur_cabinet_id bigint NULL,
CONSTRAINT <t>_un_auteur CHECK (num_nonnulls(auteur_id, auteur_cabinet_id) = 1),
CONSTRAINT <t>_cabinet_exige CHECK (auteur_cabinet_id IS NULL OR cabinet_id IS NOT NULL),
CONSTRAINT <t>_societe_id_lien_id_fk FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
CONSTRAINT <t>_lien_cabinet_fk FOREIGN KEY (societe_id, lien_id, cabinet_id) REFERENCES liens_cabinet (societe_id, id, cabinet_id) ON DELETE RESTRICT,
CONSTRAINT <t>_societe_id_auteur_id_fk FOREIGN KEY (societe_id, auteur_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
CONSTRAINT <t>_cabinet_id_auteur_cabinet_id_fk FOREIGN KEY (cabinet_id, auteur_cabinet_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
CREATE INDEX <t>_societe_id_auteur_id_idx ON <t> (societe_id, auteur_id) WHERE auteur_id IS NOT NULL;
CREATE INDEX <t>_cabinet_id_auteur_cabinet_id_idx ON <t> (cabinet_id, auteur_cabinet_id) WHERE auteur_cabinet_id IS NOT NULL;
```

  Un validant ou un second auteur suit la même forme (`valide_par_id`, `valide_par_cabinet_id`, contrainte `<t>_un_validant`). Une table du journal ou des jetons, où l'auteur du cabinet s'inscrit, porte aussi `lien_id`, et `<t>_cabinet_exige` exige alors `cabinet_id` et `lien_id` ; au journal, `<t>_un_auteur` dit « au plus un » (`<= 1`), une entrée de l'éditeur ou du système n'ayant aucun compte (point 11 de `tables-de-la-base.donnees-2.md`).
- Table d'un cabinet écrite aussi par la société cliente (tables-de-la-base.md:53) : `client_societe_id`, `auteur_id`, `auteur_client_id`, contraintes `<t>_un_auteur` et `<t>_client_exige CHECK (auteur_client_id IS NULL OR client_societe_id IS NOT NULL)`, clé `<t>_lien_fk` (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id) (essai T13).
- Table du niveau Cabinet : `type_societe text NOT NULL DEFAULT 'cabinet'`, `CONSTRAINT <t>_type_societe_cabinet CHECK (type_societe = 'cabinet')`, clé `<t>_societe_id_type_societe_fk` (societe_id, type_societe) → societes (id, type_activite) (tables-de-la-base.md:39 la nomme `type` : point 9 de `tables-de-la-base.donnees-2.md`).

### Types et contraintes de contrôle

- Instants : `timestamptz(0)` (à la seconde) ou `timestamptz(6)` quand l'ordre de deux instants d'une même seconde compte ; la fiche écrit toujours la précision ; aucun `DEFAULT now()` ; `created_at` et `updated_at` `NOT NULL` ; jour du calendrier : `date` (contrôle V08).
- Montants `bigint` en centimes, taux `smallint` en centièmes de point, `CHECK` de bornes nommée `<t>_<colonne>_borne` ; textes `text` avec `<t>_<colonne>_longueur CHECK (char_length(…) BETWEEN 1 AND n)` ; états et sortes `text` avec `<t>_<colonne>_connu CHECK (… IN (…))` ; empreinte SHA-256 `char(64)` avec `<t>_<colonne>_forme CHECK (… ~ '^[0-9a-f]{64}$')`.
- Une contrainte qui lie plusieurs colonnes se nomme par son sens : `<t>_emis_complet CHECK ((statut = 'emis') = (numero IS NOT NULL AND emis_le IS NOT NULL))`.
- Une contrainte de contrôle ne lit ni l'heure ni une autre ligne (tables-de-la-base.md:90) : le jour d'un établissement se lit par `jour_de_l_etablissement`, dans un déclencheur ou une action.
- Pas de colonne polymorphe : une colonne par sorte de ligne visée ; un renvoi gardé hors d'une clé (journal) se fait par l'uuid de la ligne (tables-de-la-base.md:94).
- Recherche sans casse ni accents : colonne générée stockée, en `COLLATE "C"`, son index B-tree commençant par l'établissement ou la société :

```sql
nom_cle text COLLATE "C" GENERATED ALWAYS AS (public.sans_casse_ni_accents(nom)) STORED,
numero_cle text COLLATE "C" GENERATED ALWAYS AS (public.forme_compacte(numero)) STORED,
CREATE INDEX <t>_etablissement_id_nom_cle_idx ON <t> (etablissement_id, nom_cle);
-- recherche « contient » (fonction de la base) :
CREATE INDEX <t>_recherche_trgm_idx ON <t> USING gin (etablissement_id, nom_cle gin_trgm_ops);
```

## Noms des objets

- Chaque nom tient en 63 octets ; l'essai le vérifie au journal du serveur (aucun nom tronqué) (contrôle V10).
- Clé primaire `<t>_pkey` ; unicité `<t>_<colonnes>_unique`, ou `<t>_<sens>_unique` quand les colonnes dépassent ; clé étrangère `<t>_<colonnes>_fk`, ou `<t>_<sens>_fk` (`<t>_lien_cabinet_fk`) ; index `<t>_<colonnes>_idx`, partiel `<t>_<sens>_idx` (`<t>_brouillons_idx`) ; contrainte de contrôle `<t>_<sens>` ; politique `<t>_<commande>` ou `<t>_fn_<sujet>_<commande>` ; déclencheur `<t>_<rang>_<sujet>`.
- Rang d'un déclencheur, sur deux chiffres : PostgreSQL lance les déclencheurs d'un même moment et d'un même événement dans l'ordre alphabétique de leurs noms ; `10` refus (figement, ajout seul), `20` auteur, `30` calculs d'une colonne, `40` ce qui écrit ailleurs ; le déclencheur `BEFORE TRUNCATE` du même sujet finit par `_vidage` (essai T14 : le figement refuse avant l'auteur).

## Déclencheurs communs

- Un déclencheur `BEFORE` passe avant le `WITH CHECK` de la politique (essai T02) : il ne lit ni ne dit rien d'une autre portée ; une garde qui lit hors du contexte est `SECURITY DEFINER` et ne lit que la société de la ligne.
- Figement (tables-de-la-base.md:178) : `garde_colonnes_figees`, `SECURITY INVOKER`, colonnes figées en arguments, condition dans le `WHEN` :

```sql
CREATE TRIGGER <t>_10_emis_fige BEFORE UPDATE OR DELETE ON <t>
  FOR EACH ROW WHEN (OLD.statut = 'emis') EXECUTE FUNCTION public.garde_colonnes_figees('numero', 'total_ttc', 'emis_le');
CREATE TRIGGER <t>_10_emis_fige_vidage BEFORE TRUNCATE ON <t>
  FOR EACH STATEMENT EXECUTE FUNCTION public.garde_colonnes_figees();
```

- Ajout seul (tables-de-la-base.md:163) : `garde_ajout_seul`, déclencheurs `<t>_10_ajout_seul` (`BEFORE UPDATE OR DELETE`, `FOR EACH ROW`) et `<t>_10_ajout_seul_vidage` (`BEFORE TRUNCATE`, `FOR EACH STATEMENT`), même si un droit était donné par erreur (essai D01).
- Auteur : `CREATE TRIGGER <t>_20_auteur BEFORE INSERT OR UPDATE OF auteur_id ON <t> FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_de_l_etablissement('auteur_id');`.
- Les deux gardes communes laissent passer le seul rôle des migrations (`current_user`), pour ses fonctions d'effacement (essai T15).

## Verrous

- Une ligne lue pour garder une écriture (le compte d'un auteur, la société d'une vente du propriétaire, le lien d'un cabinet) se verrouille `FOR SHARE`, jamais `FOR KEY SHARE`, que prend déjà une clé étrangère et qui ne retient pas un changement de rôle (essai C3) ; le geste qui la change prend `FOR UPDATE`.
- Ligne de sa propre portée : la politique de modification du compte, le rôle de PILIQI ayant `UPDATE` sur une de ses colonnes ; ligne d'une autre portée : sa fonction `verrouiller_*` et sa politique `_fn_<sujet>_verrou` (tables-de-la-base.md:167).
- Un verrou passe seul dans sa requête, les vérifications après lui.

## Modèles

- Trait `BelongsToEtablissement` (niveaux Établissement, Lien et établissement) ou `BelongsToSociete` (Société, Société et établissement, Lien, Cabinet) ; `HasUuids` avec `uniqueIds()` rendant `['uuid']` ; `getRouteKeyName()` rendant `uuid` ; `id` et chaque `*_id` dans `$hidden`.
- `$fillable` (tables-de-la-base.md:214) : les seuls champs qu'un formulaire remplit ; jamais `societe_id`, `etablissement_id`, `lien_id`, `cabinet_id`, `client_societe_id`, `auteur_id`, `auteur_cabinet_id`, `auteur_client_id`, le rôle, le statut, le numéro, l'uuid, une colonne générée, un instant d'enregistrement ni un montant enregistré : l'action les écrit.

## Registre des tables et vérification de chaque nuit

- Chaque lot qui crée ou change une table l'inscrit dans `ReglesDIsolation` (niveau, colonnes de compte, gardes, fonctions `_fn_`) et garde `app:verifier-isolation` à zéro ligne (tables-de-la-base.md:192).
- La commande se connecte par le rôle du contrôle (`BYPASSRLS`, lecture seule) et lance les requêtes V01 à V14 de `tables-de-la-base.donnees-3.md`, qui doivent rendre zéro ligne ; elle écrit son alerte par la connexion de PILIQI.
- V01 sécurité activée et forcée ; V02 forme et nom des politiques ; V03 réglages lus ; V04 rôles ; V05 fonctions et `PUBLIC` ; V06 droits ; V07 clés et leur index ; V08 instants ; V09 identité et uuid ; V10 noms et rangs ; V11 fonctions ; V12 droit sans politique ; V13 établissement visé par sa société ; V14 colonnes d'auteur.
