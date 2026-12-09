# Consigne : correction 4c du plan comptable (points 9.10)

Ton travail de la partie 9 est commité dans la copie (`d3776514`). Voici mes décisions sur tes points 9.10 et sur
l'écart 9.9.6. Les règles qui en découlent sont écrites dans le dépôt principal (commit `6b912890` ;
`git -C /home/user/piliqiediteur show 6b912890` montre ce qui change). Tu les reportes dans la copie, avec leurs tests.
Compte rendu : une partie 10 dans `rapport-3.md`, au même format.

## Décisions

1. **Chaîne du crédit après la levée : l'autre lecture.** Règle réécrite (`charges-et-tva.md`, « Société
   suspendue… ») : tant qu'une période finie avant la levée n'est ni déclarée dans PILIQI ni notée, les périodes qui la
   suivent, jusqu'à la première déclarée ou notée, sont des estimations sans crédit reporté ; la ligne 27 de cette
   première période déclarée ou notée ancre de nouveau la chaîne. L'exercice qui couvre la période non déclarée ne se
   clôture toujours pas. Remets les deux tests de 9.1 dans le sens de cette règle et ajoute : avril déclaré hors de
   PILIQI et noté, mars pas encore noté : mai part de la ligne 27 d'avril ; mars non noté et avril non déclaré : avril
   et mai sans crédit reporté ; la clôture de l'exercice refusée tant que mars n'est pas noté.
2. **Lecture du cabinet pour préparer la CA3 d'un client lié : nouvelle lecture permise.** Règle écrite
   (`isolation-et-lectures.md`, espace du cabinet, juste après l'identité légale et les réglages fiscaux) : pour les
   membres de l'équipe du dossier qui préparent la CA3, l'état de suspension ou de résiliation de la société, le seul
   fait qu'elle a noté une CA3 pour une période, et la décision notée sur chaque remboursement demandé par une CA3 que
   le cabinet a télétransmise pour elle (date et parts), lus dans la société par le lien actif. La règle a maintenant
   68 entrées : ajoute sa ligne à la table 1.7 du plan et sa fonction LP, mets `LECTURES_PERMISES_DE_LA_REGLE` à 68
   dans la copie (C10 doit alors passer dans la copie aussi, si la copie a la règle à jour : sinon, prouve-le avec
   `verifier_regle_principale.py`), et code le refus de L60 (préparer une période déjà notée), le refus pendant la
   suspension, et la ligne 22 du cabinet qui reprend la part refusée en la forme. Tests : chaque lecture permise et
   refusée (autre cabinet, lien terminé, membre hors de l'équipe du dossier, rôle qui ne prépare pas la CA3), aucun
   montant de la CA3 notée lu par le cabinet.
3. **Refus au fond : `6352`, confirmé.** Ajoute la phrase « aucun texte ne le dit pour ce cas » dans `rp6.md`
   et une ligne à faire vérifier par un professionnel dans ton compte rendu ; je l'ajouterai à `cahier/4`.
4. **Décision notée tard : la première CA3 que PILIQI prépare après la note de la décision.** Règle écrite : dans
   PILIQI, la part refusée en la forme entre sur la ligne 22 de la première CA3 qu'il prépare après la note de la
   décision ; une CA3 déjà déposée, notée ou copiée ne change jamais. Une CA3 notée garde ses propres montants, que la
   société a tapés. L'écriture du refus en la forme reste datée du jour de la décision (44567 au débit, 44583 au
   crédit) ; elle ne dépend d'aucune CA3. Tests : la décision du 15/03 notée le 20/04, mars noté le 18/04 : mars ne
   change pas ; la CA3 préparée après le 20/04 porte la part ; une CA3 préparée le 19/04 ne la porte pas.
5. **R21 et le contrôle (d) : le dossier suit la société.** Garde le contrôle. Un dossier au régime simplifié
   jusqu'au 31/12/2026, ou jusqu'à la clôture de son exercice ouvert en 2026, se paramètre comme une société :
   `reel_normal` daté du lendemain, et la dernière CA12 ou CA12E bornée comme pour la société (dates de l'exercice du
   dossier ; date de création du dossier pour une création en 2026). Réécris R21 et l'exception de EF-M01-03 dans ce
   sens, avec leurs tests.
6. **Noms des déclencheurs sur `lignes_avoir` (module 6) :** `lignes_avoir_motif_declare` et
   `lignes_avoir_mode_consommation_en_restauration`, par analogie ; mets les listes et le recomptage à jour.
7. Couvert par la décision 2.
8. **Lien entre la demande de remboursement et la ligne 26.** Chaque déclaration de la société dont la ligne 26 est
   positive (CA3 notée ou copiée) a une et une seule demande dans `remboursements_credit_tva`, du même montant, par une
   clé composée (`societe_id`, …) ; une demande ne naît que de là. Quand une copie remplace une note de la même
   période, la demande suit la déclaration qui reste ; si le montant de la ligne 26 change alors qu'une décision est
   déjà notée, le remplacement est refusé et le coordinateur est prévenu par une ligne de ton compte rendu (cas à
   trancher). Contrôles en base et tests, concurrence comprise (une note et une copie de la même période en même
   temps).
9. **Écart 9.9.6 (`444` hors du rapprochement) : confirmé.**

## Façon de travailler

Comme pour 4b : seulement dans la copie et dans `modules-etapes/` ; ni commit ni push ; ne touche ni `CLAUDE.md` ni
`.claude/` ; laisse `stash@{0}` ; mêmes contrôles à la fin (schéma, `build.py` avec et sans `--publique`,
`verifier.py`, tests Node, vérificateur avec la règle principale, recomptage du § 6.1).
