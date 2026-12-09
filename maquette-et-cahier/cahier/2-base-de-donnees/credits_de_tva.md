# `credits_de_tva`

- Partie : [10 · Charges et TVA](partie-10-charges-et-tva.md)
- Niveau : Société
- Nom dans le code existant : `credits_de_tva`
- Migration existante : `database/migrations/2026_10_15_100005_create_credits_de_tva_table.php`
- État : existe
- Ce qui change : —
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `credits_de_tva`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : CreditDeTva · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `cadence` | varchar(15) | non | — |  |
| `periode` | char(7) | non | — |  |
| `solde` | bigint | non | — |  |
| `saisi_par` | bigint | non | — |  |
| `saisi_par_nom` | varchar(255) | non | — |  |
| `saisi_comme` | varchar(20) | non | — |  |
| `saisi_le` | timestamptz | non | — |  |
| `verifie_par` | bigint | oui | — |  |
| `verifie_par_nom` | varchar(255) | oui | — |  |
| `verifie_comme` | varchar(20) | oui | — |  |
| `verifie_le` | timestamptz | oui | — |  |
| `motif` | text | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (societe_id, cadence, periode)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, saisi_par) → users (societe_id, id)
  - (societe_id, verifie_par) → users (societe_id, id)
- Contraintes : 
  - `credits_de_tva_cadence_connue` : `cadence IN ('mensuelle', 'trimestrielle')`
  - `credits_de_tva_periode_lisible` : `periode ~ '^[0-9]{4}-(0[1-9]|1[0-2])$' AND (cadence = 'mensuelle' OR substr(periode, 6, 2) IN ('01', '04', '07', '10'))`
  - `credits_de_tva_solde_jamais_positif` : `solde <= 0`
  - `credits_de_tva_auteur_connu` : `saisi_comme IN ('cabinet', 'expert_comptable', 'proprietaire')`
  - `credits_de_tva_verifie_par_un_comptable` : `verifie_comme IS NULL OR verifie_comme IN ('cabinet', 'expert_comptable')`
  - `credits_de_tva_verification_entiere` : `(verifie_le IS NULL) = (verifie_par IS NULL) AND (verifie_le IS NULL) = (verifie_comme IS NULL) AND (verifie_le IS NULL) = (verifie_par_nom IS NULL)`
  - `credits_de_tva_motif_d_une_verification` : `motif IS NULL OR verifie_le IS NOT NULL`
- Déclencheurs : 
  - `credits_de_tva_d_une_societe_au_reel`
  - `credits_de_tva_figee`
  - `credits_de_tva_sans_suppression_delete`
  - `credits_de_tva_sans_suppression_truncate`
- Elle ne garde que les crédits de départ déclarés (`charges-et-tva.md`, « Report du crédit de TVA ») : une CA3 notée est une ligne de `ca3_societe`, jamais de cette table ; la chaîne du report part du dernier crédit de départ ou de la ligne 27 de la dernière CA3 déposée ou notée.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'credits_de_tva' where not exists (select 1 from pg_constraint c where c.conrelid = 'credits_de_tva'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from credits_de_tva t join users u on u.id = t.saisi_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Compte cité
select t.id from credits_de_tva t join users u on u.id = t.verifie_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
```
