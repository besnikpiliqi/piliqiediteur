# `lignes_inventaire_ouverture`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : `lignes_inventaire_ouverture`
- Migration existante : `database/migrations/2026_10_07_100006_create_lignes_inventaire_ouverture_table.php`
- État : à changer
- Ce qui change : coût en dix-millièmes d'euro, valeur en centimes ; une ligne peut être un objet d'occasion au régime de la marge (S50) ; le taux de la TVA déduite à l'achat d'un article au régime normal (ST1, module 19)

## Description

- Ancien nom : `lignes_inventaire_ouverture`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneInventaireOuverture · BelongsToEtablissement
- État : à changer : coût en dix-millièmes d'euro, valeur en centimes ; une ligne peut être un objet d'occasion au régime de la marge (S50) ; le taux de la TVA déduite à l'achat d'un article au régime normal (ST1, module 19)
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `inventaire_ouverture_id` | bigint | non | — |  |
| `produit_id` | bigint | oui | — |  |
| `nouveau_produit` | json | oui | — |  |
| `description` | varchar(255) | non | — |  |
| `reference` | varchar(60) | oui | — |  |
| `quantite` | integer | non | — |  |
| `cout_unitaire_ht` | bigint | non | — | dix-millièmes d'euro ; était decimal(18,6) |
| `suivi_stock` | boolean | non | — |  |
| `valeur_ht` | bigint | non | — | centimes ; était decimal(14,2) |
| `regime_tva` | varchar(10) | non | normal | normal ou marge : un objet d'occasion déjà en stock (S50) |
| `taux_tva_deduite` | smallint | oui | — | centièmes de point : taux de la TVA déduite à l'achat d'un article au régime normal, choisi à la saisie parmi les taux du territoire de l'établissement, 0 quand l'achat n'a porté aucune TVA déductible ; vide pour un objet sur la marge ; la TVA déduite unitaire de l'entrée en est l'arrondi au dix-millième de `cout_unitaire_ht` × taux (ST1) |
| `numero_ancien_livre` | varchar(30) | oui | — | son numéro dans l'ancien livre de police |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, inventaire_ouverture_id) → inventaires_ouverture (etablissement_id, id) ; en cascade
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
- Contraintes : 
  - `lignes_inventaire_ouverture_quantite_au_moins_1` : `quantite >= 1`
  - `lignes_inventaire_ouverture_regime_connu` : `regime_tva IN ('normal', 'marge')`
  - `lignes_inventaire_ouverture_objet_d_occasion` : `regime_tva = 'normal' OR (quantite = 1 AND numero_ancien_livre IS NOT NULL)`
  - `lignes_inventaire_ouverture_taux_deduit` : `(regime_tva = 'marge' AND taux_tva_deduite IS NULL) OR (regime_tva = 'normal' AND ((NOT suivi_stock AND taux_tva_deduite IS NULL) OR (suivi_stock AND taux_tva_deduite IN (2000, 1300, 1000, 850, 550, 210, 175, 105, 90, 0))))`
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_inventaire_ouverture' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_inventaire_ouverture'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_inventaire_ouverture t join inventaires_ouverture r on r.id = t.inventaire_ouverture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_inventaire_ouverture t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
```
