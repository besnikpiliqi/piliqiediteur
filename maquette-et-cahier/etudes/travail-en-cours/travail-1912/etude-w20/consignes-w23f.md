# Lot W23f : « Charges » du dossier, identique à l'écran d'origine

Tu travailles seul, sans commit. Lis d'abord, en entier :
- `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` (interdits, captures, LISEZMOI, porte), avec le lot `W23f` ;
- la règle `/home/user/piliqiediteur/.claude/rules/charges-et-tva.md` l. 12 et l. 31 (changée le 21/12/2026 : le comptable qui valide les charges règle aussi les types de charge, comme l'écran d'origine) — lecture seule, tu ne touches jamais à `/home/user/piliqiediteur` ;
- la page `EC/images-module-14/R14.2-charges-collaboratrice.html` et sa capture claire 1280 ;
- l'écran d'origine : `W/travail/W23c/modele-charges-cabinet.html` (le HTML de l'onglet « Charges » du dossier 0633 dans la maquette unique, vu par le cabinet) et sa capture `W/travail/W23c/modele-charges-cabinet.png`, ainsi que `/tmp/claude-0/s/776445562285/scratchpad/page-w23/modeles/modele-charges.png`.

W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`, EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`.

## Ce que l'éditeur demande

L'éditeur a refusé la page `R14.2-charges-collaboratrice` et écrit : « tu fais comme l'écran d'origine (maquette unique) ». La page doit donc montrer, sous la barre des onglets du dossier, **exactement** l'écran d'origine : mêmes blocs, même ordre, mêmes textes, mêmes nombres, mêmes boutons, mêmes icônes, même disposition. Concrètement, reprends de l'origine, mot pour mot et chiffre pour chiffre :
- les quatre tuiles (« Charges validées en 2027 », « TVA récupérée », « À valider » avec « Déposées, à vous de valider », « Renvoyées à la société ») ;
- les filtres « Période », « Vue », « Établissement » et « Télécharger » ;
- les boutons « Ajouter une charge », « Types de charge », « Ajouter un type » (et « Supprimer un type » si l'origine le montre) ;
- « Ce qui est déjà saisi » : la grille, ses cases, sa légende ;
- « Charges de novembre 2027 » : les puces des mois, le tableau, et les gestes de chaque ligne comme l'origine (une charge validée : « Corriger » seul, sans icône de pièce en plus ; une charge à valider : l'icône de la pièce, « Valider », modifier, renvoyer, supprimer) ; le total du mois ;
- « La TVA du mois » : sa phrase, le choix du mois, les quatre tuiles et leurs nombres, le tableau du trimestre et la phrase du bas, tels que l'origine les écrit.

Ce qui ne vient pas de l'origine et reste : le menu latéral et l'en-tête de PILIQI de la page, le haut du dossier (fil d'Ariane, carte du dossier, onglets, ligne « Votre rôle dans ce dossier »), tels qu'ils sont aujourd'hui sur la page, parce qu'ils sont communs à tous les onglets du dossier. Ne recopie pas la bande « Écran proposé » de la maquette unique. Le mot « magasin » ne s'écrit jamais.

Reprends le style de l'origine (couleurs, tailles, arrondis, icônes) pour tout ce qui est sous les onglets ; pas de reconstruction approximative.

## Pages

- `R14.2-charges-collaboratrice.html` corrigée en place : copie-la d'abord dans `W/travail/W23f/avant/`. En tête de sa bande, la ligne « Corrigé le 21/12/2026 · refusé par l'éditeur, refait à l'identique de l'écran d'origine, avec « Types de charge » et « Ajouter un type » (charges-et-tva.md l. 12 et l. 31). ». Retire de la bande ce qui n'est plus vrai (le retrait de « Types de charge », l'icône de pièce ajoutée, etc.).
- `R14.2-fenetre-charges-d-une-case.html` : la fenêtre ne change pas ; refais seulement son fond assombri à partir de la page corrigée, pour qu'il montre le nouvel écran.
- Les liens de la page (`W/lots/W23c-liens-pages-corrigees.json`) restent valables si les libellés des cases ne changent pas ; vérifie-le et, si un libellé change, écris la liste juste dans `W/lots/W23f-liens-pages-corrigees.json`. Écris aussi dans `W/lots/W23f-liens.json` les gestes nouveaux : « Types de charge » et « Ajouter un type » vers les fenêtres existantes qui les montrent pour la société (cherche dans `EC/images-module-10/` les pages « types de charge » et « ajouter un type » ; sinon `affichage`, et dis-le).

## Captures, porte, compte rendu

- Captures : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W23f images-module-14 R14.2-charges-collaboratrice R14.2-fenetre-charges-d-une-case` ; aucune alerte « contraste », « TROP HAUTE » ni « texte coupé ».
- Compare toi-même, côte à côte, ta capture claire 1280 et `W/travail/W23c/modele-charges-cabinet.png` : sous les onglets, tout doit être pareil ; écris dans ton compte rendu chaque différence qui reste, avec sa raison.
- Si un lot `W/lots/W23f.json` est exigé par la porte, fais-le au format de `W/lots/W22.json` avec la page corrigée comme seule entrée ; sinon n'en fais pas. Porte : `flock W/verif/porte.lock python3 -I W/verif/porte-w20.py W23f` (« page de départ changée » attendue pour la page corrigée).
- Liste des fichiers changés (chemins relatifs à `EC`) dans `W/travail/w23f-a-commiter.txt`.
- Compte rendu court, en français.
