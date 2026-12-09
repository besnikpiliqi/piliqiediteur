# `ca3_societe`

- Partie : [10 · Charges et TVA](partie-10-charges-et-tva.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : `charges-et-tva.md` (CA3 notée ; copie à l'accusé de la CA3 que télétransmet le cabinet lié ; notes après la levée d'une suspension, pour une période finie avant la levée) ; troisième contrôle du plan comptable, B1 ; quatrième contrôle, D3 (ligne 26), D6 (bornes de la dernière CA12 et de la dernière CA12E) et Q5 ; correction 4b (reprise après la levée ; dernière CA12 bornée par la date de création lue au répertoire Sirene et par le régime qui la suit) ; correction 4c (la demande de remboursement née de la ligne 26 ; la chaîne qui repart après la levée) ; correction 4d (une copie jamais refusée, la ligne 26 qui change annulant la demande ; la liquidation qui attend ce dont elle dépend)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Ca3Societe · BelongsToSociete
- État : nouvelle
- Source : `charges-et-tva.md` (CA3 notée, la copie de la CA3 que le cabinet lié télétransmet, « Société suspendue, résiliée, révoquée ou close ») ; `cabinets.md` (fin du lien) ; troisième contrôle du plan comptable, B1 ; voir aussi `charges-et-tva.md`, « Report du crédit de TVA », `tva-exigible-et-regimes.md`, « TVA d'une période », « Régime simplifié agricole » et « Fin du régime simplifié », et le plan, module 10 (LP-64), module 11, seconde partie (écriture de liquidation), module 17 (la copie à l'accusé) et module 24 (la levée d'une suspension) ; créée par L35, complétée par L60 (la copie) et par L83 (la levée d'une suspension)
- Rôle : Une déclaration de TVA de la société : celle qu'elle a déposée hors de PILIQI et qu'elle note, ou celle que le cabinet lié a télétransmise pour elle, que PILIQI copie ici à l'accusé de la DGFiP ; une CA3, la déclaration annuelle du régime simplifié agricole (CA12A), la dernière CA12 (2026) ou la dernière CA12E ; en ajout seul, une erreur se corrigeant par une nouvelle ligne de la même période, avec un motif, la ligne que nulle autre ne remplace valant. Elle déclare la période (`TvaDeLaPeriode`), ancre la chaîne du crédit par sa ligne 27, garde le remboursement demandé (ligne 26), dont la demande (`remboursements_credit_tva`) s'écrit avec elle, et génère l'écriture de liquidation du journal `TV`.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | désigne la ligne hors de la base (jamais son id) |
| `societe_id` | bigint | non | — | société de la ligne |
| `formulaire` | varchar(10) | non | — | ca3 (3310-CA3), ca12a (3517-AGR-SD, régime simplifié agricole), ca12 (dernière CA12, celle de 2026) ou ca12e (dernière CA12E, exercice ouvert en 2026 et clos entre janvier et novembre 2027) |
| `cadence` | varchar(15) | non | — | mensuelle ou trimestrielle pour une CA3, selon le rythme de la société pour la période ; annuelle pour les trois autres formulaires |
| `periode_debut` | date | non | — | premier jour de la période déclarée (mois, trimestre civil, année ou exercice) |
| `periode_fin` | date | non | — | dernier jour de la période déclarée |
| `ligne_26` | bigint | non | 0 | centimes, en euros entiers : remboursement de crédit de TVA demandé (ligne 26 de la CA3 ; pour une déclaration annuelle, la part de son excédent dont elle demande le remboursement) ; il sort de la chaîne du crédit, et l'écriture de liquidation en débite `44583` et en crédite `44567` (Q1 du quatrième contrôle, tranchée par le coordinateur) |
| `ligne_27` | bigint | non | 0 | centimes, en euros entiers : crédit à reporter (ligne 27 de la CA3, la ligne 25 moins la ligne 26 ; excédent de la déclaration annuelle, hors la part dont le remboursement est demandé), qui ancre la chaîne du crédit |
| `tva_nette_due` | bigint | non | 0 | centimes, en euros entiers : TVA nette due (ligne 28 de la CA3 ; solde à payer de la déclaration annuelle) |
| `acomptes_imputes` | bigint | non | 0 | centimes, en euros entiers : acomptes imputés sur une déclaration annuelle (`44581` crédit dans son écriture de liquidation) ; 0 pour une CA3 |
| `depose_le` | date | non | — | date du dépôt, celle de l'accusé de la DGFiP (pour une copie, la date de dépôt écrite dans l'accusé, jamais l'instant où PILIQI le reçoit) ; `EcritureDate` de l'écriture de liquidation |
| `accuse_chemin` | varchar(255) | non | — | accusé de réception de la DGFiP, en pièce jointe, gardé dans la société (pour une copie, le fichier de l'accusé copié dans la société) |
| `accuse_taille` | bigint | non | — | octets |
| `accuse_empreinte` | char(64) | non | — | SHA-256 du fichier |
| `remplace_id` | bigint | oui | — | ligne de la même période que celle-ci remplace ; vide pour la première ligne d'une période |
| `motif` | text | oui | — | motif de la correction, exigé quand `remplace_id` est posé ; pour une copie qui remplace une ligne, le texte de PILIQI « CA3 télétransmise de nouveau par le cabinet lié, accusé du JJ/MM/AAAA » |
| `saisi_par` | bigint | oui | — | compte qui note : le propriétaire ou l'expert-comptable déclaré qui voit la TVA de la société ; vide pour une copie, que fait PILIQI |
| `saisi_par_nom` | varchar(255) | oui | — | nom du compte, figé ; vide pour une copie |
| `saisi_comme` | varchar(20) | oui | — | proprietaire ou expert_comptable ; vide pour une copie |
| `source` | varchar(30) | non | notee | notee (CA3 notée par la société) ou deposee_par_le_cabinet (CA3 que le cabinet lié a télétransmise pour la société, copiée par PILIQI à l'accusé de la DGFiP ; colonnes de la copie ajoutées par L60) |
| `lien_id` | bigint | oui | — | lien du cabinet qui a télétransmis la CA3 copiée ; vide pour une note |
| `transmission_source_id` | bigint | oui | — | la télétransmission copiée (`transmissions_edi`, dans la société du cabinet), pour mémoire : aucune clé vers la société du cabinet ; vide pour une note |
| `accuse_le` | timestamptz | oui | — | instant de l'accusé de la DGFiP de la télétransmission copiée, qui ordonne deux copies de la même période ; vide pour une note |
| `created_at` | timestamptz | non | — | instant de la note ou de la copie ; `ValidDate` de l'écriture de liquidation |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - ca3_societe_une_correction : (societe_id, remplace_id) où remplace_id IS NOT NULL
  - ca3_societe_une_premiere_note : (societe_id, formulaire, periode_debut) où remplace_id IS NULL
  - ca3_societe_une_copie_par_transmission : (societe_id, transmission_source_id) où transmission_source_id IS NOT NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, remplace_id) → ca3_societe (societe_id, id)
  - (societe_id, saisi_par) → users (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
- Contraintes : 
  - `ca3_societe_formulaire_connu` : `formulaire IN ('ca3', 'ca12a', 'ca12', 'ca12e')`
  - `ca3_societe_cadence_de_son_formulaire` : `cadence IN ('mensuelle', 'trimestrielle', 'annuelle') AND (formulaire = 'ca3') = (cadence <> 'annuelle')`
  - `ca3_societe_periode_dans_l_ordre` : `periode_debut < periode_fin AND depose_le > periode_fin`
  - `ca3_societe_derniere_ca12` : `(formulaire <> 'ca12' OR (periode_debut BETWEEN '2026-01-01' AND '2026-12-31' AND periode_fin BETWEEN '2026-01-01' AND '2026-12-31')) AND (formulaire <> 'ca12e' OR (periode_debut BETWEEN '2026-01-01' AND '2026-12-31' AND periode_fin BETWEEN '2027-01-01' AND '2027-11-30'))`
  - `ca3_societe_montants` : `ligne_26 >= 0 AND ligne_27 >= 0 AND tva_nette_due >= 0 AND acomptes_imputes >= 0 AND (ligne_26 = 0 OR tva_nette_due = 0) AND (ligne_27 = 0 OR tva_nette_due = 0) AND (acomptes_imputes = 0 OR formulaire <> 'ca3')`
  - `ca3_societe_accuse_joint` : `accuse_taille > 0 AND accuse_empreinte ~ '^[0-9a-f]{64}$' AND accuse_chemin ~ '\S'`
  - `ca3_societe_correction_motivee` : `(remplace_id IS NULL) = (motif IS NULL) AND (motif IS NULL OR motif ~ '\S')`
  - `ca3_societe_auteur_connu` : `saisi_comme IN ('proprietaire', 'expert_comptable')`
  - `ca3_societe_source_et_auteur` : `(source = 'notee' AND saisi_par IS NOT NULL AND saisi_par_nom IS NOT NULL AND saisi_comme IS NOT NULL AND lien_id IS NULL AND transmission_source_id IS NULL AND accuse_le IS NULL) OR (source = 'deposee_par_le_cabinet' AND saisi_par IS NULL AND saisi_par_nom IS NULL AND saisi_comme IS NULL AND lien_id IS NOT NULL AND transmission_source_id IS NOT NULL AND accuse_le IS NOT NULL)`
- Déclencheurs : 
  - `ca3_societe_ajout_seul_delete`
  - `ca3_societe_ajout_seul_update`
  - `ca3_societe_ajout_seul_truncate`
  - `ca3_societe_declaration_de_son_regime`
  - `ca3_societe_note_valable`
  - `ca3_societe_societe_active`
  - `ca3_societe_compte_qui_note`
  - `ca3_societe_sa_demande_de_remboursement`
- Ce que font ses déclencheurs : 
  - `ca3_societe_declaration_de_son_regime` : refuse une ligne, note ou copie, d'une société sans établissement dans un territoire de la TVA ; refuse un formulaire que le régime de la société en vigueur pour la période (`regimes_tva_societe`) ne prévoit pas : une CA3 au réel normal seulement, mensuelle sur un mois civil au rythme mensuel, trimestrielle sur un trimestre civil au rythme trimestriel ; une CA12A au régime simplifié agricole seulement, sur l'année que fixe la règle (`tva-exigible-et-regimes.md`, relue au lot L35) ; une CA12 ou une CA12E pour la seule société que la fin du régime simplifié y soumet (`tva-exigible-et-regimes.md`, « Fin du régime simplifié » ; correction 4b du plan comptable) : la CA12 commence le 01/01/2026, ou le jour de la création de la société quand il tombe en 2026 (`societes.date_creation`, lue au répertoire Sirene ; sans date de création, le 01/01/2026), et finit le 31/12/2026, ou la veille du régime qui la suit quand il prend effet en 2026 (la première ligne de `regimes_tva_societe` dont la `date_effet` tombe en 2026 après son premier jour) ; la CA12E couvre l'exercice ouvert en 2026, de son premier à son dernier jour (`exercices_comptables`, ou la date de clôture que PILIQI lui demande).
  - `ca3_societe_note_valable` : refuse `ligne_26`, `ligne_27`, `tva_nette_due` ou `acomptes_imputes` qui ne sont pas des euros entiers (multiples de 100 centimes) ; refuse une `depose_le` postérieure au jour de la note ou de la copie, au calendrier du siège ; refuse une ligne qui en remplace une autre qui n'est pas de la même société, du même formulaire et de la même période (`periode_debut` et `periode_fin`) ; refuse une copie qui remplace une copie dont l'accusé est postérieur au sien (`accuse_le`), si bien que la copie du dernier accusé vaut, quel que soit l'ordre où les accusés arrivent (branche de la copie ajoutée par L60).
  - `ca3_societe_societe_active` : refuse toute note (`source` notee) d'une société suspendue, résiliée, révoquée ou close (`societes.statut` autre que active, ou `close_le` posé), même pour une période antérieure à la suspension (`charges-et-tva.md`, « Société suspendue, résiliée, révoquée ou close ») ; laisse passer une copie (`source` deposee_par_le_cabinet) quel que soit l'état de la société : elle recopie une télétransmission faite quand la société était active, le circuit de la CA3 refusant toute télétransmission dès la suspension (plan, module 17).
  - `ca3_societe_compte_qui_note` : pour une note, refuse `saisi_par` qui n'est ni le propriétaire de la société (`saisi_comme` proprietaire), ni son expert-comptable déclaré non retiré qui voit la TVA de la société (`saisi_comme` expert_comptable) ; jamais un administrateur, un comptable, un vendeur, un observateur ni un compte d'un cabinet ; refuse toute note d'une société qui a un lien actif avec un cabinet, dont le cabinet prépare et télétransmet la CA3 (`charges-et-tva.md`, « Déclaration de TVA (CA3) »), sauf, après la levée d'une suspension (`suspensions_societe`, `levee_le` posée), la note d'une CA3 que la société a déposée hors de PILIQI pour une période finie avant la levée, quelle que soit la date de son dépôt : `periode_fin` tombe au plus tard la veille du jour de la dernière levée, au calendrier du siège ; même alors, refuse la note d'une période qui a déjà une copie (`source` deposee_par_le_cabinet) ; une CA3 télétransmise par le cabinet lié n'est pas lue ici, la société ne lisant pas les télétransmissions du cabinet : acceptée, elle a sa copie dès l'accusé, qui remplace une note de la même période ; pour une copie, refuse un lien de la société qui n'a jamais été actif (`liens_cabinet.actif_depuis` vide) ; codé par L35, complété par L60 (la copie) et par L83 (la levée d'une suspension).
  - `ca3_societe_sa_demande_de_remboursement` : déclencheur de contrainte, différé à la fin de la transaction (corrections 4c et 4d du plan comptable) ; chaque ligne écrite que nulle autre ne remplace et dont la ligne 26 est positive a une et une seule demande non annulee (`remboursements_credit_tva`) qui la cite, du même montant, demandee ou décidée ; quand elle remplace une ligne dont la demande n'est pas annulee : avec la même ligne 26, cette demande la cite maintenant, sa décision gardée (la demande suit la déclaration qui reste) ; avec une autre ligne 26, une ligne 26 à 0 comprise, cette demande est annulee, avec sa décision si elle en a une, gardées en historique, et la nouvelle ligne 26, quand elle est positive, a sa nouvelle demande, sans décision ; aucune ligne, note, correction ou copie, n'est refusée parce que la demande de la ligne qu'elle remplace a une décision notée : une copie est la CA3 acceptée par la DGFiP, que la tâche `declaration.accuse_recu` écrit toujours (correction 4d du plan comptable) ; codé par L35, complété par L60 (la copie).
- Seules la ligne 26, la ligne 27, la TVA nette due et, pour une déclaration annuelle, les acomptes imputés se notent : la règle nomme la ligne 26 (remboursement demandé), la ligne 27, la TVA nette due et les acomptes imputés (`charges-et-tva.md`, « CA3 notée », et la copie à l'accusé, avec LP-67 : phrases écrites le 09/12/2026 ; Q1 du quatrième contrôle, tranchée par le coordinateur) ; la borne de l'écart de la liquidation (0,50 € par ligne arrondie plus l'excédent de la taxe portée à la base × le taux) se calcule depuis `TvaDeLaPeriode` de la période, qui donne les lignes que la déclaration remplit et leurs bases.
- La dernière ligne d'une période, note ou copie, est celle que nulle autre ne remplace ; deux corrections de la même ligne se refusent l'une l'autre (`ca3_societe_une_correction`), et une seconde première ligne de la même période aussi (`ca3_societe_une_premiere_note`).
- Chaque ligne garde son écriture de liquidation, générée une seule fois et jamais recalculée (plan, module 11, seconde partie), comme toute écriture générée, dans un exercice que tient la société (tenue piliqi, exercice repris compris), jamais dans un exercice en tenue cabinet_lie non repris, dont le FEC remis par le cabinet porte la liquidation ; une correction génère, à sa propre date, l'extourne de l'écriture de la ligne qu'elle remplace et sa propre écriture : un mois figé ne change jamais.
- La liquidation attend ce dont elle dépend (correction 4d du plan comptable) : l'écriture d'une ligne se génère quand chaque période d'avant est déclarée ou notée et que sa ligne 22 s'accorde à la chaîne, décisions de remboursement comprises (une période d'avant ni déclarée ni notée fait attendre chaque période qui la suit, même quand une période déclarée après elle ancre de nouveau la chaîne du crédit) ; d'ici là, ni écriture ni alerte d'écart, seulement l'« À faire » du propriétaire qui dit ce qui manque (la CA3 d'une période à noter, une décision de remboursement à noter) ; la ligne 22 ne se note pas, si bien que PILIQI la lit dans l'écart de la liquidation : un écart au-delà de la borne attend tant qu'une demande d'une période d'avant, non annulee, n'a pas de décision notée, et lève l'alerte quand rien ne lui manque ; une ligne qui en remplace une dont l'écriture attend encore n'a rien à extourner, et attend à son tour.
- Copie de la CA3 que le cabinet lié télétransmet (`charges-et-tva.md`, « Déclaration de TVA (CA3) » ; L60) : à l'accusé de la DGFiP d'une CA3, ou d'une déclaration annuelle qui suit son circuit, que le cabinet lié a télétransmise pour la société (`transmissions_edi`, statut acceptee), la tâche de PILIQI qui reçoit l'accusé (`declaration.accuse_recu`, origine systeme) la copie ici, par LP-67 (`isolation-et-lectures.md`, « Liens entre cabinets et sociétés »), jamais un geste du cabinet ; une transmission envoyee, deposee ou rejetee n'en donne aucune.
- Ce que copie la tâche : le formulaire (3310-CA3 donne ca3, 3517-AGR-SD ca12a, 3517-S ca12 ou ca12e selon sa période), la période (`periode_du`, `periode_au` de la déclaration), la cadence (mensuelle sur un mois civil, trimestrielle sur un trimestre civil, annuelle sinon), la ligne 26, la ligne 27 et la TVA nette due (cases 26, 27 et 28 de `valeurs_declaration`, une case absente valant 0 ; pour une déclaration annuelle, le remboursement demandé, l'excédent qui reste, le solde à payer et les acomptes imputés, cases relues dans sa notice au lot L60), la date de dépôt écrite dans l'accusé, l'instant de l'accusé (`accuse_le`), le fichier de l'accusé, copié dans la société, le lien et l'identifiant de la transmission.
- La copie se fait dans sa propre transaction, après celle qui enregistre l'accusé dans le cabinet ; la tâche lit la transmission, sa déclaration et ses cases dans la société du cabinet, filtrées par cette société et par l'identifiant de la transmission, puis écrit dans la société cliente du lien de son dossier, filtrée par elle ; elle se rejoue sans doublon (`ca3_societe_une_copie_par_transmission`) ; un conflit d'unicité avec une autre ligne de la même période se rejoue en relisant la période ; tout autre refus de la base lève une alerte dans l'« À faire » du propriétaire de la société et du chef de mission du dossier, et la tâche se rejoue à chaque nouvel essai.
- Deux accusés de la même période : la copie du dernier accusé vaut, quel que soit l'ordre où la tâche les reçoit ; une copie dont l'accusé est antérieur à celui de la dernière copie de la période ne s'écrit pas, et la tâche finit sans alerte (`ca3_societe_note_valable` la refuserait) ; une copie remplace la dernière ligne de sa période, note ou copie, avec le motif écrit par PILIQI.
- La copie déclare la période (`TvaDeLaPeriode`) et ancre la chaîne du crédit par sa ligne 27, comme une note ; avec une ligne 26 positive, la tâche écrit sa demande de remboursement dans la même transaction, ou fait suivre à la copie la demande de la ligne qu'elle remplace (`ca3_societe_sa_demande_de_remboursement`) : avec une autre ligne 26 que la ligne qu'elle remplace, la demande de cette ligne s'annule avec sa décision et la copie a sa nouvelle demande, jamais refusée ; la copie reste à la société à la fin du lien (`cabinets.md`) ; les fichiers de la déclaration et de l'accusé reviennent aussi dans la société en livrables (`documents_remis`, natures declaration et accuse).
- Une note ne remplace une copie que dans une société qui n'a plus de cabinet lié, par une nouvelle note de la même période, avec un motif ; avec un cabinet lié, même après la levée d'une suspension, une période qui a une copie ne se note pas.
- Après la levée d'une suspension (`charges-et-tva.md`, « Société suspendue, résiliée, révoquée ou close » ; L83 ; correction 4b du plan comptable) : chaque période qui n'a dans PILIQI ni CA3 déposée, ni note, ni copie se prépare de nouveau dans PILIQI comme avant la suspension, par le cabinet lié (module 17), ou, sans cabinet lié, se note ; quand la société l'a déjà déclarée hors de PILIQI, elle la note, comme une CA3 notée et même avec un cabinet lié, pour une période finie avant la levée (`ca3_societe_compte_qui_note`) ; une transmission rejetée ne compte pas comme une CA3 déposée ; pendant la suspension, toute note reste refusée (`ca3_societe_societe_active`) ; une télétransmission du cabinet encore sans accusé au moment de la note n'est pas visible de la société, et sa copie, à l'accusé, remplace la note ; tant qu'une période finie avant la levée n'est ni déclarée dans PILIQI ni notée, les périodes qui la suivent, jusqu'à la première déclarée dans PILIQI ou notée, dont la ligne 27 ancre de nouveau la chaîne, sont des estimations sans crédit reporté, et l'exercice qui couvre la période non déclarée ne se clôture pas dans PILIQI (règle réécrite, correction 4c du plan comptable).
- Chaque note porte son jeton de demande répétée, se fait avec la double authentification et s'inscrit au journal d'audit de la société, catégorie « opérations » ; chaque copie s'y inscrit au nom de PILIQI (origine systeme) ; LP-64 lit les notes et les copies dans l'espace de la société, par qui y voit la TVA de la société.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'ca3_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'ca3_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from ca3_societe t join ca3_societe r on r.id = t.remplace_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from ca3_societe t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from ca3_societe t join users u on u.id = t.saisi_par where u.societe_id <> t.societe_id;
-- Chaînes
-- ca3_societe : une correction est de la même période et du même formulaire que la ligne qu'elle remplace
select t.id from ca3_societe t join ca3_societe r on r.id = t.remplace_id where r.formulaire <> t.formulaire or r.periode_debut <> t.periode_debut or r.periode_fin <> t.periode_fin;
-- ca3_societe : une copie ne remplace jamais une copie dont l'accusé est postérieur au sien
select t.id from ca3_societe t join ca3_societe r on r.id = t.remplace_id where t.source = 'deposee_par_le_cabinet' and r.source = 'deposee_par_le_cabinet' and r.accuse_le > t.accuse_le;
```
