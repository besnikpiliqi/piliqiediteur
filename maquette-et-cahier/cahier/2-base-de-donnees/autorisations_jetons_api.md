# `autorisations_jetons_api`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 10 (L81) ; module 22 de la maquette : autorisations cochées d'un jeton de l'API

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : AutorisationJetonApi · BelongsToSociete
- État : nouvelle
- Source : Étape 10 (L81) ; module 22 de la maquette : autorisations cochées d'un jeton de l'API
- Rôle : Les autorisations cochées d'un jeton de l'API, prises dans le référentiel de sa portée, fixées à sa création.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `jeton_api_id` | bigint | non | — | jeton de la case |
| `autorisation_etablissement` | varchar(60) | oui | — | case de l'établissement, pour un jeton d'un établissement |
| `autorisation_societe` | varchar(60) | oui | — | case de la société, pour un jeton de la société |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (jeton_api_id, autorisation_etablissement, autorisation_societe) NULLS NOT DISTINCT
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, jeton_api_id) → jetons_api (societe_id, id)
  - autorisation_etablissement → referentiel_autorisations_etablissement (cle)
  - autorisation_societe → referentiel_autorisations_societe (cle)
- Contraintes : 
  - `autorisations_jetons_api_une_case` : `num_nonnulls(autorisation_etablissement, autorisation_societe) = 1`
- Déclencheurs : 
  - `autorisations_jetons_api_ajout_seul_delete`
  - `autorisations_jetons_api_ajout_seul_truncate`
  - `autorisations_jetons_api_ajout_seul_update`
  - `autorisations_jetons_api_de_la_portee_du_jeton`
- Ce que font ses déclencheurs : 
  - `autorisations_jetons_api_de_la_portee_du_jeton` : refuse une case de l'établissement pour un jeton de la société, une case de la société pour un jeton d'un établissement, une case de vente (facture.create, facture.emettre, paiement.creer, stock.vendre_sans_stock) pour un compte qui ne vend pas dans cet établissement, et toute case que le compte du jeton n'a pas lui-même.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'autorisations_jetons_api' where not exists (select 1 from pg_constraint c where c.conrelid = 'autorisations_jetons_api'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from autorisations_jetons_api t join jetons_api r on r.id = t.jeton_api_id where r.societe_id <> t.societe_id;
```
