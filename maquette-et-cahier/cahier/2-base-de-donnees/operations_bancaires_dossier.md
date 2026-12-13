# `operations_bancaires_dossier`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M05-01 à EF-M05-08 ; section 4.2 ; étude de la partie 16 : clé au dossier (M16.44), uuid (M16.45), mise en attente motivée (D2), relevés partagés (C16.6), index partiel (M16.50)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : OperationBancaireDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M05-01 à EF-M05-08 ; section 4.2 ; étude de la partie 16 (M16.44, M16.45)
- Rôle : Le travail du cabinet sur une opération bancaire.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne l'opération dans les écrans |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_bancaire_dossier_id` | bigint | non | — |  |
| `releve_id` | bigint | oui | — | relevé importé |
| `client_societe_id` | bigint | oui | — | pont vers la société cliente |
| `lien_id` | bigint | oui | — |  |
| `operation_bancaire_id` | bigint | oui | — | opération d'un relevé que la société importe et partage |
| `date_operation` | date | non | — |  |
| `libelle` | varchar(255) | non | — |  |
| `montant` | bigint | non | — | centimes, négatif pour un débit |
| `statut` | varchar(20) | non | a_affecter | a_affecter, affectee, en_attente, rapprochee ; en_attente : au compte d'attente du dossier, par « Mettre en attente » (D2 de l'étude de la partie 16) |
| `motif_attente` | varchar(255) | oui | — | motif écrit de la mise en attente |
| `ecriture_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (societe_id, dossier_id, id)
  - (uuid)
  - (dossier_id, operation_bancaire_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, dossier_id, compte_bancaire_dossier_id) → comptes_bancaires_dossier (societe_id, dossier_id, id)
  - (societe_id, dossier_id, releve_id) → releves_bancaires (societe_id, dossier_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, operation_bancaire_id) → operations_bancaires (societe_id, id)
  - (societe_id, dossier_id, ecriture_id) → ecritures (societe_id, dossier_id, id)
- Contraintes : 
  - `operations_bancaires_dossier_une_source` : `num_nonnulls(releve_id, operation_bancaire_id) = 1`
  - `operations_bancaires_dossier_pont_entier` : `operation_bancaire_id IS NULL OR (client_societe_id IS NOT NULL AND lien_id IS NOT NULL)`
  - `operations_bancaires_dossier_statut_connu` : `statut IN ('a_affecter', 'affectee', 'en_attente', 'rapprochee')`
  - `operations_bancaires_dossier_attente_motivee` : `statut <> 'en_attente' OR motif_attente IS NOT NULL`
- Déclencheurs : aucun
- Index partiel (societe_id, dossier_id, compte_bancaire_dossier_id, date_operation) où statut IN ('a_affecter', 'en_attente') (M16.50 de l'étude de la partie 16).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'operations_bancaires_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'operations_bancaires_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join comptes_bancaires_dossier r on r.id = t.compte_bancaire_dossier_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join releves_bancaires r on r.id = t.releve_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join operations_bancaires r on r.id = t.operation_bancaire_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from operations_bancaires_dossier t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
```
