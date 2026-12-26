# Lots W25c, W25d, W25e et W25f : les derniers écrans manquants de la maquette cliquable

Tu travailles seul, sur UN lot (celui que te donne ton message), sans commit. Lis d'abord, en entier :
- `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` (interdits, sortes d'écrans, liens, captures, LISEZMOI, porte), avec ton lot ;
- ton fichier de lot `W/lots/<lot>.json` : pour chaque écran, la page nouvelle, la page de départ et son compte, le bouton qui y mène, la règle, les modèles ;
- les règles citées par ton lot, sous `/home/user/piliqiediteur/.claude/rules/`, chaque fois le passage entier autour de la ligne citée (lecture seule : tu ne touches jamais à rien sous `/home/user/piliqiediteur`) ;
- chaque page de départ et chaque modèle de ton lot (`EC/images-module-NN/<page>.html`, la partie `NN` étant celle écrite avant « : » ; `roles` est `EC/images-module-1d/` ou la page de référence dont le nom suit), avec la capture claire 1280 de chacune.

W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`, EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`. La liste des pages et de leur compte est dans `W/travail/W25/pages-et-comptes.tsv` (partie, page, compte, titre).

## Ce que l'éditeur a décidé (vaut pour tous les lots)

- Un écran déjà dessiné pour un autre compte est le même écran pour ce compte-ci : reprends du modèle la forme (titre, champs, ordre, boutons, styles) et change seulement ce qui dépend du compte, de la société, du dossier et du rôle.
- Fond d'une fenêtre : la page de départ telle qu'elle est (recopie du fichier par un script Python), la fenêtre par-dessus, comme les modèles. Une page `-apres` est la page de départ (ou la page nouvelle) dans l'état d'après le geste, avec un bandeau de réussite court.
- L'en-tête et le menu d'une page nouvelle sont ceux du compte qui regarde : ceux de la page de départ, sauf quand le lot dit que le compte passe dans un autre espace (alors ceux du modèle d'en-tête et de menu que le lot donne).
- Données : celles de la page de départ (société, dossier, établissements, année 2027), justes entre elles sur la même page ; ne corrige aucun chiffre fictif d'une page existante.
- Un geste que les règles permettent n'est jamais montré refusé. Aucune marque de travail à l'écran ; aucune citation de règle dans les textes de l'écran (les citations vont seulement dans la bande `<aside class="annotation">`). Le mot « magasin » ne s'écrit jamais. Les tableaux tiennent à 1280 px sans défilement de côté.
- Quand une règle tranche autrement que le modèle, la règle l'emporte ; note l'écart dans la bande.

## Lot W25c (Claire D.)

- Pages 1 à 3 : Claire D. passe dans l'administration de la société Cabinet Exemple (son cabinet est une société comme une autre, avec son établissement de Lyon 2e, où il facture ses honoraires). L'en-tête est celui de `EC/images-module-26/N25.2-administration-societe-cabinet-vue-proprietaire.html` (« Claire D. · Propriétaire · Cabinet Exemple ») et le menu celui de la référence REF-14 (`roles:REF-14-menu-proprietaire-administration-du-cabinet`, menu de Claire D. dans l'administration du cabinet) ; l'entrée allumée du menu est celle de la page.
- Page 5 : le niveau de risque se choisit sans valeur précochée ; montre-le choisi dans l'exemple, avec la vigilance qui en suit à côté, sans choix.
- Page 6 : la page de départ dit à l'étape 3 « Apport du capital, frais de constitution, compte courant du dirigeant : les écritures de création sont proposées. » et son bouton « Passer les écritures de création » : aucune règle ne dit cela. Corrige sur place `EC/images-module-09/F9.4-dossier-du-cabinet-date-de-l-obligation.html` (avant, copie de sauvegarde dans `W/travail/W25c/avant/`) : texte de l'étape 3 « Le bilan de clôture de l'exercice précédent, importé d'un FEC ou d'une balance, ou saisi, contrôlé puis validé par le cabinet. » et bouton « Préparer le bilan d'ouverture » ; ajoute en tête de sa bande une ligne `<li><b>Changé</b> · Corrigé le 21/12/2026 : …</li>` qui dit ce qui a changé, avec la citation de la règle. Ta page `R9.4-bilan-d-ouverture-du-dossier` est la cible de ce bouton. Recapture F9.4 avec tes pages. Dans le lot, `depart.libelle` reste l'ancien libellé : ne t'en occupe pas.

## Lot W25d (comptables)

- Page 1 : la fenêtre de lecture se pose sur `R14.1-suivi-des-pieces`, comme `R14.1-fenetre-rachat`.
- Pages 3 et 4 : choisis l'opération de la première ligne qui porte le bouton (`#24` pour la contre-passation, `#33` pour « Affecter ») ; reprends la fenêtre du modèle N11.7 et vérifie dans la règle de la banque ce que l'expert-comptable déclaré peut faire (le bouton est actif sur la page de départ : le geste lui est permis).

## Lot W25e (sociétés)

- Pages 1 et 2 : une seule fenêtre par bouton ; le mot de passe actuel se donne dans la fenêtre ; l'adresse de contact d'un vendeur ne demande aucun lien de confirmation.
- Page 4 : la sorte est « menu » (le menu du compte ouvert par-dessus la page, comme `E26.2-menu-du-compte-societe-ouvert`) ; ses trois entrées mènent : « Télécharger mes données » et « Votre profil » à `"hors"` avec leur cible la plus proche si une page de ce compte existe (sinon `"affichage"`), « Déconnexion » à `"depart"`.
- Page 7 : la remise de fidélité s'inscrit sur le total et se répartit sur les lignes, le ticket se calcule une seule fois, ligne par ligne, en centimes entiers ; vérifie chaque montant.

## Lot W25f (éditeur)

- Pages 1 à 4 : chaque page reprend la page de la société (le modèle donné, ou une page de S. Haddad plus juste que tu trouves dans `pages-et-comptes.tsv`) dans le bandeau et le cadre rouges de `N25.11-ouverte-cadre-rouge`, son menu de l'espace de la société lu par l'opérateur, l'entrée de la page allumée ; aucun bouton d'écriture, ni e-mail, ni téléchargement.
- Page 5 : l'en-tête et le menu sont ceux de l'espace de l'éditeur, comme `N26.21-menu-compte-ouvert-vu-operateur-editeur` ; lis dans `administration-de-l-editeur.md` ce qui vaut pour la sécurité des comptes de l'éditeur.

## Liens

Dans `W/lots/<lot>-liens.json`, comme le dit `consignes-w20.md` : chaque bouton nouveau de tes pages (« Annuler », « × », « Fermer » : `"depart"` ; bouton principal : la page `-apres` ; champs, listes, choix : `"affichage"`). Une page `-apres` n'a aucun bouton nouveau sans cible.

## Captures, porte, compte rendu

- Captures, par appel 12 noms au plus et par dossier : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html…>` ; aucune alerte « contraste », « TROP HAUTE » ni « texte coupé » ne doit rester pour tes pages.
- Regarde la capture claire 1280 de chaque page nouvelle, côte à côte avec son modèle.
- LISEZMOI : `EC/images-module-1d/LISEZMOI-ECH-<lot>.md`, comme le dit `consignes-w20.md`.
- Porte : `flock W/verif/porte.lock python3 -I W/verif/porte-w20.py <lot>`, jusqu'à « 0 problème » (un avertissement sur un fichier suivi d'un autre lot n'est pas de toi).
- Liste des fichiers créés ou changés (chemins relatifs à `EC`, pages et images) dans `W/travail/<lot>-a-commiter.txt`.
- Compte rendu court, en français : résultat de la porte, pages créées, choix à connaître, ce que tu n'as pas pu faire et pourquoi.
