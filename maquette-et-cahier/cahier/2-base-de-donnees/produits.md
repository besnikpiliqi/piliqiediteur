# `produits`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Établissement
- Nom dans le code existant : `produits`
- Migration existante : `database/migrations/2026_10_02_200003_create_produits_table.php`
- État : à changer
- Ce qui change : montants en centimes, coût moyen en dix-millièmes d'euro (S149), taux en centièmes de point ; origine, objet racheté et régime de TVA (cahier, partie 4 du 6 décembre 2026 ; S85, S51)
- Voir aussi : [Du livre au stock : facture d'achat, lot et produit](partie-08-livre-de-police.md)

## Description

- Ancien nom : `produits`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Produit · BelongsToEtablissement
- État : à changer : montants en centimes, coût moyen en dix-millièmes d'euro (S149), taux en centièmes de point ; origine, objet racheté et régime de TVA (cahier, partie 4 du 6 décembre 2026 ; S85, S51)
- Étude : à revoir après l'étude des points de loi S10 à S26 ; à revoir après l'étude des types d'activité

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — |  |
| `fournisseur_id` | bigint | oui | — |  |
| `reference` | varchar(60) | non | — |  |
| `reference_normalisee` | varchar(60) | non | — |  |
| `code_barres` | varchar(50) | oui | — |  |
| `nom` | varchar(200) | non | — |  |
| `taille` | varchar(20) | oui | — |  |
| `couleur` | varchar(30) | oui | — |  |
| `cmup_ht` | bigint | non | 0 | dix-millièmes d'euro ; était decimal(14,4) |
| `prix_vente_ttc` | bigint | oui | — | centimes ; vide tant qu'il n'est pas fixé, pour un objet d'occasion (S85) ; était decimal(12,2) |
| `taux_tva` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `stock_quantite` | integer | non | 0 |  |
| `dernier_mouvement_stock_id` | bigint | oui | — |  |
| `suivi_stock` | boolean | non | true |  |
| `seuil_alerte` | integer | non | 0 |  |
| `origine` | varchar(20) | non | catalogue | catalogue ou livre_de_police |
| `objet_rachete_id` | bigint | oui | — | objet du livre de police dont le produit est né |
| `regime_tva` | varchar(10) | non | normal | normal ou marge (biens d'occasion) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |
| `deleted_at` | timestamptz | oui | — | archivage |

- Unicités : 
  - (etablissement_id, reference_normalisee)
  - (etablissement_id, id)
  - (objet_rachete_id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, fournisseur_id) → fournisseurs (societe_id, id)
  - (etablissement_id, objet_rachete_id) → objets_rachetes (etablissement_id, id)
- Contraintes : 
  - `produits_seuil_alerte_au_moins_0` : `seuil_alerte >= 0`
  - `produits_origine_connue` : `origine IN ('catalogue', 'livre_de_police')`
  - `produits_objet_du_livre` : `(origine = 'livre_de_police') = (objet_rachete_id IS NOT NULL)`
  - `produits_stock_d_un_objet` : `objet_rachete_id IS NULL OR stock_quantite IN (0, 1)`
  - `produits_prix_du_catalogue` : `origine = 'livre_de_police' OR prix_vente_ttc IS NOT NULL`
  - `produits_regime_connu` : `regime_tva IN ('normal', 'marge')`
- Déclencheurs : 
  - `produits_nes_sans_stock`
  - `produits_seulement_avec_des_articles`
  - `produits_stock_par_le_grand_livre`
  - `produits_reference_d_objet_reservee`
- Le régime de la marge (S10) est à revoir après l'étude des points de loi ; produits_seulement_avec_des_articles, après l'étude des types d'activité.
- produits_reference_d_objet_reservee : la forme de référence d'un objet d'occasion est refusée à la saisie manuelle (S51).
- dernier_mouvement_stock_id est une référence polymorphe contrôlée par « Références polymorphes » (mouvements_stock du même établissement).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'produits' where not exists (select 1 from pg_constraint c where c.conrelid = 'produits'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from produits t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from produits t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from produits t join objets_rachetes r on r.id = t.objet_rachete_id where r.etablissement_id <> t.etablissement_id;
-- Références polymorphes
-- produits.dernier_mouvement_stock_id
select t.id from produits t left join mouvements_stock m on m.id = t.dernier_mouvement_stock_id where t.dernier_mouvement_stock_id is not null and m.etablissement_id is distinct from t.etablissement_id;
```
