# `messages_declaration`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 15 : les messages de l'expert-comptable déclaré, données de la société, copiés dans le dossier du cabinet au rattachement (Q15.1, option recommandée ; M15.39)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : MessageDeclaration · BelongsToSociete (société cliente)
- État : nouvelle
- Source : étude de la partie 15 (Q15.1, option recommandée ; M15.39)
- Rôle : Un message d'un fil entre la société et son expert-comptable déclaré.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne le message dans les écrans |
| `societe_id` | bigint | non | — | société cliente |
| `lien_id` | bigint | non | — | déclaration de l'expert-comptable |
| `fil_id` | bigint | non | — |  |
| `texte` | text | non | — |  |
| `auteur_id` | bigint | non | — | compte de l'expert-comptable déclaré ou de la société |
| `auteur_nom` | varchar(255) | non | — | nom du compte, figé |
| `piece_deposee_id` | bigint | oui | — | premier fichier joint ; les autres fichiers du même envoi se lisent par `pieces_deposees.envoi` |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, fil_id) → fils_declaration (societe_id, id)
  - (societe_id, auteur_id) → users (societe_id, id)
  - (societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `messages_declaration_ajout_seul_delete`
  - `messages_declaration_ajout_seul_truncate`
  - `messages_declaration_ajout_seul_update`
  - `messages_declaration_dernier_message_du_fil`
- messages_declaration_dernier_message_du_fil : écrit `fils_declaration.dernier_message_le` dans la transaction de l'inscription.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'messages_declaration' where not exists (select 1 from pg_constraint c where c.conrelid = 'messages_declaration'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from messages_declaration t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from messages_declaration t join fils_declaration r on r.id = t.fil_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from messages_declaration t join users r on r.id = t.auteur_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from messages_declaration t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.societe_id;
```
