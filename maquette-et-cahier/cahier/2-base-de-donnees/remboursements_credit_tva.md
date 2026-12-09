# `remboursements_credit_tva`

- Partie : [10 · Charges et TVA](partie-10-charges-et-tva.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : S100 ; EF-M08-14 ; décision du service des impôts, notée (correction 4b du plan comptable)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : RemboursementCreditTva · BelongsToSociete
- État : nouvelle
- Source : S100 ; EF-M08-14 ; `charges-et-tva.md`, « Report du crédit de TVA » (la part refusée en la forme, la part refusée au fond, la part imputée sur une dette) ; correction 4b du plan comptable
- Rôle : Une demande de remboursement d'un crédit de TVA (ligne 26), qui sort son montant de la chaîne du report, et la décision du service des impôts sur elle : versée, imputée sur une dette fiscale, refusée en la forme ou refusée au fond.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société de la ligne |
| `cadence` | varchar(15) | non | — | mensuelle ou trimestrielle |
| `periode` | char(7) | non | — | période de la déclaration qui la porte, AAAA-MM |
| `montant` | bigint | non | — | centimes demandés |
| `etat` | varchar(20) | non | demandee | demandee, accordee (rien de refusé), accordee_en_partie ou refusee (rien d'accordé), selon les montants de la décision |
| `demandee_le` | date | non | — |  |
| `decidee_le` | date | oui | — | jour de la décision du service des impôts, au calendrier du siège ; nul tant qu'elle n'est pas notée |
| `montant_verse` | bigint | oui | — | centimes accordés et versés ; le virement reçu solde `44583` par l'opération bancaire affectée |
| `montant_impute` | bigint | oui | — | centimes accordés et imputés par le service des impôts sur une dette fiscale de la société, sans être versés |
| `compte_dette_imputee` | varchar(10) | oui | — | compte du PCG 2026 de la dette réglée par l'imputation : `444` (impôts sur les bénéfices), `44551` (TVA à décaisser) ou `447` (autres impôts, taxes et versements assimilés) ; posé avec une part imputée seulement |
| `montant_refuse_forme` | bigint | oui | — | centimes refusés pour irrecevabilité de la demande en la forme, seuil non atteint compris : ils reviennent au crédit à reporter, sur la ligne 22 de la première déclaration de la société déposée, notée ou copiée après `decidee_le` |
| `montant_refuse_fond` | bigint | oui | — | centimes refusés au fond : ils ne reviennent jamais au crédit à reporter |
| `decision_par` | bigint | oui | — | compte qui note la décision : le propriétaire, ou l'expert-comptable déclaré qui voit la TVA de la société |
| `decision_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `decision_comme` | varchar(20) | oui | — | proprietaire ou expert_comptable |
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
  - (societe_id, decision_par) → users (societe_id, id)
- Contraintes : 
  - `remboursements_credit_tva_cadence_connue` : `cadence IN ('mensuelle', 'trimestrielle')`
  - `remboursements_credit_tva_periode_lisible` : `periode ~ '^[0-9]{4}-(0[1-9]|1[0-2])$'`
  - `remboursements_credit_tva_montant_positif` : `montant > 0`
  - `remboursements_credit_tva_etat_connu` : `etat IN ('demandee', 'accordee', 'accordee_en_partie', 'refusee')`
  - `remboursements_credit_tva_decision_datee` : `(etat = 'demandee') = (decidee_le IS NULL)`
  - `remboursements_credit_tva_decision_complete` : `(etat = 'demandee' AND num_nonnulls(montant_verse, montant_impute, montant_refuse_forme, montant_refuse_fond, decision_par, decision_par_nom, decision_comme) = 0) OR (etat <> 'demandee' AND num_nonnulls(montant_verse, montant_impute, montant_refuse_forme, montant_refuse_fond, decision_par, decision_par_nom, decision_comme) = 7)`
  - `remboursements_credit_tva_decision_egale_a_la_demande` : `etat = 'demandee' OR (montant_verse >= 0 AND montant_impute >= 0 AND montant_refuse_forme >= 0 AND montant_refuse_fond >= 0 AND montant_verse + montant_impute + montant_refuse_forme + montant_refuse_fond = montant)`
  - `remboursements_credit_tva_etat_de_sa_decision` : `etat = 'demandee' OR (etat = 'accordee' AND montant_refuse_forme + montant_refuse_fond = 0) OR (etat = 'refusee' AND montant_verse + montant_impute = 0) OR (etat = 'accordee_en_partie' AND montant_verse + montant_impute > 0 AND montant_refuse_forme + montant_refuse_fond > 0)`
  - `remboursements_credit_tva_dette_imputee` : `(compte_dette_imputee IS NULL AND (montant_impute IS NULL OR montant_impute = 0)) OR (compte_dette_imputee IN ('444', '44551', '447') AND montant_impute > 0)`
  - `remboursements_credit_tva_decision_par_connu` : `decision_comme IS NULL OR decision_comme IN ('proprietaire', 'expert_comptable')`
- Déclencheurs : 
  - `remboursements_credit_tva_d_une_societe_au_reel`
  - `remboursements_credit_tva_sans_suppression_delete`
  - `remboursements_credit_tva_sans_suppression_truncate`
  - `remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet`
  - `remboursements_credit_tva_decision_une_seule_fois`
- remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet : refuse un compte (saisi_par) qui n'est ni un compte de la société de la ligne ni un compte d'un cabinet que liens_cabinet lie à cette société.
- La clé vers users est simple (saisi_par → users (id)) pour admettre le compte du cabinet lié ; le déclencheur remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet refuse à l'écriture tout autre compte, et « Comptes cités » vérifie chaque nuit qu'il est de la société ou de son cabinet lié.
- remboursements_credit_tva_decision_une_seule_fois : refuse toute modification de la demande (`uuid`, `societe_id`, `cadence`, `periode`, `montant`, `demandee_le`, `saisi_par`, `saisi_par_nom`, `saisi_comme`) ; refuse de changer une décision déjà notée (`etat` qui n'est plus demandee) ; refuse une décision datée avant `demandee_le` ou après le jour où elle se note, au calendrier du siège ; refuse une décision dans une société suspendue, résiliée, révoquée ou close (`societes.statut` autre que active, ou `close_le` posé) ; la décision se note une fois, par `remboursement_credit_tva.noter_decision` (module 10), avec la double authentification et un jeton, au journal d'audit de la société.
- La décision (`charges-et-tva.md`, « Report du crédit de TVA ») : la part refusée en la forme revient au crédit à reporter, sur la ligne 22 de la première déclaration de la société (note ou copie de `ca3_societe`, celle que nulle autre ne remplace) dont la date de dépôt (`depose_le`) est postérieure à `decidee_le`, une seule fois ; la part refusée au fond ne revient jamais ; la part imputée est accordée sans être versée. Son écriture, au journal `TV`, datée de `decidee_le` (module 11, seconde partie) : la part imputée, le compte de la dette réglée débit et `44583` crédit ; la part refusée en la forme, `44567` débit et `44583` crédit ; la part refusée au fond, `6352` « Taxe sur le chiffre d'affaires non récupérables » débit et `44583` crédit ; la part versée n'a pas d'écriture à la décision : le virement reçu, `512…` débit et `44583` crédit, par l'opération bancaire affectée.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'remboursements_credit_tva' where not exists (select 1 from pg_constraint c where c.conrelid = 'remboursements_credit_tva'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from remboursements_credit_tva t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from remboursements_credit_tva t join users r on r.id = t.decision_par where r.societe_id <> t.societe_id;
```
