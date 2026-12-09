# `lignes_lettrage_societe`

- Partie : [11 · Banque et comptabilité de la société](partie-11-banque-de-la-societe.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : LigneLettrageSociete · BelongsToSociete
- État : nouvelle
- Source : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1
- Rôle : Une ligne d'un lettrage de la société : une ligne d'écriture enregistrée, ou la ligne d'une écriture générée, désignée par son document.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `lettrage_id` | bigint | non | — |  |
| `ligne_ecriture_id` | bigint | oui | — | ligne d'une écriture enregistrée |
| `etablissement_id` | bigint | oui | — | établissement du document |
| `facture_id` | bigint | oui | — |  |
| `avoir_id` | bigint | oui | — |  |
| `paiement_id` | bigint | oui | — |  |
| `facture_achat_id` | bigint | oui | — |  |
| `avoir_fournisseur_id` | bigint | oui | — |  |
| `charge_id` | bigint | oui | — |  |
| `affectation_id` | bigint | oui | — | part affectée d'une opération bancaire |
| `montant` | bigint | non | — | centimes de la ligne sur le compte lettré, débit positif et crédit négatif, recalculé par le déclencheur |
| `created_at` | timestamptz | non | — | création |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lettrage_id) → lettrages_societe (societe_id, id)
  - (societe_id, ligne_ecriture_id) → lignes_ecriture_societe (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
  - (etablissement_id, avoir_id) → avoirs (etablissement_id, id)
  - (etablissement_id, paiement_id) → paiements (etablissement_id, id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id)
  - (etablissement_id, avoir_fournisseur_id) → avoirs_fournisseur (etablissement_id, id)
  - (societe_id, charge_id) → charges (societe_id, id)
  - (societe_id, affectation_id) → affectations_operations_bancaires (societe_id, id)
- Contraintes : 
  - `lignes_lettrage_societe_une_ligne_designee` : `num_nonnulls(ligne_ecriture_id, facture_id, avoir_id, paiement_id, facture_achat_id, avoir_fournisseur_id, charge_id, affectation_id) = 1`
  - `lignes_lettrage_societe_document_de_son_etablissement` : `(etablissement_id IS NOT NULL) = (num_nonnulls(facture_id, avoir_id, paiement_id, facture_achat_id, avoir_fournisseur_id) = 1)`
  - `lignes_lettrage_societe_montant_non_nul` : `montant <> 0`
- Déclencheurs : 
  - `lignes_lettrage_societe_ajout_seul_delete`
  - `lignes_lettrage_societe_ajout_seul_update`
  - `lignes_lettrage_societe_ajout_seul_truncate`
  - `lignes_lettrage_societe_ligne_du_compte_lettre`
- Ce que font ses déclencheurs : 
  - `lignes_lettrage_societe_ligne_du_compte_lettre` : refuse une ligne dont l'écriture n'est pas validée, ou dont le document n'a pas de ligne sur le compte et l'auxiliaire du lettrage ; refuse une ligne déjà dans un autre lettrage actif ; écrit `montant` depuis l'écriture enregistrée ou générée, jamais depuis la saisie.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_lettrage_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_lettrage_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_lettrage_societe t join lettrages_societe r on r.id = t.lettrage_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_lettrage_societe t join lignes_ecriture_societe r on r.id = t.ligne_ecriture_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from lignes_lettrage_societe t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_lettrage_societe t join charges r on r.id = t.charge_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_lettrage_societe t join affectations_operations_bancaires r on r.id = t.affectation_id where r.societe_id <> t.societe_id;
-- Document de son établissement
select t.id from lignes_lettrage_societe t join factures r on r.id = t.facture_id where r.etablissement_id is distinct from t.etablissement_id;
-- Document de son établissement
select t.id from lignes_lettrage_societe t join avoirs r on r.id = t.avoir_id where r.etablissement_id is distinct from t.etablissement_id;
-- Document de son établissement
select t.id from lignes_lettrage_societe t join paiements r on r.id = t.paiement_id where r.etablissement_id is distinct from t.etablissement_id;
-- Document de son établissement
select t.id from lignes_lettrage_societe t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id is distinct from t.etablissement_id;
-- Document de son établissement
select t.id from lignes_lettrage_societe t join avoirs_fournisseur r on r.id = t.avoir_fournisseur_id where r.etablissement_id is distinct from t.etablissement_id;
```
