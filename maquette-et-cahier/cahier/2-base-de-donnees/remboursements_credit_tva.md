# `remboursements_credit_tva`

- Partie : [10 · Charges et TVA](partie-10-charges-et-tva.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : S100 ; EF-M08-14

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : RemboursementCreditTva · BelongsToSociete
- État : nouvelle
- Source : S100 ; EF-M08-14
- Rôle : Une demande de remboursement d'un crédit de TVA (ligne 26), qui sort son montant de la chaîne du report.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société de la ligne |
| `cadence` | varchar(15) | non | — | mensuelle ou trimestrielle |
| `periode` | char(7) | non | — | période de la déclaration qui la porte, AAAA-MM |
| `montant` | bigint | non | — | centimes demandés |
| `etat` | varchar(15) | non | demandee | demandee, accordee ou refusee |
| `demandee_le` | date | non | — |  |
| `decidee_le` | date | oui | — |  |
| `saisi_par` | bigint | non | — | compte auteur |
| `saisi_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `saisi_comme` | varchar(20) | non | — | proprietaire, cabinet ou expert_comptable |
| `motif` | text | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (societe_id, cadence, periode)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - saisi_par → users (id) ; clé simple : le compte du cabinet lié saisit la demande ; gardée par `remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet`
- Contraintes : 
  - `remboursements_credit_tva_cadence_connue` : `cadence IN ('mensuelle', 'trimestrielle')`
  - `remboursements_credit_tva_periode_lisible` : `periode ~ '^[0-9]{4}-(0[1-9]|1[0-2])$'`
  - `remboursements_credit_tva_montant_positif` : `montant > 0`
  - `remboursements_credit_tva_etat_connu` : `etat IN ('demandee', 'accordee', 'refusee')`
  - `remboursements_credit_tva_decision_datee` : `(etat = 'demandee') = (decidee_le IS NULL)`
- Déclencheurs : 
  - `remboursements_credit_tva_d_une_societe_au_reel`
  - `remboursements_credit_tva_sans_suppression_delete`
  - `remboursements_credit_tva_sans_suppression_truncate`
  - `remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet`
- remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet : refuse un compte (saisi_par) qui n'est ni un compte de la société de la ligne ni un compte d'un cabinet que liens_cabinet lie à cette société.
- La clé vers users est simple (saisi_par → users (id)) pour admettre le compte du cabinet lié ; le déclencheur remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet refuse à l'écriture tout autre compte, et « Comptes cités » vérifie chaque nuit qu'il est de la société ou de son cabinet lié.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'remboursements_credit_tva' where not exists (select 1 from pg_constraint c where c.conrelid = 'remboursements_credit_tva'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from remboursements_credit_tva t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
```
