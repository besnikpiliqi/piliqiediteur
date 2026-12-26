# Lot W23d : la fenêtre « Poser une question au client » du suivi des pièces

Tu travailles seul, sans commit. Lis d'abord, en entier :
- `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, sa façon de construire une page nouvelle (fenêtre posée sur la page de départ assombrie), ses liens, ses captures, son LISEZMOI et sa porte valent ici, avec le lot `W23d` (fichier `W/lots/W23d.json`, liens `W/lots/W23d-liens.json`, LISEZMOI `EC/images-module-1d/LISEZMOI-ECH-W23d.md`, captures `ECH-W23d`) ;
- la règle `/home/user/piliqiediteur/.claude/rules/cabinet-hors-des-etablissements.md` l. 23 (sa dernière phrase surtout), l. 29 et l. 31, `/home/user/piliqiediteur/.claude/rules/echanges-cabinet-client.md` l. 18 et l. 26 (lecture seule : tu ne touches jamais à `/home/user/piliqiediteur`) ;
- la page de départ `EC/images-module-14/R14.1-suivi-des-pieces.html` et sa capture claire 1280, et la fenêtre voisine `EC/images-module-14/R14.1-piece-et-questions.html` (pour le style d'une fenêtre du suivi).

W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`, EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`.

## Ce que l'éditeur demande

Dans l'écran d'origine (maquette unique), « Question » sur une pièce du suivi ouvre aussitôt une fenêtre « Poser une question au client ». Elle montre : le numéro de la pièce, son établissement et sa date (« FAC-LYN-2027-000397 · Lyon 3e · 22/11/2027 ») ; une phrase ; le champ « Votre question » marqué exigé (astérisque) ; « Envoyer la question » (bouton principal) et « Annuler » ; la croix de fermeture en haut à droite. Nos pages doivent faire de même, avec ce que la règle y ajoute.

La phrase de l'origine (« la pièce reste « Question au client » jusqu'à sa réponse ») est fausse au regard de la règle : la pièce reste « Question » jusqu'à ce que le cabinet la marque « Traitée », même après la réponse. Écris : « Le client la reçoit dans son espace ; la pièce reste « Question au client » jusqu'à ce que vous la marquiez traitée. »

La règle ajoute « Réponse attendue le », une date proposée sept jours après le jour de la question, que l'auteur change (champ date). Le jour de la maquette est celui que la page de départ montre ou que `EC/donnees-fixes-des-images.md` donne ; si c'est le 03/12/2027, la date proposée est le 10/12/2027.

## Pages nouvelles (`EC/images-module-14/`)

Toutes posées sur la liste de `R14.1-suivi-des-pieces` assombrie derrière (même compte, même dossier, même mois), une pièce « À traiter » de cette liste comme pièce de la question.

1. `R14.1-fenetre-poser-une-question.html` : la fenêtre ouverte par « Question » sur cette pièce, champ vide, date proposée.
2. `R14.1-fenetre-poser-une-question-texte-manquant.html` : même fenêtre après « Envoyer la question » sans texte : le champ en rouge et, dessous, « Écrivez votre question. » ; ce contrôle se fait dans la page, sans appel au serveur (dis-le dans la bande).
3. `R14.1-fenetre-poser-une-question-plusieurs.html` : la fenêtre ouverte par « Poser une question » sur trois pièces choisies (derrière, les trois cases cochées et la barre « 3 pièces choisies ») : à la place de la ligne de la pièce, la liste des trois pièces (numéro, établissement, date), et la phrase « Chaque pièce reçoit la même question. » avant la phrase de la règle.
4. `R14.1-fenetre-poser-une-question-apres.html` : la liste après l'envoi : la pièce est « Question au client », avec la question sous elle dans le style de l'origine (`p.cpt-qq`), ses gestes ceux d'une pièce en question (« Traitée » seul), les nombres des onglets suivent (« À traiter » un de moins, « Questions au client » un de plus, « Toutes » pareil), et un message bref « Question envoyée au client. ».

Bande de chaque page : première ligne « Nouvel écran », puis ce qui se montre, avec `cabinet-hors-des-etablissements.md l. 23` et `l. 29`, et `demandes-repetees.md` pour le jeton de « Envoyer la question » (le geste « poser une question sur une pièce » y est, l. 24). Pas de « magasin ».

## Fichier du lot et liens

`W/lots/W23d.json` au format exact de `W/lots/W22.json` : entrées `W23d-1` (fenêtre, départ `R14.1-suivi-des-pieces`, libellé « Question » de la pièce choisie, `menu` « contenu »), `W23d-2` (texte manquant, départ la fenêtre 1, libellé « Envoyer la question »), `W23d-3` (plusieurs, départ `R14.1-suivi-des-pieces`, libellé « Poser une question » si ce bouton y est actif ; sinon pars d'une page existante où trois pièces sont choisies, ou de la fenêtre 1, et dis-le), `W23d-4` (après, départ la fenêtre 1, libellé « Envoyer la question »). Dans `W/lots/W23d-liens.json`, relie aussi « Annuler » et la croix de chaque fenêtre à `R14.1-suivi-des-pieces`, et « Envoyer la question » de la fenêtre 3 à une page après si tu en dessines une, sinon à la page 4.

Ne change aucune page existante.

## Captures, porte, compte rendu

- Captures : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W23d images-module-14 <les 4 noms sans .html>` ; aucune alerte « contraste », « TROP HAUTE » ni « texte coupé » ; regarde toi-même la capture claire 1280 et la claire 390 de la fenêtre 1 : à 390, la fenêtre tient dans l'écran et défile en elle-même.
- Porte : `flock W/verif/porte.lock python3 -I W/verif/porte-w20.py W23d` jusqu'à « 0 problème ».
- Liste des fichiers créés (chemins relatifs à `EC`) dans `W/travail/w23d-a-commiter.txt`.
- Compte rendu court, en français : pages créées, porte, ce que tu n'as pas pu faire.
