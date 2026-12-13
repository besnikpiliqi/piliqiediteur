# `registres_juridiques`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M20-08 ; EF-M19-08 ; étude de la partie 18 : ne se crée pas : PILIQI ne tient pas les registres légaux et ne fait signer aucun procès-verbal (D3 ; C. com., R. 221-3)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : RegistreJuridique · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M20-08 ; EF-M19-08
- Rôle : Une inscription d'un registre légal dématérialisé.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `registre` | varchar(20) | non | — | decisions, mouvements_titres, personnel |
| `operation_id` | bigint | oui | — |  |
| `numero` | integer | non | — |  |
| `inscrit_le` | date | non | — |  |
| `contenu` | text | non | — |  |
| `empreinte` | char(64) | non | — |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (dossier_id, registre, numero)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, operation_id) → operations_juridiques (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `registres_juridiques_ajout_seul_delete`
  - `registres_juridiques_ajout_seul_truncate`
  - `registres_juridiques_ajout_seul_update`
- Ce que la société garde de ses registres légaux à la fin du lien n'est pas tranché : voir « Écarts sans décision ».

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'registres_juridiques' where not exists (select 1 from pg_constraint c where c.conrelid = 'registres_juridiques'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from registres_juridiques t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from registres_juridiques t join operations_juridiques r on r.id = t.operation_id where r.societe_id <> t.societe_id;
```
