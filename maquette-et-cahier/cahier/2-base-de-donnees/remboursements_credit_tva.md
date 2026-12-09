# `remboursements_credit_tva`

- Partie : [10 · Charges et TVA](partie-10-charges-et-tva.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : S100 ; EF-M08-14 ; décision du service des impôts, notée (correction 4b du plan comptable) ; demande née de la ligne 26 de sa déclaration, instant de la note de la décision (correction 4c du plan comptable)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : RemboursementCreditTva · BelongsToSociete
- État : nouvelle
- Source : S100 ; EF-M08-14 ; `charges-et-tva.md`, « Report du crédit de TVA » (la part refusée en la forme, la part refusée au fond, la part imputée sur une dette ; la part refusée en la forme sur la ligne 22 de la première CA3 que PILIQI prépare après la note de la décision) ; corrections 4b et 4c du plan comptable
- Rôle : La demande de remboursement d'un crédit de TVA que porte une déclaration de la société (`ca3_societe`, note ou copie) par sa ligne 26, qui sort son montant de la chaîne du report, et la décision du service des impôts sur elle : versée, imputée sur une dette fiscale, refusée en la forme ou refusée au fond. Chaque déclaration de la société que nulle autre ne remplace et dont la ligne 26 est positive a une et une seule demande, du même montant ; une demande ne naît que de là.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société de la ligne |
| `ca3_societe_id` | bigint | non | — | déclaration qui porte la demande : la ligne de `ca3_societe` de sa période que nulle autre ne remplace ; quand une correction ou une copie la remplace, la demande la suit |
| `cadence` | varchar(15) | non | — | celle de la déclaration qui la porte : mensuelle ou trimestrielle pour une CA3, annuelle pour une déclaration annuelle (CA12A, CA12 ou CA12E) |
| `periode` | char(7) | non | — | premier mois de la période de la déclaration qui la porte (`periode_debut`), AAAA-MM |
| `montant` | bigint | non | — | centimes demandés : la ligne 26 de la déclaration qui la porte ; pour une demande annulee, la dernière ligne 26 positive |
| `etat` | varchar(20) | non | demandee | demandee ; annulee (la déclaration qui la porte maintenant, une correction ou une copie, a une ligne 26 à 0, sans décision notée) ; accordee (rien de refusé), accordee_en_partie ou refusee (rien d'accordé), selon les montants de la décision |
| `demandee_le` | date | non | — | date de dépôt (`depose_le`) de la déclaration qui la porte ; elle la suit tant qu'aucune décision n'est notée |
| `decidee_le` | date | oui | — | jour de la décision du service des impôts, au calendrier du siège ; nul tant qu'elle n'est pas notée |
| `decision_notee_le` | timestamptz | oui | — | instant où la décision se note dans PILIQI ; la part refusée en la forme entre sur la ligne 22 de la première CA3 que PILIQI prépare après lui ; nul tant qu'elle n'est pas notée |
| `montant_verse` | bigint | oui | — | centimes accordés et versés ; le virement reçu solde `44583` par l'opération bancaire affectée |
| `montant_impute` | bigint | oui | — | centimes accordés et imputés par le service des impôts sur une dette fiscale de la société, sans être versés |
| `compte_dette_imputee` | varchar(10) | oui | — | compte du PCG 2026 de la dette réglée par l'imputation : `444` (impôts sur les bénéfices), `44551` (TVA à décaisser) ou `447` (autres impôts, taxes et versements assimilés) ; posé avec une part imputée seulement |
| `montant_refuse_forme` | bigint | oui | — | centimes refusés pour irrecevabilité de la demande en la forme, seuil non atteint compris : ils reviennent au crédit à reporter, sur la ligne 22 de la première CA3 que PILIQI prépare après `decision_notee_le` |
| `montant_refuse_fond` | bigint | oui | — | centimes refusés au fond : ils ne reviennent jamais au crédit à reporter |
| `decision_par` | bigint | oui | — | compte qui note la décision : le propriétaire, ou l'expert-comptable déclaré qui voit la TVA de la société |
| `decision_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `decision_comme` | varchar(20) | oui | — | proprietaire ou expert_comptable |
| `saisi_par` | bigint | oui | — | compte qui a noté la déclaration qui porte la demande : le propriétaire ou l'expert-comptable déclaré ; vide quand elle est une copie, que fait PILIQI |
| `saisi_par_nom` | varchar(255) | oui | — | nom du compte, figé ; vide pour une copie |
| `saisi_comme` | varchar(20) | oui | — | proprietaire ou expert_comptable ; vide pour une copie |
| `motif` | text | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (societe_id, cadence, periode)
  - (societe_id, ca3_societe_id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, ca3_societe_id) → ca3_societe (societe_id, id)
  - saisi_par → users (id) ; clé simple : déclarée au module 1 pour le compte du cabinet lié qui saisissait la demande, sans objet depuis la correction 4c du plan comptable ; gardée par `remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet`
  - (societe_id, decision_par) → users (societe_id, id)
- Contraintes : 
  - `remboursements_credit_tva_cadence_connue` : `cadence IN ('mensuelle', 'trimestrielle', 'annuelle')`
  - `remboursements_credit_tva_periode_lisible` : `periode ~ '^[0-9]{4}-(0[1-9]|1[0-2])$'`
  - `remboursements_credit_tva_montant_positif` : `montant > 0`
  - `remboursements_credit_tva_etat_connu` : `etat IN ('demandee', 'annulee', 'accordee', 'accordee_en_partie', 'refusee')`
  - `remboursements_credit_tva_decision_datee` : `(etat IN ('demandee', 'annulee')) = (decidee_le IS NULL)`
  - `remboursements_credit_tva_decision_complete` : `(etat IN ('demandee', 'annulee') AND num_nonnulls(montant_verse, montant_impute, montant_refuse_forme, montant_refuse_fond, decision_par, decision_par_nom, decision_comme, decision_notee_le) = 0) OR (etat NOT IN ('demandee', 'annulee') AND num_nonnulls(montant_verse, montant_impute, montant_refuse_forme, montant_refuse_fond, decision_par, decision_par_nom, decision_comme, decision_notee_le) = 8)`
  - `remboursements_credit_tva_decision_egale_a_la_demande` : `etat IN ('demandee', 'annulee') OR (montant_verse >= 0 AND montant_impute >= 0 AND montant_refuse_forme >= 0 AND montant_refuse_fond >= 0 AND montant_verse + montant_impute + montant_refuse_forme + montant_refuse_fond = montant)`
  - `remboursements_credit_tva_etat_de_sa_decision` : `etat IN ('demandee', 'annulee') OR (etat = 'accordee' AND montant_refuse_forme + montant_refuse_fond = 0) OR (etat = 'refusee' AND montant_verse + montant_impute = 0) OR (etat = 'accordee_en_partie' AND montant_verse + montant_impute > 0 AND montant_refuse_forme + montant_refuse_fond > 0)`
  - `remboursements_credit_tva_dette_imputee` : `(compte_dette_imputee IS NULL AND (montant_impute IS NULL OR montant_impute = 0)) OR (compte_dette_imputee IN ('444', '44551', '447') AND montant_impute > 0)`
  - `remboursements_credit_tva_decision_par_connu` : `decision_comme IS NULL OR decision_comme IN ('proprietaire', 'expert_comptable')`
  - `remboursements_credit_tva_auteur_de_sa_declaration` : `num_nonnulls(saisi_par, saisi_par_nom, saisi_comme) IN (0, 3) AND (saisi_comme IS NULL OR saisi_comme IN ('proprietaire', 'expert_comptable'))`
- Déclencheurs : 
  - `remboursements_credit_tva_d_une_societe_au_reel`
  - `remboursements_credit_tva_sans_suppression_delete`
  - `remboursements_credit_tva_sans_suppression_truncate`
  - `remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet`
  - `remboursements_credit_tva_decision_une_seule_fois`
  - `remboursements_credit_tva_de_sa_declaration`
- remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet : refuse un compte (saisi_par) qui n'est ni un compte de la société de la ligne ni un compte d'un cabinet que liens_cabinet lie à cette société.
- La clé vers users est simple (saisi_par → users (id)), déclarée au module 1 pour admettre le compte du cabinet lié qui saisissait la demande ; depuis la correction 4c du plan comptable, la demande naît de sa déclaration et `remboursements_credit_tva_de_sa_declaration` exige l'auteur de sa note, un compte de la société, si bien que « Comptes cités » vérifie chaque nuit que le compte est de la société de la ligne ; la clé simple n'a plus d'objet et reste, avec sa garde, jusqu'à la décision du coordinateur (partie 10 du compte rendu).
- remboursements_credit_tva_de_sa_declaration : une demande ne naît que de la ligne 26 positive d'une déclaration de la société (`ca3_societe`, note ou copie), dans la transaction qui écrit cette déclaration (`ca3.noter` et `ca3.corriger`, module 10 ; `declaration.accuse_recu`, module 17) ; à l'insertion, refuse une déclaration citée qu'une autre remplace déjà, un montant autre que sa ligne 26, une cadence ou une période (`periode`, premier mois de `periode_debut`) qui ne sont pas les siennes, une `demandee_le` autre que sa date de dépôt, un auteur autre que celui de sa note (vide pour une copie) et un état autre que demandee ; ensuite, la demande ne change de déclaration que pour celle qui remplace la sienne (`ca3_societe.remplace_id`), et la suit : sans décision notée, son montant devient la ligne 26 de la nouvelle déclaration, ou, quand elle est à 0, son état devient annulee, son montant gardant la dernière ligne 26 positive ; une demande annulee redevient demandee, au montant de la ligne 26, quand une déclaration suivante de la période a de nouveau une ligne 26 positive ; sa `demandee_le` et son auteur deviennent ceux de la nouvelle déclaration ; avec une décision notée, seule la déclaration citée change, la ligne 26 de la nouvelle déclaration restant égale au montant (`ca3_societe_sa_demande_de_remboursement` refuse sinon le remplacement).
- remboursements_credit_tva_decision_une_seule_fois : refuse toute modification de `uuid`, `societe_id`, `cadence` et `periode` ; laisse changer `ca3_societe_id`, `montant`, `etat` (de demandee à annulee et retour), `demandee_le`, `saisi_par`, `saisi_par_nom` et `saisi_comme` dans les seuls cas où la demande suit sa déclaration (`remboursements_credit_tva_de_sa_declaration`) ; refuse de changer une décision déjà notée (`etat` qui n'est plus demandee ni annulee, ses parts, `decidee_le` et `decision_notee_le` compris) ; refuse une décision d'une demande annulee ; refuse une décision datée avant `demandee_le` ou après le jour où elle se note, au calendrier du siège ; refuse une `decision_notee_le` autre que l'instant de la transaction qui la note ; refuse une décision dans une société suspendue, résiliée, révoquée ou close (`societes.statut` autre que active, ou `close_le` posé) ; la décision se note une fois, par `remboursement_credit_tva.noter_decision` (module 10), avec la double authentification et un jeton, au journal d'audit de la société.
- remboursements_credit_tva_d_une_societe_au_reel (changement de la correction 4c du plan comptable, à confirmer par le coordinateur) : une demande que porte une déclaration annuelle (CA12A, CA12 ou CA12E), régime simplifié agricole compris, passe comme celle d'une CA3, la déclaration de son régime étant contrôlée par `ca3_societe_declaration_de_son_regime`.
- La décision (`charges-et-tva.md`, « Report du crédit de TVA ») : la part refusée en la forme revient au crédit à reporter, une seule fois, sur la ligne 22 de la première CA3 que PILIQI prépare après la note de la décision (`decision_notee_le`) : dans le dossier du cabinet lié, la première CA3 de la société que le cabinet prépare après cet instant (`declarations_fiscales.created_at`, la décision lue par LP-68) ; sans cabinet lié, la chaîne calculée de la société (`TvaDeLaPeriode`) la met sur la première période qui suit celle de la demande et qui n'a, à cet instant, aucune CA3 déposée, notée ni copiée (lecture de la correction 4c : la CA3 que PILIQI prépare pour une société sans cabinet lié est l'estimation de la période) ; une CA3 déjà déposée, notée ou copiée ne change jamais, et une CA3 notée garde les montants que la société a tapés ; la part refusée au fond ne revient jamais ; la part imputée est accordée sans être versée. Son écriture, au journal `TV`, datée de `decidee_le` (module 11, seconde partie), ne dépend d'aucune CA3 : la part imputée, le compte de la dette réglée débit et `44583` crédit ; la part refusée en la forme, `44567` débit et `44583` crédit ; la part refusée au fond, `6352` « Taxe sur le chiffre d'affaires non récupérables » débit et `44583` crédit ; la part versée n'a pas d'écriture à la décision : le virement reçu, `512…` débit et `44583` crédit, par l'opération bancaire affectée.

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
-- remboursements_credit_tva : chaque déclaration de la société que nulle autre ne remplace et dont la ligne 26 est positive a sa demande, du même montant
select r.id from ca3_societe r where r.ligne_26 > 0 and not exists (select 1 from ca3_societe n where n.societe_id = r.societe_id and n.remplace_id = r.id) and not exists (select 1 from remboursements_credit_tva t where t.societe_id = r.societe_id and t.ca3_societe_id = r.id and t.montant = r.ligne_26 and t.etat <> 'annulee');
-- remboursements_credit_tva : une demande cite la déclaration de sa période que nulle autre ne remplace, et une demande annulee une déclaration dont la ligne 26 est à 0
select t.id from remboursements_credit_tva t join ca3_societe r on r.societe_id = t.societe_id and r.id = t.ca3_societe_id where exists (select 1 from ca3_societe n where n.societe_id = r.societe_id and n.remplace_id = r.id) or (t.etat = 'annulee' and r.ligne_26 <> 0) or (t.etat <> 'annulee' and r.ligne_26 <> t.montant);
```
