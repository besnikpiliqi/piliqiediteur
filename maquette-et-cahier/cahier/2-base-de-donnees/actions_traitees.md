# `actions_traitees`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `actions_traitees`
- Migration existante : `database/migrations/2026_10_14_100005_create_actions_traitees_table.php`
- État : à changer
- Ce qui change : societe_id s'ajoute ; user_id devient une clé composée vers un compte de la même société

## Description

- Ancien nom : `actions_traitees`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ActionTraitee · BelongsToEtablissement
- État : à changer : societe_id s'ajoute ; user_id devient une clé composée vers un compte de la même société

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de l'établissement |
| `etablissement_id` | bigint | non | — |  |
| `jeton` | uuid | non | — | secret : jeton de la demande |
| `action` | varchar(40) | non | — |  |
| `user_id` | bigint | non | — |  |
| `empreinte_demande` | char(64) | non | — | secret : empreinte de la demande |
| `resultat_type` | varchar(40) | oui | — | nom de NomsPolymorphes |
| `resultat_id` | bigint | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (etablissement_id, jeton)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
- user_id est une clé composée vers un compte de la société de l'établissement : la ligne porte societe_id, celle de son établissement, que tient la clé (societe_id, etablissement_id) ; le serveur n'y écrit que le compte de la session, et la base refuse le compte d'une autre société (un compte d'un cabinet n'ouvre jamais l'établissement d'un client). « Comptes cités » vérifie chaque nuit que le compte n'est pas un expert-comptable et qu'un compte de membre l'est de cet établissement.
- Un jeton déjà traité ne rend son résultat qu'après les mêmes contrôles de portée et d'autorisation qu'une demande neuve (`paiements-et-avoirs.md`) : un compte qui ne voit plus la cible ou n'a plus le droit reçoit exactement la réponse d'une demande neuve.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'actions_traitees' where not exists (select 1 from pg_constraint c where c.conrelid = 'actions_traitees'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from actions_traitees t join users u on u.id = t.user_id where u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from actions_traitees t join affectations a on a.user_id = t.user_id and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from actions_traitees t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
