# Lot W25a : les fenêtres des charges dans le dossier du client, côté cabinet

Tu travailles seul, sans commit. Lis d'abord, en entier :
- `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` (interdits, sortes d'écrans, liens, captures, LISEZMOI, porte), avec le lot `W25a` ;
- ton fichier de lot `W/lots/W25a.json` (7 écrans) ;
- la règle `/home/user/piliqiediteur/.claude/rules/charges-et-tva.md`, lignes 10 à 60 en entier (lecture seule : tu ne touches jamais à rien sous `/home/user/piliqiediteur`) ;
- les pages de départ `EC/images-module-14/R14.2-charges-collaboratrice.html`, `R14.2-charges-assistante.html`, `R14.2-charges-sans-signataire.html`, `R14.2-charges-sans-report-du-credit.html`, et la capture claire 1280 de chacune ;
- les modèles (le même écran, déjà dessiné pour l'expert-comptable déclaré dans l'espace de la société) : `EC/images-module-14/E14.1-fenetre-ajouter-une-charge-expert-comptable-declare.html` et `-apres.html`, `EC/images-module-17/N17.12-correction-charge-validee-formulaire-charge-edit.html` et `-apres.html`, `EC/images-module-17/N17.12-apercu-piece-charge.html`, `EC/images-module-17/N17.12-suppression-charge-confirmation.html` et `-apres.html`, avec leurs captures claires 1280.

W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`, EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`.

## Ce que l'éditeur a décidé

- La page « Charges » est le même écran dans l'espace de la société et dans le dossier du cabinet ; seuls ses gestes suivent les droits de chacun. Les fenêtres aussi : reprends des modèles la forme de chaque fenêtre (titre, champs, ordre, boutons, styles), et change seulement ce qui dépend du compte, du dossier et du rôle.
- Un clic sur une case vide de « Ce qui est déjà saisi » ajoute une charge de ce type et de ce mois, pour qui peut en ajouter. Une fenêtre « Ajouter une charge » se dessine donc remplie d'un exemple : un type et un mois choisis (comme après un clic sur une case vide), une pièce déposée, les chiffres saisis. Choisis le type et le mois d'une case vide (« · ») de la grille de la page de départ.
- Fond de chaque fenêtre : la page de départ telle qu'elle est (recopie du fichier par un script Python), la fenêtre par-dessus, comme les modèles. Le haut du dossier (fil d'Ariane, carte du dossier, onglets, ligne « Votre rôle dans ce dossier »), le menu et l'en-tête restent ceux de la page de départ : c'est ce compte qui regarde.
- Aucune marque de travail à l'écran ; aucune citation de règle dans les textes de l'écran (les citations vont seulement dans la bande `<aside class="annotation">`). Le mot « magasin » ne s'écrit jamais.

## Les pages

Dans `EC/images-module-14/`, sorte entre parenthèses (voir les quatre sortes de `consignes-w20.md`) :

1. `R14.2-fenetre-ajouter-une-charge` (fenêtre), Inès B., collaboratrice comptable, sur `R14.2-charges-collaboratrice`. Son bouton principal (« Ajouter », ou le libellé du modèle) mène à `R14.2-fenetre-ajouter-une-charge-apres` (après) : la page de départ, la charge ajoutée dans la grille (case ✓) et dans la liste du mois, « Validée par le cabinet », bandeau de réussite court, tuiles mises à jour.
2. `R14.2-fenetre-ajouter-une-charge-assistante` (fenêtre), Sarah V., assistante, sur `R14.2-charges-assistante` ; puis `R14.2-fenetre-ajouter-une-charge-assistante-apres` (après) : la charge est « à valider » (case !), le compteur « À valider » augmente.
3. `R14.2-fenetre-ajouter-une-charge-sans-signataire` (fenêtre), Paul R., chef de mission d'un dossier sans signataire valable, sur `R14.2-charges-sans-signataire` ; puis `-apres` (après) : la charge est « à valider », sans aucun bouton « Valider » (aucune charge du dossier ne se valide sans signataire valable).
4. `R14.2-fenetre-ajouter-une-charge-signataire` (fenêtre), Paul R., signataire, sur `R14.2-charges-sans-report-du-credit` ; puis `-apres` (après) : la charge naît validée.
5. `R14.2-fenetre-corriger-une-charge` (fenêtre), Inès B., sur `R14.2-charges-collaboratrice`, pour une charge validée de la liste du mois : motif obligatoire, la correction ; son bouton principal mène à `R14.2-fenetre-corriger-une-charge-apres` (après) : l'extourne et la charge nouvelle dans la liste, liées à la charge corrigée, au mois de TVA de la charge, la charge d'origine restée telle quelle.
6. `R14.2-apercu-piece-charge` (aperçu), Inès B., sur `R14.2-charges-collaboratrice` : la pièce FE-27-4410 lue dans une fenêtre de lecture, comme `N17.12-apercu-piece-charge`.
7. `R14.2-fenetre-supprimer-une-charge` (fenêtre, confirmation), Inès B., sur `R14.2-charges-collaboratrice`, pour une charge à valider : « Annuler » et « Supprimer » ; puis `R14.2-fenetre-supprimer-une-charge-apres` (après) : la ligne a quitté la liste et la grille, compteurs mis à jour.

Dans chaque fenêtre, les données sont celles du dossier de la page de départ (0633 SAS Lebrun Mobile, ses établissements, l'année 2027), justes entre elles sur la même page.

## Liens

Dans `W/lots/W25a-liens.json`, comme le dit `consignes-w20.md` : chaque bouton nouveau de tes pages (« Annuler », « × », « Fermer » : `"depart"` ; bouton principal : la page `-apres` ; champs, listes, choix de fichier : `"affichage"`). Une page `-apres` n'a aucun bouton nouveau sans cible.

## Captures, porte, compte rendu

- Captures, un appel pour tes pages (12 noms au plus par appel ; deux appels s'il le faut) : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W25a images-module-14 <noms sans .html…>` ; aucune alerte « contraste », « TROP HAUTE » ni « texte coupé » ne doit rester pour tes pages.
- Regarde la capture claire 1280 d'une fenêtre, d'une page `-apres` et de l'aperçu, côte à côte avec le modèle : la fenêtre doit être la même que celle du modèle, hors ce qui dépend du compte.
- LISEZMOI : `EC/images-module-1d/LISEZMOI-ECH-W25a.md`, comme le dit `consignes-w20.md`.
- Porte : `flock W/verif/porte.lock python3 -I W/verif/porte-w20.py W25a`, jusqu'à « 0 problème ».
- Liste des fichiers créés (chemins relatifs à `EC`, pages et images) dans `W/travail/W25a-a-commiter.txt`.
- Compte rendu court, en français : résultat de la porte, nombre de pages créées, ce que tu n'as pas pu faire et pourquoi.
