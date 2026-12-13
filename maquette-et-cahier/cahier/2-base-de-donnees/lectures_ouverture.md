# `lectures_ouverture`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : chaque page lue pendant une ouverture de l'éditeur, l'objet désigné par son uuid, en ajout seul, effacée trois ans après sa lecture ; ne se crée qu'avec la réponse de l'éditeur sur les outils extérieurs de son espace (Q25.7, ouverte) (D3, Q25.5, M25.41)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : LectureOuverture · BelongsToSociete
- État : nouvelle
- Source : `administration-de-l-editeur.md`, « Ouverture », « Journal de l'éditeur » ; `caisse-et-clotures.md`, « Seules s'effacent » ; `cahier/4`, R421 et R422 ; étude de la partie 25 (D3, Q25.5)
- Rôle : Une page lue par l'opérateur pendant une ouverture : la page, l'objet qu'elle montre, désigné par son uuid, et l'instant.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de l'ouverture |
| `ouverture_id` | bigint | non | — | ouverture pendant laquelle la page est lue |
| `page` | varchar(100) | non | — | page lue, par son nom à l'écran |
| `objet` | varchar(40) | oui | — | sorte de l'objet que montre la page (document, fiche, écriture) |
| `objet_uuid` | uuid | oui | — | uuid de l'objet ; jamais son identifiant interne |
| `lue_le` | timestamptz | non | — | instant de la lecture |
| `expire_le` | timestamptz | non | — | trois ans après la lecture |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, ouverture_id) → ouvertures_editeur (societe_id, id)
- Contraintes : 
  - `lectures_ouverture_trois_ans` : `expire_le = lue_le + interval '3 years'`
  - `lectures_ouverture_objet_complet` : `(objet IS NULL) = (objet_uuid IS NULL)`
- Déclencheurs : 
  - `lectures_ouverture_effacement_apres_expiration_delete`
  - `lectures_ouverture_effacement_apres_expiration_update`
  - `lectures_ouverture_effacement_apres_expiration_truncate`
  - `lectures_ouverture_pendant_l_ouverture`
- Ce que font ses déclencheurs : 
  - `lectures_ouverture_pendant_l_ouverture` : à l'insertion, refuse une lecture si son ouverture n'est pas ouverte ou si `lue_le` passe son terme, et avance `nombre_pages` de l'ouverture dans la même transaction.
- Index : (societe_id, ouverture_id, lue_le) pour la liste des pages lues ; (expire_le) pour l'effacement (`developpement.md`, « Vitesse », « Espace de l'éditeur »).
- Plus de 50 pages lues en une heure pendant une ouverture alertent chaque administrateur de l'éditeur.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lectures_ouverture' where not exists (select 1 from pg_constraint c where c.conrelid = 'lectures_ouverture'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Ouverture dans la société de la ligne
select t.id from lectures_ouverture t join ouvertures_editeur r on r.id = t.ouverture_id where r.societe_id <> t.societe_id;
```
