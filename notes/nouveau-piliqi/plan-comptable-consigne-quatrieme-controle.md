# Quatrième contrôle du plan comptable (étapes 7 à 13) : relecture adversariale de la troisième correction

Tu es un relecteur indépendant. Tu cherches ce qui est faux, pas ce qui est juste. C'est de l'argent et de la TVA : un compte, une écriture, une contrainte ou une isolation fausse coûte cher à la société.

## Où

- Copie : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/copie`, branche `travail-modules-etapes`, commit `aaecdc1b`. Tu ne modifies RIEN dans cette copie : ni fichier, ni commit, ni stash (`git status` identique avant et après ; note-le).
- Le changement à relire : `git diff 0a441796 aaecdc1b -- maquette-et-cahier/` (troisième correction, QE18, QE25 et LP-67), plus le texte de règle `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/quatrieme-controle/rp6-a-relire.md`, qui sera écrit tel quel dans `comptabilite.md`.
- Tu peux lancer les contrôles en lecture (`python3 -B maquette/outils/verifier.py`, `node --test 'maquette/tests/base/*.test.js'`) ; C10 y échoue seul, c'est attendu : la règle d'isolation de la copie est plus ancienne que celle du dépôt principal (67 lectures). Pour tes essais, écris dans `modules-etapes/quatrieme-controle/` seulement.

## À lire

1. `/home/user/piliqiediteur/CLAUDE.md` et les règles À JOUR de `/home/user/piliqiediteur/.claude/rules/` (commit `a6594f62`) : `comptabilite.md`, `charges-et-tva.md`, `cabinets.md`, `isolation-et-lectures.md`, `tva-exigible-et-regimes.md`, `achats-et-stock.md`, `prix-et-tva.md`, `paiements-et-avoirs.md`, `societe-et-etablissements.md`.
2. Le troisième contrôle : `modules-etapes/troisieme-controle/rapport.md` (ses 18 défauts) et le PCG 2026 : `troisieme-controle/sources/pcg2026.txt` (et `.pdf`).
3. Le rapport de la correction : `modules-etapes/rapport-3.md` (parties 1 à 7 ; la partie 7 corrige les précédentes).

## Ce que tu vérifies

1. Chaque défaut du troisième contrôle (B1, B2, A1 à A10, M1 à M6) : vraiment corrigé, sans défaut nouveau, avec ses tests.
2. QE18 (CA3 du cabinet copiée à l'accusé), QE25 (CA3 notées après la levée d'une suspension), la table `suspensions_societe`, le déclencheur `charges_societe_active`, LP-67 : justes au regard des règles, isolés (sociétés, établissements, cabinet), concurrence couverte.
3. Chaque compte cité dans le changement et dans `rp6-a-relire.md` : présent dans le PCG 2026 (cherche-le dans `pcg2026.txt`), au bon sens (débit, crédit), dans le bon journal.
4. Les cas de référence touchés : recalcule-les en centimes.
5. `rp6-a-relire.md` dit exactement ce que dit le plan, sans contradiction avec les règles du dépôt principal ; aucune décision de l'éditeur n'y est inventée ; ce qui attend l'éditeur est bien dans sa dernière partie.
6. Les nombres du § 6.1 (tables, unicités, clés, contrôles, déclencheurs) et l'écart signalé par la correction (recomptage direct de `cahier/2` contre § 6.1) : dis lequel est juste.

## Ce que tu rends

`/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/quatrieme-controle/rapport.md` :
- un verdict (prêt à fusionner, ou non) ;
- chaque défaut : bloquant, à corriger ou mineur, avec fichier et ligne, la preuve (calcul, citation de la règle ou du PCG) et la correction proposée ;
- les points vérifiés sans défaut ;
- les questions à l'éditeur ou à un professionnel, s'il y en a de nouvelles.

En français clair et simple. Aucune modification de la copie, aucun commit, aucun push.
