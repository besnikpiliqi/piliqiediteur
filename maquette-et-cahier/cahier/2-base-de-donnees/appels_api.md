# `appels_api`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 22 : le journal des appels d'un jeton de l'API, sans corps ni réponse, effacé un an après chaque appel ; aucune ligne dans `echanges_interfaces` ; la table ne se crée qu'avec l'accord de l'éditeur sur l'API (Q22.1, ouverte) (D4, Q22.3, C22.3, M22.34, M22.35)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : AppelApi · BelongsToSociete
- État : nouvelle
- Source : `api-et-webhooks.md`, « Journaux » ; `caisse-et-clotures.md`, « Seules s'effacent » ; `cahier/4`, R363 et R366 ; étude de la partie 22 (D4, Q22.3 a, C22.3, M22.34, M22.35)
- Rôle : Chaque appel authentifié d'un jeton, sans son corps, sa réponse, l'en-tête `Authorization` ni le jeton, lu par le créateur du jeton et par le propriétaire sur la page « API et webhooks ».

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne l'appel dans le journal du jeton |
| `societe_id` | bigint | non | — | société du jeton |
| `etablissement_id` | bigint | oui | — | établissement où l'appel agit ; vide pour une ressource de la société |
| `jeton_api_id` | bigint | non | — | jeton de l'appel |
| `instant` | timestamptz | non | — | réception de l'appel |
| `methode` | varchar(7) | non | — | GET, POST ou PATCH |
| `route` | varchar(100) | non | — | nom de la route appelée, jamais l'adresse avec ses paramètres |
| `ressource_uuid` | uuid | oui | — | uuid de la ligne visée, s'il y en a une |
| `code` | smallint | non | — | code HTTP rendu |
| `duree_ms` | integer | non | — | durée de la réponse, en millisecondes |
| `adresse_ip` | inet | non | — | rangée à part : montrée sur un clic dans le journal du jeton, jamais rendue par l'API ni exportée ; effacée avec la ligne |

- Unicités : 
  - (uuid)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, jeton_api_id) → jetons_api (societe_id, id)
- Contraintes : 
  - `appels_api_methode_connue` : `methode IN ('GET', 'POST', 'PATCH')`
  - `appels_api_code_http` : `code BETWEEN 100 AND 599`
  - `appels_api_duree_positive` : `duree_ms >= 0`
- Déclencheurs : 
  - `appels_api_ajout_seul_update`
  - `appels_api_effacement_apres_un_an_delete`
  - `appels_api_effacement_apres_un_an_truncate`
- Ce que font ses déclencheurs : 
  - `appels_api_ajout_seul_update` : refuse toute modification.
  - `appels_api_effacement_apres_un_an_delete` et `appels_api_effacement_apres_un_an_truncate` : refusent la suppression d'un appel de moins d'un an et tout `TRUNCATE` ; la fonction unique des effacements efface chaque appel un an après lui, par paquets, une société à la fois (`caisse-et-clotures.md`, « Seules s'effacent »).
- Index : (societe_id, jeton_api_id, instant), pour le journal d'un jeton, par pages de 50 et par jour ; partiel (societe_id, jeton_api_id, instant) sur les appels refusés par la limite (`code = 429`), pour « Limite atteinte [n] fois aujourd'hui » ; (instant), pour les effacements (`developpement.md`, « Vitesse », « API et webhooks »).
- La ligne s'écrit après la réponse, hors de la requête. Un appel refusé en 401 n'a pas de ligne : il ne compte qu'au plafond contre les abus, par adresse IP, dans le cache (IL22.4).
- Ni les appels ni leurs réponses n'entrent dans `echanges_interfaces` (C22.3).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'appels_api' where not exists (select 1 from pg_constraint c where c.conrelid = 'appels_api'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from appels_api t join jetons_api r on r.id = t.jeton_api_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from appels_api t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Appel d'un jeton d'établissement hors de son établissement
select t.id from appels_api t join jetons_api j on j.id = t.jeton_api_id where j.etablissement_id is not null and t.etablissement_id is distinct from j.etablissement_id;
```
