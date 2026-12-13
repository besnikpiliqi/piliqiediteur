# `invitations_cabinet`

- Partie : [3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : `invitations_cabinet`
- Migration existante : `database/migrations/2026_10_02_100022_create_invitations_cabinet_table.php`
- État : à changer
- Ce qui change : vise le dossier ; ses établissements choisis sont dans `invitations_cabinet_etablissements` ; plus de type d'activité, une société invitée étant toujours du type « Entreprise » (étude de la partie 13, C13.4) ; une invitation ouverte au plus par cabinet et par SIREN (S42), déjà en base ; étude de la partie 23 (C23.2) : le lien porte l'uuid public de sa ligne et un secret ; `jeton_hache` garde l'empreinte SHA-256 du secret, comparée en temps constant, sans unicité dans tout le logiciel

## Description

- Ancien nom : `invitations_cabinet`
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : InvitationCabinet · BelongsToSociete
- État : à changer : vise le dossier ; ses établissements choisis sont dans `invitations_cabinet_etablissements` ; plus de type d'activité (C13.4) ; une invitation ouverte au plus par cabinet et par SIREN (S42), déjà en base ; uuid public du lien, empreinte sans unicité (C23.2)
- Étude : revue par l'étude de la partie 13 (C13.4, M13.38)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : uuid public que porte le lien de l'invitation (`<uuid>.<secret>`) ; désigne la ligne |
| `societe_id` | bigint | non | — |  |
| `siren` | char(9) | non | — |  |
| `dossier_id` | bigint | non | — | dossier du cabinet pour lequel il invite |
| `email` | varchar(255) | non | — |  |
| `jeton_hache` | char(64) | non | — | secret : SHA-256 du secret du lien, en hexadécimal, comparée en temps constant ; sans unicité (C23.2) |
| `invitee_par` | bigint | non | — |  |
| `invitee_par_nom` | varchar(255) | non | — |  |
| `etat` | varchar(20) | non | — | ouverte, acceptee, refusee, expiree, retiree, caduque ou non_activee |
| `expire_le` | timestamptz | non | — |  |
| `close_le` | timestamptz | oui | — |  |
| `retiree_par` | bigint | oui | — |  |
| `retiree_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - invitations_cabinet_une_ouverte_par_siren : (societe_id, siren) où etat = 'ouverte'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, invitee_par) → users (societe_id, id)
  - (societe_id, retiree_par) → users (societe_id, id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : 
  - `invitations_cabinet_etat_connu` : `etat IN ('ouverte', 'acceptee', 'refusee', 'expiree', 'retiree', 'caduque', 'non_activee')`
- Déclencheurs : 
  - `invitations_d_un_cabinet`
- La société invitée est toujours du type « Entreprise » (`inscription-et-verification.md`, `cabinets.md`) : aucune colonne ne le porte. Le client voit en lecture seule, à l'activation, les établissements et les activités que le cabinet a choisis (`invitations_cabinet_etablissements`) et ne choisit que son mot de passe ; l'adresse de l'invitation devient son adresse de connexion (S72).
- `caduque` : rendue caduque par PILIQI quand le SIREN est inscrit autrement ; `non_activee` : activation refusée parce que l'adresse est déjà celle d'un propriétaire ; le cabinet voit « Close » ou « Non activée », jamais la raison (`cabinets.md`).
- Index : (societe_id, etat, expire_le), pour la liste et l'expiration (`developpement.md`, « Vitesse »).

- Aucune unicité sur `jeton_hache` (C23.2 de l'étude de la partie 23, comme C22.2) : l'uuid public, tiré au hasard, désigne la ligne comme tout uuid (RG-BD-06) ; le secret se compare à son empreinte en temps constant ; un lien inconnu, faux, expiré ou d'une autre société reçoit la même réponse.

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
