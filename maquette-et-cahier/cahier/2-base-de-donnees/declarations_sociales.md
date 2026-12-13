# `declarations_sociales`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M19-06 ; EF-M19-07 ; EF-M19-08 ; étude de la partie 18 : ne se crée pas : la DSN d'un mois et d'un établissement employeur est dans `dsn_societe` de la société (D2, Q18.3, option recommandée ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : DeclarationSociale · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M19-06 ; EF-M19-07 ; EF-M19-08
- Rôle : Une DSN ou une DPAE.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nature` | varchar(25) | non | — | dsn_mensuelle, dsn_evenementielle, dpae |
| `mois` | char(7) | oui | — |  |
| `salarie_id` | bigint | oui | — |  |
| `evenement` | varchar(30) | oui | — | arret, reprise, fin_de_contrat, embauche |
| `statut` | varchar(15) | non | preparee | preparee, deposee, acceptee, rejetee |
| `reference` | varchar(100) | oui | — |  |
| `deposee_le` | timestamptz | oui | — |  |
| `deposee_par` | bigint | oui | — | compte auteur |
| `deposee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, deposee_par) → users (societe_id, id)
  - (societe_id, salarie_id) → salaries (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'declarations_sociales' where not exists (select 1 from pg_constraint c where c.conrelid = 'declarations_sociales'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from declarations_sociales t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from declarations_sociales t join users r on r.id = t.deposee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from declarations_sociales t join salaries r on r.id = t.salarie_id where r.societe_id <> t.societe_id;
```
