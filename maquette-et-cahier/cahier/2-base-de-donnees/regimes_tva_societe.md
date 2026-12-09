# `regimes_tva_societe`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : S101 (régime de TVA daté) ; EF-M01-12 (paramètre fiscal historisé) ; cinq régimes, le rythme de la CA3 à part

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : RegimeTvaSociete · BelongsToSociete
- État : nouvelle
- Source : S101 (régime de TVA daté) ; EF-M01-12 (paramètre fiscal historisé) ; `societe-et-etablissements.md`, « Identité et réglages communs » (cinq régimes, le rythme de la CA3 à part)
- Rôle : Le régime de TVA de la société, le rythme de sa CA3 et l'option pour les débits, chaque changement daté, en ajout seul.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `regime` | varchar(40) | non | — | reel_normal, franchise_en_base, simplifie_agricole, remboursement_forfaitaire_agricole ou activite_exoneree |
| `rythme_ca3` | varchar(12) | oui | — | mensuel ou trimestriel, au réel normal seulement, choisi sans valeur par défaut |
| `option_debits` | boolean | non | false | option pour les débits (services), au réel normal ou au régime simplifié agricole |
| `date_effet` | date | non | — | premier jour de son calendrier où la ligne s'applique |
| `motif` | varchar(255) | oui | — | pourquoi il change (choix, passage d'office rappelé, seuil) |
| `saisi_par` | bigint | non | — | compte qui l'a saisi : le propriétaire, ou un administrateur autorisé à régler les paramètres de la société |
| `saisi_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités :
  - (societe_id, id)
  - (societe_id, date_effet)
- Clés étrangères :
  - societe_id → societes (id)
  - (societe_id, saisi_par) → users (societe_id, id)
- Contraintes :
  - `regimes_tva_societe_regime_connu` : `regime IN ('reel_normal', 'franchise_en_base', 'simplifie_agricole', 'remboursement_forfaitaire_agricole', 'activite_exoneree')`
  - `regimes_tva_societe_rythme_du_reel` : `(regime = 'reel_normal' AND rythme_ca3 IS NOT NULL AND rythme_ca3 IN ('mensuel', 'trimestriel')) OR (regime <> 'reel_normal' AND rythme_ca3 IS NULL)`
  - `regimes_tva_societe_debits_au_reel` : `NOT option_debits OR regime IN ('reel_normal', 'simplifie_agricole')`
- Déclencheurs :
  - `regimes_tva_societe_ajout_seul_delete`
  - `regimes_tva_societe_ajout_seul_truncate`
  - `regimes_tva_societe_ajout_seul_update`
- Chaque changement du régime, du rythme de la CA3 ou de l'option pour les débits ajoute une ligne datée qui recopie les deux autres réglages ; une fois choisi, le régime ne redevient jamais vide.
- Le remboursement forfaitaire agricole se traite comme la franchise en base, sauf sa page TVA (module 10) ; le régime simplifié d'imposition, supprimé au 01/01/2027, n'a aucune valeur.
- La TVA à payer, la chaîne du report et le crédit de départ lisent le régime en vigueur pour chaque période (S101).
- Aucune opération commerciale réelle d'un établissement d'un territoire de la TVA tant qu'aucune ligne n'existe pour la société : les gardes garde_regime_tva_* le vérifient. Une société dont aucun établissement n'est dans un territoire de la TVA n'en choisit pas.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'regimes_tva_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'regimes_tva_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from regimes_tva_societe t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
```
