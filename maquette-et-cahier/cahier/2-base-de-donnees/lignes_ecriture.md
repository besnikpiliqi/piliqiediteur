# `lignes_ecriture`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M04-01 à EF-M04-12 ; étude de la partie 16 : clé au dossier (M16.44), uuid (M16.45)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : LigneEcriture · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M04-01 à EF-M04-12 ; étude de la partie 16 (M16.44, M16.45)
- Rôle : Une ligne d'écriture, au débit ou au crédit.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne la ligne dans les écrans |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `ecriture_id` | bigint | non | — |  |
| `compte_id` | bigint | non | — |  |
| `tiers_id` | bigint | oui | — |  |
| `libelle` | varchar(255) | oui | — |  |
| `debit` | bigint | non | 0 | centimes |
| `credit` | bigint | non | 0 | centimes |
| `montant_devise` | bigint | oui | — | centimes de la devise |
| `code_devise` | char(3) | oui | — | ISO 4217 |
| `cours` | bigint | oui | — | millionièmes |
| `code_tva` | varchar(10) | oui | — |  |
| `analytique` | jsonb | oui | — | ventilation par axe et section |
| `echeance` | date | oui | — |  |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (societe_id, dossier_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, dossier_id, ecriture_id) → ecritures (societe_id, dossier_id, id)
  - (societe_id, dossier_id, compte_id) → comptes_dossier (societe_id, dossier_id, id)
  - (societe_id, dossier_id, tiers_id) → tiers_dossier (societe_id, dossier_id, id)
- Contraintes : 
  - `lignes_ecriture_un_sens` : `debit >= 0 AND credit >= 0 AND (debit = 0 OR credit = 0)`
- Déclencheurs : 
  - `lignes_ecriture_d_une_ecriture_en_brouillard`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_ecriture' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_ecriture'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_ecriture t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_ecriture t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from lignes_ecriture t join comptes_dossier r on r.id = t.compte_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from lignes_ecriture t join tiers_dossier r on r.id = t.tiers_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
```
