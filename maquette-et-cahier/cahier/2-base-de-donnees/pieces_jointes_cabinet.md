# `pieces_jointes_cabinet`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 15 : documents que le cabinet joint à un message (M15.10, M15.36, D3)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : PieceJointeCabinet · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : étude de la partie 15 (M15.10, M15.36, D3)
- Rôle : Un fichier que le cabinet joint à un message du dossier, contrôlé comme tout fichier reçu ; il n'entre dans la société cliente que par la copie figée de la fin du lien.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne la pièce jointe dans les écrans |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `message_id` | bigint | non | — | message qui la porte |
| `ordre` | smallint | non | 1 | rang dans l'envoi, dix au plus |
| `nom` | varchar(255) | non | — | nom du fichier reçu |
| `type_mime` | varchar(30) | non | — | type contrôlé |
| `taille` | integer | non | — | octets ; 10 Mo au plus |
| `empreinte` | char(64) | non | — | SHA-256 du fichier |
| `chemin` | varchar(255) | oui | — | emplacement privé ; ne se vide qu'au terme de dix ans, par la fonction unique des effacements |
| `analysee_le` | timestamptz | oui | — | analyse antivirus |
| `bloquee_le` | timestamptz | oui | — | fichier bloqué par l'analyse |
| `menace` | varchar(255) | oui | — | menace trouvée |
| `deposee_par` | bigint | non | — | compte du cabinet |
| `deposee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (uuid)
  - (message_id, ordre)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, message_id) → messages (societe_id, id)
  - (societe_id, deposee_par) → users (societe_id, id)
- Contraintes : 
  - `pieces_jointes_cabinet_taille_au_moins_0` : `taille >= 0`
  - `pieces_jointes_cabinet_ordre_de_l_envoi` : `ordre BETWEEN 1 AND 10`
- Déclencheurs : 
  - `pieces_jointes_cabinet_jamais_modifiees`
  - `pieces_jointes_cabinet_aucun_effacement_avant_le_terme`
- pieces_jointes_cabinet_jamais_modifiees : refuse tout changement, hors `chemin`, vidé par la fonction unique des effacements.
- pieces_jointes_cabinet_aucun_effacement_avant_le_terme : refuse la suppression d'une ligne et un `chemin` vidé avant dix ans après `created_at`, hors la fonction unique des effacements.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'pieces_jointes_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_jointes_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_jointes_cabinet t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from pieces_jointes_cabinet t join messages r on r.id = t.message_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from pieces_jointes_cabinet t join users r on r.id = t.deposee_par where r.societe_id <> t.societe_id;
```
