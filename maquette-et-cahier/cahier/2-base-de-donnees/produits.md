# `produits`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Établissement
- Nom dans le code existant : `produits`
- Migration existante : `database/migrations/2026_10_02_200003_create_produits_table.php`
- État : à changer
- Ce qui change : montants en centimes, coût moyen en dix-millièmes d'euro (S149), taux en centièmes de point ; origine, objet racheté et régime de TVA (cahier, partie 4 du 6 décembre 2026 ; S85, S51) ; étude de la partie 19 : catégorie, unité de vente, quantité nette et unité de mesure des étiquettes, date du dernier comptage, index du rappel d'inventaire et de la cession (M19.45, M19.49, M19.50 ; Q19.1, option recommandée)
- Voir aussi : [Du livre au stock : facture d'achat, lot et produit](partie-08-livre-de-police.md)

## Description

- Ancien nom : `produits`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Produit · BelongsToEtablissement
- État : à changer : montants en centimes, coût moyen en dix-millièmes d'euro (S149), taux en centièmes de point ; origine, objet racheté et régime de TVA (cahier, partie 4 du 6 décembre 2026 ; S85, S51) ; étude de la partie 19 : catégorie, unité de vente, quantité nette et unité de mesure des étiquettes, date du dernier comptage, index du rappel d'inventaire et de la cession (M19.45, M19.49, M19.50 ; Q19.1, option recommandée)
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
| `categorie_id` | bigint | oui | — | catégorie de l'établissement (`categories_produits`) |
| `unite_id` | bigint | oui | — | unité de vente de l'établissement (`unites_produits`) ; vide : « unité » (C62) |
| `quantite_nette` | integer | oui | — | quantité nette du conditionnement, entière, dans unite_mesure ; ne sert qu'au prix à l'unité de mesure des étiquettes, jamais à la quantité vendue |
| `unite_mesure` | varchar(2) | oui | — | g (grammes), ml (millilitres) ou mm (millimètres) : l'étiquette montre le prix au kilogramme, au litre ou au mètre |
| `dernier_comptage_le` | date | oui | — | date de la dernière fiche de comptage validée qui a compté le produit, écrite à la validation |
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
  - (etablissement_id, categorie_id) → categories_produits (etablissement_id, id)
  - (etablissement_id, unite_id) → unites_produits (etablissement_id, id)
- Contraintes : 
  - `produits_seuil_alerte_au_moins_0` : `seuil_alerte >= 0`
  - `produits_origine_connue` : `origine IN ('catalogue', 'livre_de_police')`
  - `produits_objet_du_livre` : `(origine = 'livre_de_police') = (objet_rachete_id IS NOT NULL)`
  - `produits_stock_d_un_objet` : `objet_rachete_id IS NULL OR stock_quantite IN (0, 1)`
  - `produits_prix_du_catalogue` : `origine = 'livre_de_police' OR prix_vente_ttc IS NOT NULL`
  - `produits_regime_connu` : `regime_tva IN ('normal', 'marge')`
  - `produits_mesure_complete` : `(quantite_nette IS NULL) = (unite_mesure IS NULL) AND (quantite_nette IS NULL OR quantite_nette > 0) AND (unite_mesure IS NULL OR unite_mesure IN ('g', 'ml', 'mm'))`
- Déclencheurs : 
  - `produits_nes_sans_stock`
  - `produits_seulement_avec_des_articles`
  - `produits_stock_par_le_grand_livre`
  - `produits_reference_d_objet_reservee`
  - `produits_categorie_et_unite_choisissables`
- Le régime de la marge (S10) est à revoir après l'étude des points de loi ; produits_seulement_avec_des_articles, après l'étude des types d'activité.
- produits_reference_d_objet_reservee : la forme de référence d'un objet d'occasion est refusée à la saisie manuelle (S51).
- produits_categorie_et_unite_choisissables : refuse une catégorie ou une unité archivée quand categorie_id ou unite_id change ; une fiche qui la porte déjà la garde (étude de la partie 19).
- Index (étude de la partie 19, `developpement.md`, « Vitesse ») : (etablissement_id, dernier_comptage_le) des produits suivis en stock, pour le rappel d'inventaire ; partiel (etablissement_id) où stock_quantite <> 0, pour les produits qu'une cession fait sortir, par paquets de 500 ; (etablissement_id, categorie_id) pour le filtre et le regroupement de l'état du stock.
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
select t.id from produits t join categories_produits r on r.id = t.categorie_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from produits t join unites_produits r on r.id = t.unite_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from produits t join objets_rachetes r on r.id = t.objet_rachete_id where r.etablissement_id <> t.etablissement_id;
-- Références polymorphes
-- produits.dernier_mouvement_stock_id
select t.id from produits t left join mouvements_stock m on m.id = t.dernier_mouvement_stock_id where t.dernier_mouvement_stock_id is not null and m.etablissement_id is distinct from t.etablissement_id;
```
