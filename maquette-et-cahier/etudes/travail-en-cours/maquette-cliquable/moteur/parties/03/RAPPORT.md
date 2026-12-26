# Rapport — partie 03 « Règles fiscales et régimes de TVA » (maquette cliquable)

## 1. Durée
Début 03:04:58 UTC, fin 03:20:03 UTC (`date -u`) : environ **15 min** (lecture des consignes et du moteur, `inventaire.py`, un générateur `outils/generer.py` qui écrit `decisions.json`, `construire.py`, `verifier.py`, contrôle au pixel, un parcours cliqué `outils/parcours.js`).

## 2. Éléments et décisions
- 100 pages, 3 443 éléments cliquables ; 770 « à décider » au départ (120 gestes) → **0** à la fin.
- Décisions : 2 671 mécaniques ; **457 par règle** (58 règles par clé) ; **315 par élément** (listes de l'accueil du cabinet, boutons dont la cible dépend de la page, 2 menus passés de « à dessiner » à « hors »).
- Marques : liens **516**, dont **74 « Autre exemple »** (Fermer/Annuler/Enregistrer vers l'écran d'une autre société d'exemple : Maison Ferrand, Atelier Lemoine) ; hors **2 272** (liens entre parties, tous avec une `cible_hors` sauf 2) ; à dessiner **27 boutons / 6 écrans** ; affichage 552 ; sans effet 2 ; « au plus proche » 112.
- `verifier.py 03` : **RÉSULTAT : OK**, 0 « à décider », 101/101 atteignables depuis l'index.

## 3. Pages atteignables depuis « Commencer » (`E3.1-parametres-fiscaux-ajouts`)
**30 / 100** (28 pages de Lebrun Mobile et 2 de Maison Ferrand). Non atteintes : 41 pages de Lebrun Mobile (états qu'aucun bouton ne dessine : franchise, simplifié agricole, remboursement forfaitaire, activité exonérée, refus de date, concurrence, premier exercice, variantes F3.x…), 13 pages de l'espace du cabinet (CD Claire D.), 12 pages d'établissements (H. Perrin), 3 d'Atelier Lemoine / Y. Bernard / Maison Ferrand : on change d'espace par le menu du même compte, et aucun lien de contenu ne traverse les comptes de cabinet et de société. Un refus ou un changement d'état ne s'atteint que par une donnée, pas par un geste de la page : le bouton « Enregistrer » d'une fenêtre mène à l'écran enregistré (`E3.1-parametres-fiscaux-ajouts`), le refus reste sur sa propre page. Pour élargir : « Changer » de la page des réglages mène à la fenêtre « un changement est déjà prévu » (la page affiche « À venir : … »), « Enregistrer » de chaque page des réglages mène à la fenêtre datée de son réglage (régime, débits, assujetti unique, rythme).

## 4. Contrôles visuels
- Pixels (`controle_pixels.js` + `comparer_pixels.py`, pages `E3.1-parametres-fiscaux-ajouts` et `N3.1-regime-de-tva`) : 8 captures, 3 différentes de 7 à 46 px sur 1,7–1,9 M (marques des boutons liens).
- Parcours cliqué (1280 et 390 px, `outils/parcours.js`), 9 clics chacun, tous OK : Commencer → « Changer » (un changement est déjà prévu) → « Ouvrir l'historique » → « Corriger » → « Annuler cette saisie » → menu « Tableau de bord » → « Passer au mensuel » → « Annuler » → « Enregistrer » (fenêtre de l'option pour les débits) ; aucun défilement horizontal, aucune erreur de script.

## 5. Écrans à dessiner (6 écrans, 27 boutons)
**C** = manque pour le code ; **M** = manque pour la maquette seulement. Aucun en **C**.

| # | Écran à dessiner | Boutons | Pages | Classe |
|---|---|---|---|---|
| 1 | Saisie ou modification du crédit de TVA de départ de la société par son propriétaire | 18 | E3.5-menu-de-la-societe, E3.8-a-faire-* (« Saisir », « Indiquer mon crédit de TVA », « Votre TVA avant PILIQI… »), E3.10-tva-societe-simplifie-jusqu-a-la-cloture | M (le texte des cartes décrit la saisie : « négatif pour un crédit, 0 € si vous n'en avez pas ») ; même décision qu'en partie 17 |
| 2 | Changement du numéro TGCA ou de l'état (mensuel / trimestriel) d'une société | 4 | N3.6-tgca-de-saint-martin (#29, #32), N3.6-…-changer (#29, #30) | M (seule la ligne « exigibilité » est dessinée en édition ; les autres suivent le même modèle) |
| 3 | Documents à vérifier d'un dossier, vue du cabinet | 2 | E3.4-veille-du-cabinet-versions, …-aucune-version-a-venir (« Voir les documents à vérifier ») | M (la règle dit « listés pour vérification dans les seuls dossiers où vous avez un rôle » ; la liste N3.11 n'est dessinée que côté société, lien cabinet → société refusé) |
| 4 | Démonstration du cabinet ouverte | 1 | E3.5-menu-du-cabinet-version-des-regles (« Ouvrir ma démonstration ») | M |
| 5 | Création de la démonstration du cabinet | 1 | E3.5-menu-du-cabinet-version-des-regles | M |
| 6 | « La société » d'un établissement de Corse (Ajaccio) | 1 | E3.6-taux-corse (entrée de menu, règle 7 : même compte) | M (E3.3 montre l'écran pour Montreuil, Marigot et Cayenne) |

## 6. Contradictions vues entre pages
- **E3.8-a-faire-regimes-et-exercice** (et les autres tableaux de bord de Lebrun Mobile) : la carte « Choisir le régime de TVA de la société » (régime non choisi) côtoie « Vos premières étapes : Régime choisi : Réel normal, déclaration trimestrielle (CA3) ».
- Même page : la carte « Saisir le numéro TGCA » (« requis avant la première vente d'un établissement de Saint-Martin ») alors que Lebrun Mobile n'a « 1 établissement » (Lyon) ; la page E3.1-…-saint-martin-et-societe-mixte suppose un établissement à Saint-Martin pour la même société.
- **E3.13-a-traiter** (ligne « Pour information · Régime de TVA » de 0633 Lebrun Mobile, « message de PILIQI dans le fil du dossier ») contre `15:R15.1-echanges-sans-echange` (0633, « aucun échange »).
- **E3.1-parametres-fiscaux-ajouts** : « À venir : réel normal mensuel le 01/01/2028 » alors que la carte « Passer au mensuel » (E3.8) dit que la TVA se déclare chaque mois « dès novembre » 2027, et que le rythme affiché est « Trimestriel · Depuis le 01/01/2027 · À venir : mensuel le 01/01/2028 ».
- Les pages F3.x (« Aujourd'hui / Proposé ») gardent les anciens textes (art. 293 B, « équipe de veille », « échéance le ») : ce sont des corrections annoncées, pas des contradictions à lever ici.

## 7. Ce qui a gêné
- Le moteur n'a pas de notion de page « sans fenêtre » équivalente : pour les « Fermer »/« Annuler » des fenêtres, aucune page de la partie ne montre exactement l'écran sous la fenêtre (le régime courant diffère) ; il a fallu des « au plus proche » (112).
- `a-decider.md` regroupe par clé : les 70 « Ouvrir » des listes du cabinet ne se décident pas par clé (chacun une autre cible) ; j'ai lu la ligne qui précède chaque bouton (`outils/generer.py`, `contexte_lignes`). Le moteur gagnerait à donner le texte de la ligne dans l'inventaire.
- Une entrée de menu en « à dessiner » mécanique (carte de l'établissement, route `dash` identique à « Tableau de bord ») est restée telle quelle : je l'ai passée à « hors » par `elements` (2 pages).
- La politique interdit un lien de contenu cabinet → société : la liste « documents à vérifier » du cabinet reste donc « à dessiner ».

## 8. Fichiers
`decisions.json` (écrit par `outils/generer.py`, relançable), `outils/chercher.py`, `voir.py`, `contexte.py`, `gesto.py` (aides de lecture), `outils/parcours.js`, `sortie/`, `liens-entre-parties.json`, `ecrans-a-dessiner.json`.
