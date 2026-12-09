# `lignes_fiche_stock`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 7 (stock avancé, L78) ; module 19 de la maquette : ligne d'une fiche de comptage ou de casse

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneFicheStock · BelongsToEtablissement
- État : nouvelle
- Source : Étape 7 (stock avancé, L78) ; module 19 de la maquette : ligne d'une fiche de comptage ou de casse
- Rôle : Une ligne d'une fiche de comptage ou de casse : un produit suivi en stock, sa quantité comptée ou cassée et, figés à la validation, la quantité du grand livre, l'écart, le coût moyen et la TVA à reverser.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `fiche_stock_id` | bigint | non | — | fiche de la ligne |
| `produit_id` | bigint | non | — | produit suivi en stock |
| `position` | smallint | non | — | rang de la ligne dans la fiche |
| `quantite_comptee` | integer | oui | — | quantité comptée, pour une fiche de comptage |
| `quantite_cassee` | integer | oui | — | quantité sortie, pour une fiche de casse |
| `quantite_au_livre` | integer | oui | — | stock du grand livre à l'instant du comptage, figé à la validation |
| `ecart` | integer | oui | — | figé à la validation : comptée moins au livre, ou moins la quantité cassée |
| `cout_unitaire_ht` | bigint | oui | — | dix-millièmes d'euro : coût moyen pondéré à la validation (S149) |
| `taux_tva_reverse` | smallint | oui | — | centièmes de point : taux de la TVA déduite à l'achat, pour un manquant à régulariser (ST1) |
| `tva_a_reverser` | bigint | oui | — | centimes : TVA déduite à reverser pour cette ligne, arrondie une fois à la validation (ST1) |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (etablissement_id, id)
  - (fiche_stock_id, produit_id)
  - (fiche_stock_id, position)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, fiche_stock_id) → fiches_stock (etablissement_id, id)
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
- Contraintes : 
  - `lignes_fiche_stock_une_quantite` : `num_nonnulls(quantite_comptee, quantite_cassee) = 1`
  - `lignes_fiche_stock_comptee_positive` : `quantite_comptee IS NULL OR quantite_comptee >= 0`
  - `lignes_fiche_stock_cassee_positive` : `quantite_cassee IS NULL OR quantite_cassee > 0`
  - `lignes_fiche_stock_tva_positive` : `tva_a_reverser IS NULL OR tva_a_reverser >= 0`
  - `lignes_fiche_stock_tva_avec_son_taux` : `(tva_a_reverser IS NULL) = (taux_tva_reverse IS NULL)`
- Déclencheurs : 
  - `lignes_fiche_stock_de_sa_fiche_ouverte`
  - `lignes_fiche_stock_produit_suivi`
  - `lignes_fiche_stock_quantite_selon_la_nature`
- Ce que font ses déclencheurs : 
  - `lignes_fiche_stock_de_sa_fiche_ouverte` : refuse l'ajout, la modification et la suppression d'une ligne d'une fiche validée ; seule la validation pose, une fois et dans sa transaction, quantite_au_livre, ecart, cout_unitaire_ht, taux_tva_reverse et tva_a_reverser.
  - `lignes_fiche_stock_produit_suivi` : refuse un produit qui n'est pas suivi en stock, un article fabriqué ou préparé par l'entreprise, et un objet d'occasion, dont le stock ne bouge que par le livre de police (S47).
  - `lignes_fiche_stock_quantite_selon_la_nature` : refuse quantite_comptee sur une fiche de casse et quantite_cassee sur une fiche de comptage.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_fiche_stock' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_fiche_stock'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_fiche_stock t join fiches_stock r on r.id = t.fiche_stock_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_fiche_stock t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
```
