# Rapport — partie 19 « Comptages, casses, inventaires, cession » rendue cliquable

## Durée

Début 02:50:10 UTC, fin 03:09 UTC (dernier `construire.py` / `verifier.py` à 03:07) : **19 min** (heure du mur, `date -u`). Méthode : `inventaire.py 19`, lecture de `a-decider.md` (199 gestes, 1 572 éléments), un générateur `outils/decide.py` (idempotent : il relit `inventaire.json` et réécrit `decisions.json`, avec sa table de décisions et les précédents des parties 04, 09, 11, 23, 24), `construire.py`, `verifier.py`, contrôle des pixels, parcours cliqué `outils/parcours.js`.

## Éléments et marques

| | |
|---|---|
| Éléments cliquables | 4 672 (98 pages ; 17 pages retirées écartées) |
| Décidés mécaniquement | 3 097 (3 100 avant : trois éléments mécaniques repris par élément : l'entrée « Produits » du menu ouvert et les deux onglets « Comptages et casses » des listes d'inventaires) |
| Décidés par règle de clé (`regles`) | 0 (le générateur écrit tout par élément, avec une raison propre) |
| Décidés par élément | 1 575 |
| Liens vers une page de la partie | 716 « lien » + 238 marqués « Autre exemple » (le moteur marque ainsi tout « au plus proche » qui n'est pas un « Fermer » : même compte avec une autre donnée, ou autre compte du même côté) |
| Hors (autre partie, grisé) | 2 896, dont 121 sans page visée (`cible_hors` nulle ; 57 choisis par moi) |
| À dessiner | 78 boutons, 10 écrans |
| Affichage / sans effet | 737 / 9 |
| `verifier.py 19` | **RÉSULTAT : OK** (0 « à décider », 99/99 depuis l'index) |

## Pages atteignables depuis « Commencer »

« Commencer » = `E19.1-produits-menu-ouvert` (la liste « Produits » avec son menu « ⋯ » ouvert : le seul écran de la partie qui montre en clair les gestes « Nouveau comptage », « Nouvelle fiche de casse », « Comptages et casses », « Catégories et unités », « Imprimer des étiquettes »). La liste sans menu ouvert (`E19.1-produits`) s'atteint par l'entrée « Produits » du menu.

**20 pages sur 98** par les seuls liens : E19.1 (liste, menu ouvert et menu fermé), E19.2 fiche produit, E19.3 modification, E19.4 liste après la première vente, E19.5 « À faire », E19.6 documents de l'établissement, E19.7 services, E19.12 état du stock, N19.1 liste des fiches, N19.2 fiche de comptage brouillon et fiche validée, N19.3 validation partielle, N19.4 fiche de casse « motif à choisir » et don validé, N19.5 feuille de comptage, N19.6 catégories et unités (liste, nom déjà pris, unité utilisée), N19.8 étiquettes.

Les 78 autres ne s'atteignent pas par un clic, par construction du dessin :
- **import et saisie d'un inventaire d'ouverture (E19.4 liste « avant la première vente » et saisie, N19.7 : 5 pages)** : le menu « Inventaire d'ouverture » de Montreuil mène à la liste « après la première vente », seule fidèle aux données de ces pages (ventes, comptages) ; les pages « avant la première vente » ne se relient qu'entre elles ;
- **états qui dépendent d'une saisie ou d'un choix de liste** (code-barres inconnu, quantité négative, produit non suivi, ligne changée par un autre, motifs de casse choisis dans une liste déroulante, plateau de 40, fichier refusé, import en cours ou repris) ; ces pages n'ont aucun bouton qui y mène ;
- **états qui dépendent du temps ou de l'établissement** (rappel d'inventaire à onze et à douze mois, lecture seule, aucun inventaire, avant la première entrée en stock, après la première vente) ;
- **autres comptes** : vendeur R. Diallo (7 pages), propriétaire S. Haddad (cession, cartes, documents de la cession, « Stock et occasions » : 18 pages), cabinet (2) et expert-comptable déclaré (2) ; un lien de contenu ne peut pas quitter le compte de l'espace (règle 7 pour les menus, politique du 20/12/2026 pour le cabinet ↔ société). Aucun lien ne mène d'un compte à l'autre ; l'index de la partie donne l'accès à chaque page.

## Choix particuliers

- **Lignes de produits** : seule la « Carte microSD 128 Go » est dessinée (fiche E19.2, modification E19.3). « Voir / Modifier » les neuf autres produits mènent à la même page, marquée « Autre exemple » (même écran, autre donnée, comme la partie 4 l'a fait pour les clients) : la fiche affichée est celle de la carte microSD, à reprendre à la maquette.
- **Lignes de clients** (fenêtres d'import E19.11) : hors vers les fiches de la partie 04 (Camille Roux, Atelier Mobile Bruxelles, SAS Nettoyage Pro Est exactes ; les autres vers la fiche du même type, comme la partie 04) ; « Modifier » vers le formulaire de client de la partie 04 (candidat).
- **Numéros de fiches** : CMP-…0002 → fiche validée (exacte) ; CAS-…0003 → don validé en attente d'attestation (exact) ; CMP-…0001 et CAS-…0001 → les mêmes écrans avec une autre donnée (« Autre exemple ») ; CAS-…0005, …0004, …0002 (perte, vol, destruction) → « à dessiner ». Pour le cabinet, l'expert-comptable déclaré et le vendeur R. Diallo : « à dessiner » (un lien vers la fiche du responsable est refusé pour le cabinet et fausse la valeur pour le vendeur).
- **Menu « Inventaire d'ouverture »** : liste « après la première vente » partout où la page montre des ventes ou des comptages de Montreuil (le cas de presque toutes les pages) ; liste « avant la première vente » seulement sur les pages qui n'en montrent aucune (import et saisie d'inventaire, aucun inventaire complet, avant la première entrée en stock). Les deux onglets « Comptages et casses » de ces listes mènent à `N19.1-comptages-et-casses`.
- **Vendeur R. Diallo** : « Nouveau comptage », « Nouvelle fiche de casse » et « Supprimer le brouillon » restent dans ses propres pages (fiche du compteur, fiche de casse sans valeur, liste sans valeur).
- **Autres liens par donnée** : « Nouvelle catégorie » → fenêtre « nom déjà pris » (seule fenêtre de création dessinée) ; « Archiver » l'unité « boîte » → « unité utilisée par des produits vendus » ; « Compter » du rappel d'inventaire → fiche d'inventaire complet ; « État du stock » sans inventaire → sa fenêtre dédiée.
- **Fermer / Annuler** : cession → liste des établissements de la partie 9 (exacte, hors) ; validation d'un comptage → fiche de comptage la plus proche ; import → liste des inventaires ; import de clients → liste des clients de la partie 04 ; état du stock → liste des produits (au plus proche) ; cabinet et expert-comptable → pages « Ventes et achats » de la partie 14, même compte.
- **Cession confirmée** → carte « Cession en cours » ; « Documents de la cession » → fenêtre dédiée (en cours / autre).
- **Menus des comptes sans page propre** (vendeur R. Diallo : Tableau de bord, établissement, Services ; H. Perrin de Nantes ; cabinet ; expert-comptable) : « hors » sans page visée ou page de la partie 13, 14, 16 du même compte (règle 7).

## Écrans à dessiner (10 écrans, 78 boutons)

| # | Écran à dessiner | Boutons | Classe |
|---|---|---|---|
| 1 | Fiche de casse validée (perte, vol, destruction accidentelle), lecture seule | 14 | M (achats-et-stock.md l. 80 : une fiche validée ne se change plus) |
| 2 | Fiche validée de comptage ou de casse vue par un compte sans la valeur du stock | 11 | M |
| 3 | Fiche validée lue en lecture seule par le cabinet lié | 7 | M |
| 4 | Fiche validée lue en lecture seule par l'expert-comptable déclaré | 7 | M |
| 5 | Changement de SIRET d'un établissement de la SAS Mobile Express | 21 | M (societe-et-etablissements.md l. 105 ; même écran qu'en parties 9 et 24) |
| 6 | Établissement indiqué comme principal (siège) | 12 | **C : manque pour le code** (aucune règle ni écran ne dit ce que fait le geste ; même constat qu'en parties 9 et 24) |
| 7 | Annulation de la nomination d'un administrateur | 1 | M (comptes-et-equipe.md l. 43) |
| 8 | Nomination d'un administrateur gardée | 1 | M |
| 9 | Chiffres détaillés d'un graphique du tableau de bord | 3 | M (tableau-de-bord.md l. 79) |
| 10 | Don validé dont l'attestation est jointe (sans la puce « Attestation attendue ») | 1 | M |

Un seul écran « manque pour le code » : l'indication du siège. Les neuf autres se déduisent d'une règle ou d'un écran voisin.

## Contradictions vues entre pages

- `E19.1-produits` : tuile « Produits 11 » et pied « Affichage de 1 à 11 sur 11 » (10 produits + « Pack protection iPhone 15 », article fabriqué) ; `E19.1-produits-menu-ouvert` : tuile « Produits 10 » et 10 lignes, sans le pack : le même établissement et le même jour montrent deux nombres.
- `E19.1-produits` : la ligne du pack porte les boutons « Voir / Modifier Batterie externe 10 000 mAh » (mêmes `aria-label` que la première ligne, route du produit p5) : à corriger dans la maquette.
- `E19.1-produits` (dernier inventaire du 14/01/2027) et `E19.4-liste-inventaires-avant-vente` : Montreuil a déjà vendu et compté, mais la liste « avant la première vente » est dessinée pour le même compte.

## Contrôle visuel

Pixels : `E19.1-produits-menu-ouvert` et `N19.3-valider-comptage-partiel`, 390 et 1280 px, clair et sombre : 8 paires, 4 différentes : 35 à 38 px d'écart max 3 à 85 au bouton de l'en-tête (menu ouvert, 390 et 1280) et 7 270 px d'écart de couleur max 25/765 dans la fenêtre de validation (aucun pixel au-dessus de 10 par canal : teinte des boutons passés en liens, invisible à l'œil). Un premier essai à 2 985 px venait de ma tentative de relier le `summary` du menu « ⋯ » (le lien y devenait invisible) : retirée. Parcours Playwright (`outils/parcours.js`, sous `flock`), 1280 et 390 px, sans erreur de script ni défilement horizontal : Commencer → « Comptages et casses » → « Nouveau comptage » → « Valider le comptage » (fenêtre) → « Valider le comptage » (fiche validée) → « Comptages et casses » → « Produits » → « Voir Carte microSD 128 Go » → « Modifier » → « Annuler » : 10 étapes OK. Captures gardées : 6 (`controle/` : menu ouvert et fenêtre N19.3 en 1280 clair, originale et construite, et deux captures du parcours).

## Ce qui a gêné dans le moteur ou la politique

- **Un `summary` passé en lien cache tout son `<details>`** (« Autres gestes de la liste » de `E19.1-produits` : le `<a>` n'est plus un `summary`, donc invisible tant que le `<details>` est fermé). Je n'ai donc pas relié ce `summary` ; j'ai pris la page « menu ouvert » comme « Commencer » et relié l'entrée de menu « Produits » (active) à la liste sans menu. Le moteur devrait refuser (ou garder `summary`) une décision `page` sur un `summary`.
- « Au plus proche » sur un bouton qui n'est pas « Fermer » est marqué « Autre exemple » même pour le même compte : 238 liens bleus dont la plupart ne changent pas de compte. Pratique pour signaler « autre donnée », mais le nom induit en erreur.
- Les galeries à états sans bouton (saisie, choix dans une liste, temps) laissent 78 pages sur 98 hors de portée d'un clic ; rien dans le moteur ne permet de relier un état à une saisie.
- La politique ne dit pas si une ligne d'une autre donnée du même compte (autre produit, autre fiche) mène à « la même page » (retenu, avec marque « Autre exemple ») ou est « à dessiner ».

## W16 (20/12/2026)

Liens des pages nouvelles et des pages à part posés par `outils/w16.py` (entrées marquées `"lot": "W16"`) ; détail dans `../../../RAPPORT-W16.md`.
