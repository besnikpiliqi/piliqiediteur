# `avoirs_fournisseur`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : `avoirs_fournisseur`
- Migration existante : `database/migrations/2026_10_07_100003_create_avoirs_fournisseur_table.php`
- État : à changer
- Ce qui change : totaux en centimes ; nouvelle garde d'auteur ; étude de la partie 20 : index partiel des avoirs sans pièce (M20.40)
- Voir aussi : [Du livre au stock : facture d'achat, lot et produit](partie-08-livre-de-police.md) ; [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `avoirs_fournisseur`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : AvoirFournisseur · BelongsToEtablissement
- État : à changer : totaux en centimes ; nouvelle garde d'auteur ; étude de la partie 20 : index partiel des avoirs sans pièce (M20.40)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `facture_achat_id` | bigint | non | — |  |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `source` | varchar(20) | non | manuelle |  |
| `numero` | varchar(40) | oui | — |  |
| `numero_fournisseur` | varchar(60) | oui | — |  |
| `statut` | varchar(20) | non | brouillon |  |
| `date_emission` | timestamptz | oui | — |  |
| `devise` | varchar(3) | non | EUR |  |
| `motif` | text | oui | — |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `tva_a_verifier` | boolean | non | false |  |
| `piece_manquante` | boolean | non | false |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `avoirs_fournisseur_seulement_avec_des_articles`
  - `avoirs_fournisseur_auteur_de_l_etablissement`
- Index : index partiel (etablissement_id, date_emission) où piece_manquante, pour l'« À faire » des avoirs sans pièce du fournisseur, posé à la validation sans pièce et levé dans la transaction qui joint la pièce (`developpement.md`, « Pièces et fournisseurs »).
- Décision du 7 décembre 2026 : avoirs_fournisseur_auteur_de_l_etablissement refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un collaborateur d'un cabinet ou un expert-comptable déclaré ; elle remplace etablissements_ouverts_a_l_expert_comptable, qui laissait un comptable écrire dans un établissement ouvert.
- Un avoir sur une ligne de lot rend la part pas encore inscrite, sans mouvement, ou un objet inscrit désigné, avec une sortie de stock et une mention au livre (S150).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'avoirs_fournisseur' where not exists (select 1 from pg_constraint c where c.conrelid = 'avoirs_fournisseur'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from avoirs_fournisseur t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from avoirs_fournisseur t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoirs_fournisseur t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from avoirs_fournisseur t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
