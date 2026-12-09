# `annulations_bordereau_detaxe`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : G10 (`territoires-et-ventes-hors-de-france.md`, « Détaxe » : l'annulation d'un bordereau notée sur la fiche du ticket, en ajout seul, par qui note les bordereaux)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : AnnulationBordereauDetaxe · BelongsToEtablissement
- État : nouvelle
- Source : G10 (`territoires-et-ventes-hors-de-france.md`, « Détaxe » : l'annulation d'un bordereau notée sur la fiche du ticket, en ajout seul, par qui note les bordereaux)
- Rôle : L'annulation dans PABLO d'un bordereau de détaxe, notée par l'établissement après un avoir sur son ticket : sa date, son auteur et le numéro du nouveau bordereau s'il y en a un ; un bordereau annulé ne reçoit plus de visa.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement du bordereau |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `bordereau_detaxe_id` | bigint | non | — | le bordereau annulé, de cet établissement |
| `date_annulation` | date | non | — | jour de l'annulation dans PABLO, au calendrier de l'établissement |
| `numero_nouveau_bordereau` | varchar(30) | oui | — | numéro du nouveau bordereau émis pour les articles qui restent, s'il y en a un |
| `note_par` | bigint | oui | — | compte qui note les bordereaux et note l'annulation |
| `note_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | non | — | instant où l'annulation est notée |

- Unicités : 
  - (etablissement_id, bordereau_detaxe_id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, note_par) → users (societe_id, id)
  - (etablissement_id, bordereau_detaxe_id) → bordereaux_detaxe (etablissement_id, id)
- Contraintes : 
  - `annulations_bordereau_detaxe_numero_ecrit` : `numero_nouveau_bordereau IS NULL OR numero_nouveau_bordereau ~ '\S'`
- Déclencheurs : 
  - `annulations_bordereau_detaxe_ajout_seul_delete`
  - `annulations_bordereau_detaxe_ajout_seul_truncate`
  - `annulations_bordereau_detaxe_ajout_seul_update`
- Une seule annulation par bordereau : deux annulations du même bordereau en même temps n'en gardent qu'une, l'autre est refusée par l'unicité (geste `detaxe.annulation`, module 7) ; `visas_detaxe_bordereau_non_annule` refuse ensuite tout visa de ce bordereau.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'annulations_bordereau_detaxe' where not exists (select 1 from pg_constraint c where c.conrelid = 'annulations_bordereau_detaxe'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from annulations_bordereau_detaxe t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.note_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from annulations_bordereau_detaxe t join affectations a on a.user_id = t.note_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from annulations_bordereau_detaxe t join bordereaux_detaxe r on r.id = t.bordereau_detaxe_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from annulations_bordereau_detaxe t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Visa d'un bordereau annulé par l'établissement
select v.id from visas_detaxe v join annulations_bordereau_detaxe t on t.etablissement_id = v.etablissement_id and t.bordereau_detaxe_id = v.bordereau_detaxe_id where v.created_at > t.created_at;
```
