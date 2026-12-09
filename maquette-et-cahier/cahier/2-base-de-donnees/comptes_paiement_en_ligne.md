# `comptes_paiement_en_ligne`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 11 (L82) ; module 23 de la maquette : compte de l'établissement chez le prestataire de paiement en ligne (réponses de l'éditeur du 09/12/2026)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ComptePaiementEnLigne · BelongsToEtablissement
- État : nouvelle
- Source : Étape 11 (L82) ; module 23 de la maquette : compte de l'établissement chez le prestataire de paiement en ligne (réponses de l'éditeur du 09/12/2026)
- Rôle : Le compte d'un établissement chez le prestataire de paiement en ligne, au nom de l'entreprise : l'argent payé par ses clients y va directement, jamais à l'éditeur ; un seul compte en cours par établissement.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `prestataire` | varchar(30) | non | — | prestataire de la liste fermée retenue par l'éditeur |
| `identifiant_chez_le_prestataire` | varchar(100) | non | — | compte de l'établissement chez le prestataire |
| `jeton_du_prestataire` | text | oui | — | secret : accès délégué au compte, chiffré |
| `secret_des_notifications` | varchar(100) | non | — | secret : clé qui vérifie la signature de chaque notification du prestataire, chiffrée |
| `statut` | varchar(20) | non | 'en_attente' | en_attente, actif ou retire |
| `connecte_par` | bigint | non | — | propriétaire qui connecte le compte |
| `connecte_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `active_le` | timestamptz | oui | — | confirmation par le prestataire |
| `retire_le` | timestamptz | oui | — |  |
| `retire_par` | bigint | oui | — | compte qui retire le compte |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - comptes_paiement_en_ligne_un_en_cours : (etablissement_id) où statut <> 'retire'
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, connecte_par) → users (societe_id, id)
  - (societe_id, retire_par) → users (societe_id, id)
- Contraintes : 
  - `comptes_paiement_en_ligne_statut_connu` : `statut IN ('en_attente', 'actif', 'retire')`
  - `comptes_paiement_en_ligne_actif_date` : `statut <> 'actif' OR active_le IS NOT NULL`
  - `comptes_paiement_en_ligne_retrait_complet` : `(statut = 'retire') = (retire_le IS NOT NULL) AND (retire_le IS NULL) = (retire_par IS NULL)`
- Déclencheurs : 
  - `comptes_paiement_en_ligne_sans_suppression_delete`
  - `comptes_paiement_en_ligne_sans_suppression_truncate`
  - `comptes_paiement_en_ligne_par_le_proprietaire`
  - `comptes_paiement_en_ligne_societe_validee`
- Ce que font ses déclencheurs : 
  - `comptes_paiement_en_ligne_par_le_proprietaire` : refuse un auteur qui n'est pas le propriétaire de la société : l'argent va au compte de l'entreprise ; jamais un compte d'un cabinet ni un expert-comptable déclaré.
  - `comptes_paiement_en_ligne_societe_validee` : refuse un compte actif dans une société non validée, suspendue ou résiliée, ou dans un établissement fermé.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'comptes_paiement_en_ligne' where not exists (select 1 from pg_constraint c where c.conrelid = 'comptes_paiement_en_ligne'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from comptes_paiement_en_ligne t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.connecte_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité
select t.id from comptes_paiement_en_ligne t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.retire_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Établissement dans la société de la ligne
select t.id from comptes_paiement_en_ligne t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
