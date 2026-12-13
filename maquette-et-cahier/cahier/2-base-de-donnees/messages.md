# `messages`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M18-10 ; S115 ; S163 ; étude de la partie 15 : uuid, auteur par clé composée, message de PILIQI, pièces jointes de l'envoi (M15.31, M15.32, M15.35, D3)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Message · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M18-10 ; S115 ; S163 ; étude de la partie 15 (M15.31, M15.32, M15.35, D3)
- Rôle : Un message d'un fil.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne le message dans les écrans |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `fil_id` | bigint | non | — |  |
| `texte` | text | non | — |  |
| `auteur_type` | varchar(10) | non | — | cabinet, client ou piliqi |
| `auteur_id` | bigint | oui | — | compte du cabinet |
| `auteur_client_id` | bigint | oui | — | compte de la société cliente |
| `auteur_nom` | varchar(255) | oui | — | nom du compte, figé ; vide pour PILIQI |
| `client_societe_id` | bigint | non | — | pont vers la société cliente |
| `lien_id` | bigint | non | — |  |
| `piece_deposee_id` | bigint | oui | — | premier fichier joint par le client ; les autres fichiers du même envoi se lisent par `pieces_deposees.envoi` |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, fil_id) → fils_messages (societe_id, id)
  - (societe_id, auteur_id) → users (societe_id, id)
  - (client_societe_id, auteur_client_id) → users (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
- Contraintes : 
  - `messages_un_auteur_de_son_cote` : `auteur_type IN ('cabinet', 'client', 'piliqi') AND (auteur_type = 'cabinet') = (auteur_id IS NOT NULL) AND (auteur_type = 'client') = (auteur_client_id IS NOT NULL) AND (auteur_type = 'piliqi') = (auteur_nom IS NULL)`
  - `messages_piece_du_client` : `piece_deposee_id IS NULL OR auteur_type = 'client'`
- Déclencheurs : 
  - `messages_ajout_seul_delete`
  - `messages_ajout_seul_truncate`
  - `messages_ajout_seul_update`
  - `messages_dernier_message_du_fil`
- messages_dernier_message_du_fil : écrit `fils_messages.dernier_message_le` dans la transaction de l'inscription.
- Les fichiers joints par le cabinet sont dans `pieces_jointes_cabinet` ; la clé simple `auteur_id` et sa garde `messages_auteur_du_cabinet_ou_du_client_lie` disparaissent (étude de la partie 15, C15.5, M15.32).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'messages' where not exists (select 1 from pg_constraint c where c.conrelid = 'messages'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from messages t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from messages t join fils_messages r on r.id = t.fil_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from messages t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from messages t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Compte cité
select t.id from messages t join users r on r.id = t.auteur_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from messages t join users r on r.id = t.auteur_client_id where r.societe_id is distinct from t.client_societe_id;
-- Référence entre lignes
select t.id from messages t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.client_societe_id;
```
