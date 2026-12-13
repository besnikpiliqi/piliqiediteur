# `invitations_cabinet_etablissements`

- Partie : [3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 13, C13.4 et M13.38 ; `cabinets.md`, « (a) Entreprise pas encore inscrite »

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : InvitationCabinetEtablissement · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : `cabinets.md`, « (a) Entreprise pas encore inscrite » ; étude de la partie 13, C13.4, M13.38
- Rôle : Un établissement actif du SIREN invité, lu au répertoire Sirene, que le cabinet choisit en invitant, avec les activités qu'il lui donne ; la société naît avec ces établissements à l'acceptation.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `invitation_id` | bigint | non | — | invitation du cabinet |
| `nic` | char(5) | non | — | NIC de l'établissement, lu au répertoire Sirene |
| `nom` | varchar(255) | non | — | enseigne ou nom lu au répertoire |
| `adresse` | varchar(255) | non | — | adresse lue au répertoire |
| `code_activite` | varchar(6) | oui | — | code lu au répertoire, qui propose les activités |
| `activites` | jsonb | non | — | activités confirmées par le cabinet, prises dans la liste fermée des activités |
| `lu_au_repertoire_le` | timestamptz | non | — | instant de la lecture |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (invitation_id, nic)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, invitation_id) → invitations_cabinet (societe_id, id)
- Contraintes : 
  - `invitations_cabinet_etablissements_nic_chiffres` : `nic ~ '^[0-9]{5}$'`
- Déclencheurs : 
  - `invitations_cabinet_etablissements_figes`
- invitations_cabinet_etablissements_figes : refuse toute ligne ajoutée, changée ou supprimée une fois l'invitation envoyée ; une invitation qui ne convient pas se retire, et le cabinet en envoie une nouvelle.
- Au moins un établissement par invitation, contrôlé dans la transaction de l'envoi ; à l'acceptation, PILIQI relit chaque NIC au répertoire Sirene et refuse si l'un n'est plus actif.
- La personne invitée voit ces lignes en lecture seule à l'activation ; jamais le dossier du cabinet ni ses autres invitations.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'invitations_cabinet_etablissements' where not exists (select 1 from pg_constraint c where c.conrelid = 'invitations_cabinet_etablissements'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from invitations_cabinet_etablissements t join invitations_cabinet r on r.id = t.invitation_id where r.societe_id <> t.societe_id;
```
