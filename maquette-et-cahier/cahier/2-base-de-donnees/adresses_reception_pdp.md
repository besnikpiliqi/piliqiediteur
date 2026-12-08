# `adresses_reception_pdp`

- Partie : [9 · Facture électronique](partie-09-facture-electronique.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Règle de la facture électronique (une adresse SIREN_SIRET par établissement)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : AdresseReceptionPdp · BelongsToEtablissement
- État : nouvelle
- Source : Règle de la facture électronique (une adresse SIREN_SIRET par établissement)
- Rôle : L'adresse de réception d'un établissement chez SUPER PDP, rattachée à la connexion de la société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de l'établissement, pour viser sa connexion |
| `connexion_id` | bigint | non | — | connexion de la société |
| `adresse` | varchar(30) | non | — | SIREN_SIRET |
| `code_routage` | varchar(100) | oui | — | code de routage de l'établissement |
| `statut` | varchar(20) | non | demandee | demandee, active ou retiree |
| `active_le` | timestamptz | oui | — |  |
| `retiree_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (etablissement_id, id)
  - adresses_reception_pdp_une_en_cours : (etablissement_id) où statut <> 'retiree'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, connexion_id) → connexions_pdp (societe_id, id)
- Contraintes : 
  - `adresses_reception_pdp_statut_connu` : `statut IN ('demandee', 'active', 'retiree')`
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'adresses_reception_pdp' where not exists (select 1 from pg_constraint c where c.conrelid = 'adresses_reception_pdp'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from adresses_reception_pdp t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from adresses_reception_pdp t join connexions_pdp r on r.id = t.connexion_id where r.societe_id <> t.societe_id;
```
