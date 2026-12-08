# `declarations_fiscales`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M08 ; EF-M14 ; EF-M18-15 ; EF-M25 ; S80, S98

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : DeclarationFiscale · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M08 ; EF-M14 ; EF-M18-15 ; EF-M25 ; S80, S98
- Rôle : Une déclaration préparée par le cabinet.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | oui | — |  |
| `formulaire` | varchar(20) | non | — | 3310-CA3, 3517-S, 3519, 2571, 2572, 1330-CVAE, 1329, DAS2, 2065, 2031, 2033, 2035, 2050, 2042, 2044, 2561, 2777 et les autres de M25 |
| `millesime` | smallint | non | — |  |
| `periode_du` | date | non | — |  |
| `periode_au` | date | non | — |  |
| `statut` | varchar(25) | non | en_preparation | en_preparation, a_accorder, question, accordee, transmise, acceptee, rejetee, sans_objet |
| `motif_sans_objet` | varchar(255) | oui | — |  |
| `accord_par` | bigint | oui | — | propriétaire de la société cliente (S80) |
| `accord_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `accord_le` | timestamptz | oui | — |  |
| `montant_du` | bigint | oui | — | centimes |
| `credit` | bigint | oui | — | centimes |
| `publiee_le` | timestamptz | oui | — | publiée dans l'espace société |
| `preparee_par` | bigint | non | — | compte auteur |
| `preparee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - accord_par → users (id) ; clé simple : le propriétaire de la société cliente donne l'accord ; gardée par `declarations_fiscales_accord_du_proprietaire`
  - (societe_id, preparee_par) → users (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
- Contraintes : 
  - `declarations_fiscales_dans_l_ordre` : `periode_du <= periode_au`
  - `declarations_fiscales_sans_objet_motive` : `(statut = 'sans_objet') = (motif_sans_objet IS NOT NULL)`
  - `declarations_fiscales_accord_entier` : `(accord_le IS NULL) = (accord_par IS NULL)`
- Déclencheurs : 
  - `declarations_fiscales_accord_du_proprietaire`
  - `declarations_fiscales_transmise_figee`
- declarations_fiscales_accord_du_proprietaire : seul le propriétaire de la société cliente donne l'accord sur une CA3 ; le cabinet télétransmet dès l'accord (S80).
- La liasse fiscale et les déclarations complémentaires sont des déclarations de cette table ; une période est déclarée quand sa déclaration est déposée (S98).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'declarations_fiscales' where not exists (select 1 from pg_constraint c where c.conrelid = 'declarations_fiscales'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from declarations_fiscales t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from declarations_fiscales t join users u on u.id = t.accord_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = t.societe_id and l.societe_id = u.societe_id);
-- Compte cité
select t.id from declarations_fiscales t join users r on r.id = t.preparee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from declarations_fiscales t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
```
