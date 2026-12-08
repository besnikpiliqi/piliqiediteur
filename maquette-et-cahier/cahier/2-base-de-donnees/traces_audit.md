# `traces_audit`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : `traces_audit`
- Migration existante : `database/migrations/2026_10_02_100010_create_traces_audit_table.php`
- État : à changer
- Ce qui change : entree_audit_id devient la clé composée (societe_id, entree_audit_id) vers journal_audit (societe_id, id) (RG-BD-02)

## Description

- Ancien nom : `traces_audit`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : TraceAudit · BelongsToSociete
- État : à changer : entree_audit_id devient la clé composée (societe_id, entree_audit_id) vers journal_audit (societe_id, id) (RG-BD-02)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `entree_audit_id` | bigint | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `ip` | varchar(45) | oui | — |  |
| `agent_utilisateur` | varchar(255) | oui | — |  |
| `expire_le` | timestamptz | non | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - clé primaire (entree_audit_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, entree_audit_id) → journal_audit (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `traces_audit_effacement_apres_expiration_delete`
  - `traces_audit_effacement_apres_expiration_truncate`
  - `traces_audit_effacement_apres_expiration_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'traces_audit' where not exists (select 1 from pg_constraint c where c.conrelid = 'traces_audit'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.entree_audit_id from traces_audit t join journal_audit r on r.id = t.entree_audit_id where r.societe_id <> t.societe_id;
```
