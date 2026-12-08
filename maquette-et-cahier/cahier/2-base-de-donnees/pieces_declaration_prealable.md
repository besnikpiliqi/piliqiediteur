# `pieces_declaration_prealable`

- Partie : [8 · Livre de police](partie-08-livre-de-police.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Cahier, partie 4 du 6 décembre 2026 ; S114

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : PieceDeclarationPrealable · BelongsToSociete
- État : nouvelle
- Source : Cahier, partie 4 du 6 décembre 2026 ; S114
- Étude : à revoir après l'étude des points de loi S10 à S26
- Rôle : Le fichier du récépissé ; remplacé sans être effacé.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `declaration_id` | bigint | non | — | déclaration du récépissé |
| `nom` | varchar(255) | non | — | nom du fichier reçu |
| `type_mime` | varchar(30) | non | — | type contrôlé |
| `taille` | integer | non | — | octets |
| `empreinte` | char(64) | non | — | SHA-256 du fichier |
| `chemin` | varchar(255) | oui | — | emplacement privé ; vide une fois effacé |
| `analysee_le` | timestamptz | oui | — | analyse antivirus |
| `bloquee_le` | timestamptz | oui | — | fichier bloqué par l'analyse |
| `menace` | varchar(255) | oui | — | menace trouvée |
| `remplacee_le` | timestamptz | oui | — | un nouveau fichier l'a remplacé |
| `deposee_par` | bigint | non | — | compte auteur |
| `deposee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, declaration_id) → declarations_prealables (societe_id, id)
  - (societe_id, deposee_par) → users (societe_id, id)
- Contraintes : 
  - `pieces_declaration_prealable_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : 
  - `pieces_declaration_prealable_sans_suppression_delete`
  - `pieces_declaration_prealable_sans_suppression_truncate`
  - `pieces_declaration_prealable_jamais_modifiees`
- S26 : garder l'original tel qu'il est reçu est à revoir après l'étude des points de loi.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'pieces_declaration_prealable' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_declaration_prealable'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_declaration_prealable t join declarations_prealables r on r.id = t.declaration_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from pieces_declaration_prealable t join users r on r.id = t.deposee_par where r.societe_id <> t.societe_id;
```
