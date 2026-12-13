# `autorisations_jetons_api`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 22 : les cases d'un jeton de l'API, « Lire » et « Écrire » par ressource, fixées à sa création ; la table ne se crée qu'avec l'accord de l'éditeur sur l'API (Q22.1, ouverte) (D1, M22.35)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : AutorisationJetonApi · BelongsToSociete
- État : nouvelle
- Source : `api-et-webhooks.md`, « Jeton de l'API » et « Ce que fait l'API v1 » ; `cahier/4`, R360 et R361 ; étude de la partie 22 (D1, D2, M22.35)
- Rôle : Les cases d'un jeton : par ressource, « Lire » et, là où l'écran le permet au compte du jeton, « Écrire » ; écrites dans la transaction qui crée le jeton, elles ne changent plus. Une case n'est qu'un plafond : chaque appel relit aussi les droits du compte à cet instant.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `jeton_api_id` | bigint | non | — | jeton de la case |
| `ressource` | varchar(30) | non | — | clients, produits_services, fournisseurs, devis, factures, avoirs, paiements, tickets_clotures, achats, charges, stock, telechargements |
| `acces` | varchar(10) | non | — | lire ou ecrire |
| `created_at` | timestamptz | non | — | instant de la création du jeton |

- Unicités : 
  - (societe_id, id)
  - (societe_id, jeton_api_id, ressource, acces)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, jeton_api_id) → jetons_api (societe_id, id)
- Contraintes : 
  - `autorisations_jetons_api_ressource_connue` : `ressource IN ('clients', 'produits_services', 'fournisseurs', 'devis', 'factures', 'avoirs', 'paiements', 'tickets_clotures', 'achats', 'charges', 'stock', 'telechargements')`
  - `autorisations_jetons_api_acces_connu` : `acces IN ('lire', 'ecrire')`
  - `autorisations_jetons_api_ecriture_permise` : `acces = 'lire' OR ressource NOT IN ('tickets_clotures', 'charges', 'stock')`
- Déclencheurs : 
  - `autorisations_jetons_api_ajout_seul_update`
  - `autorisations_jetons_api_ajout_seul_delete`
  - `autorisations_jetons_api_ajout_seul_truncate`
  - `autorisations_jetons_api_a_la_creation_du_jeton`
- Ce que font ses déclencheurs : 
  - `autorisations_jetons_api_ajout_seul_update`, `autorisations_jetons_api_ajout_seul_delete` et `autorisations_jetons_api_ajout_seul_truncate` : refusent toute modification, toute suppression et tout `TRUNCATE`.
  - `autorisations_jetons_api_a_la_creation_du_jeton` : refuse une case ajoutée hors de la transaction qui crée son jeton.
- Aucune ressource n'écrit dans une caisse : tickets et clôtures, charges et stock ne se lisent que (D2) ; les établissements de la portée se lisent toujours, sans case.
- « Écrire » sur devis, factures, avoirs et paiements exige, à chaque appel, que le compte du jeton soit autorisé à vendre dans l'établissement, le propriétaire seulement là où il a coché « Je vends moi-même ici » (`comptes-et-equipe.md`) ; l'action de l'écran le contrôle, comme pour un geste à l'écran.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'autorisations_jetons_api' where not exists (select 1 from pg_constraint c where c.conrelid = 'autorisations_jetons_api'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from autorisations_jetons_api t join jetons_api r on r.id = t.jeton_api_id where r.societe_id <> t.societe_id;
```
