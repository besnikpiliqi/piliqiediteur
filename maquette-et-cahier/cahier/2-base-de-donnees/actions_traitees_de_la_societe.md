# `actions_traitees_de_la_societe`

- Partie : [12 · Tableau de bord, téléchargements, notifications](partie-12-tableau-de-bord-et-notifications.md)
- Niveau : Société
- Nom dans le code existant : `actions_traitees_de_la_societe`
- Migration existante : `database/migrations/2026_10_14_100010_create_actions_traitees_de_la_societe_table.php`
- État : existe
- Ce qui change : —
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `actions_traitees_de_la_societe`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ActionTraiteeDeLaSociete · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `jeton` | uuid | non | — | secret : jeton de la demande |
| `action` | varchar(40) | non | — |  |
| `user_id` | bigint | non | — |  |
| `empreinte_demande` | char(64) | non | — | secret : empreinte de la demande |
| `resultat_type` | varchar(40) | oui | — | nom de NomsPolymorphes |
| `resultat_id` | bigint | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (societe_id, jeton)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, user_id) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
- user_id est une clé composée vers un compte de la société : le serveur n'y écrit que le compte de la session, de la société, et la base refuse le compte d'une autre société. Si le module 14 fait écrire ici les jetons des gestes sur les charges au nom d'un compte du cabinet lié (partie 3, « Revue des tables »), il déclare la clé simple avec sa raison et son déclencheur, comme journal_audit, et le contrôle « Compte cité » de cette table admet alors le cabinet lié.
- Un jeton déjà traité ne rend son résultat qu'après les mêmes contrôles de portée et d'autorisation qu'une demande neuve (`paiements-et-avoirs.md`).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'actions_traitees_de_la_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'actions_traitees_de_la_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from actions_traitees_de_la_societe t join users u on u.id = t.user_id where u.societe_id <> t.societe_id;
```
