# `vigilances_lcbft`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M01-10 ; EF-M17-07 ; RG-M18-05

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : VigilanceLcbft · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M01-10 ; EF-M17-07 ; RG-M18-05
- Rôle : Le niveau de vigilance anti-blanchiment et ses revues.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `niveau` | varchar(10) | non | — | simple, normal ou renforce |
| `questionnaire` | jsonb | non | — | réponses au questionnaire |
| `revue_le` | date | non | — |  |
| `prochaine_revue_le` | date | non | — |  |
| `revue_par` | bigint | non | — | compte auteur |
| `revue_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, revue_par) → users (societe_id, id)
- Contraintes : 
  - `vigilances_lcbft_niveau_connu` : `niveau IN ('simple', 'normal', 'renforce')`
- Déclencheurs : 
  - `vigilances_lcbft_ajout_seul_delete`
  - `vigilances_lcbft_ajout_seul_truncate`
  - `vigilances_lcbft_ajout_seul_update`
- Privée au cabinet : le client lié ne la lit jamais (RG-M18-05).
- vigilances_lcbft_ajout_seul_delete laisse passer la seule fonction d'effacement de la vigilance, cinq ans après `dossiers_cabinet.fin_relation_le`, inscrite au journal d'audit du cabinet (CMF, L. 561-12 ; `caisse-et-clotures.md`, « Seules s'effacent »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'vigilances_lcbft' where not exists (select 1 from pg_constraint c where c.conrelid = 'vigilances_lcbft'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from vigilances_lcbft t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from vigilances_lcbft t join users r on r.id = t.revue_par where r.societe_id <> t.societe_id;
```
