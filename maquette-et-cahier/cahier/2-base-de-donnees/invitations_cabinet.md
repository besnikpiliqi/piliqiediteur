# `invitations_cabinet`

- Partie : [3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : `invitations_cabinet`
- Migration existante : `database/migrations/2026_10_02_100022_create_invitations_cabinet_table.php`
- État : à changer
- Ce qui change : vise le dossier et porte le type d'activité choisi par le cabinet (S72) ; une invitation ouverte au plus par cabinet et par SIREN (S42), déjà en base

## Description

- Ancien nom : `invitations_cabinet`
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : InvitationCabinet · BelongsToSociete
- État : à changer : vise le dossier et porte le type d'activité choisi par le cabinet (S72) ; une invitation ouverte au plus par cabinet et par SIREN (S42), déjà en base
- Étude : à revoir après l'étude des types d'activité

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `siren` | char(9) | non | — |  |
| `dossier_id` | bigint | non | — | dossier du cabinet pour lequel il invite |
| `type_activite` | varchar(20) | non | — | commerce ou services, choisi par le cabinet, jamais cabinet (S72) |
| `email` | varchar(255) | non | — |  |
| `jeton_hache` | char(64) | non | — | unique |
| `invitee_par` | bigint | non | — |  |
| `invitee_par_nom` | varchar(255) | non | — |  |
| `etat` | varchar(20) | non | — |  |
| `expire_le` | timestamptz | non | — |  |
| `close_le` | timestamptz | oui | — |  |
| `retiree_par` | bigint | oui | — |  |
| `retiree_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (jeton_hache)
  - invitations_cabinet_une_ouverte_par_siren : (societe_id, siren) où etat = 'ouverte'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, invitee_par) → users (societe_id, id)
  - (societe_id, retiree_par) → users (societe_id, id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : 
  - `invitations_cabinet_type_connu` : `type_activite IN ('commerce', 'services')`
- Déclencheurs : 
  - `invitations_d_un_cabinet`
- Le client voit le type en lecture seule à l'activation et ne choisit que son mot de passe ; l'adresse de l'invitation devient son adresse de connexion (S72).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'invitations_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'invitations_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from invitations_cabinet t join users r on r.id = t.invitee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from invitations_cabinet t join users r on r.id = t.retiree_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from invitations_cabinet t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```
