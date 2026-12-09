# `suspensions_societe`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 12 (L83) ; `charges-et-tva.md`, « Société suspendue, résiliée, révoquée ou close » : chaque suspension de la société et sa levée, gardées pour les CA3 notées après la levée

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : SuspensionSociete · BelongsToSociete
- État : nouvelle
- Source : Étape 12 (L83) ; `charges-et-tva.md`, « Société suspendue, résiliée, révoquée ou close » ; plan, module 24 (suspension et réactivation) et module 10 (CA3 notées après la levée) ; troisième contrôle du plan comptable, partie 6 du rapport (QE25 tranchée) ; quatrième contrôle, Q5 (une période finie avant la levée)
- Rôle : Une suspension de la société, de l'instant où elle commence à l'instant où elle est levée : la ligne garde les dates que `societes.statut` et `periodes_abonnement`, qui changent en place, ne gardent pas, pour les CA3 que la société note après la levée.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | désigne la ligne hors de la base (jamais son id) |
| `societe_id` | bigint | non | — | société suspendue |
| `motif` | varchar(30) | non | — | impaye, demande_de_la_societe ou editeur, comme `periodes_abonnement.motif_suspension` |
| `suspendue_le` | timestamptz | non | — | instant de la suspension |
| `levee_le` | timestamptz | oui | — | instant de la levée, quand la société redevient active ; vide tant qu'elle ne l'est pas, après une résiliation, une révocation ou une fermeture comprises |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la levée |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - suspensions_societe_une_en_cours : (societe_id) où levee_le IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
- Contraintes : 
  - `suspensions_societe_motif_connu` : `motif IN ('impaye', 'demande_de_la_societe', 'editeur')`
  - `suspensions_societe_levee_apres_la_suspension` : `levee_le IS NULL OR levee_le > suspendue_le`
- Déclencheurs : 
  - `suspensions_societe_sans_suppression_delete`
  - `suspensions_societe_sans_suppression_truncate`
  - `suspensions_societe_seule_la_levee`
- Ce que font ses déclencheurs : 
  - `suspensions_societe_seule_la_levee` : refuse une suspension d'une société qui n'est pas suspendue (`societes.statut` suspendue), le geste qui la suspend passant d'abord la société à suspendue ; refuse tout changement d'une ligne autre que la pose de `levee_le`, avec `updated_at`, une seule fois ; refuse cette pose tant que la société n'est pas active (`societes.statut` active, `close_le` vide), le geste qui la réactive passant d'abord la société à active, dans la même transaction.
- Écrite dans la transaction de chaque geste qui suspend la société (`facturation.rejet`, après 15 jours sans paiement ; la demande de la société ; la procédure de l'éditeur, module 25) : la suspension s'ouvre ; dans celle de chaque geste qui la rend active (`abonnement.reactiver` ; la levée par l'éditeur, module 25) : elle se lève. Une résiliation, une révocation ou la fermeture d'une société suspendue ne la lèvent pas : la suspension reste ouverte, et aucune CA3 ne se note plus (`ca3_societe_societe_active`) ; chaque geste s'inscrit au journal d'audit de la société et, pour l'éditeur, à `journal_editeur`.
- Lue, dans la société seule, par `ca3_societe_compte_qui_note` (une CA3 déposée hors de PILIQI pour une période finie avant la levée, qui n'a dans la société aucune copie, se note après la levée, même avec un cabinet lié : `periode_fin` au plus tard la veille du jour de la dernière levée), par la chaîne du crédit (tant qu'une période finie avant la levée n'est ni déclarée dans PILIQI ni notée, les périodes qui la suivent, jusqu'à la première déclarée dans PILIQI ou notée, dont la ligne 27 ancre de nouveau la chaîne, sont des estimations sans crédit reporté ; règle réécrite, correction 4c du plan comptable) et par la page TVA, qui dit les périodes finies avant la levée encore à déclarer dans PILIQI ou à noter (sans CA3 déposée, notée ou copiée, une transmission rejetée ne comptant pas) ; jamais par un cabinet, qui lit l'état de la société par LP-68 (`societes.statut`), jamais cette table.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'suspensions_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'suspensions_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Chaînes
-- suspensions_societe : une société suspendue a sa suspension ouverte
select s.id from societes s where s.statut = 'suspendue' and not exists (select 1 from suspensions_societe t where t.societe_id = s.id and t.levee_le is null);
-- suspensions_societe : une société active et non close n'a aucune suspension ouverte
select t.id from suspensions_societe t join societes s on s.id = t.societe_id where t.levee_le is null and s.statut = 'active' and s.close_le is null;
```
