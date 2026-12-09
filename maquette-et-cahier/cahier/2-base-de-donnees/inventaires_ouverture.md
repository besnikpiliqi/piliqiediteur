# `inventaires_ouverture`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : `inventaires_ouverture`
- Migration existante : `database/migrations/2026_10_07_100005_create_inventaires_ouverture_table.php`
- État : à changer
- Ce qui change : valeur en centimes ; nouvelle garde d'auteur
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `inventaires_ouverture`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : InventaireOuverture · BelongsToEtablissement
- État : à changer : valeur en centimes ; nouvelle garde d'auteur

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `valide_par` | bigint | oui | — |  |
| `valide_par_nom` | varchar(255) | oui | — |  |
| `numero` | varchar(40) | oui | — |  |
| `statut` | varchar(20) | non | brouillon |  |
| `date_validation` | timestamptz | oui | — |  |
| `notes` | text | oui | — |  |
| `valeur_ht` | bigint | non | 0 | centimes ; était decimal(14,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (societe_id, valide_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `inventaires_ouverture_seulement_avec_des_articles`
  - `inventaires_ouverture_auteur_de_l_etablissement`
- Décision du 7 décembre 2026 : inventaires_ouverture_auteur_de_l_etablissement refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un collaborateur d'un cabinet ou un expert-comptable déclaré ; elle remplace etablissements_ouverts_a_l_expert_comptable, qui laissait un comptable écrire dans un établissement ouvert.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'inventaires_ouverture' where not exists (select 1 from pg_constraint c where c.conrelid = 'inventaires_ouverture'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from inventaires_ouverture t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from inventaires_ouverture t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from inventaires_ouverture t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.valide_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from inventaires_ouverture t join affectations a on a.user_id = t.valide_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from inventaires_ouverture t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
