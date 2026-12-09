# `ouvertures_editeur`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 13 (L84) ; module 25 de la maquette : accès de l'éditeur aux données d'un établissement, explicite, borné et audité (AD1)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : OuvertureEditeur · BelongsToEtablissement
- État : nouvelle
- Source : Étape 13 (L84) ; module 25 de la maquette : accès de l'éditeur aux données d'un établissement, explicite, borné et audité (AD1)
- Rôle : Un accès d'un opérateur de l'éditeur aux données d'un établissement : demandé par le propriétaire, ou pour un incident ou une réquisition, motivé, borné dans le temps, visible du propriétaire ; aucune lecture de l'éditeur sans un accès ouvert.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `operateur_editeur_id` | bigint | non | — | opérateur qui lit |
| `origine` | varchar(30) | non | — | demande_du_proprietaire, incident ou requisition |
| `motif` | text | non | — | motif écrit, montré au propriétaire |
| `demande_par` | bigint | oui | — | propriétaire qui demande l'assistance |
| `ouvert_le` | timestamptz | non | — |  |
| `ferme_au_plus_tard_le` | timestamptz | non | — | fin de l'accès : 24 heures au plus après son ouverture |
| `ferme_le` | timestamptz | oui | — | fermeture avant le terme |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - operateur_editeur_id → operateurs_editeur (id)
  - (societe_id, demande_par) → users (societe_id, id)
- Contraintes : 
  - `ouvertures_editeur_origine_connue` : `origine IN ('demande_du_proprietaire', 'incident', 'requisition')`
  - `ouvertures_editeur_motif_ecrit` : `motif ~ '\S'`
  - `ouvertures_editeur_demande_notee` : `origine <> 'demande_du_proprietaire' OR demande_par IS NOT NULL`
- Déclencheurs : 
  - `ouvertures_editeur_sans_suppression_delete`
  - `ouvertures_editeur_sans_suppression_truncate`
  - `ouvertures_editeur_ferme_le_figee`
  - `ouvertures_editeur_seule_la_fermeture`
  - `ouvertures_editeur_demande_du_proprietaire`
- Ce que font ses déclencheurs : 
  - `ouvertures_editeur_seule_la_fermeture` : refuse toute modification hors la pose unique de ferme_le, et un ferme_au_plus_tard_le à plus de 24 heures de ouvert_le.
  - `ouvertures_editeur_demande_du_proprietaire` : refuse un demande_par qui n'est pas le propriétaire de la société de l'établissement.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'ouvertures_editeur' where not exists (select 1 from pg_constraint c where c.conrelid = 'ouvertures_editeur'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from ouvertures_editeur t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.demande_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Établissement dans la société de la ligne
select t.id from ouvertures_editeur t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
