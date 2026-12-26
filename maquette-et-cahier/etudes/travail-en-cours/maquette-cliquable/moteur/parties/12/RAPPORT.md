# Partie 12 · rapport (livre de police et objets d'occasion)

Début 02:51:56 UTC, fin 03:03:34 UTC (20/12/2026) : environ 12 minutes.

## Éléments
- 79 pages, 4 713 éléments cliquables ; 2 026 « à décider » en 179 gestes, tous décidés.
- Mécaniques : 2 686 · par règle (`regles`, 159 clés) : 1 249 · par élément (`elements`, 778 entrées, dont 1 correction d'une décision mécanique : la marque de l'établissement de Nantes) : 778.
- Tout est produit par `outils/gen.py` (relit `inventaire.json`, écrit `decisions.json`) ; relançable.

## Marques
- Liens : 590, plus 1 122 « Autre exemple » (lignes du livre autres que MTR-085, comptes d'un autre exemple du même côté).
- Hors : 2 075 (surtout les entrées de menu des autres écrans, déjà mécaniques, et les boutons des tableaux de bord) ; affichage : 722 ; sans effet : 151 ; à dessiner : 53 boutons en 10 écrans.
- Pages atteignables depuis « Commencer » (`E12.1-livre`) par les seuls liens : **18 / 79** (80 / 80 depuis l'index). Les autres sont des états de formulaire (nature, case décochée, mode de règlement : aucun bouton n'y mène) ou des pages d'un autre compte (société, Troc Multimédia, vendeur de Vincennes, Lyon), où l'on entre par un autre menu.

## Choix notables
- Filtres du livre et du registre (`lpfilt`, « Prix à fixer », « En atelier »…) : `affichage` (précédent des parties 04 et 26). « À contrôler 1 » : sans effet (retiré par F12.1).
- Lignes du livre : fiche, bon signé, étiquette, « Joindre » (= mention datée) mènent aux fenêtres dessinées pour MTR-085 ; « Autre exemple » pour les autres lignes.
- Fermer / Annuler des fenêtres du livre : `E12.1-livre` (page de départ, au plus proche), pas `F12.2-piece-manquante`, plus proche par le texte.
- Pages de refus (don, mineur, matière, dépôt sans estimation, IMEI, plafond) : « Inscrire le rachat » reste sur la même page.
- « Imprimer », « Télécharger PDF / CSV » d'une fenêtre : affichage (précédent des parties 2, 2b, 24). « Télécharger le PDF » d'une facture : `F12.9-facture-pdf`.
- Tableaux de bord (Nantes, Lyon, S. Haddad) : mêmes cibles que la partie 11 ; les deux lignes « dépôt » de Nantes mènent à `E12.4-depot-vente-echeance` et `E12.4-depot-vente`.
- Menus de J. Masson : aucune page de ce compte dans la partie 12, donc `hors` vers ses pages des parties 15, 17, 05, 1 ; « Établissements » : `hors` sans page sûre.
- Caisse : `Encaisser` → ticket (06:N6.3), « Retour d'un ticket » → 06:N6.2 (remplacé par « Retrouver un ticket »).

## Écrans à dessiner
Tous classés **« manque pour la maquette seulement »** (la règle donne le résultat) :
1. Aperçu du fichier du récépissé de la déclaration préalable (36 boutons « Voir le récépissé »).
2. Clôture du livre de police d'un établissement (« Clore », 5) : la règle dit l'effet (livre clos, consultable) ; les champs de la fenêtre ne sont écrits nulle part, à confirmer avant le code.
3. Historique des récépissés (« Voir l'historique », 1).
4. Registre : objet mis en atelier / réservé / remis en vente (3).
5. Caisse après l'abandon d'une vente (5, même décision qu'en partie 26).
6. Annulation de la nomination d'un administrateur, nomination gardée, création de la démonstration (1 chacun, comme en partie 11).
Aucun « manque pour le code ».

## Contradictions vues entre pages
- Les pages E12.1 gardent « Contrôle » / « À contrôler » / « Pièce manquante », retirés par F12.1 et F12.2 : le livre dessiné n'existe qu'en deux versions, et les fenêtres sont posées sur l'ancienne.
- Le bon de rachat et la fin d'inscription montrent MTR-086 et MTR-087 alors que le livre dessiné s'arrête à MTR-085 ; l'étiquette et la fiche sont MTR-085.
- « Étiquette » (MTR-085) vs fiche objet de MTR-086 : numéros différents pour un même parcours.
- La caisse garde « Retour d'un ticket », remplacé par « Retrouver un ticket » en partie 06.

## Résultat de `verifier.py`
RÉSULTAT : OK (0 « à décider », 79 pages construites, 80/80 depuis l'index, 18/79 depuis « Commencer »).
Contrôle au pixel (`E12.1-livre`, `E12.1-fiche-rachat`) : 8 comparaisons, 0 pixel différent. Parcours Playwright : Commencer → Nouveau rachat → Inscrire le rachat → Fermer → MTR-085 → Ajouter une mention → Annuler, 0 erreur de page ; captures gardées : `controle/parcours-1.png`, `parcours-2.png`.

## Gêne dans le moteur / la politique
- Les fenêtres du livre ont un fond « presque identique » à plusieurs livres : la règle 4 ne propose rien, la proposition se fait à la main.
- Une marque d'établissement dont la route est celle de la page elle-même sort « à dessiner » (corrigé par un élément).
- Les lignes d'un tableau (« Voir » des « À faire ») ne se distinguent que par leur rang : décision par élément nécessaire.
