# `messages`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M18-10 ; S115 ; S163

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Message · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M18-10 ; S115 ; S163
- Rôle : Un message d'un fil.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `fil_id` | bigint | non | — |  |
| `texte` | text | non | — |  |
| `auteur_id` | bigint | non | — | compte du cabinet ou du client lié |
| `auteur_id_nom` | varchar(255) | non | — | nom du compte, figé |
| `client_societe_id` | bigint | oui | — | pont, pour une pièce jointe du client |
| `lien_id` | bigint | oui | — |  |
| `piece_deposee_id` | bigint | oui | — |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - auteur_id → users (id) ; clé simple : un compte du cabinet ou du client lié écrit le message ; gardée par `messages_auteur_du_cabinet_ou_du_client_lie`
  - (societe_id, fil_id) → fils_messages (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `messages_ajout_seul_delete`
  - `messages_ajout_seul_truncate`
  - `messages_ajout_seul_update`
  - `messages_auteur_du_cabinet_ou_du_client_lie`
- messages_auteur_du_cabinet_ou_du_client_lie : refuse un auteur (auteur_id) qui n'est ni un compte du cabinet (societe_id) ni un compte de la société cliente du dossier, que désigne son lien (liens_cabinet).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'messages' where not exists (select 1 from pg_constraint c where c.conrelid = 'messages'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from messages t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from messages t join users u on u.id = t.auteur_id where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.cabinet_id = t.societe_id and l.societe_id = u.societe_id);
-- Référence entre lignes
select t.id from messages t join fils_messages r on r.id = t.fil_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from messages t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from messages t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from messages t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.client_societe_id;
```
