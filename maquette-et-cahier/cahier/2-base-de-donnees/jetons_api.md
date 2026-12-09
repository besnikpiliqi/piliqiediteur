# `jetons_api`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 10 (L81) ; module 22 de la maquette : jeton de l'API v1, d'une société ou d'un seul établissement, au nom d'un compte

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : JetonApi · BelongsToSociete
- État : nouvelle
- Source : Étape 10 (L81) ; module 22 de la maquette : jeton de l'API v1, d'une société ou d'un seul établissement, au nom d'un compte
- Rôle : Un jeton de l'API v1 : il agit au nom du compte qui le crée, dans une seule portée (la société, ou un établissement), avec les autorisations cochées que ce compte a lui-même ; seule son empreinte se garde.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `societe_id` | bigint | non | — | société de la ligne |
| `etablissement_id` | bigint | oui | — | établissement de la portée ; vide pour toute la société |
| `user_id` | bigint | non | — | compte au nom duquel le jeton agit |
| `nom` | varchar(100) | non | — | nom donné au jeton |
| `prefixe` | varchar(12) | non | — | début du jeton, montré pour le reconnaître |
| `empreinte_du_jeton_api` | char(64) | non | — | secret : SHA-256 du jeton, jamais le jeton |
| `limite_par_minute` | integer | non | 60 | demandes permises par minute |
| `derniere_utilisation_le` | timestamptz | oui | — |  |
| `expire_le` | timestamptz | non | — | un an au plus après la création |
| `revoque_le` | timestamptz | oui | — | instant de la révocation |
| `revoque_par` | bigint | oui | — | compte qui révoque |
| `cree_par` | bigint | non | — | compte qui crée le jeton |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - (empreinte_du_jeton_api)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
  - (societe_id, revoque_par) → users (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : 
  - `jetons_api_limite_permise` : `limite_par_minute BETWEEN 1 AND 600`
  - `jetons_api_revocation_complete` : `(revoque_le IS NULL) = (revoque_par IS NULL)`
  - `jetons_api_prefixe_lisible` : `prefixe ~ '^[a-z0-9]{8,12}$'`
  - `jetons_api_empreinte_lisible` : `empreinte_du_jeton_api ~ '^[0-9a-f]{64}$'`
- Déclencheurs : 
  - `jetons_api_sans_suppression_delete`
  - `jetons_api_sans_suppression_truncate`
  - `jetons_api_revoque_le_figee`
  - `jetons_api_empreinte_du_jeton_api_figee`
  - `jetons_api_compte_qui_ouvre_sa_portee`
  - `jetons_api_un_an_au_plus`
- Ce que font ses déclencheurs : 
  - `jetons_api_compte_qui_ouvre_sa_portee` : refuse un compte (user_id, cree_par) qui n'ouvre pas la portée du jeton : le propriétaire, un administrateur qui a cette portée, ou un responsable de cet établissement ; jamais un vendeur, un observateur, un compte d'un cabinet ni un expert-comptable déclaré.
  - `jetons_api_un_an_au_plus` : refuse un expire_le à plus d'un an de created_at, et tout report de expire_le.
- L'unicité de l'empreinte est celle d'un secret aléatoire de 256 bits, comme liens_des_devis.jeton_hache : elle ne dit rien d'une autre société. Un jeton dont le compte perd la portée cesse aussitôt d'agir (contrôlé à chaque demande).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'jetons_api' where not exists (select 1 from pg_constraint c where c.conrelid = 'jetons_api'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from jetons_api t join users u on u.id = t.user_id where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Compte cité
select t.id from jetons_api t join users u on u.id = t.revoque_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Compte cité
select t.id from jetons_api t join users u on u.id = t.cree_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Établissement dans la société de la ligne
select t.id from jetons_api t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
