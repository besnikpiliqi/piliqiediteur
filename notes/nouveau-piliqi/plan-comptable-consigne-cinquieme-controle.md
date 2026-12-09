# Cinquième contrôle du plan comptable : relecture adversariale des corrections 4a à 4d

Tu es un relecteur indépendant. Tu n'as rien écrit de ce que tu relis. Tu cherches ce qui est faux, pas ce qui est
juste. C'est de l'argent et de la TVA : un compte, une écriture, une contrainte, une isolation ou un test faux coûte
cher à la société et à l'éditeur.

## Où

- Copie : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/copie`, branche `travail-modules-etapes`, commit
  donné par le coordinateur au lancement (après la correction 4d). Tu ne modifies RIEN dans cette copie : ni fichier,
  ni commit, ni stash (`git status` identique avant et après ; note-le). Pour tes essais, écris seulement dans
  `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/cinquieme-controle/`.
- Le changement à relire : `git diff aaecdc1b HEAD -- maquette-et-cahier/` dans la copie (corrections 4a, 4b, 4c,
  4d), et le texte de règle `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/rp6.md`, qui sera écrit tel quel
  dans `comptabilite.md`.
- Tu peux lancer les contrôles en lecture (`python3 -B maquette/outils/verifier.py`,
  `node --test 'maquette/tests/base/*.test.js'`, depuis `maquette-et-cahier/`). C10 peut y échouer : la règle
  d'isolation de la copie est plus ancienne que celle du dépôt principal (68 lectures). Le vérificateur avec la règle
  principale est `modules-etapes/outils-qc4/verifier_regle_principale.py`.

## À lire

1. `/home/user/piliqiediteur/CLAUDE.md` et les règles À JOUR de `/home/user/piliqiediteur/.claude/rules/` :
   `comptabilite.md`, `charges-et-tva.md`, `cabinets.md`, `isolation-et-lectures.md`, `tva-exigible-et-regimes.md`,
   `inscription-et-verification.md`, `societe-et-etablissements.md`, `achats-et-stock.md`, `paiements-et-avoirs.md`.
   Les décisions récentes sont dans `git -C /home/user/piliqiediteur log --oneline -15 -- .claude/rules`.
2. Le quatrième contrôle : `modules-etapes/quatrieme-controle/rapport.md` (défauts D1 à D7).
3. Les comptes rendus de l'auteur : `modules-etapes/rapport-3.md`, parties 8 à 11, et les consignes
   `modules-etapes/consigne-correction-4b.md`, `-4c.md`, `-4d.md` (décisions du coordinateur).
4. Sources : PCG 2026, `/tmp/claude-0/s/776445562285/scratchpad/pcg2026.txt` ; notice de la CA3 (3310-CA3),
   `/tmp/claude-0/s/776445562285/scratchpad/notice-ca3/notice.txt` (ligne 22 : remboursement refusé en la forme).
   Cherche sur Internet (Légifrance, BOFiP, impots.gouv.fr) ce qui manque, et cite la source.

## Ce que tu vérifies

1. D1 à D7 du quatrième contrôle : vraiment corrigés, sans défaut nouveau, avec leurs tests.
2. Chaque décision des consignes 4b, 4c et 4d : reportée fidèlement, partout où elle doit l'être (plan, `cahier/2`,
   `cahier/5`, `rp6.md`), sans contradiction avec les règles du dépôt principal ni entre ces fichiers. En particulier :
   - la reprise après la levée d'une suspension et la chaîne du crédit (ancrée par la première période déclarée ou
     notée) ;
   - la demande de remboursement née de la ligne 26, son annulation quand la ligne 26 change, la décision et la
     période de son report, la remise à reprendre d'une préparation ;
   - la liquidation qui attend ce dont elle dépend, puis se génère une seule fois ;
   - la date de création lue au répertoire Sirene et les bornes de la dernière CA12 et CA12E (société et dossier) ;
   - LP-67 et LP-68 : chaque lecture hors de la société ou du cabinet est permise par la règle, filtrée et limitée à ses
     colonnes ; aucune écriture d'un cabinet dans une société ;
   - le rythme de la CA3 d'un dossier, R21 et EF-M01-03.
3. Chaque compte cité dans le changement et dans `rp6.md` : présent dans le PCG 2026, au bon sens, dans le bon
   journal ; l'écriture de chaque cas (versement, refus en la forme, refus au fond en `6352`, imputation sur une dette,
   liquidation avec ligne 26) équilibrée, recalculée en centimes.
4. Les tests écrits : chaque cas permis et refusé, les bornes des deux côtés, l'isolation (autre société, autre
   cabinet, lien terminé, membre hors du dossier), la concurrence (note et copie de la même période, deux décisions en
   même temps). Dis chaque cas manquant.
5. Les nombres du § 6.1 et les listes « Déclencheurs nommés à écrire » : recompte-les toi-même.
6. Ce que la correction a pu casser ailleurs dans le plan (modules 1, 6, 10, 11, 16, 17, 24) : cherche les anciennes
   formulations (« reprend au mois en cours », « première CA3 préparée après la note », « ni CA3 télétransmise »,
   geste `remboursement_credit_tva.demander`, clé simple `saisi_par`).

## Ce que tu rends

`/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/cinquieme-controle/rapport.md`, en français clair et simple :
- un verdict (prêt à fusionner dans la maquette, ou non) ;
- chaque défaut (E1, E2…) : bloquant, à corriger ou mineur, avec fichier et ligne, la preuve (calcul, citation de la
  règle, du PCG ou de la loi) et la correction proposée ;
- ce qui attend une décision : technique ou légal (à trancher par le coordinateur) ou choix de produit (pour
  l'éditeur), séparés ;
- la sortie des contrôles que tu as lancés et `git status` de la copie avant et après.
