# `lignes_import_fichier`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 19 : l'état de chaque ligne d'un import de l'établissement (prête, à vérifier, refusée, appliquée), sa raison et son choix, ses valeurs effacées avec le fichier (D4, D5 ; M19.48, M19.50)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneImportFichier · BelongsToEtablissement
- État : nouvelle
- Source : étude de la partie 19 (D4, D5, M19.48, M19.50) ; `catalogue.md`, « Import » ; `cahier/4`, R303 et R304
- Rôle : Une ligne d'un fichier importé dans un établissement : son rang, son état, la raison d'un refus ou d'une vérification et, tant que le fichier est gardé, ses valeurs lues pour l'aperçu et l'application.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base (choix d'une ligne à vérifier) |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `import_fichier_id` | bigint | non | — | import de la ligne |
| `rang` | integer | non | — | rang dans le fichier, en-tête exclu, à partir de 1 |
| `statut` | varchar(20) | non | — | prete, a_verifier, refusee ou appliquee |
| `choisie` | boolean | non | false | ligne à vérifier choisie pour « Importer » |
| `raison` | text | oui | — | pour une ligne à vérifier ou refusée : sa raison et la colonne en cause, sans recopier la ligne |
| `valeurs` | jsonb | oui | — | valeurs lues de la ligne, chaque cellule gardée comme du texte, pour l'aperçu et l'application ; vidées avec le fichier de l'import |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière écriture |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (import_fichier_id, rang)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, import_fichier_id) → imports_fichiers (etablissement_id, id)
- Contraintes : 
  - `lignes_import_fichier_statut_connu` : `statut IN ('prete', 'a_verifier', 'refusee', 'appliquee')`
  - `lignes_import_fichier_rang_positif` : `rang >= 1`
  - `lignes_import_fichier_raison_ecrite` : `statut NOT IN ('a_verifier', 'refusee') OR raison ~ '\S'`
  - `lignes_import_fichier_choix_d_une_ligne_a_verifier` : `NOT choisie OR statut IN ('a_verifier', 'appliquee')`
  - `lignes_import_fichier_valeurs_en_objet` : `valeurs IS NULL OR jsonb_typeof(valeurs) = 'object'`
- Déclencheurs : 
  - `lignes_import_fichier_sans_suppression_delete`
  - `lignes_import_fichier_sans_suppression_truncate`
  - `lignes_import_fichier_de_son_import_en_cours`
- Ce que font ses déclencheurs : 
  - `lignes_import_fichier_de_son_import_en_cours` : refuse l'ajout et la modification d'une ligne d'un import appliqué ou abandonné, hors l'effacement de ses valeurs avec le fichier ; refuse le choix d'une ligne ailleurs qu'à l'état a_importer de son import, et le passage à appliquee ailleurs qu'à son état application.
- Le rapport téléchargeable des refus se lit sur ces lignes (rang, raison), sans le contenu des lignes ; la recherche des doublons d'une ligne lit les index d'unicité de l'établissement (référence normalisée, nom normalisé, SIREN, code-barres), jamais toutes les fiches, et ne cite aucune ligne d'ailleurs.
- Index : (etablissement_id, import_fichier_id, statut, rang), cinquante lignes par page (`developpement.md`, « Vitesse »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_import_fichier' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_import_fichier'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_import_fichier t join imports_fichiers r on r.id = t.import_fichier_id where r.etablissement_id <> t.etablissement_id;
-- Valeurs gardées après l'effacement du fichier
select t.id from lignes_import_fichier t join imports_fichiers r on r.id = t.import_fichier_id where r.fichier_efface_le is not null and t.valeurs is not null;
```
