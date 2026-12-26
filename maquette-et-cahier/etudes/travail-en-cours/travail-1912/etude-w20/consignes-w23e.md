# Lot W23e : les pièces ouvertes en fenêtre, comme l'écran d'origine

Tu travailles seul, sans commit. Lis d'abord, en entier :
- `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, sa façon de construire une page nouvelle (fenêtre posée sur la page de départ assombrie), ses liens, ses captures, son LISEZMOI et sa porte valent ici, avec le lot `W23e` (fichier `W/lots/W23e.json`, liens `W/lots/W23e-liens.json`, LISEZMOI `EC/images-module-1d/LISEZMOI-ECH-W23e.md`, captures `ECH-W23e`) ;
- la règle `/home/user/piliqiediteur/.claude/rules/cabinet-hors-des-etablissements.md` l. 16, l. 23 (ses deux dernières phrases surtout, la dernière écrite le 21/12/2026), l. 26, l. 29 ; `cabinets.md` l. 30 et l. 60 ; `livre-de-police-et-occasion.md` pour le bon de rachat (jamais le numéro de la pièce d'identité) ; `documents-de-vente.md` pour les mentions d'une facture et d'un ticket (lecture seule : tu ne touches jamais à `/home/user/piliqiediteur`) ;
- les pages de départ `EC/images-module-14/R14.1-journal-ventes.html`, `R14.1-journal-achats.html`, `R14.1-journal-encaissements.html`, `R14.1-journal-clotures.html`, `R14.1-mois-par-mois.html`, `R14.1-suivi-des-pieces.html` et leurs captures claires 1280 ; les fenêtres déjà dessinées `R14.1-piece-et-questions.html`, `R14.1-ticket-ouvert.html`, `N14.1-ventes-et-achats-piece-ouverte.html` ; et, si elle existe déjà (un autre lot la dessine en ce moment), `R14.1-fenetre-poser-une-question.html`.

W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`, EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`.

## Ce que l'éditeur demande

Dans l'écran d'origine (maquette unique `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette/piliqi-demo.html`, en lecture seule), le numéro d'une pièce dans « Ventes et achats » d'un dossier ouvre la pièce en lecture dans une fenêtre (geste `cptvoir`, code vers la ligne 33187 du fichier). Exemple que l'éditeur a montré : dans « Journaux », « Ventes · novembre 2027 », un clic sur `Z-LYN-2027-0234` ouvre « Ventes au comptoir du 01/11/2027 » ; dans cette fenêtre, « Voir la clôture Z-LYN-2027-0234 » ouvre la fenêtre de la clôture de caisse, avec l'état « Traitée », « Poser une question » et « Fermer ». Nos pages doivent faire de même, avec la disposition de l'origine et ce que la règle y ajoute.

Capture d'abord les fenêtres de l'origine pour les avoir sous les yeux, avec l'outil de la maquette, comme le fait `/tmp/claude-0/s/776445562285/scratchpad/page-w23/modeles/capturer.js` : `t.aller('claire', {v:'dos', d:'0633', t:'vach'})`, la vue « Journaux » (`[data-a="cptm"][data-v="A"]`), puis un clic sur les numéros de pièce (`[data-a="cptvoir"]`) de chaque journal : ventes au comptoir, facture, avoir s'il y en a, facture d'achat, avoir fournisseur s'il y en a, encaissements, clôture. Range tes captures dans `W/travail/W23e/modele-*.png`. N'écris rien dans le dossier de la maquette.

Ce que montre chaque fenêtre de l'origine (garde cette disposition : en-tête du document à deux colonnes, tableau des lignes, tableau de la TVA par taux à gauche et totaux à droite, puis le pied) :
- en-tête : à gauche la raison sociale en majuscules, l'établissement, son adresse ; à droite le type de la pièce en capitales colorées, son numéro, sa date ;
- pied : l'état en pastille (« À traiter », « Question au client », « Traitée ») suivi de « Lecture seule : la pièce est telle que l'établissement l'a émise ou reçue. » ; la question posée s'il y en a une ; puis les boutons « Marquer traitée », « Poser une question », « Fermer », selon l'état.

Ce que la règle change ou ajoute (cabinet-hors-des-etablissements.md l. 23 et l. 29) :
- jamais « magasin » : « établissement » ;
- les ventes au comptoir montrent la liste de leurs tickets (numéro, heure, mode de paiement, TTC), chacun s'ouvrant en lecture comme une facture (`R14.1-ticket-ouvert` le fait déjà pour un autre dossier) ; la phrase de l'origine « Le détail ticket par ticket reste dans la caisse sécurisée… » ne vaut plus : écris à la place « Chaque ticket s'ouvre en lecture ; la clôture de la journée arrête ces totaux. » ; elles n'ont pas d'état à elles : seule la clôture de leur journée le porte ;
- une pièce « Traitée » montre « Remettre à traiter » à la place de « Marquer traitée » ;
- une pièce en question montre le fil de ses questions et de leurs réponses (comme `R14.1-piece-et-questions`), et reste « Question au client » même après la réponse ;
- un rachat montre son bon de rachat, sans le numéro de la pièce d'identité ;
- « Poser une question » ouvre la fenêtre « Poser une question au client » de la pièce (même fenêtre que `R14.1-fenetre-poser-une-question`, avec le numéro, l'établissement et la date de cette pièce).

## Pages nouvelles (`EC/images-module-14/`)

Même compte et même dossier que la page de départ de chaque fenêtre (dossier 0633 SAS Lebrun Mobile ; reprends les numéros, dates et montants que les pages de départ montrent, et pour le contenu d'une pièce ceux de `EC/donnees-fixes-des-images.md`, ou ceux de l'origine quand la page de départ montre la même pièce). Chaque fenêtre est posée sur sa page de départ assombrie.

1. `R14.1-fenetre-ventes-au-comptoir.html` : sur `R14.1-journal-ventes`, la première ligne de tickets du journal ; nombre de tickets, TVA par taux, totaux, la liste des tickets, « Voir la clôture … », « Fermer ».
2. `R14.1-fenetre-cloture-de-caisse.html` : ouverte par « Voir la clôture » de la fenêtre 1 (même fond) ; rubriques « Tickets », « Factures », « Avoirs » avec leur nombre, « Ventes nettes », « Encaissé par mode » avec « Paiements » et « Contre-passations », grands totaux perpétuels réel et absolu, l'auteur de la clôture ; état « Traitée », « Remettre à traiter », « Poser une question », « Fermer ».
3. `R14.1-fenetre-ticket.html` : un ticket ouvert depuis la liste de la fenêtre 1 (même fond) : en-tête de l'établissement, numéro, date et heure, lignes, mode de paiement, TVA par taux, total, « Télécharger le PDF », « Retour aux ventes du jour », « Fermer » ; ni état ni question.
4. `R14.1-fenetre-facture.html` : sur `R14.1-journal-ventes`, une facture du journal, état « À traiter » : client tel qu'écrit sur la pièce, lignes, TVA par taux, totaux, « Reste dû … » ou « Réglée » ; « Marquer traitée », « Poser une question », « Fermer ».
5. `R14.1-fenetre-avoir.html` : seulement si le journal des ventes montre un avoir ; sinon ne la fais pas et dis-le.
6. `R14.1-fenetre-facture-d-achat.html` : sur `R14.1-journal-achats`, une facture d'achat avec sa facture électronique reçue ou son fichier joint.
7. `R14.1-fenetre-facture-d-achat-piece-manquante.html` : même journal, une facture d'achat sans fichier : « Pièce jointe manquante » et « Demandez-la au client par une question. ».
8. `R14.1-fenetre-rachat.html` : seulement si le journal des achats montre un rachat : le rachat avec son bon de rachat (« Relevé au livre de police n° … »).
9. `R14.1-fenetre-encaissements.html` : sur `R14.1-journal-encaissements`, une ligne de ce journal : mode et journée, tableau « Pièce réglée », « Référence », « Montant », total et nombre de paiements.
10. `R14.1-fenetre-piece-en-question.html` : sur `R14.1-journal-ventes` ou `R14.1-journal-achats`, une pièce « Question au client » avec le fil de la question et de la réponse reçue ; « Marquer traitée », « Poser une question », « Fermer ».
11. `R14.1-fenetre-poser-une-question-cloture.html` : la fenêtre « Poser une question au client » ouverte par « Poser une question » de la fenêtre 2, sur le même fond, avec le numéro de la clôture, son établissement et sa date ; reprends exactement la fenêtre de `R14.1-fenetre-poser-une-question.html` si elle existe, sinon celle de l'origine (geste `cptq`), avec la phrase « Le client la reçoit dans son espace ; la pièce reste « Question au client » jusqu'à ce que vous la marquiez traitée. », « Votre question * », « Réponse attendue le » (date proposée sept jours plus tard, que l'auteur change), « Envoyer la question », « Annuler ».

Bande de chaque page : première ligne « Nouvel écran », puis ce qui se montre, avec `cabinet-hors-des-etablissements.md l. 23` et les autres règles qui servent. Pas de « magasin ».

## Pages corrigées en place (même nom de fichier)

Copie chaque page avant de la changer dans `W/travail/W23e/avant/`.

- `R14.1-piece-et-questions.html`, `N14.1-ventes-et-achats-piece-ouverte.html` et `R14.1-ticket-ouvert.html` : la fenêtre prend la disposition de l'origine décrite plus haut, en gardant tout ce qu'elle montrait (bon de rachat, fil des questions, boutons, « Télécharger le PDF » du ticket) ; le fond derrière ne change pas. Ajoute en tête de leur bande la ligne « Corrigé le 21/12/2026 · la fenêtre de la pièce suit la disposition de l'écran d'origine (cabinet-hors-des-etablissements.md l. 23). ».

Ne change aucune autre page existante.

## Fichier du lot et liens

- `W/lots/W23e.json` au format exact de `W/lots/W22.json` : une entrée par page nouvelle (`W23e-1`…), avec sa page de départ et le libellé exact du numéro de pièce ou du bouton qui l'ouvre, `menu` « contenu ».
- `W/lots/W23e-liens.json` (format de `W/lots/W23c-liens.json`) : les gestes de chaque fenêtre nouvelle : « Fermer » et la croix vers la page de départ (`depart`), « Voir la clôture … » vers la fenêtre 2, chaque ticket de la liste vers la fenêtre 3, « Retour aux ventes du jour » vers la fenêtre 1, « Poser une question » vers la fenêtre 11 (depuis la clôture) ou vers `14:R14.1-fenetre-poser-une-question` (depuis les autres), « Marquer traitée » et « Remettre à traiter » vers `affichage`, « Télécharger le PDF » vers `affichage`.
- `W/lots/W23e-liens-pages-corrigees.json` (format de `W/lots/W23c-liens-pages-corrigees.json`) : chaque numéro de pièce des pages `R14.1-journal-ventes`, `R14.1-journal-achats`, `R14.1-journal-encaissements`, `R14.1-journal-clotures`, `R14.1-mois-par-mois` (s'il y en a) et `R14.1-suivi-des-pieces` vers la fenêtre de son type (`14:R14.1-fenetre-…`) : une ligne de tickets vers la fenêtre 1, une clôture vers la fenêtre 2, une facture vers la 4, un avoir vers la 5 si elle existe (sinon la 4), une facture d'achat vers la 6, un rachat vers la 8 si elle existe (sinon `14:R14.1-piece-et-questions`), un encaissement vers la 9, une pièce « Question au client » vers la 10. Le libellé est le texte exact du lien dans la page.

## Captures, porte, compte rendu

- Captures : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W23e images-module-14 <les noms sans .html>` (pages nouvelles et corrigées) ; aucune alerte « contraste », « TROP HAUTE » ni « texte coupé » ; regarde toi-même la capture claire 1280 des fenêtres 1, 2 et 4 et la claire 390 de la fenêtre 2 : à 390, la fenêtre tient dans l'écran et défile en elle-même.
- Porte : `flock W/verif/porte.lock python3 -I W/verif/porte-w20.py W23e` jusqu'à « 0 problème », hors « page de départ changée » pour les trois pages corrigées en place si elles sont le départ d'une entrée (dis-le).
- Liste des fichiers créés ou changés (chemins relatifs à `EC`) dans `W/travail/w23e-a-commiter.txt`.
- Compte rendu court, en français : pages créées et corrigées, porte, ce que tu n'as pas pu faire.
