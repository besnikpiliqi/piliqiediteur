# `periodes_abonnement`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 12 (L83) ; module 24 de la maquette : abonnement de la société, une ligne par période d'un même plan, sa suspension, sa résiliation et sa réactivation

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : PeriodeAbonnement · BelongsToSociete
- État : nouvelle
- Source : Étape 12 (L83) ; module 24 de la maquette : abonnement de la société, une ligne par période d'un même plan, sa suspension, sa résiliation et sa réactivation
- Rôle : L'abonnement d'une société validée à un plan : une ligne par période d'un même plan, la ligne en cours sans fin ; la suspension, la résiliation et la réactivation valent pour toute la société ; un client lié peut faire payer son abonnement par son cabinet, s'il l'accepte.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `societe_id` | bigint | non | — | société de la ligne |
| `plan_abonnement_id` | bigint | non | — | plan souscrit |
| `statut` | varchar(20) | non | 'actif' | actif, suspendu ou resilie |
| `debut_le` | date | non | — |  |
| `fin_le` | date | oui | — | fin de cette ligne : changement de plan ou résiliation |
| `mode_paiement` | varchar(20) | non | — | prelevement, carte ou virement |
| `reference_mandat` | varchar(100) | oui | — | mandat de prélèvement SEPA ou référence chez le prestataire de l'éditeur |
| `lien_payeur_id` | bigint | oui | — | lien du cabinet qui paie cet abonnement, accepté par le client |
| `suspendu_le` | timestamptz | oui | — |  |
| `motif_suspension` | varchar(30) | oui | — | impaye, demande_de_la_societe ou editeur |
| `resilie_le` | timestamptz | oui | — |  |
| `souscrit_par` | bigint | non | — | propriétaire qui souscrit |
| `souscrit_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - periodes_abonnement_une_en_cours : (societe_id) où fin_le IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - plan_abonnement_id → plans_abonnement (id)
  - (societe_id, lien_payeur_id) → liens_cabinet (societe_id, id)
  - (societe_id, souscrit_par) → users (societe_id, id)
- Contraintes : 
  - `periodes_abonnement_statut_connu` : `statut IN ('actif', 'suspendu', 'resilie')`
  - `periodes_abonnement_mode_connu` : `mode_paiement IN ('prelevement', 'carte', 'virement')`
  - `periodes_abonnement_fin_apres_debut` : `fin_le IS NULL OR fin_le >= debut_le`
  - `periodes_abonnement_suspension_motivee` : `statut <> 'suspendu' OR (suspendu_le IS NOT NULL AND motif_suspension IN ('impaye', 'demande_de_la_societe', 'editeur'))`
  - `periodes_abonnement_resiliation_complete` : `statut <> 'resilie' OR (resilie_le IS NOT NULL AND fin_le IS NOT NULL)`
- Déclencheurs : 
  - `periodes_abonnement_sans_suppression_delete`
  - `periodes_abonnement_sans_suppression_truncate`
  - `periodes_abonnement_societe_validee`
  - `periodes_abonnement_par_le_proprietaire`
- Ce que font ses déclencheurs : 
  - `periodes_abonnement_societe_validee` : refuse un abonnement d'une société qui n'est pas validée, ou dont l'inscription est close ou révoquée.
  - `periodes_abonnement_par_le_proprietaire` : refuse qu'un autre compte que le propriétaire souscrive, change de plan ou résilie ; la suspension et la réactivation passent aussi par la procédure de l'éditeur (journal_editeur).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'periodes_abonnement' where not exists (select 1 from pg_constraint c where c.conrelid = 'periodes_abonnement'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from periodes_abonnement t join users u on u.id = t.souscrit_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Référence entre lignes
select t.id from periodes_abonnement t join liens_cabinet r on r.id = t.lien_payeur_id where r.societe_id <> t.societe_id;
```
