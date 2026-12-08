# `presentations_livre`

- Partie : [8 · Livre de police](partie-08-livre-de-police.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Cahier, section 4.7 et partie 4 du 6 décembre 2026

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PresentationLivre · BelongsToEtablissement
- État : nouvelle
- Source : Cahier, section 4.7 et partie 4 du 6 décembre 2026
- Rôle : Une présentation du livre aux autorités : le PDF daté produit, aussi au journal d'audit.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `livre_id` | bigint | non | — |  |
| `periode_du` | date | non | — | premier jour présenté |
| `periode_au` | date | non | — | dernier jour présenté |
| `empreinte_pdf` | char(64) | non | — | SHA-256 du PDF produit |
| `presente_par` | bigint | non | — | compte auteur |
| `presente_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, livre_id) → livres_police (etablissement_id, id)
  - (societe_id, presente_par) → users (societe_id, id)
- Contraintes : 
  - `presentations_livre_dans_l_ordre` : `periode_du <= periode_au`
- Déclencheurs : 
  - `presentations_livre_ajout_seul_delete`
  - `presentations_livre_ajout_seul_truncate`
  - `presentations_livre_ajout_seul_update`
  - `presentations_livre_auteur_de_l_etablissement`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'presentations_livre' where not exists (select 1 from pg_constraint c where c.conrelid = 'presentations_livre'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from presentations_livre t join livres_police r on r.id = t.livre_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from presentations_livre t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.presente_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from presentations_livre t join affectations a on a.user_id = t.presente_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from presentations_livre t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
