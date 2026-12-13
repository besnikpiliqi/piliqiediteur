# `relances_factures_editeur`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 24 : chaque relance, rappel, mise en demeure et annonce d'une facture de PILIQI en retard, une par nature et par facture ; ne se crée qu'avec l'accord de l'éditeur sur Q24.1, Q24.4 et Q24.5, ouvertes (D5, Q24.6 a, Q24.7 a, M24.42)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : RelanceFactureEditeur · BelongsToSociete
- État : nouvelle
- Source : `abonnements.md`, « Impayé » ; `cahier/4`, R404 ; étude de la partie 24 (D5, Q24.6 a, Q24.7 a, M24.42)
- Rôle : Le suivi d'une facture de PILIQI en retard, que la tâche quotidienne des relances écrit, une étape à la fois.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la relance dans « Factures de PILIQI » |
| `societe_id` | bigint | non | — | société de la facture |
| `facture_editeur_id` | bigint | non | — | la facture en retard |
| `nature` | varchar(30) | non | — | relance (lendemain de l'échéance), rappel (sept jours après), mise_en_demeure (quinzième jour), suspension (trentième jour), mise_en_demeure_resolution ou resolution (après trois mois de suspension) |
| `reste_du` | bigint | non | — | centimes : reste dû dit dans l'e-mail, à cet instant |
| `envoyee_le` | timestamptz | non | — | instant de l'envoi |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - relances_factures_editeur_une_par_nature : (facture_editeur_id, nature)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, facture_editeur_id) → factures_editeur (societe_id, id)
- Contraintes : 
  - `relances_factures_editeur_nature_connue` : `nature IN ('relance', 'rappel', 'mise_en_demeure', 'suspension', 'mise_en_demeure_resolution', 'resolution')`
  - `relances_factures_editeur_reste_du_positif` : `reste_du > 0`
- Déclencheurs : 
  - `relances_factures_editeur_effacement_avec_sa_piece_delete`
  - `relances_factures_editeur_effacement_avec_sa_piece_truncate`
  - `relances_factures_editeur_figees`
  - `relances_factures_editeur_dans_l_ordre`
- Ce que font ses déclencheurs : 
  - `relances_factures_editeur_effacement_avec_sa_piece_delete` : laisse effacer une relance seulement avec sa pièce, quand la `conservee_jusqu_au` de sa pièce est passée ; refuse toute autre suppression.
  - `relances_factures_editeur_effacement_avec_sa_piece_truncate` : refuse tout `TRUNCATE`.
  - `relances_factures_editeur_figees` : refuse toute modification.
  - `relances_factures_editeur_dans_l_ordre` : refuse une relance d'un avoir ou d'une facture dont le reste dû est nul ; refuse une nature avant son jour (lendemain de l'échéance, sept, quinze, trente jours après) ou sans la précédente ; refuse une suspension moins de huit jours après la mise en demeure ; refuse une mise en demeure de résolution moins de trois mois après le début de la suspension pour impayé en cours, et une résolution moins de huit jours après elle.
- Index : l'unicité relances_factures_editeur_une_par_nature sert la tâche quotidienne, qui ne relance pas deux fois.
- Les pénalités et l'indemnité forfaitaire s'impriment sur la facture et se disent dans la mise en demeure, jamais ajoutées d'office (Q24.7 a) ; la tâche travaille une société à la fois, chaque requête filtrée par elle (`abonnements.md`, « Lectures permises hors portée »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'relances_factures_editeur' where not exists (select 1 from pg_constraint c where c.conrelid = 'relances_factures_editeur'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Facture dans la société de la ligne
select t.id from relances_factures_editeur t join factures_editeur r on r.id = t.facture_editeur_id where r.societe_id <> t.societe_id or r.nature <> 'facture';
```
