# `adresses_webhooks`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 10 (L81) ; module 22 de la maquette : adresse qui reçoit les événements choisis, signés

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : AdresseWebhook · BelongsToSociete
- État : nouvelle
- Source : Étape 10 (L81) ; module 22 de la maquette : adresse qui reçoit les événements choisis, signés
- Rôle : Une adresse HTTPS d'un outil choisi par la société qui reçoit, signés, les événements cochés de sa portée (la société, ou un établissement).

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `societe_id` | bigint | non | — | société de la ligne |
| `etablissement_id` | bigint | oui | — | établissement de la portée ; vide pour toute la société |
| `url` | varchar(500) | non | — | adresse HTTPS appelée |
| `evenements` | jsonb | non | — | liste des événements choisis, pris dans la liste fermée de l'API v1 |
| `secret_de_signature_webhook` | varchar(100) | non | — | secret : clé de la signature HMAC-SHA256 de chaque envoi, chiffrée |
| `actif` | boolean | non | true |  |
| `desactive_le` | timestamptz | oui | — |  |
| `desactive_motif` | varchar(30) | oui | — | par_le_compte ou echecs_repetes |
| `echecs_consecutifs` | integer | non | 0 | envois en échec à la suite |
| `cree_par` | bigint | non | — | compte qui crée l'abonnement |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : 
  - `adresses_webhooks_url_https` : `substr(url, 1, 8) = 'https://'`
  - `adresses_webhooks_evenements_liste` : `jsonb_typeof(evenements) = 'array'`
  - `adresses_webhooks_desactivation_complete` : `(actif = TRUE AND desactive_le IS NULL AND desactive_motif IS NULL) OR (actif = FALSE AND desactive_le IS NOT NULL AND desactive_motif IN ('par_le_compte', 'echecs_repetes'))`
  - `adresses_webhooks_echecs_positifs` : `echecs_consecutifs >= 0`
- Déclencheurs : 
  - `adresses_webhooks_sans_suppression_delete`
  - `adresses_webhooks_sans_suppression_truncate`
  - `adresses_webhooks_compte_qui_ouvre_sa_portee`
- Ce que font ses déclencheurs : 
  - `adresses_webhooks_compte_qui_ouvre_sa_portee` : refuse un auteur qui n'ouvre pas la portée de l'adresse : le propriétaire, un administrateur qui a cette portée, ou un responsable de cet établissement ; jamais un compte d'un cabinet ni un expert-comptable déclaré.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'adresses_webhooks' where not exists (select 1 from pg_constraint c where c.conrelid = 'adresses_webhooks'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from adresses_webhooks t join users u on u.id = t.cree_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Établissement dans la société de la ligne
select t.id from adresses_webhooks t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
