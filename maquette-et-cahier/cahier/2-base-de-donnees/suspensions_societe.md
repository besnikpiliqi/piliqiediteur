# `suspensions_societe`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 24 : chaque suspension de la société, pour impayé ou décidée par l'éditeur, datée et levée ; la suspension pour impayé se lève d'elle-même au paiement du reste dû ; ne se crée qu'avec l'accord de l'éditeur sur Q24.1, Q24.4 et Q24.5, ouvertes (D5, Q24.6 a, M24.42 ; `suspensions_societe` du plan, son motif réduit à deux)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : SuspensionSociete · BelongsToSociete
- État : nouvelle
- Source : `abonnements.md`, « Impayé » ; `societe-et-etablissements.md` (lecture seule d'une société suspendue) ; `cahier/4`, R404 ; étude de la partie 24 (D5, Q24.6 a, M24.42)
- Rôle : Les suspensions d'une société, chacune avec son motif, son début et sa levée ; un jour où une suspension court ne compte pas.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la suspension dans le bandeau et la page « Abonnement » |
| `societe_id` | bigint | non | — | société suspendue |
| `motif` | varchar(20) | non | — | impaye ou editeur |
| `facture_editeur_id` | bigint | oui | — | pour une suspension pour impayé : la facture de PILIQI restée due après la mise en demeure |
| `debut_le` | timestamptz | non | — | instant de la suspension |
| `levee_le` | timestamptz | oui | — | instant de la levée |
| `motif_levee` | varchar(20) | oui | — | paiement (reste dû payé, levée d'elle-même), editeur, resolution ou revocation |
| `conservee_jusqu_au` | date | oui | — | dix ans après la fin de l'exercice de l'éditeur où la suspension est levée |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - suspensions_societe_une_en_cours_par_motif : (societe_id, motif) où levee_le IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, facture_editeur_id) → factures_editeur (societe_id, id)
- Contraintes : 
  - `suspensions_societe_motif_connu` : `motif IN ('impaye', 'editeur')`
  - `suspensions_societe_facture_de_l_impaye` : `(motif = 'impaye') = (facture_editeur_id IS NOT NULL)`
  - `suspensions_societe_levee_complete` : `(levee_le IS NULL) = (motif_levee IS NULL) AND (levee_le IS NULL) = (conservee_jusqu_au IS NULL) AND (levee_le IS NULL OR levee_le >= debut_le) AND (motif_levee IS NULL OR motif_levee IN ('paiement', 'editeur', 'resolution', 'revocation')) AND (motif_levee IS DISTINCT FROM 'paiement' OR motif = 'impaye')`
- Déclencheurs : 
  - `suspensions_societe_effacement_apres_expiration_delete`
  - `suspensions_societe_effacement_apres_expiration_truncate`
  - `suspensions_societe_figee`
  - `suspensions_societe_apres_mise_en_demeure`
  - `suspensions_societe_statut_de_la_societe`
- Ce que font ses déclencheurs : 
  - `suspensions_societe_effacement_apres_expiration_delete` : laisse effacer une suspension levée dont `conservee_jusqu_au` est passée, par la fonction unique des effacements, une société à la fois ; refuse toute autre suppression, même après « Effacer maintenant » (`caisse-et-clotures.md`, « Seules s'effacent »).
  - `suspensions_societe_effacement_apres_expiration_truncate` : refuse tout `TRUNCATE`.
  - `suspensions_societe_figee` : refuse toute modification, sauf la pose unique de `levee_le`, de `motif_levee` et de `conservee_jusqu_au` ; une suspension pour impayé ne se lève par `paiement` que si le reste dû de toutes les factures de PILIQI de la société en retard est nul.
  - `suspensions_societe_apres_mise_en_demeure` : refuse une suspension pour impayé sans relance de nature `mise_en_demeure` de sa facture envoyée huit jours avant au moins, ou avant le trentième jour après l'échéance (`relances_factures_editeur`).
  - `suspensions_societe_statut_de_la_societe` : dans la même transaction, passe `societes.statut` de `active` à `suspendue` au début d'une suspension, et de `suspendue` à `active` à la levée de la dernière en cours ; ne touche jamais une société résiliée ou révoquée.
- Index : partiel (societe_id) des seules suspensions non levées, pour le bandeau, la page « Abonnement » et la tâche du 1er du mois (`developpement.md`, « Abonnements »).
- Les deux motifs peuvent courir ensemble : payer le reste dû lève la suspension pour impayé, jamais celle de l'éditeur.
- La suspension et sa levée s'inscrivent au journal d'audit de la société, sans auteur de la société (`emails-audit-fichiers.md`).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'suspensions_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'suspensions_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Facture dans la société de la ligne
select t.id from suspensions_societe t join factures_editeur r on r.id = t.facture_editeur_id where r.societe_id <> t.societe_id;
-- Société active avec une suspension en cours
select t.id from suspensions_societe t join societes s on s.id = t.societe_id where t.levee_le is null and s.statut = 'active';
```
