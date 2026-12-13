# `lignes_lettrage`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M06-01 à EF-M06-03 ; étude de la partie 16 : clé au dossier (M16.44), ajout seul (D3)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : LigneLettrage · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M06-01 à EF-M06-03 ; étude de la partie 16 (M16.44)
- Rôle : Une ligne d'écriture prise dans un lettrage.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `lettrage_id` | bigint | non | — |  |
| `ligne_ecriture_id` | bigint | non | — |  |
| `montant` | bigint | non | — | centimes lettrés |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (societe_id, dossier_id, id)
  - (lettrage_id, ligne_ecriture_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, dossier_id, lettrage_id) → lettrages (societe_id, dossier_id, id)
  - (societe_id, dossier_id, ligne_ecriture_id) → lignes_ecriture (societe_id, dossier_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `lignes_lettrage_ajout_seul_update`
  - `lignes_lettrage_ajout_seul_delete`
  - `lignes_lettrage_ajout_seul_truncate`
  - `lignes_lettrage_un_seul_en_vigueur` : une ligne d'écriture validée n'est que dans un lettrage non annulé (D3 de l'étude de la partie 16)
  - `lignes_lettrage_meme_compte` : la ligne est validée, du compte et du compte auxiliaire de son lettrage

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_lettrage' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_lettrage'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_lettrage t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_lettrage t join lettrages r on r.id = t.lettrage_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from lignes_lettrage t join lignes_ecriture r on r.id = t.ligne_ecriture_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
```
