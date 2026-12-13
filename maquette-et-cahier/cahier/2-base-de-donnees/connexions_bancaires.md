# `connexions_bancaires`

- Partie : [11 · Banque de la société](partie-11-banque-de-la-societe.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Section 4.2 du cahier (une seule connexion bancaire) ; EF-M05-01 ; S73, S116 ; étude de la partie 16 : table vide tant que l'éditeur n'a pas choisi de service (C16.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ConnexionBancaire · BelongsToSociete
- État : nouvelle
- Source : Section 4.2 du cahier (une seule connexion bancaire) ; EF-M05-01 ; S73, S116
- Rôle : La connexion de la société à un agrégateur bancaire agréé ; aucune ne se crée tant que l'éditeur n'a pas choisi le service (S116), la banque entrant par l'import des relevés.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `agregateur` | varchar(60) | non | — | service agréé |
| `reference_externe` | varchar(100) | oui | — | identifiant donné par le service |
| `statut` | varchar(20) | non | demandee | demandee, active, expiree ou retiree |
| `consentement_expire_le` | timestamptz | oui | — | fin du consentement DSP2 |
| `accordee_par` | bigint | non | — | propriétaire |
| `accordee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - connexions_bancaires_une_active : (societe_id) où statut = 'active'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, accordee_par) → users (societe_id, id)
- Contraintes : 
  - `connexions_bancaires_statut_connu` : `statut IN ('demandee', 'active', 'expiree', 'retiree')`
- Déclencheurs : 
  - `connexions_bancaires_par_le_proprietaire`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'connexions_bancaires' where not exists (select 1 from pg_constraint c where c.conrelid = 'connexions_bancaires'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from connexions_bancaires t join users r on r.id = t.accordee_par where r.societe_id <> t.societe_id;
```
