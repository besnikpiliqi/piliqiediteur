# `lettres_mission`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M17-01 ; EF-M01-15 ; EF-M01-17 ; EF-M18-09

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : LettreMission · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M17-01 ; EF-M01-15 ; EF-M01-17 ; EF-M18-09
- Rôle : La lettre de mission, signée des deux côtés.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `modele` | varchar(60) | non | — | modèle du cabinet |
| `version` | integer | non | 1 |  |
| `honoraires_forfait` | bigint | oui | — | centimes par an |
| `honoraires_mensuels` | bigint | oui | — | centimes par mois |
| `taux_horaire` | bigint | oui | — | centimes par heure |
| `signee_cabinet_le` | timestamptz | oui | — |  |
| `signee_cabinet_par` | bigint | oui | — | expert-comptable signataire |
| `signee_cabinet_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `signee_client_le` | timestamptz | oui | — |  |
| `signee_client_par` | bigint | oui | — | compte du client lié |
| `signee_client_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `empreinte_pdf` | char(64) | oui | — |  |
| `remplacee_par_id` | bigint | oui | — | lettre de renouvellement |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, signee_cabinet_par) → users (societe_id, id)
  - signee_client_par → users (id) ; clé simple : le compte du client lié signe la lettre de mission du cabinet ; gardée par `lettres_mission_signataire_du_client_lie`
  - (societe_id, remplacee_par_id) → lettres_mission (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `lettres_mission_signee_figee`
  - `lettres_mission_signataire_du_client_lie`
- lettres_mission_signataire_du_client_lie : refuse un signataire du client (signee_client_par) qui n'est pas un compte de la société cliente du dossier, que désigne son lien (liens_cabinet).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lettres_mission' where not exists (select 1 from pg_constraint c where c.conrelid = 'lettres_mission'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lettres_mission t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from lettres_mission t join users r on r.id = t.signee_cabinet_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from lettres_mission t join users u on u.id = t.signee_client_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = t.societe_id and l.societe_id = u.societe_id);
-- Référence entre lignes
select t.id from lettres_mission t join lettres_mission r on r.id = t.remplacee_par_id where r.societe_id <> t.societe_id;
```
