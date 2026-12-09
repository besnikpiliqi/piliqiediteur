# `lignes_facture`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `lignes_facture`
- Migration existante : `database/migrations/2026_10_03_100004_create_lignes_facture_table.php`
- État : à changer
- Ce qui change : montants en centimes, taux et remise en centièmes de point ; la ligne sur la marge garde sa marge, sa TVA et son taux (cahier, partie 4 du 6 décembre 2026 ; S10)

## Description

- Ancien nom : `lignes_facture`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneFacture · BelongsToEtablissement
- État : à changer : montants en centimes, taux et remise en centièmes de point ; la ligne sur la marge garde sa marge, sa TVA et son taux (cahier, partie 4 du 6 décembre 2026 ; S10)
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `facture_id` | bigint | non | — |  |
| `produit_id` | bigint | oui | — |  |
| `service_id` | bigint | oui | — |  |
| `nature` | varchar(10) | non | — |  |
| `description` | varchar(255) | non | — |  |
| `reference` | varchar(60) | oui | — |  |
| `quantite` | integer | non | — |  |
| `prix_unitaire_ht` | bigint | non | — | millionièmes d'euro, précision à trancher (voir « Écarts sans décision ») ; était decimal(18,6) |
| `prix_unitaire_ttc` | bigint | non | — | centimes ; était decimal(12,2) |
| `taux_tva` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `taux_tva_du_prix` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `remise_pourcentage` | smallint | non | 0 | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `montant_ht` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_ttc` | bigint | non | — | centimes ; était decimal(12,2) |
| `regime_tva` | varchar(10) | non | normal | normal ou marge |
| `prix_achat_objet` | bigint | oui | — | centimes : prix d'achat de l'objet d'occasion vendu sur la marge |
| `montant_marge` | bigint | oui | — | centimes : prix de vente TTC moins le prix d'achat, enregistré une fois |
| `cession_immobilisation` | boolean | non | false | case de la ligne de vente « Cession d'un bien d'investissement de la société » (`societe-et-etablissements.md`) : cette seule colonne sert aux trois usages : son HT va en `757` (PCG, art. 1214-46) et la sortie de l'immobilisation la désigne (`immobilisations_societe.cession_ligne_facture_id`) ; elle n'entre pas dans les cumuls de la franchise en base (L. 233-15 et L. 233-16) ; elle n'entre pas dans le prorata de déduction (cahier/4) |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id) ; en cascade
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
  - (etablissement_id, service_id) → services (etablissement_id, id)
- Contraintes : 
  - `lignes_facture_quantite_au_moins_1` : `quantite >= 1`
  - `lignes_facture_regime_connu` : `regime_tva IN ('normal', 'marge')`
  - `lignes_facture_marge_d_un_objet` : `(regime_tva = 'marge') = (prix_achat_objet IS NOT NULL AND montant_marge IS NOT NULL)`
  - `lignes_facture_cession_d_une_immobilisation` : `NOT cession_immobilisation OR (regime_tva = 'normal' AND produit_id IS NULL AND service_id IS NULL AND quantite = 1)`
- Déclencheurs : 
  - `garde_documents_emis_lignes_facture`
- Le calcul de la marge (S10 : taux du territoire, base sans les frais de remise en état, marge négative non compensée) est à revoir après l'étude des points de loi.
- Une ligne de cession d'immobilisation (plan, module 11, seconde partie ; qui la marque : QE14, plan, partie 5) se marque sur le brouillon, comme toute ligne, et se fige à l'émission ; l'avoir d'une telle ligne la désigne par `lignes_avoir.ligne_facture_id` et son écriture générée débite `757` ; la clôture de l'exercice est refusée tant qu'une ligne de cession émise dans l'exercice n'est désignée par aucune sortie d'immobilisation.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_facture' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_facture'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_facture t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_facture t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_facture t join services r on r.id = t.service_id where r.etablissement_id <> t.etablissement_id;
```
