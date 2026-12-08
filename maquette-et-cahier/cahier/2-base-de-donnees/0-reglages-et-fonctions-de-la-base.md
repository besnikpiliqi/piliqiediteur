# Réglages et fonctions de la base

8 décembre 2026

Deux des 88 fichiers de `database/migrations` ne créent aucune table : l'un règle la base elle-même, l'autre y crée une fonction SQL. Ils font partie de la base de PILIQI et se gardent ; ce fichier les décrit comme le fichier d'une table, et l'index ne les compte pas parmi les tables.

## Fuseau par défaut de la base

- Nom dans le code existant : réglage `timezone` de la base PostgreSQL (aucune table)
- Migration existante : `database/migrations/0000_00_00_000000_fixer_le_fuseau_par_defaut_de_la_base.php`
- État : à changer
- Ce qui change : la migration appelle directement `FuseauParDefautDeLaBase::fixerAUtc()`, sans passer par `ReglagesDeLaBase`, retirée avec l'ancien site de démonstration (lot L01, voir `cahier/8-reprise-du-code-existant/database.md`).

### Description

- Première migration de PILIQI, passée avant toute table : elle fixe à UTC le fuseau par défaut de la base courante (`ALTER DATABASE … SET timezone TO 'UTC'`).
- Ce fuseau est celui que reçoit toute session avant que l'application ne fixe le sien : psql, une sauvegarde, un script, un répartiteur de connexions qui perd le réglage de la session. Tous lisent ainsi les horodatages en UTC, comme l'application (les instants s'enregistrent, se comparent et se calculent en UTC, `outillage.md`).
- Seul le propriétaire de la base, ou un superutilisateur, change ce réglage. Si le rôle qui lance les migrations ne l'est pas, la migration échoue en disant quelle commande lancer, sauf si la base est déjà à UTC : le déploiement s'arrête au lieu d'oublier le réglage en silence.
- Le réglage appartient à la base, pas au schéma : `migrate:fresh` le laisse en place, et le rejouer ne change rien. Une sauvegarde logique restaurée sans `--create` le perd, et la migration, déjà inscrite, ne passe plus : `caisse:diagnostiquer` lit le fuseau que reçoit vraiment une session (`pg_settings.reset_val`, jamais `SHOW TIMEZONE`), nomme sa cause parmi les réglages du catalogue (`pg_db_role_setting` : rôle dans la base, rôle, base) et donne la commande qui le rétablit.
- Retour arrière : `FuseauParDefautDeLaBase::retirer()`.

### Isolation

Aucune donnée : le réglage vaut pour toute la base, sans société ni établissement.

### Dans la maquette

La maquette n'a pas de serveur PostgreSQL : sa base, dans le navigateur, enregistre déjà tous les instants en UTC, et seule la classe Calendrier connaît un fuseau. Le refus d'un rôle qui n'est pas propriétaire et le diagnostic de `caisse:diagnostiquer` ne se prouvent que dans PILIQI (étape 15, `cahier/7-tests-de-piliqi/tests-generaux.md`).

## Fonction `sans_casse_ni_accents`

- Nom dans le code existant : fonction SQL `sans_casse_ni_accents(texte text)` (aucune table)
- Migration existante : `database/migrations/2026_10_02_100001_create_fonction_sans_casse_ni_accents.php`
- État : existe
- Ce qui change : rien ; elle se garde, avec `App\Domain\Recherche\RechercheSansAccents` et son test (lot L06, voir `cahier/8-reprise-du-code-existant/database.md`).

### Description

- `CREATE OR REPLACE FUNCTION sans_casse_ni_accents(texte text) RETURNS text LANGUAGE sql IMMUTABLE STRICT PARALLEL SAFE`, écrite par `RechercheSansAccents::creationDeLaFonction()` avec les fonctions natives de PostgreSQL, sans extension à installer. `OR REPLACE` : `migrate:fresh` supprime les tables, pas les fonctions.
- Son pliage, dans l'ordre :
  1. décomposition canonique : `normalize(texte, NFD)` ;
  2. retrait des diacritiques combinants des blocs U+0300–U+036F, U+1AB0–U+1AFF, U+1DC0–U+1DFF, U+20D0–U+20FF et U+FE20–U+FE2F ;
  3. minuscules : `lower(…)` ;
  4. remplacement des lettres que la décomposition ne sépare d'aucun accent et des apostrophes typographiques : æ → ae, œ → oe, ß → ss, ø → o, đ → d, ð → d, ħ → h, ı → i, ł → l, ŀ → l, ŧ → t, þ → th, ’ → ', ‘ → ', ʼ → '.
- Toute recherche de l'utilisateur passe la colonne et le terme cherché par cette fonction (`sans_casse_ni_accents(colonne) like sans_casse_ni_accents(?) escape '!'`) : « creme » trouve « Crème », « ECRAN » trouve « écran », « oeuf » trouve « Œuf ». Les caractères `%` et `_` tapés se cherchent tels quels, échappés par `!`.
- Elle sert aux colonnes de recherche des tableaux, aux listes de choix d'une fiche liée et aux recherches écrites à la main (produits, clients et services de la caisse, nom du client d'un document). Un test compare son pliage, sur toutes les lettres et tous les symboles courants, à celui que définit Unicode (`tests/Feature/Recherche/RechercheSansAccentsTest.php`).

### Isolation

La fonction ne lit aucune table : elle plie le texte qu'on lui donne. Une recherche reste une requête de son modèle, filtrée par `EtablissementScope` ou `SocieteScope` comme toute autre ; la fonction n'ouvre aucune ligne d'un autre établissement ni d'une autre société.

### Dans la maquette

Chaque recherche de la maquette plie la colonne et le terme par une seule fonction, qui suit exactement les quatre étapes ci-dessus, avec les mêmes blocs de diacritiques et les mêmes remplacements, pour que la maquette trouve ce que PILIQI trouve.
