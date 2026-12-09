# `envois_webhooks`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 10 (L81) ; module 22 de la maquette : chaque envoi d'un événement à un abonnement, rejoué sans doublon

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : EnvoiWebhook · BelongsToSociete
- État : nouvelle
- Source : Étape 10 (L81) ; module 22 de la maquette : chaque envoi d'un événement à un abonnement, rejoué sans doublon
- Rôle : L'envoi d'un événement à une adresse abonnée : une fois par événement et par abonnement, retenté après un échec, effacé à la fin de sa conservation.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `societe_id` | bigint | non | — | société de la ligne |
| `etablissement_id` | bigint | oui | — | établissement de l'événement, s'il y en a un |
| `adresse_webhook_id` | bigint | non | — | adresse destinataire |
| `evenement` | varchar(60) | non | — | nom de l'événement de la liste fermée |
| `objet_uuid` | uuid | oui | — | ligne visée, citée par son uuid, jamais par son id |
| `cle_de_rejeu` | char(64) | non | — | empreinte de l'événement : un événement rejoué ne s'envoie qu'une fois à chaque abonnement |
| `corps` | jsonb | non | — | ce qui est envoyé, sans id ni colonne secrète |
| `statut` | varchar(20) | non | 'en_attente' | en_attente, reussi, en_echec ou abandonne |
| `tentatives` | smallint | non | 0 |  |
| `prochaine_tentative_le` | timestamptz | oui | — |  |
| `dernier_code_reponse` | smallint | oui | — | code HTTP de la dernière réponse |
| `reussi_le` | timestamptz | oui | — |  |
| `expire_le` | timestamptz | non | — | fin de la conservation : 30 jours après l'événement |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - (adresse_webhook_id, cle_de_rejeu)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, adresse_webhook_id) → adresses_webhooks (societe_id, id)
- Contraintes : 
  - `envois_webhooks_statut_connu` : `statut IN ('en_attente', 'reussi', 'en_echec', 'abandonne')`
  - `envois_webhooks_tentatives_permises` : `tentatives BETWEEN 0 AND 10`
  - `envois_webhooks_reussite_datee` : `(statut = 'reussi') = (reussi_le IS NOT NULL)`
  - `envois_webhooks_corps_objet` : `jsonb_typeof(corps) = 'object'`
- Déclencheurs : 
  - `envois_webhooks_effacement_apres_expiration_delete`
  - `envois_webhooks_effacement_apres_expiration_truncate`
  - `envois_webhooks_seul_l_envoi_avance`
- Ce que font ses déclencheurs : 
  - `envois_webhooks_seul_l_envoi_avance` : refuse toute modification hors statut, tentatives, prochaine_tentative_le, dernier_code_reponse et reussi_le, et toute modification d'un envoi reussi ou abandonne.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'envois_webhooks' where not exists (select 1 from pg_constraint c where c.conrelid = 'envois_webhooks'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from envois_webhooks t join adresses_webhooks r on r.id = t.adresse_webhook_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from envois_webhooks t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
