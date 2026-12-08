# `notifications`

- Partie : [12 · Tableau de bord, téléchargements, notifications](partie-12-tableau-de-bord-et-notifications.md)
- Niveau : Dérivée
- Nom dans le code existant : `notifications`
- Migration existante : `database/migrations/2026_10_13_100001_create_notifications_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `notifications`
- Niveau : Dérivée · portée `DERIVEE`
- Modèle et scope : Notification de Laravel, lue par son compte
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | uuid | non | — | clé primaire |
| `type` | varchar(255) | non | — |  |
| `notifiable_type` | varchar(255) | non | — | référence polymorphe : nom de NomsPolymorphes (utilisateur) |
| `notifiable_id` | bigint | non | — | référence polymorphe |
| `data` | json | non | — | clé du message et ses paramètres, des textes (noms, dates) ; une ligne n'y serait citée que par son uuid, sous une clé déclarée en « références json » : aucune au module 1 |
| `read_at` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - clé primaire (id)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
- Les données (data) qui citent une ligne sont contrôlées par « Références polymorphes ».
- Destinataires (LP-16, `isolation-et-lectures.md`) : la lecture permise qui dit qui recevra une notification désigne chaque destinataire par son rôle, `{ destinataire: 'proprietaire' }`, jamais par l'uuid de son compte, que le lecteur (un vendeur, un responsable) ne voit pas ; PILIQI fait de même dans la réponse de l'écran.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Tables dérivées et racine
-- notifications : son compte porte la société
select n.id from notifications n left join users u on u.id = n.notifiable_id where n.notifiable_type = 'utilisateur' and u.id is null;
-- Références polymorphes
-- notifications : société de son compte, ou client de son cabinet, et établissement de cette société, cités par leur uuid, jamais par leur id
select n.id from notifications n left join users u on u.id = n.notifiable_id and n.notifiable_type = 'utilisateur' left join societes s on s.uuid::text = n.data::jsonb ->> 'societe' left join etablissements m on m.uuid::text = n.data::jsonb ->> 'etablissement' where u.id is null or n.data::jsonb ?| array['societe_id', 'etablissement_id'] or ((n.data::jsonb ->> 'societe') is not null and (s.id is null or (s.id <> u.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = u.societe_id and l.societe_id = s.id)))) or ((n.data::jsonb ->> 'etablissement') is not null and (m.id is null or m.societe_id <> coalesce(s.id, u.societe_id)));
```
