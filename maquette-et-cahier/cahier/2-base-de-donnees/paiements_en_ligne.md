# `paiements_en_ligne`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 11 (L82) ; module 23 de la maquette : paiement confirmé par le prestataire, inscrit seul au nom de l'établissement (PE1)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PaiementEnLigne · BelongsToEtablissement
- État : nouvelle
- Source : Étape 11 (L82) ; module 23 de la maquette : paiement confirmé par le prestataire, inscrit seul au nom de l'établissement (PE1)
- Rôle : Un paiement en ligne confirmé par le prestataire : PILIQI inscrit aussitôt l'encaissement dans la caisse sécurisée, au nom de l'établissement, sans vendeur ; une contestation bancaire le contre-passe et la facture redevient due.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `lien_paiement_id` | bigint | non | — | lien payé |
| `reference_prestataire` | varchar(100) | non | — | référence du paiement chez le prestataire |
| `montant` | bigint | non | — | centimes : montant payé, celui du lien |
| `statut` | varchar(20) | non | 'confirme' | confirme ou conteste |
| `confirme_le` | timestamptz | non | — | instant de la confirmation du prestataire : celui de l'encaissement |
| `paiement_id` | bigint | non | — | encaissement inscrit dans la caisse sécurisée |
| `conteste_le` | timestamptz | oui | — | instant de la contestation notifiée par le prestataire |
| `contre_passation_paiement_id` | bigint | oui | — | contre-passation de l'encaissement, à la contestation |
| `cle_de_rejeu` | char(64) | non | — | empreinte de la notification : une notification rejouée ne s'inscrit qu'une fois |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (etablissement_id, reference_prestataire)
  - (etablissement_id, cle_de_rejeu)
  - (paiement_id)
  - (contre_passation_paiement_id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, lien_paiement_id) → liens_paiement (etablissement_id, id)
  - (etablissement_id, paiement_id) → paiements (etablissement_id, id)
  - (etablissement_id, contre_passation_paiement_id) → paiements (etablissement_id, id)
- Contraintes : 
  - `paiements_en_ligne_montant_positif` : `montant > 0`
  - `paiements_en_ligne_statut_connu` : `statut IN ('confirme', 'conteste')`
  - `paiements_en_ligne_contestation_complete` : `(statut = 'conteste') = (conteste_le IS NOT NULL) AND (conteste_le IS NULL) = (contre_passation_paiement_id IS NULL)`
- Déclencheurs : 
  - `paiements_en_ligne_sans_suppression_delete`
  - `paiements_en_ligne_sans_suppression_truncate`
  - `paiements_en_ligne_seule_la_contestation`
  - `paiements_en_ligne_montant_du_lien`
- Ce que font ses déclencheurs : 
  - `paiements_en_ligne_seule_la_contestation` : refuse toute modification hors la contestation, posée une fois avec sa contre-passation.
  - `paiements_en_ligne_montant_du_lien` : refuse un montant différent de celui du lien, un lien qui n'est pas ouvert, et un encaissement (paiement_id) qui n'est pas du mode « Paiement en ligne » de la même facture.
- L'encaissement (paiements) qu'inscrit un paiement en ligne n'a pas de vendeur : le nettoyage du module 23 ajoute à paiements son origine (comptoir ou en_ligne) et l'exception du contrôle « Ventes et encaissements » pour une ligne que désigne paiements_en_ligne.paiement_id.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'paiements_en_ligne' where not exists (select 1 from pg_constraint c where c.conrelid = 'paiements_en_ligne'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from paiements_en_ligne t join liens_paiement r on r.id = t.lien_paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paiements_en_ligne t join paiements r on r.id = t.paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paiements_en_ligne t join paiements r on r.id = t.contre_passation_paiement_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from paiements_en_ligne t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
