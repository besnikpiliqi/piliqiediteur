# `versements_prestataire`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 23 : le versement du prestataire à la banque, net de ses frais, avec ce qu'il porte, proposé à l'affectation de l'opération de banque de même montant ; ne se crée qu'avec l'accord de l'éditeur sur le prestataire (Q23.1, ouverte) (D4, M23.43)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : VersementPrestataire · BelongsToEtablissement
- État : nouvelle
- Source : `integrations-et-paiement-en-ligne.md`, « Après le paiement » ; `comptabilite.md`, « Banque » ; `cahier/4`, R383 ; étude de la partie 23 (D4, M23.43)
- Rôle : Le versement que le prestataire fait du compte de l'établissement chez lui vers la banque de la société : ses paiements, ses remboursements, ses contestations et ses frais, et l'opération de banque qui le reçoit.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne le versement dans « Affecter une opération » et l'onglet « Versements » |
| `etablissement_id` | bigint | non | — | établissement du compte |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id), et de l'opération de banque |
| `compte_paiement_en_ligne_id` | bigint | non | — | compte qui verse |
| `reference_chez_le_prestataire` | varchar(255) | non | — | référence du versement chez le prestataire ; unique dans l'établissement |
| `verse_le` | date | non | — | jour du versement annoncé par le prestataire |
| `paiements_centimes` | bigint | non | — | centimes des paiements reçus qu'il solde |
| `remboursements_centimes` | bigint | non | 0 | centimes des remboursements qu'il déduit |
| `contestations_centimes` | bigint | non | 0 | centimes des contestations qu'il déduit |
| `frais_centimes` | bigint | non | 0 | centimes des frais que le prestataire retient |
| `montant_net` | bigint | non | — | centimes versés à la banque |
| `operation_bancaire_id` | bigint | oui | — | opération de banque à laquelle il est affecté |
| `affecte_le` | timestamptz | oui | — | instant de l'affectation |
| `created_at` | timestamptz | non | — | instant de la notification |
| `updated_at` | timestamptz | oui | — | instant de l'affectation |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (etablissement_id, reference_chez_le_prestataire)
  - (societe_id, operation_bancaire_id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, compte_paiement_en_ligne_id) → comptes_paiement_en_ligne (etablissement_id, id)
  - (societe_id, operation_bancaire_id) → operations_bancaires (societe_id, id)
- Contraintes : 
  - `versements_prestataire_parts_positives` : `paiements_centimes >= 0 AND remboursements_centimes >= 0 AND contestations_centimes >= 0 AND frais_centimes >= 0`
  - `versements_prestataire_net_juste` : `montant_net = paiements_centimes - remboursements_centimes - contestations_centimes - frais_centimes`
  - `versements_prestataire_affectation_complete` : `(operation_bancaire_id IS NULL) = (affecte_le IS NULL)`
- Déclencheurs : 
  - `versements_prestataire_sans_suppression_delete`
  - `versements_prestataire_sans_suppression_truncate`
  - `versements_prestataire_champs_figes`
  - `versements_prestataire_operation_de_meme_montant`
- Ce que font ses déclencheurs : 
  - `versements_prestataire_sans_suppression_delete` et `versements_prestataire_sans_suppression_truncate` : refusent toute suppression et tout `TRUNCATE`.
  - `versements_prestataire_champs_figes` : refuse toute modification hors l'affectation, posée une seule fois ; une affectation se défait par la contre-passation de l'affectation de l'opération de banque (`comptabilite.md`, « Banque »).
  - `versements_prestataire_operation_de_meme_montant` : refuse une opération de banque d'une autre société ou dont le montant n'est pas `montant_net`.
- Index : partiel (societe_id, verse_le) des seuls versements sans opération de banque, pour « Affecter une opération » et l'« À faire » de qui tient la comptabilité (`developpement.md`, « Vitesse »).
- Dans la banque de la société, un versement ne se lit que pour les établissements de la portée de la personne, sans le client ni la facture (`integrations-et-paiement-en-ligne.md`, « Lectures permises hors portée »).
- La table ne se crée qu'avec l'accord de l'éditeur sur le prestataire (Q23.1, ouverte).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'versements_prestataire' where not exists (select 1 from pg_constraint c where c.conrelid = 'versements_prestataire'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from versements_prestataire t join comptes_paiement_en_ligne r on r.id = t.compte_paiement_en_ligne_id where r.etablissement_id <> t.etablissement_id;
-- Référence vers la société
select t.id from versements_prestataire t join operations_bancaires r on r.id = t.operation_bancaire_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from versements_prestataire t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
