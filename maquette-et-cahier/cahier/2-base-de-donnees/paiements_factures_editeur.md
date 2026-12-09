# `paiements_factures_editeur`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 12 (L83) ; module 24 de la maquette : paiements reçus par l'éditeur sur ses factures, et leurs rejets

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : PaiementFactureEditeur · BelongsToSociete
- État : nouvelle
- Source : Étape 12 (L83) ; module 24 de la maquette : paiements reçus par l'éditeur sur ses factures, et leurs rejets
- Rôle : Un paiement reçu par l'éditeur sur une de ses factures (prélèvement, carte, virement), ou sa contre-passation quand la banque le rejette.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `societe_id` | bigint | non | — | société de la ligne |
| `facture_editeur_id` | bigint | non | — | facture payée |
| `montant` | bigint | non | — | centimes ; négatif pour une contre-passation |
| `recu_le` | timestamptz | non | — |  |
| `mode` | varchar(20) | non | — | prelevement, carte ou virement |
| `reference_prestataire` | varchar(100) | oui | — |  |
| `contre_passe_paiement_id` | bigint | oui | — | paiement rejeté que cette ligne contre-passe |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - (contre_passe_paiement_id)
  - paiements_factures_editeur_reference_unique : (societe_id, reference_prestataire) où reference_prestataire IS NOT NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, facture_editeur_id) → factures_editeur (societe_id, id)
  - (societe_id, contre_passe_paiement_id) → paiements_factures_editeur (societe_id, id)
- Contraintes : 
  - `paiements_factures_editeur_montant_non_nul` : `montant <> 0`
  - `paiements_factures_editeur_signe` : `(montant < 0) = (contre_passe_paiement_id IS NOT NULL)`
  - `paiements_factures_editeur_mode_connu` : `mode IN ('prelevement', 'carte', 'virement')`
- Déclencheurs : 
  - `paiements_factures_editeur_ajout_seul_delete`
  - `paiements_factures_editeur_ajout_seul_truncate`
  - `paiements_factures_editeur_ajout_seul_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'paiements_factures_editeur' where not exists (select 1 from pg_constraint c where c.conrelid = 'paiements_factures_editeur'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from paiements_factures_editeur t join factures_editeur r on r.id = t.facture_editeur_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from paiements_factures_editeur t join paiements_factures_editeur r on r.id = t.contre_passe_paiement_id where r.societe_id <> t.societe_id;
```
