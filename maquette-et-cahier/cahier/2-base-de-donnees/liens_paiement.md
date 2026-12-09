# `liens_paiement`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 11 (L82) ; module 23 de la maquette : lien de paiement en ligne d'une facture émise, jamais d'un devis

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LienPaiement · BelongsToEtablissement
- État : nouvelle
- Source : Étape 11 (L82) ; module 23 de la maquette : lien de paiement en ligne d'une facture émise, jamais d'un devis
- Rôle : Le lien envoyé au client pour payer en ligne le reste dû d'une facture émise ; un devis se transforme d'abord en facture par l'établissement (réponses de l'éditeur du 09/12/2026) ; un seul lien ouvert par facture.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `facture_id` | bigint | non | — | facture à payer |
| `compte_paiement_en_ligne_id` | bigint | non | — | compte de l'établissement qui reçoit le paiement |
| `montant` | bigint | non | — | centimes : reste dû de la facture à la création du lien |
| `empreinte_du_lien_de_paiement` | char(64) | non | — | secret : SHA-256 du jeton de l'adresse envoyée au client |
| `envoi_document_id` | bigint | oui | — | envoi par e-mail qui porte le lien |
| `statut` | varchar(20) | non | 'ouvert' | ouvert, paye, expire ou retire |
| `expire_le` | timestamptz | non | — | fin de validité du lien |
| `retire_le` | timestamptz | oui | — |  |
| `retire_par` | bigint | oui | — | compte qui retire le lien |
| `retire_par_nom` | varchar(255) | oui | — | nom du compte, figé au moment de l'acte |
| `cree_par` | bigint | non | — | compte qui crée le lien |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (empreinte_du_lien_de_paiement)
  - liens_paiement_un_ouvert : (facture_id) où statut = 'ouvert'
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
  - (etablissement_id, compte_paiement_en_ligne_id) → comptes_paiement_en_ligne (etablissement_id, id)
  - (etablissement_id, envoi_document_id) → envois_documents (etablissement_id, id)
  - (societe_id, retire_par) → users (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : 
  - `liens_paiement_montant_positif` : `montant > 0`
  - `liens_paiement_statut_connu` : `statut IN ('ouvert', 'paye', 'expire', 'retire')`
  - `liens_paiement_retrait_complet` : `(statut = 'retire') = (retire_le IS NOT NULL) AND (retire_le IS NULL) = (retire_par IS NULL)`
- Déclencheurs : 
  - `liens_paiement_sans_suppression_delete`
  - `liens_paiement_sans_suppression_truncate`
  - `liens_paiement_d_une_facture_emise`
  - `liens_paiement_auteur_de_l_etablissement`
- Ce que font ses déclencheurs : 
  - `liens_paiement_d_une_facture_emise` : refuse un lien d'une facture qui n'est pas émise ou qui n'a plus de reste dû, un montant différent de ce reste dû, et un lien d'un compte de paiement qui n'est pas actif.
  - `liens_paiement_auteur_de_l_etablissement` : refuse un auteur qui n'a pas l'autorisation d'encaisser (paiement.creer) dans cet établissement, ou qui est un compte d'un cabinet ou un expert-comptable déclaré.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'liens_paiement' where not exists (select 1 from pg_constraint c where c.conrelid = 'liens_paiement'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from liens_paiement t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.retire_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité
select t.id from liens_paiement t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from liens_paiement t join affectations a on a.user_id = t.retire_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité : un membre l'est de cet établissement
select t.id from liens_paiement t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from liens_paiement t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from liens_paiement t join comptes_paiement_en_ligne r on r.id = t.compte_paiement_en_ligne_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from liens_paiement t join envois_documents r on r.id = t.envoi_document_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from liens_paiement t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
