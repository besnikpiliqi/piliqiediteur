# `variables_paie`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M19-04 ; S84

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : VariablePaie · BelongsToSociete (société cliente)
- État : nouvelle
- Source : EF-M19-04 ; S84
- Rôle : Une variable du mois saisie par la société dans « Mon cabinet ».

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société cliente |
| `cabinet_id` | bigint | non | — | société du cabinet du lien |
| `lien_id` | bigint | non | — | lien entre le cabinet et le client |
| `salarie_id` | bigint | non | — | salarié du dossier du cabinet |
| `mois` | char(7) | non | — | AAAA-MM |
| `nature` | varchar(20) | non | — | absence, heures, prime, note_de_frais |
| `valeur` | jsonb | non | — | détail saisi |
| `piece_deposee_id` | bigint | oui | — |  |
| `saisie_par` | bigint | non | — | compte du client qui a la case Paie |
| `saisie_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (cabinet_id, salarie_id) → salaries (societe_id, id)
  - (societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
  - (societe_id, saisie_par) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : aucune
- Déclencheurs : 
  - `variables_paie_ajout_seul_delete`
  - `variables_paie_ajout_seul_truncate`
  - `variables_paie_ajout_seul_update`
  - `variables_paie_d_un_lien_actif`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'variables_paie' where not exists (select 1 from pg_constraint c where c.conrelid = 'variables_paie'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from variables_paie t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from variables_paie t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Référence entre lignes
select t.id from variables_paie t join salaries r on r.id = t.salarie_id where r.societe_id <> t.cabinet_id;
-- Référence entre lignes
select t.id from variables_paie t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from variables_paie t join users r on r.id = t.saisie_par where r.societe_id <> t.societe_id;
-- Société visée
select t.id from variables_paie t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```
