# `pieces_rachat`

- Partie : [8 · Livre de police](partie-08-livre-de-police.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S21, S22, S114

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PieceRachat · BelongsToEtablissement
- État : nouvelle
- Source : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S21, S22, S114
- Étude : à revoir après l'étude des points de loi S10 à S26
- Rôle : Une pièce d'un rachat : photo de l'objet, bon signé ou copie de la pièce d'identité.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `rachat_id` | bigint | non | — |  |
| `nature` | varchar(20) | non | — | photo_objet, bon_signe ou piece_identite |
| `mention_id` | bigint | oui | — | mention qui l'ajoute après le rachat |
| `nom` | varchar(255) | non | — | nom du fichier reçu |
| `type_mime` | varchar(30) | non | — | type contrôlé |
| `taille` | integer | non | — | octets |
| `empreinte` | char(64) | non | — | SHA-256 du fichier |
| `chemin` | varchar(255) | oui | — | emplacement privé ; vide une fois effacé |
| `analysee_le` | timestamptz | oui | — | analyse antivirus |
| `bloquee_le` | timestamptz | oui | — | fichier bloqué par l'analyse |
| `menace` | varchar(255) | oui | — | menace trouvée |
| `effacee_le` | timestamptz | oui | — | copie de la pièce d'identité effacée au bout de dix ans (S22) |
| `ajoutee_par` | bigint | non | — | compte auteur |
| `ajoutee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, rachat_id) → rachats (etablissement_id, id)
  - (etablissement_id, mention_id) → mentions_rachat (etablissement_id, id)
  - (societe_id, ajoutee_par) → users (societe_id, id)
- Contraintes : 
  - `pieces_rachat_nature_connue` : `nature IN ('photo_objet', 'bon_signe', 'piece_identite')`
  - `pieces_rachat_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : 
  - `pieces_rachat_jamais_modifiees`
  - `pieces_rachat_effacement_apres_dix_ans`
  - `pieces_rachat_complement_par_une_mention`
- pieces_rachat_complement_par_une_mention : une copie de la pièce d'identité jointe après coup vise sa mention.
- S22 et S26 sont à revoir après l'étude des points de loi.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'pieces_rachat' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_rachat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_rachat t join rachats r on r.id = t.rachat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from pieces_rachat t join mentions_rachat r on r.id = t.mention_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from pieces_rachat t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ajoutee_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from pieces_rachat t join affectations a on a.user_id = t.ajoutee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from pieces_rachat t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
