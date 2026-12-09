# `remboursements_credit_tva`

- Partie : [10 · Charges et TVA](partie-10-charges-et-tva.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : S100 ; EF-M08-14 ; décision du service des impôts, notée (correction 4b du plan comptable) ; demande née de la ligne 26 de sa déclaration, instant de la note de la décision (correction 4c du plan comptable) ; demande annulée avec sa décision quand la ligne 26 change, période du report de la part refusée en la forme, clé composée vers le compte qui note (correction 4d du plan comptable)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : RemboursementCreditTva · BelongsToSociete
- État : nouvelle
- Source : S100 ; EF-M08-14 ; `charges-et-tva.md`, « Report du crédit de TVA » (la part refusée en la forme, la part refusée au fond, la part imputée sur une dette ; la période dont la CA3 reprend la part refusée en la forme, que dit la décision notée ; la demande annulée quand la ligne 26 de sa période change) ; corrections 4b, 4c et 4d du plan comptable
- Rôle : La demande de remboursement d'un crédit de TVA que porte une déclaration de la société (`ca3_societe`, note ou copie) par sa ligne 26, qui sort son montant de la chaîne du report, et la décision du service des impôts sur elle : versée, imputée sur une dette fiscale, refusée en la forme ou refusée au fond. Chaque déclaration de la société que nulle autre ne remplace et dont la ligne 26 est positive a une et une seule demande non annulée, du même montant ; une demande ne naît que de là. Quand la ligne 26 d'une période change, sa demande s'annule avec sa décision, gardées en historique, et une nouvelle demande naît du nouveau montant, sans décision.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société de la ligne |
| `ca3_societe_id` | bigint | non | — | déclaration qui porte la demande : la ligne de `ca3_societe` dont la ligne 26 l'a fait naître ; quand une correction ou une copie de la même ligne 26 la remplace, la demande la suit ; une demande annulee garde la déclaration qu'elle citait quand elle a été annulée |
| `cadence` | varchar(15) | non | — | celle de la déclaration qui la porte : mensuelle ou trimestrielle pour une CA3, annuelle pour une déclaration annuelle (CA12A, CA12 ou CA12E) |
| `periode` | char(7) | non | — | premier mois de la période de la déclaration qui la porte (`periode_debut`), AAAA-MM |
| `montant` | bigint | non | — | centimes demandés : la ligne 26 de la déclaration dont elle est née ; il ne change jamais |
| `etat` | varchar(20) | non | demandee | demandee ; accordee (rien de refusé), accordee_en_partie ou refusee (rien d'accordé), selon les montants de la décision ; annulee : une correction ou une copie a remplacé sa déclaration avec une autre ligne 26, et sa décision, si elle en a une, reste en historique sans plus compter ; une demande annulee ne change plus |
| `demandee_le` | date | non | — | date de dépôt (`depose_le`) de la déclaration qui la porte ; elle suit la déclaration de la même ligne 26 qui remplace la sienne tant qu'aucune décision n'est notée |
| `decidee_le` | date | oui | — | jour de la décision du service des impôts, au calendrier du siège ; nul tant qu'elle n'est pas notée |
| `decision_notee_le` | timestamptz | oui | — | instant où la décision se note dans PILIQI, que LP-68 rend au cabinet lié ; nul tant qu'elle n'est pas notée |
| `report_periode` | char(7) | oui | — | période dont la déclaration reprend la part refusée en la forme, AAAA-MM, son premier mois, que dit la décision notée : une période déjà notée, dont la ligne 27 la comprend, ou une période pas encore déclarée, dont la CA3 que PILIQI prépare la reprend sur sa ligne 22 ; jamais une période déposée ou copiée ; posée quand la part refusée en la forme est positive, nulle sinon |
| `montant_verse` | bigint | oui | — | centimes accordés et versés ; le virement reçu solde `44583` par l'opération bancaire affectée |
| `montant_impute` | bigint | oui | — | centimes accordés et imputés par le service des impôts sur une dette fiscale de la société, sans être versés |
| `compte_dette_imputee` | varchar(10) | oui | — | compte du PCG 2026 de la dette réglée par l'imputation : `444` (impôts sur les bénéfices), `44551` (TVA à décaisser) ou `447` (autres impôts, taxes et versements assimilés) ; posé avec une part imputée seulement |
| `montant_refuse_forme` | bigint | oui | — | centimes refusés pour irrecevabilité de la demande en la forme, seuil non atteint compris : ils reviennent au crédit à reporter, une seule fois, sur la déclaration de la période du report (`report_periode`) |
| `montant_refuse_fond` | bigint | oui | — | centimes refusés au fond : ils ne reviennent jamais au crédit à reporter |
| `decision_par` | bigint | oui | — | compte qui note la décision : le propriétaire, ou l'expert-comptable déclaré qui voit la TVA de la société |
| `decision_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `decision_comme` | varchar(20) | oui | — | proprietaire ou expert_comptable |
| `saisi_par` | bigint | oui | — | compte qui a noté la déclaration qui porte la demande : le propriétaire ou l'expert-comptable déclaré, un compte de la société ; vide quand elle est une copie, que fait PILIQI |
| `saisi_par_nom` | varchar(255) | oui | — | nom du compte, figé ; vide pour une copie |
| `saisi_comme` | varchar(20) | oui | — | proprietaire ou expert_comptable ; vide pour une copie |
| `motif` | text | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - remboursements_credit_tva_une_demande_par_periode : (societe_id, cadence, periode) où etat <> 'annulee'
  - (societe_id, ca3_societe_id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, ca3_societe_id) → ca3_societe (societe_id, id)
  - (societe_id, saisi_par) → users (societe_id, id)
  - (societe_id, decision_par) → users (societe_id, id)
- Contraintes : 
  - `remboursements_credit_tva_cadence_connue` : `cadence IN ('mensuelle', 'trimestrielle', 'annuelle')`
  - `remboursements_credit_tva_periode_lisible` : `periode ~ '^[0-9]{4}-(0[1-9]|1[0-2])$'`
  - `remboursements_credit_tva_montant_positif` : `montant > 0`
  - `remboursements_credit_tva_etat_connu` : `etat IN ('demandee', 'annulee', 'accordee', 'accordee_en_partie', 'refusee')`
  - `remboursements_credit_tva_decision_datee` : `etat = 'annulee' OR (etat = 'demandee') = (decidee_le IS NULL)`
  - `remboursements_credit_tva_decision_complete` : `(decidee_le IS NULL AND num_nonnulls(montant_verse, montant_impute, montant_refuse_forme, montant_refuse_fond, decision_par, decision_par_nom, decision_comme, decision_notee_le) = 0) OR (decidee_le IS NOT NULL AND num_nonnulls(montant_verse, montant_impute, montant_refuse_forme, montant_refuse_fond, decision_par, decision_par_nom, decision_comme, decision_notee_le) = 8)`
  - `remboursements_credit_tva_decision_egale_a_la_demande` : `decidee_le IS NULL OR (montant_verse >= 0 AND montant_impute >= 0 AND montant_refuse_forme >= 0 AND montant_refuse_fond >= 0 AND montant_verse + montant_impute + montant_refuse_forme + montant_refuse_fond = montant)`
  - `remboursements_credit_tva_etat_de_sa_decision` : `etat IN ('demandee', 'annulee') OR (etat = 'accordee' AND montant_refuse_forme + montant_refuse_fond = 0) OR (etat = 'refusee' AND montant_verse + montant_impute = 0) OR (etat = 'accordee_en_partie' AND montant_verse + montant_impute > 0 AND montant_refuse_forme + montant_refuse_fond > 0)`
  - `remboursements_credit_tva_dette_imputee` : `(compte_dette_imputee IS NULL AND (montant_impute IS NULL OR montant_impute = 0)) OR (compte_dette_imputee IN ('444', '44551', '447') AND montant_impute > 0)`
  - `remboursements_credit_tva_decision_par_connu` : `decision_comme IS NULL OR decision_comme IN ('proprietaire', 'expert_comptable')`
  - `remboursements_credit_tva_auteur_de_sa_declaration` : `num_nonnulls(saisi_par, saisi_par_nom, saisi_comme) IN (0, 3) AND (saisi_comme IS NULL OR saisi_comme IN ('proprietaire', 'expert_comptable'))`
  - `remboursements_credit_tva_periode_du_report` : `(report_periode IS NULL OR report_periode ~ '^[0-9]{4}-(0[1-9]|1[0-2])$') AND (report_periode IS NOT NULL) = (montant_refuse_forme IS NOT NULL AND montant_refuse_forme > 0)`
- Déclencheurs : 
  - `remboursements_credit_tva_d_une_societe_au_reel`
  - `remboursements_credit_tva_sans_suppression_delete`
  - `remboursements_credit_tva_sans_suppression_truncate`
  - `remboursements_credit_tva_decision_une_seule_fois`
  - `remboursements_credit_tva_de_sa_declaration`
- La clé vers le compte qui a noté la déclaration est composée, (societe_id, saisi_par) → users (societe_id, id) : la demande garde l'auteur de sa note, un compte de la société, ou aucun pour une copie ; la clé simple déclarée au module 1 pour le compte du cabinet lié qui saisissait la demande, et son déclencheur de garde, sont retirés (correction 4d du plan comptable).
- remboursements_credit_tva_de_sa_declaration : une demande ne naît que de la ligne 26 positive d'une déclaration de la société (`ca3_societe`, note ou copie), dans la transaction qui écrit cette déclaration (`ca3.noter` et `ca3.corriger`, module 10 ; `declaration.accuse_recu`, module 17) ; à l'insertion, refuse une déclaration citée qu'une autre remplace déjà, un montant autre que sa ligne 26, une cadence ou une période (`periode`, premier mois de `periode_debut`) qui ne sont pas les siennes, une `demandee_le` autre que sa date de dépôt, un auteur autre que celui de sa note (vide pour une copie) et un état autre que demandee ; ensuite, quand une déclaration remplace la sienne (`ca3_societe.remplace_id`) : avec la même ligne 26, la demande la cite et la suit, sa décision gardée, sa `demandee_le` et son auteur devenant ceux de la nouvelle déclaration tant qu'aucune décision n'est notée ; avec une autre ligne 26, une ligne 26 à 0 comprise, la demande devient annulee, avec sa décision si elle en a une, gardées telles quelles, et cite toujours sa déclaration, et une nouvelle demande, sans décision, naît de la nouvelle ligne 26 quand elle est positive (correction 4d du plan comptable : une copie, la CA3 acceptée par la DGFiP, n'est jamais refusée) ; une demande ne change jamais de déclaration pour une autre que celle qui remplace la sienne avec la même ligne 26.
- remboursements_credit_tva_decision_une_seule_fois : refuse toute modification de `uuid`, `societe_id`, `cadence`, `periode` et `montant` ; laisse changer `ca3_societe_id`, et, sans décision notée, `demandee_le`, `saisi_par`, `saisi_par_nom` et `saisi_comme`, dans le seul suivi d'une déclaration de la même ligne 26 (`remboursements_credit_tva_de_sa_declaration`) ; laisse passer `etat` à annulee une seule fois, quand une déclaration d'une autre ligne 26 remplace la sienne, sans rien changer d'autre, quel que soit l'état de la société, comme la copie qui l'annule ; refuse tout changement d'une demande annulee ; refuse de changer une décision déjà notée (`etat` accordee, accordee_en_partie ou refusee, ses parts, `decidee_le`, `decision_notee_le` et `report_periode` compris) ; refuse une décision d'une demande annulee ; refuse une décision datée avant `demandee_le` ou après le jour où elle se note, au calendrier du siège ; refuse une `decision_notee_le` autre que l'instant de la transaction qui la note ; refuse une décision dans une société suspendue, résiliée, révoquée ou close (`societes.statut` autre que active, ou `close_le` posé) ; refuse une période du report (`report_periode`) qui n'est pas le premier mois d'une période que le régime de la société en vigueur pour elle déclare (`regimes_tva_societe`, comme `ca3_societe_declaration_de_son_regime`), qui ne commence pas après la période de la demande (`periode_fin` de sa déclaration), ou dont la ligne de `ca3_societe` que nulle autre ne remplace, lue dans la société de la ligne seule, est une copie (`source` deposee_par_le_cabinet) ; laisse passer une période sans aucune ligne de `ca3_societe`, ou dont cette ligne est une note ; refuse une période notée dont l'écriture de liquidation est déjà générée, sa ligne 27 ne comprenant pas la part (branche ajoutée au module 11, seconde partie, qui génère les écritures ; correction 4d du plan comptable) ; la décision se note une fois, par `remboursement_credit_tva.noter_decision` (module 10), avec la double authentification et un jeton, au journal d'audit de la société.
- remboursements_credit_tva_d_une_societe_au_reel (changement de la correction 4c du plan comptable, confirmé par le coordinateur) : une demande que porte une déclaration annuelle (CA12A, CA12 ou CA12E), régime simplifié agricole compris, passe comme celle d'une CA3, la déclaration de son régime étant contrôlée par `ca3_societe_declaration_de_son_regime`.
- La décision (`charges-et-tva.md`, « Report du crédit de TVA » ; correction 4d du plan comptable) : la décision notée dit la période dont la CA3 reprend la part refusée en la forme (`report_periode`), obligatoire dès que cette part est positive ; l'écran propose d'office la première période qui suit celle de la demande et qui n'est pas encore déclarée. La part revient au crédit à reporter, une seule fois, sur la déclaration de cette seule période : une période déjà notée, dont la ligne 27 la comprend, la note gardant les montants que la société a tapés ; ou une période pas encore déclarée, dont la CA3 que PILIQI prépare la reprend sur sa ligne 22 : sans cabinet lié, la TVA de la période (`TvaDeLaPeriode`) ; avec un cabinet lié, la CA3 que le cabinet prépare dans le dossier, la décision lue par LP-68, une préparation pas encore télétransmise revenant à reprendre, l'accord donné tombant (tâche `declaration.reprendre_apres_decision`, module 17). Jamais une période dont la CA3 est déposée ou copiée : une CA3 déjà déposée, notée ou copiée ne change jamais. La chaîne de la société (`TvaDeLaPeriode`) et la ligne 22 de la CA3 du cabinet lisent cette seule période ; l'instant de la note ne choisit aucune CA3. La part refusée au fond ne revient jamais ; la part imputée est accordée sans être versée. Son écriture, au journal `TV`, datée de `decidee_le` (module 11, seconde partie), ne dépend d'aucune CA3 : la part imputée, le compte de la dette réglée débit et `44583` crédit ; la part refusée en la forme, `44567` débit et `44583` crédit ; la part refusée au fond, `6352` « Taxe sur le chiffre d'affaires non récupérables » débit et `44583` crédit ; la part versée n'a pas d'écriture à la décision : le virement reçu, `512…` débit et `44583` crédit, par l'opération bancaire affectée.
- Une demande annulee (correction 4d du plan comptable) garde sa décision en historique, lisible dans l'espace de la société : sa part refusée en la forme ne revient plus sur aucune ligne 22, LP-68 ne la rend plus, et l'écriture déjà générée de sa décision reste, rien d'enregistré ne se recalculant.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'remboursements_credit_tva' where not exists (select 1 from pg_constraint c where c.conrelid = 'remboursements_credit_tva'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from remboursements_credit_tva t join ca3_societe r on r.id = t.ca3_societe_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from remboursements_credit_tva t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from remboursements_credit_tva t join users r on r.id = t.decision_par where r.societe_id <> t.societe_id;
-- Chaînes
-- remboursements_credit_tva : chaque déclaration de la société que nulle autre ne remplace et dont la ligne 26 est positive a sa demande non annulee, du même montant
select r.id from ca3_societe r where r.ligne_26 > 0 and not exists (select 1 from ca3_societe n where n.societe_id = r.societe_id and n.remplace_id = r.id) and not exists (select 1 from remboursements_credit_tva t where t.societe_id = r.societe_id and t.ca3_societe_id = r.id and t.montant = r.ligne_26 and t.etat <> 'annulee');
-- remboursements_credit_tva : une demande cite une déclaration de sa ligne 26 ; non annulee, la déclaration que nulle autre ne remplace ; annulee, une déclaration qu'une autre, d'une autre ligne 26, remplace
select t.id from remboursements_credit_tva t join ca3_societe r on r.societe_id = t.societe_id and r.id = t.ca3_societe_id where r.ligne_26 <> t.montant or (t.etat <> 'annulee' and exists (select 1 from ca3_societe n where n.societe_id = r.societe_id and n.remplace_id = r.id)) or (t.etat = 'annulee' and not exists (select 1 from ca3_societe n where n.societe_id = r.societe_id and n.remplace_id = r.id and n.ligne_26 <> t.montant));
```
