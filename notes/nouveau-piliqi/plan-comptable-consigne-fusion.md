# Consigne : fusion du plan comptable dans la maquette

Tu fusionnes deux lignes de travail de la maquette de PILIQI, qui ont touché les mêmes fichiers. C'est de l'argent et
de la TVA : aucune décision de l'une ni de l'autre ne doit se perdre.

## Où

- Ta copie de travail : `/tmp/claude-0/s/776445562285/scratchpad/essai-fusion/copie`, en tête détachée sur `61a48f2e`
  (la maquette, avec les corrections 6 et 7 du module 1).
- À fusionner : la branche `travail-modules-etapes` (le plan comptable, au commit que le coordinateur te donne).
- Base commune : `3804615f`. Côté maquette, `git log 3804615f..61a48f2e` ; côté plan comptable,
  `git log 3804615f..travail-modules-etapes`.
- Un essai fait par le coordinateur donne 23 conflits dans 8 fichiers : le plan (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`,
  7), `cahier/2` (`0-index.md` 3, `charges.md` 1, `factures_achat.md` 5, `partie-07-achats-et-stock.md` 2),
  `cahier/5` (2), `cahier/7-tests-de-piliqi/registre.md` (2), `maquette/outils/verifier.py` (1) ; plus les fichiers
  produits (`schema.js`, `piliqi-demo.html`, `piliqi-demo-publique.html`), à régénérer, jamais à fusionner à la main.

## Ce que chaque côté a fait (à garder en entier)

- Côté maquette (correction 7, `ffa47af7`, rapport `/tmp/claude-0/s/776445562285/scratchpad/correction-7/rapport.md`) :
  les règles G1 à G10 dans le plan et le cahier (ticket transformé en facture, preuves d'une livraison
  intracommunautaire et leur annulation, achats hors de France avec nature, monnaie, taux de change, TVA étrangère,
  déclaration en douane et frais d'approche, circuit international, avoir d'un fournisseur sur une charge en nature
  `avoir_fournisseur`, détaxe et annulation d'un bordereau, paiement en ligne, visa noté pendant une suspension), trois
  tables nouvelles (`annulations_preuve_operation`, `annulations_bordereau_detaxe`, `frais_approche_achat`),
  `CRT-PSN` retiré, dates du devis, carte cadeau retirée.
- Côté plan comptable (rapport `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/rapport-3.md`, parties 1 à 11) :
  la comptabilité de la société (comptes du PCG 2026, écritures générées, journaux, clôture), `ca3_societe`,
  `suspensions_societe`, `remboursements_credit_tva`, `travaux_inventaire_societe`, LP-66, LP-67, LP-68
  (`LECTURES_PERMISES_DE_LA_REGLE` = 68), le recomptage du § 6.1 et les listes des déclencheurs nommés.

## À faire

1. `git merge --no-commit --no-ff travail-modules-etapes`, puis résous chaque conflit en gardant les deux intentions.
   Là où les deux côtés ont écrit la même table ou le même module (par exemple `factures_achat` : colonnes de la
   correction 7 et comptes du plan comptable), le résultat a toutes les colonnes, tous les contrôles, toutes les
   clés et tous les tests des deux côtés, sans doublon ni contradiction.
2. Les écritures comptables des règles G : vérifie que le plan comptable passe une écriture juste, au compte du
   PCG 2026 (`/tmp/claude-0/s/776445562285/scratchpad/pcg2026.txt`), pour chaque opération que la correction 7 a
   ajoutée et que les écritures générées doivent suivre : ticket transformé en facture (G1), paiement en ligne et ses
   frais (G2), acquisition intracommunautaire autoliquidée, importation, droits de douane et frais d'approche dans le
   coût, écart de change (G6), avoir d'un fournisseur sur une charge (G9), TVA étrangère facturée à tort et sa
   régularisation, annulation d'un bordereau et avoir sans TVA après le visa (G10). Ajoute ce qui manque au plan et à
   `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/rp6.md` (cas de référence en centimes, équilibrés, et
   leurs tests), sans changer ce qui est juste.
3. Le recomptage du § 6.1 et les listes « Déclencheurs nommés à écrire » avec les tables de la correction 7 :
   relance les scripts de `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/outils-qc4/` et mets les nombres à
   jour.
4. Régénère le schéma et les pages (`python3 -B maquette/demo/build.py` et `--publique`, depuis
   `maquette-et-cahier/`), puis `python3 -B maquette/outils/verifier.py` et
   `node --test 'maquette/tests/base/*.test.js'`. C10 et C16 peuvent échouer tant que le coordinateur n'a pas recopié
   les règles à jour : dis exactement quels échecs restent, et prouve que C10 passe avec la règle du dépôt principal
   (`/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/outils-qc4/verifier_regle_principale.py`).
5. Ne commite pas : laisse la fusion en cours (`git status` montre la fusion à conclure), le coordinateur la conclut
   après avoir recopié les règles.

## Limites

- Ne touche ni `/home/user/piliqiediteur/CLAUDE.md` ni `/home/user/piliqiediteur/.claude/`, ni la copie
  `modules-etapes/copie`, ni `stash@{0}`. Dans ta copie, ne change pas `CLAUDE.md` ni `.claude/` (le coordinateur les
  recopie).
- Protocole de rigueur : rien d'incomplet ; isolation ; tests de tous les cas.

## Compte rendu

`/tmp/claude-0/s/776445562285/scratchpad/essai-fusion/rapport.md`, en français clair et simple : chaque conflit et sa
résolution (fichier, ligne, ce que chaque côté avait, ce qui reste) ; les écritures G ajoutées ou vérifiées, avec
leurs comptes et leurs montants ; les nombres recomptés ; la sortie des contrôles ; ce qui attend une décision
(technique ou légal pour le coordinateur, choix de produit pour l'éditeur).
