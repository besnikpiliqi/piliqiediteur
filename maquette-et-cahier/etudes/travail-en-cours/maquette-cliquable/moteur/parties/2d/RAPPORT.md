# Rapport · partie 2d (Vérification du cabinet, version complète)

Début 03:33:39 UTC, fin 03:35:38 UTC : **environ 2 min** (`date -u`).

## Éléments
- 921 éléments cliquables, 24 pages (VC1 à VC7 : états du cabinet, fenêtres de nouveau courrier, de dépôt de pièces, de déclaration d'inscription, de modification et d'attestation ; un membre du cabinet en VC7). Mécaniques : 774 (84 %) ; par règle (20 clés, aucune entrée par élément) : 147.
- Marques : lien 39, « Autre exemple » 2 (« Corriger » vers la fenêtre dessinée pour l'état « en attente »), hors 756 (menus du cabinet et en-têtes), à dessiner 0, affichage 120, sans effet 4.
- Commencer : `VC3-code-expire-bientot` (le seul état où tous les gestes du parcours sont actifs : sur « courrier en attente », « Demander un nouveau courrier » et « Déposer des pièces » sont désactivés dans le dessin, donc sans effet).
- Atteignables depuis « Commencer » par les seuls liens : **10 / 24**. Non atteintes : VC1, VC2 « 69.20Y » et « bulle », VC3 « courrier en attente », VC4 « à revérifier », « introuvable », « radiée » et la fenêtre d'attestation (aucun bouton dessiné n'y mène : états décidés par l'éditeur ou par un autre événement), VC5, VC6 (suspendu, résilié, révoqué), VC7 (membre : autre compte).

## Choix à relire
- Parcours lien par lien : code qui expire → « Demander un nouveau courrier » (fenêtre) → « Envoyer un nouveau courrier » → courrier épuisé → « Déposer des pièces pour l'éditeur » (fenêtre) → « Déposer la pièce » → pièce déposée ; « Valider » → cabinet vérifié ; « Déclarer l'inscription » (fenêtre) → « Déclarer » → en attente de l'éditeur → « Modifier » (fenêtre) → « Enregistrer » → en attente.
- « Corriger » (inscription introuvable) : la fenêtre « Modifier la déclaration » (au plus proche, dessinée pour l'état « en attente »). « Déposer l'attestation » → fenêtre d'attestation → en attente.
- Menus du cabinet : mêmes cibles « hors » qu'en partie 03 et 2c.

## Écrans à dessiner : aucun.

## Contradictions vues
- Aucune entre pages (dates, libellés). Remarque : la partie 2c contient des versions plus anciennes des mêmes pages (VC1 à VC7, sans les fenêtres) ; la partie 2c renvoie ses boutons de fenêtre vers celle-ci (« hors »).

## Contrôles
- `verifier.py 2d` : **RÉSULTAT : OK**, 0 « à décider ».
- Pixels (`VC3-code-expire-bientot`, `VC3-nouveau-courrier` ; 390 et 1280 px, clair et sombre : 8 paires) : 4 identiques ; à 1280 px 21 à 35 px (zone du bouton d'en-tête, écart max 3) ; à 390 px 23 592 px (clair) et 32 077 px (sombre), écart max 42 : le bouton « Valider » (classe `bouton--principal`) est d'un bleu plus clair une fois devenu lien : une règle du dessin vise sans doute `button.bouton--principal`, que la copie pour `a` ne reprend pas à 390 px.
- Parcours Playwright sous `flock` : les deux enchaînements ci-dessus (huit clics), OK. Une capture gardée.

## Gêne rencontrée
- Différence de teinte du bouton « Valider » à 390 px (voir ci-dessus), à reprendre dans le moteur.
- Les boutons désactivés du dessin sont « sans effet » sans exception : le parcours part donc de l'état où ils sont actifs.
