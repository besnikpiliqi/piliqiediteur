# `connexions_integrations`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 11 (L82) ; module 23 de la maquette : outil comptable ou outil du client branché sur les événements de PILIQI

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ConnexionIntegration · BelongsToSociete
- État : nouvelle
- Source : Étape 11 (L82) ; module 23 de la maquette : outil comptable ou outil du client branché sur les événements de PILIQI
- Rôle : Un outil extérieur (outil comptable, outil du client) branché sur une portée de la société : il lit par un jeton de l'API v1 et reçoit les événements par un abonnement aux webhooks.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `societe_id` | bigint | non | — | société de la ligne |
| `etablissement_id` | bigint | oui | — | établissement de la portée ; vide pour toute la société |
| `outil` | varchar(40) | non | — | outil de la liste fermée retenue par l'éditeur |
| `statut` | varchar(20) | non | 'active' | active, en_erreur ou retiree |
| `jeton_d_acces_integration` | text | oui | — | secret : jeton OAuth de l'outil, chiffré |
| `jeton_api_id` | bigint | oui | — | jeton de l'API v1 que l'outil utilise |
| `adresse_webhook_id` | bigint | oui | — | adresse qui reçoit les événements envoyés à l'outil |
| `parametres` | jsonb | oui | — | réglages de l'outil, sans secret |
| `connectee_par` | bigint | non | — | compte qui branche l'outil |
| `connectee_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `retiree_le` | timestamptz | oui | — |  |
| `retiree_par` | bigint | oui | — | compte qui retire l'outil |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - connexions_integrations_une_par_etablissement : (societe_id, outil, etablissement_id) où statut <> 'retiree' AND etablissement_id IS NOT NULL
  - connexions_integrations_une_par_societe : (societe_id, outil) où statut <> 'retiree' AND etablissement_id IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, jeton_api_id) → jetons_api (societe_id, id)
  - (societe_id, adresse_webhook_id) → adresses_webhooks (societe_id, id)
  - (societe_id, connectee_par) → users (societe_id, id)
  - (societe_id, retiree_par) → users (societe_id, id)
- Contraintes : 
  - `connexions_integrations_statut_connu` : `statut IN ('active', 'en_erreur', 'retiree')`
  - `connexions_integrations_parametres_objet` : `parametres IS NULL OR jsonb_typeof(parametres) = 'object'`
  - `connexions_integrations_retrait_complet` : `(statut = 'retiree') = (retiree_le IS NOT NULL) AND (retiree_le IS NULL) = (retiree_par IS NULL)`
- Déclencheurs : 
  - `connexions_integrations_sans_suppression_delete`
  - `connexions_integrations_sans_suppression_truncate`
  - `connexions_integrations_par_le_proprietaire`
- Ce que font ses déclencheurs : 
  - `connexions_integrations_par_le_proprietaire` : refuse un auteur qui n'est ni le propriétaire ni un administrateur qui a cette portée ; jamais un compte d'un cabinet ni un expert-comptable déclaré.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'connexions_integrations' where not exists (select 1 from pg_constraint c where c.conrelid = 'connexions_integrations'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from connexions_integrations t join users u on u.id = t.connectee_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Compte cité
select t.id from connexions_integrations t join users u on u.id = t.retiree_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Référence entre lignes
select t.id from connexions_integrations t join jetons_api r on r.id = t.jeton_api_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from connexions_integrations t join adresses_webhooks r on r.id = t.adresse_webhook_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from connexions_integrations t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
