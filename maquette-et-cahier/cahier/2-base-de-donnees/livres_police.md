# `livres_police`

- Partie : [8 · Livre de police](partie-08-livre-de-police.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S83, S87

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LivrePolice · BelongsToEtablissement
- État : nouvelle
- Source : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S83, S87
- Étude : à revoir après l'étude des types d'activité
- Rôle : Le livre de police d'un établissement, ouvert par le propriétaire après la déclaration préalable.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de l'établissement, pour viser sa déclaration |
| `declaration_id` | bigint | non | — | déclaration préalable en vigueur à l'ouverture |
| `ouvert_le` | timestamptz | non | — |  |
| `ouvert_par` | bigint | non | — | propriétaire ou administrateur de toute la société |
| `ouvert_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `clos_le` | timestamptz | oui | — | clos quand l'établissement ferme ; clore reste au propriétaire (S83) |
| `clos_par` | bigint | oui | — | compte auteur |
| `clos_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `papier_clos_le` | date | oui | — | ancien livre papier : date de sa clôture |
| `papier_lieu` | varchar(255) | oui | — | ancien livre papier : lieu où il est rangé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (etablissement_id, id)
  - livres_police_un_ouvert : (etablissement_id) où clos_le IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, declaration_id) → declarations_prealables (societe_id, id)
  - (societe_id, ouvert_par) → users (societe_id, id)
  - (societe_id, clos_par) → users (societe_id, id)
- Contraintes : 
  - `livres_police_papier_avec_son_lieu` : `(papier_clos_le IS NULL) = (papier_lieu IS NULL)`
  - `livres_police_clos_entier` : `(clos_le IS NULL) = (clos_par IS NULL)`
- Déclencheurs : 
  - `livres_police_sans_suppression_delete`
  - `livres_police_sans_suppression_truncate`
  - `livres_police_papier_avant_l_ouverture`
  - `livres_police_ouverture_figee`
  - `livres_police_d_une_societe_commerce`
  - `livres_police_auteur_de_l_etablissement`
- livres_police_papier_avant_l_ouverture : la date de clôture du livre papier ne dépasse pas le jour d'ouverture, dans le calendrier de l'établissement.
- livres_police_d_une_societe_commerce : toute société « Commerce ou atelier » peut ouvrir un livre par établissement, jamais une société de services (S87) ; à revoir après l'étude des types d'activité.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'livres_police' where not exists (select 1 from pg_constraint c where c.conrelid = 'livres_police'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from livres_police t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from livres_police t join declarations_prealables r on r.id = t.declaration_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from livres_police t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ouvert_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from livres_police t join affectations a on a.user_id = t.ouvert_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from livres_police t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.clos_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from livres_police t join affectations a on a.user_id = t.clos_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
```
