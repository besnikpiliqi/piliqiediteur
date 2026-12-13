# `paiements_sous_mandat`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 18 : le paiement de cotisations ou d'impôt que le cabinet fait hors de PILIQI sous le mandat spécial de la lettre de mission, noté dans le dossier (D6 ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : PaiementSousMandat · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 18 (D6, C18.6) ; `missions-du-cabinet.md`, « Missions d'un dossier » ; décret n° 2012-432, art. 151-3
- Rôle : Un paiement d'une dette fiscale ou sociale du client que le cabinet a fait hors de PILIQI sous mandat spécial, noté avec sa pièce ; PILIQI ne paie rien.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `lettre_mission_id` | bigint | non | — | lettre de mission signée qui porte le mandat spécial |
| `paye_le` | date | non | — |  |
| `montant` | bigint | non | — | centimes |
| `organisme` | varchar(150) | non | — |  |
| `objet` | varchar(150) | non | — | cotisations, impôt et période |
| `piece_chemin` | varchar(255) | non | — |  |
| `piece_empreinte` | char(64) | non | — |  |
| `note_par` | bigint | non | — | compte du cabinet |
| `note_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, lettre_mission_id) → lettres_mission (societe_id, id)
  - (societe_id, note_par) → users (societe_id, id)
- Contraintes : 
  - `paiements_sous_mandat_montant_positif` : `montant > 0`
- Déclencheurs : 
  - `paiements_sous_mandat_ajout_seul_update`
  - `paiements_sous_mandat_ajout_seul_delete`
  - `paiements_sous_mandat_ajout_seul_truncate`
- Index : (societe_id, dossier_id, paye_le).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'paiements_sous_mandat' where not exists (select 1 from pg_constraint c where c.conrelid = 'paiements_sous_mandat'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from paiements_sous_mandat t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from paiements_sous_mandat t join lettres_mission r on r.id = t.lettre_mission_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from paiements_sous_mandat t join users r on r.id = t.note_par where r.societe_id <> t.societe_id;
```
