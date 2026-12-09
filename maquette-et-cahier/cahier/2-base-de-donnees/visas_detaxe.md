# `visas_detaxe`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `visas_detaxe`
- Migration existante : `database/migrations/2026_10_03_100009_create_visas_detaxe_table.php`
- État : à changer
- Ce qui change : un bordereau dont l'annulation est notée ne reçoit plus de visa (G10)

## Description

- Ancien nom : `visas_detaxe`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : VisaDetaxe · BelongsToEtablissement
- État : à changer : un bordereau dont l'annulation est notée ne reçoit plus de visa (G10)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `bordereau_detaxe_id` | bigint | non | — |  |
| `date_visa` | date | non | — |  |
| `note_par` | bigint | oui | — |  |
| `note_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (etablissement_id, bordereau_detaxe_id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, note_par) → users (societe_id, id)
  - (etablissement_id, bordereau_detaxe_id) → bordereaux_detaxe (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `visas_detaxe_ajout_seul_delete`
  - `visas_detaxe_ajout_seul_truncate`
  - `visas_detaxe_ajout_seul_update`
  - `visas_detaxe_bordereau_non_annule`
- Ce que font ses déclencheurs :
  - `visas_detaxe_bordereau_non_annule` : verrouille le bordereau, puis refuse le visa d'un bordereau dont l'annulation est notée dans `annulations_bordereau_detaxe` (G10) ; le geste qui note l'annulation verrouille le même bordereau, si bien qu'un visa et une annulation simultanés ne passent pas tous les deux.
- Un visa manuel de la douane sur le formulaire papier se note même quand PABLO montre le bordereau annulé par la douane : seule l'annulation notée par l'établissement le refuse (G10).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'visas_detaxe' where not exists (select 1 from pg_constraint c where c.conrelid = 'visas_detaxe'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from visas_detaxe t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.note_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from visas_detaxe t join affectations a on a.user_id = t.note_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from visas_detaxe t join bordereaux_detaxe r on r.id = t.bordereau_detaxe_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from visas_detaxe t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
