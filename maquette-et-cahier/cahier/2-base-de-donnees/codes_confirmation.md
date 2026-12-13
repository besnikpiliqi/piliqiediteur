# `codes_confirmation`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : `codes_confirmation`
- Migration existante : `database/migrations/2026_10_02_100013_create_codes_confirmation_table.php`
- État : à changer
- Ce qui change : l'unicité d'un code actif se limite à la société : (societe_id, motif) au lieu de (siren, motif), hors de la liste fermée (protocole, point 2) ; étude de la partie 25 : deux motifs, `recuperation` et `transfert_force`, portent le code du courrier d'une récupération de l'accès du propriétaire ou d'un transfert forcé, `demande_par` restant vide (D4, M25.41)

## Description

- Ancien nom : `codes_confirmation`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : CodeConfirmation · BelongsToSociete
- État : à changer : l'unicité d'un code actif se limite à la société : (societe_id, motif) au lieu de (siren, motif), hors de la liste fermée (protocole, point 2)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `siren` | varchar(9) | non | — |  |
| `siret` | varchar(14) | oui | — |  |
| `motif` | varchar(30) | non | — |  |
| `destinataire` | json | non | — |  |
| `code_hache` | varchar(255) | non | — |  |
| `reference_envoi` | varchar(100) | oui | — |  |
| `envoye_le` | timestamptz | non | — |  |
| `remis_le` | timestamptz | oui | — |  |
| `retourne_le` | timestamptz | oui | — |  |
| `expire_le` | timestamptz | non | — |  |
| `tentatives` | integer | non | 0 |  |
| `utilise_le` | timestamptz | oui | — |  |
| `procedure_faite_le` | timestamptz | oui | — |  |
| `annule_le` | timestamptz | oui | — |  |
| `demande_par` | bigint | oui | — |  |
| `demande_par_nom` | varchar(255) | oui | — |  |
| `conserver_jusqu_au` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - codes_confirmation_un_actif : (societe_id, motif) où utilise_le IS NULL AND annule_le IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, demande_par) → users (societe_id, id)
- Contraintes : 
  - `codes_confirmation_tentatives_au_moins_0` : `tentatives >= 0`
- Déclencheurs : 
  - `codes_confirmation_suppression_apres_conservation_delete`
  - `codes_confirmation_suppression_apres_conservation_truncate`
- Étude de la partie 25 : le code d'une récupération ou d'un transfert forcé part comme celui de la vérification, au représentant légal, au siège inscrit au registre ; sa saisie dans les 30 jours fait passer la procédure (`recuperations_propriete`) au délai d'opposition, sans connecter personne. Index : partiel (societe_id) des codes saisis dont la procédure n'est pas faite (`utilise_le` posée, `procedure_faite_le` vide), pour la file « À traiter » de l'éditeur.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'codes_confirmation' where not exists (select 1 from pg_constraint c where c.conrelid = 'codes_confirmation'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from codes_confirmation t join users u on u.id = t.demande_par where u.societe_id <> t.societe_id;
```
