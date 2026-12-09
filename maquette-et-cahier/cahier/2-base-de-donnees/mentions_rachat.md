# `mentions_rachat`

- Partie : [8 · Livre de police](partie-08-livre-de-police.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S47

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : MentionRachat · BelongsToEtablissement
- État : nouvelle
- Source : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S47
- Rôle : Une mention datée sous une ligne du livre : un complément, ou une correction qui justifie un mouvement de stock.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `rachat_id` | bigint | non | — |  |
| `nature` | varchar(20) | non | — | complement ou correction |
| `texte` | text | non | — |  |
| `objet_rachete_id` | bigint | oui | — | correction : l'objet corrigé |
| `ecart_cout` | bigint | oui | — | correction : nouveau coût moins l'ancien, en centimes |
| `ecrite_par` | bigint | non | — | compte auteur |
| `ecrite_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, rachat_id) → rachats (etablissement_id, id)
  - (etablissement_id, objet_rachete_id) → objets_rachetes (etablissement_id, id)
  - (societe_id, ecrite_par) → users (societe_id, id)
- Contraintes : 
  - `mentions_rachat_nature_connue` : `nature IN ('complement', 'correction')`
  - `mentions_rachat_correction_d_un_objet` : `nature = 'complement' OR objet_rachete_id IS NOT NULL`
- Déclencheurs : 
  - `mentions_rachat_ajout_seul_delete`
  - `mentions_rachat_ajout_seul_truncate`
  - `mentions_rachat_ajout_seul_update`
  - `mentions_rachat_auteur_de_l_etablissement`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'mentions_rachat' where not exists (select 1 from pg_constraint c where c.conrelid = 'mentions_rachat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from mentions_rachat t join rachats r on r.id = t.rachat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from mentions_rachat t join objets_rachetes r on r.id = t.objet_rachete_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from mentions_rachat t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ecrite_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from mentions_rachat t join affectations a on a.user_id = t.ecrite_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from mentions_rachat t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
