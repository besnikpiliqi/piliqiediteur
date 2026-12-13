# `lectures_fils`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 15 : ce qu'un compte a lu de chaque fil, pour « Non lus » (M15.33)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : LectureFil · BelongsToSociete (société du compte qui lit)
- État : nouvelle
- Source : étude de la partie 15 (M15.33)
- Rôle : Le dernier message qu'un compte a lu dans un fil, une ligne par compte et par fil, écrite ou mise à jour à l'ouverture du fil.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du compte qui lit : le cabinet ou la société cliente |
| `user_id` | bigint | non | — | compte qui lit |
| `cabinet_id` | bigint | oui | — | cabinet du fil, pour un fil du cabinet |
| `fil_id` | bigint | oui | — | fil du cabinet |
| `fil_declaration_id` | bigint | oui | — | fil d'une déclaration, de la même société |
| `dernier_message_le` | timestamptz | non | — | instant du dernier message lu |
| `lu_le` | timestamptz | non | — | instant de la lecture |

- Unicités : 
  - (societe_id, id)
  - (user_id, fil_id)
  - (user_id, fil_declaration_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, user_id) → users (societe_id, id)
  - (cabinet_id, fil_id) → fils_messages (societe_id, id)
  - (societe_id, fil_declaration_id) → fils_declaration (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `lectures_fils_un_seul_fil` : `(fil_id IS NULL) <> (fil_declaration_id IS NULL) AND (fil_id IS NULL) = (cabinet_id IS NULL)`
- Déclencheurs : 
  - `lectures_fils_lecteur_du_fil`
- lectures_fils_lecteur_du_fil : refuse un compte qui n'est ni du cabinet du fil ni de la société cliente de son lien, et, pour un fil « Paie », un compte qui ne lit pas la paie.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lectures_fils' where not exists (select 1 from pg_constraint c where c.conrelid = 'lectures_fils'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from lectures_fils t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lectures_fils t join fils_messages r on r.id = t.fil_id where r.societe_id <> t.cabinet_id;
-- Référence entre lignes
select t.id from lectures_fils t join fils_declaration r on r.id = t.fil_declaration_id where r.societe_id <> t.societe_id;
-- Lien et pont
select t.id from lectures_fils t join fils_messages r on r.id = t.fil_id where t.societe_id <> r.societe_id and t.societe_id <> r.client_societe_id;
```
