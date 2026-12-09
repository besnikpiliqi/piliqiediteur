# `factures_editeur`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 12 (L83) ; module 24 de la maquette : factures et avoirs de l'éditeur à la société, émis une fois, jamais modifiés (AB1)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : FactureEditeur · BelongsToSociete
- État : nouvelle
- Source : Étape 12 (L83) ; module 24 de la maquette : factures et avoirs de l'éditeur à la société, émis une fois, jamais modifiés (AB1)
- Rôle : Une facture ou un avoir de l'éditeur à une société : numéroté dans la série de la société, calculé une fois, figé, lu seulement par le propriétaire et l'administrateur de tous les établissements.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `societe_id` | bigint | non | — | société de la ligne |
| `nature` | varchar(10) | non | — | facture ou avoir |
| `facture_editeur_corrigee_id` | bigint | oui | — | facture que corrige un avoir |
| `numero` | varchar(30) | non | — | code de la série de la société, puis numéro |
| `periode_du` | date | non | — |  |
| `periode_au` | date | non | — |  |
| `emise_le` | timestamptz | non | — |  |
| `echeance_le` | date | non | — |  |
| `destinataire_fige` | jsonb | non | — | identité de la société facturée, figée à l'émission : dénomination, SIREN, n° de TVA, adresse |
| `total_ht` | bigint | non | — | centimes, somme des lignes faite par l'application |
| `total_tva` | bigint | non | — | centimes |
| `total_ttc` | bigint | non | — | centimes |
| `taux_penalites` | smallint | non | — | centièmes de point : taux des pénalités de retard écrit sur la facture |
| `pdf_empreinte` | char(64) | non | — | empreinte SHA-256 du PDF |
| `transmise_le` | timestamptz | oui | — | dépôt sur la plateforme agréée de l'éditeur |
| `reference_plateforme` | varchar(100) | oui | — |  |
| `payee_le` | timestamptz | oui | — | instant où le reste dû atteint zéro |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - (societe_id, numero)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, facture_editeur_corrigee_id) → factures_editeur (societe_id, id)
- Contraintes : 
  - `factures_editeur_nature_connue` : `nature IN ('facture', 'avoir')`
  - `factures_editeur_avoir_d_une_facture` : `(nature = 'avoir') = (facture_editeur_corrigee_id IS NOT NULL)`
  - `factures_editeur_totaux_justes` : `total_ht >= 0 AND total_tva >= 0 AND total_ttc = total_ht + total_tva`
  - `factures_editeur_periode` : `periode_au >= periode_du`
  - `factures_editeur_penalites_positives` : `taux_penalites >= 0`
- Déclencheurs : 
  - `factures_editeur_sans_suppression_delete`
  - `factures_editeur_sans_suppression_truncate`
  - `factures_editeur_emise_intouchable`
  - `factures_editeur_d_une_societe_validee`
- Ce que font ses déclencheurs : 
  - `factures_editeur_emise_intouchable` : refuse toute modification hors la pose unique de transmise_le, reference_plateforme et payee_le.
  - `factures_editeur_d_une_societe_validee` : refuse une facture d'une société non validée et une facture dont la période ne compte aucun établissement actif, hors l'établissement d'un cabinet.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'factures_editeur' where not exists (select 1 from pg_constraint c where c.conrelid = 'factures_editeur'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from factures_editeur t join factures_editeur r on r.id = t.facture_editeur_corrigee_id where r.societe_id <> t.societe_id;
```
