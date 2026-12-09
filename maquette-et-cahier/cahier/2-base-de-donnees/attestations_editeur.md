# `attestations_editeur`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 3 (attestation de l'éditeur, S17) et étape 13 (L84) ; module 25 de la maquette

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : AttestationEditeur · BelongsToEtablissement
- État : nouvelle
- Source : Étape 3 (attestation de l'éditeur, S17) et étape 13 (L84) ; module 25 de la maquette
- Rôle : L'attestation individuelle de l'éditeur pour la caisse sécurisée d'un établissement (S17), délivrée par l'éditeur, téléchargée par le propriétaire ; une nouvelle version du logiciel en délivre une nouvelle, l'ancienne restant gardée.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de l'attestation |
| `version_logiciel` | varchar(30) | non | — | version de PILIQI que l'attestation couvre |
| `delivree_le` | timestamptz | non | — |  |
| `pdf_empreinte` | char(64) | non | — | empreinte SHA-256 du PDF délivré |
| `pdf_chemin` | varchar(255) | non | — | PDF gardé 10 ans |
| `operateur_editeur_id` | bigint | non | — | opérateur de l'éditeur qui délivre |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (etablissement_id, version_logiciel)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - operateur_editeur_id → operateurs_editeur (id)
- Contraintes : 
  - `attestations_editeur_empreinte_lisible` : `pdf_empreinte ~ '^[0-9a-f]{64}$'`
- Déclencheurs : 
  - `attestations_editeur_ajout_seul_delete`
  - `attestations_editeur_ajout_seul_truncate`
  - `attestations_editeur_ajout_seul_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'attestations_editeur' where not exists (select 1 from pg_constraint c where c.conrelid = 'attestations_editeur'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```
