# Rapport · partie 08 (hébergement, chantiers, location, restauration)

**Temps** : début 02:51:56 UTC, fin 03:03 UTC (20/12/2026), soit environ 11 minutes.

## Chiffres
- 162 pages, 6 430 éléments cliquables ; 4 801 décidés mécaniquement par le moteur, **1 629 « à décider »** (192 gestes) : tous décidés.
  - 1 339 par règle (173 règles par clé), 290 par élément (gestes qui dépendent de la page : fenêtres « Fermer » / « Annuler », fil d’Ariane, cartes du tableau de bord, « Créer » selon le formulaire).
  - **En plus : 720 entrées de menu et d’en-tête** que le moteur avait posées « hors » ou « à dessiner » sur les anciennes pages (sans `data-r`) sont reprises par élément pour viser la même page de la partie que sur les pages récentes (voir « Gêne » ci-dessous).
- Marques finales : **liens 2 041** (dont **77 « Autre exemple »**), **hors 3 432**, **à dessiner 114 boutons (13 écrans)**, affichage 709, sans effet 57. « Au plus proche » : 174.
- Générateur : `outils/generer.py` (réécrit `decisions.json` depuis `inventaire.json`) ; `outils/atteint.py` (pages atteignables) ; `outils/parcours.js` (parcours cliqué).

## Choix principaux
- « Commencer » = `E8.10-tableau-de-bord-hebergement` (tableau de bord de l’hôtel de Vannes : de là, le menu et les boutons mènent aux trois établissements).
- Un bouton de contenu mène à la page de la partie qui montre son résultat (fenêtre ouverte, fiche, liste) ; le menu mène à la page de l’établissement, sinon à celle de l’établissement voisin du même compte (le moteur voit « H. Perrin, responsable » comme un seul compte pour les quatre établissements).
- Gestes de saisie de la vente (client, produit, service, mode de paiement, menu « ⋯ ») et raccourcis de période : « affichage » (précédent des parties 04, 09, 26).
- Listes, devis, factures, avoirs, paiements, clôtures, produits, services, achats, e-mail, PDF de facture, connexion, assistant de création d’un établissement : « hors », vers la page des parties 01, 02, 04, 05, 06, 07, 09, 12 (cibles vérifiées dans l’index global).
- « Fermer » / « Annuler » d’une fenêtre : la page sous la fenêtre (`au_plus_proche`) ; les pages « lecture seule » renvoient à la page « lecture seule » correspondante quand elle existe.

## Pages atteignables depuis « Commencer »
72 sur 162 par les seuls liens (163 sur 163 depuis l’index). Les 90 autres : états qui ne se déclenchent que par la saisie (refus, « vide », « lecture seule », « plus que le reste », variantes de la taxe, du séjour, des situations), onglets et filtres sans bouton dans le dessin (« Réceptionnés », « Échues »…), et l’espace du propriétaire (SH : attestations de la société, assistant de création) qu’un compte de responsable ne rejoint pas. Le meilleur point de départ possible plafonne à 77 (fenêtres « Tables »).

## Écrans à dessiner (13 écrans, 114 boutons) : tous « manque pour la maquette seulement »
Aucun ne manque « pour le code » : chacun est un fichier ou un aperçu dont une règle ou un écran voisin dit le contenu.
1. Liste « À émettre » des brouillons de factures (loyers préparés) — 15 boutons (règle `documents-de-vente.md`).
2. Fichier exporté : contrats de location (4) · hébergements de la taxe de séjour (11) · chantiers (5) · retenues à encaisser (6) · séjours en cours (3).
3. Aperçu du PDF du contrat de location (14).
4. Aperçu du PDF de l’état de la taxe de séjour (18) et son tableur (2).
5. Aperçu avant émission d’une situation de travaux ou d’une facture de solde (8).
6. Aperçu du PDF d’une attestation d’assurance déposée (15).
7. Aperçu du PDF de la note provisoire d’un séjour (8).
8. Caisse après l’abandon d’une vente (5) — même décision qu’en partie 26.
(Les exports en fichier auraient aussi pu se classer « affichage », comme en partie 04 : décision à confirmer.)

## Contradictions et remarques vues
- « Garder une part du dépôt » : N8.9 (dommage : indemnité de 80 € hors TVA, motif « facture due » : TVA de 20 € exigible) et C8.1 (remise en état : facture de 80 € TTC) montrent deux traitements du même geste ; C8.1 est une question laissée ouverte, non reliée par un bouton (le bouton mène au premier motif, N8.9).
- La taxe de séjour d’une nuitée est de 5,94 € sur les pages Séjour et la fiche du séjour (2 personnes × 3 nuits) mais 2,97 € sur la fiche du ticket (E8.4-fiche-ticket-sejour) : deux exemples différents, pas une erreur, mais deux montants pour un même hébergement dans la même partie.
- Le restaurant (Lyon) n’a ni tableau de bord, ni devis, ni services, ni téléchargement dessinés : son menu renvoie à l’hôtel de Vannes pour ces entrées ; de même, Rennes n’a ni caisse ni clôtures dessinées.
- Contrôle visuel (390 et 1280 px, clair et sombre) : 2 pages comparées, 8 captures ; 2 différences de 21 à 35 px (écart max 3 sur 255) dans l’en-tête (976–1263 × 10–53), sans effet visible. Parcours cliqué sous verrou : tableau de bord de l’hôtel → Caisse → « Mettre sur la chambre » (fenêtre) → fiche du séjour → « Facturer le séjour » (fenêtre) → séjour facturé → « Voir le ticket » → menu « Tableau de bord » : 7 clics, tous au bon endroit.

## Résultat de `verifier.py 08`
**RÉSULTAT : OK**, 0 « à décider », 162 pages construites, aucun lien cassé.

## Ce qui a gêné
- Les anciennes pages (N8.1 à N8.12) n’ont pas de `data-r` dans leur menu : le moteur y pose le menu mécaniquement « hors » vers d’autres parties, alors que les pages récentes (E8.*, C8.*) renvoient à la partie. J’ai repris ces 720 entrées par élément pour que la navigation reste dans la partie ; le moteur devrait traiter les deux familles de pages de la même façon.
- `meme_compte` ne regarde que la personne et le rôle : « H. Perrin, responsable de l’établissement » est le même compte à Vannes, Rennes, Lorient et Lyon. Un lien vers un autre établissement n’est donc marqué « Autre exemple » que s’il passe par `au_plus_proche`.
- Aucune façon dans `decisions.json` de dire « cette page n’a pas de variante, ne pas proposer » : la liste de suggestions reste tronquée aux trois premières pages, ce qui oblige à chercher la bonne page à la main dans l’inventaire.
