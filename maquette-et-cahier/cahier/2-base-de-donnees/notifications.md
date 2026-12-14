# `notifications`

- Partie : [12 · Tableau de bord, téléchargements, notifications](partie-12-tableau-de-bord-et-notifications.md)
- Niveau : Société
- Nom dans le code existant : `notifications`
- Migration existante : `database/migrations/2026_10_13_100001_create_notifications_table.php`
- État : à changer
- Ce qui change : étude de la partie 26 (IL26.2, M26.25) : la notification quitte la portée dérivée pour celle de la société ; elle porte la société de l'espace où elle se lit (`societe_id`, celle de son compte) et, pour une notification d'un établissement, cet établissement (`etablissement_id`), par des clés composées ; deux index servent la cloche et les cartes ; aucune colonne ne note qu'elle a été montrée en carte (`ecrans.md`, la carte n'écrit rien sur la notification)

## Description

- Ancien nom : `notifications`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Notification de Laravel, prise par un modèle de PILIQI · BelongsToSociete ; lue par son compte, dans l'espace où elle se lit
- État : à changer : `societe_id` et `etablissement_id`, clés composées, destinataire toujours un compte, index de la cloche (étude de la partie 26)
- Source : `ecrans.md`, « Une notification de la cloche… » ; `isolation-et-lectures.md`, « Produit » (notification d'un compte et de son espace) ; étude de la partie 26 (IL26.2, M26.25, M26.26 écartée)
- Rôle : Une notification de la cloche d'un compte : celle d'un établissement ne se lit que dans le panneau de cet établissement et dans l'espace de la société, tant qu'il est dans la portée du compte ; celle de la société ou du cabinet, dans l'espace de la société ou du cabinet.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | uuid | non | — | clé primaire, tirée au hasard : désigne la notification dans les écrans et les gestes |
| `societe_id` | bigint | non | — | société de l'espace où elle se lit, celle de son compte |
| `etablissement_id` | bigint | oui | — | établissement de la société où elle se lit ; nul pour une notification de la société ou du cabinet |
| `type` | varchar(255) | non | — |  |
| `notifiable_type` | varchar(255) | non | — | référence polymorphe : nom de NomsPolymorphes, toujours « utilisateur » |
| `notifiable_id` | bigint | non | — | compte destinataire, de la même société |
| `data` | json | non | — | clé du message et ses paramètres, des textes (noms, dates) ; une ligne n'y serait citée que par son uuid, sous une clé déclarée en « références json » : aucune au module 1 |
| `read_at` | timestamptz | oui | — | instant où le compte l'a lue, par le bouton de sa carte ou en l'ouvrant dans la cloche |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - clé primaire (id)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, notifiable_id) → users (societe_id, id)
- Contraintes : 
  - `notifications_destinataire_compte` : `notifiable_type = 'utilisateur'`
- Déclencheurs : aucun
- Index : 
  - `notifications_cloche` : (notifiable_id, societe_id, etablissement_id, created_at desc) : la cloche et les cartes lisent les plus récentes du compte dans l'espace de la page, sans lire tout le reste
  - `notifications_non_lues` : (notifiable_id, societe_id, etablissement_id) où read_at is null : ce que la cloche montre comme non lu
- Une notification sans établissement ne s'adresse qu'à un compte qui ouvre l'espace de la société ou du cabinet ; celle d'un compte qui n'ouvre que des panneaux porte l'établissement où il la lira (`isolation-et-lectures.md`, « Produit »).
- La cloche d'un panneau lit `etablissement_id` = l'établissement de la session ; celle de l'espace de la société lit `etablissement_id` nul ou un établissement de la portée du compte, jamais un autre (`isolation-et-lectures.md`, « Produit »).
- Les cartes regardent au rythme de la cloche par `notifications_cloche`, à partir de l'instant de la dernière lecture de la page ; ce qu'elles ont montré ne s'écrit nulle part (M26.26 de l'étude écartée : `ecrans.md` veut que la carte n'écrive rien sur la notification, et qu'afficher n'écrive jamais).
- Les données (data) qui citent une ligne sont contrôlées par « Références polymorphes ».
- Destinataires (LP-16, `isolation-et-lectures.md`) : la lecture permise qui dit qui recevra une notification désigne chaque destinataire par son rôle, `{ destinataire: 'proprietaire' }`, jamais par l'uuid de son compte, que le lecteur (un vendeur, un responsable) ne voit pas ; PILIQI fait de même dans la réponse de l'écran.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'notifications' where not exists (select 1 from pg_constraint c where c.conrelid = 'notifications'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from notifications t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from notifications t left join users r on r.id = t.notifiable_id where r.id is null or r.societe_id <> t.societe_id or t.notifiable_type <> 'utilisateur';
-- Références polymorphes
-- notifications : société de son compte, ou client de son cabinet, et établissement de cette société, cités par leur uuid, jamais par leur id
select n.id from notifications n left join users u on u.id = n.notifiable_id and n.notifiable_type = 'utilisateur' left join societes s on s.uuid::text = n.data::jsonb ->> 'societe' left join etablissements m on m.uuid::text = n.data::jsonb ->> 'etablissement' where u.id is null or n.data::jsonb ?| array['societe_id', 'etablissement_id'] or ((n.data::jsonb ->> 'societe') is not null and (s.id is null or (s.id <> u.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = u.societe_id and l.societe_id = s.id)))) or ((n.data::jsonb ->> 'etablissement') is not null and (m.id is null or m.societe_id <> coalesce(s.id, u.societe_id)));
```
