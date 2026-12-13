# `rapprochements_bancaires`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M05-09 ; EF-M05-10 ; étude de la partie 16 : clé au dossier (M16.44), uuid (M16.45), état arrêté par relevé, en ajout seul, écart expliqué (D3)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : RapprochementBancaire · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M05-09 ; EF-M05-10 ; étude de la partie 16 (M16.44, M16.45)
- Rôle : L'état de rapprochement d'un compte, arrêté pour un relevé, en ajout seul.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne l'état de rapprochement dans les écrans |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_bancaire_dossier_id` | bigint | non | — |  |
| `releve_id` | bigint | oui | — | relevé importé dont l'état est arrêté (D3 de l'étude de la partie 16) |
| `arrete_au` | date | non | — | date de fin du relevé |
| `solde_releve` | bigint | non | — | centimes |
| `solde_comptable` | bigint | non | — | centimes |
| `ecart` | bigint | non | — | centimes |
| `justification` | text | oui | — | explication écrite, exigée si l'écart n'est pas nul |
| `etabli_par` | bigint | non | — | compte auteur |
| `etabli_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (societe_id, dossier_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, etabli_par) → users (societe_id, id)
  - (societe_id, dossier_id, compte_bancaire_dossier_id) → comptes_bancaires_dossier (societe_id, dossier_id, id)
  - (societe_id, dossier_id, releve_id) → releves_bancaires (societe_id, dossier_id, id)
- Contraintes : 
  - `rapprochements_bancaires_ecart` : `ecart = solde_releve - solde_comptable`
  - `rapprochements_bancaires_ecart_explique` : `ecart = 0 OR justification IS NOT NULL`
- Déclencheurs : 
  - `rapprochements_bancaires_ajout_seul_update`
  - `rapprochements_bancaires_ajout_seul_delete`
  - `rapprochements_bancaires_ajout_seul_truncate`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'rapprochements_bancaires' where not exists (select 1 from pg_constraint c where c.conrelid = 'rapprochements_bancaires'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from rapprochements_bancaires t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from rapprochements_bancaires t join users r on r.id = t.etabli_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from rapprochements_bancaires t join comptes_bancaires_dossier r on r.id = t.compte_bancaire_dossier_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from rapprochements_bancaires t join releves_bancaires r on r.id = t.releve_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
```
