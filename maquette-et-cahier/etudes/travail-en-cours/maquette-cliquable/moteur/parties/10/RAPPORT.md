# Rapport · partie 10 (Charges, TVA, Banque, Ventes et Recettes de la société)

**Début** 03:20:58 UTC · **fin** 03:35 UTC (20/12/2026) · **durée** environ 14 minutes.

## Ce qui a été fait

- 103 pages (14 retirées écartées : trajets N10.7 à N10.11, trésorerie « semaines à venir »), **8 051 éléments cliquables**.
- Mécaniques (règles 3, 4, 5, 6, 7 du moteur) : 2 425. Décidés par moi : 5 626, dont **3 921 par règle** (72 règles par clé) et **1 705 par élément**.
- Les décisions par élément viennent surtout du type de charge d'une case vide « · » du tableau (carburant, cadeaux, hébergement ont leur fenêtre dessinée) et des pages d'état (fenêtre qui se referme, refus qui reste affiché, page « sans cabinet » ou « avec cabinet »). Un script d'aide les produit : `outils/generer.py` (il écrit `decisions.json`), `outils/attrs.py`, `outils/cherche.py`, `outils/atteignables.py`, `outils/parcours.js`.
- `commencer` : **E10.3-tva-sans-cabinet** (la page TVA d'une société sans cabinet lié, d'où partent « Noter une CA3 », la demande de remboursement et, par le menu, les Charges). La première page de la galerie (N10.1) est une fenêtre, pas un premier écran.

## Marques (8 051 éléments)

| Marque | Nombre |
|---|---|
| Lien simple | 709 |
| Lien « Autre exemple » (données autres que celles de la page visée) | 2 032 |
| Hors de la partie | 1 848 (surtout menus et en-têtes mécaniques, plus 8 décisions par élément) |
| Affichage | 3 112 |
| Écran à dessiner | 350 boutons, 16 écrans |
| Sans effet | 0 |

« Autre exemple » vient surtout des **cases vides « · »** du tableau « type × mois » (2 069 boutons) : elles mènent à la fenêtre « Ajouter une charge » dessinée (celle du carburant, du cadeau ou de l'hôtel pour ces types, sinon l'état de base E10.1), qui ne préremplit ni le type ni le mois.

## Choix à relire

- `chcase` (case d'une charge), `chgladd`, `chgldel`, `grvoir`, « Afficher plus » et les **téléchargements** (« Télécharger », « Télécharger le détail », état des charges) sont marqués **affichage** : aucun écran ne change, aucun écran n'est à montrer. Pour les téléchargements c'est un choix de ma part (les parties 23 et 24 mettaient « hors, cible nulle »).
- « Fermer », « Annuler » d'une fenêtre : la page sous la fenêtre, la plus proche par le fond. Pour les fenêtres « Ajouter une charge », c'est **F10.5** (0,979), page de « correction proposée » mais seule dont le fond colle.
- « Enregistrer » d'une fenêtre : la page sous la fenêtre (la charge ou la note saisie n'y est pas), marquée « Autre exemple ».
- Les refus (N10.1 refus, N10.2 parts différentes, N10.4 pièce déjà déposée, N10.5 relevé déjà importé ou fichier illisible) : le bouton de validation renvoie **sur la même fenêtre**, avec le même refus. Ces pages d'erreur ne sont atteignables que par une saisie.
- Menus : l'entrée TVA mène à `E10.3-tva-sans-cabinet` quand le menu de la page n'a pas « Cabinet comptable », sinon à `E10.3-tva-lignes-de-la-ca3`. Le tableau de bord et la carte de la société mènent à `E10.3-a-faire-ca3-non-deposee` (fin novembre 2027, comme Charges et TVA).
- A. Morel, M. Brunet et S. Carpentier : leur tableau de bord est « hors » (partie 11) ; leur « Charges » est « à dessiner », car la page de la partie est celle d'un autre compte (règle 7).
- Numéros de documents d'une liste « Ventes » : hors, ticket → 06:N6.3-ticket, facture → 07:E7.6-fiche-facture-envois, avoir → 06:E6.4-fiche-avoir-d-annulation.
- « Régime sans TVA » (E10.3-regime-sans-tva-fenetre) : hors, partie 03 (franchise en base).

## Pages atteignables depuis « Commencer »

**24 / 103** par les seuls liens (104 / 104 depuis l'index). Les autres pages sont des états qui se choisissent par une saisie ou une date (période choisie dans la fenêtre, refus, société suspendue, janvier 2028, établissement fermé, Saint-Martin, administrateur d'une sélection…) ou appartiennent à des menus qui ne se rejoignent pas dans le dessin : les menus de Banque, Ventes et Recettes n'existent que sur leurs pages, ceux de Trésorerie, Impôts et taxes et Achats et dépenses aussi. Aucun lien n'a été inventé pour les relier.

Parcours cliqué (Playwright, 1280 px, 3 captures dans `controle/`, sans erreur de script ni défilement horizontal) : Commencer → TVA sans cabinet → « Noter une CA3 » → N10.1 (fenêtre) → « Noter la CA3 » → TVA avec l'écart noté → « voir » → fiche du remboursement → « Noter la décision » → fenêtre → « Annuler » → fiche → menu « Charges » → « Ajouter une charge » → fenêtre → « Annuler » → page Charges → retour.
Contrôle au pixel (2 pages × 1280 px clair et sombre) : différences de 21 et 35 pixels, écart maximal 3, dans le bandeau du haut (anticrénelage).

## Écrans à dessiner (16, 350 boutons)

| # | Page, bouton | Écran qu'il faudrait | Classe |
|---|---|---|---|
| 1 | Charges (grille), « Voir la pièce : … » (129) | Fenêtre « La pièce » : aperçu et détail de la charge | maquette seulement (la règle dit que la pièce se lit ; seule la maquette JS dessine la fenêtre) |
| 2 | Charges, « Supprimer » (128) | Confirmation de la suppression d'une charge « à valider » | maquette seulement (charges-et-tva.md, suppression avant validation) |
| 3 | Charges, « Types de charge » (21) | Fenêtre des types habituels et archivés | maquette seulement (charges-et-tva.md, type de charge) |
| 4 | Charges, « Ajouter un type » (21) | Fenêtre : nom et nature (biens ou services) | maquette seulement |
| 5 | Charges, « Supprimer un type » (21) | Fenêtre : types sans charge | maquette seulement |
| 6 | TVA (9 pages), « Modifier » le crédit de départ (9) | Fenêtre « Modifier le crédit de TVA de départ » | maquette seulement (charges-et-tva.md, « Crédit de TVA de départ ») |
| 7 | N10.4 etc., « Ajouter un trajet » (5) | Fenêtre d'un trajet avec véhicule (pages N10.7 à N10.11 retirées de la galerie) | maquette seulement (charges-et-tva.md, indemnités kilométriques) |
| 8 | « À faire » (3), « Créer ma démonstration » | Création de la démonstration de la société | **manque pour le code** (aucune règle ni écran) |
| 9 | « À faire » (3), « Annuler la nomination » | Annulation de la nomination d'un administrateur | maquette seulement (comptes-et-equipe.md, ligne 44) |
| 10 | « À faire » (3), « Garder » | Nomination gardée | maquette seulement (même règle) |
| 11 | E10.1-charges-menu-reprendre-et-avoir, « Reprendre ce mois-ci » | Choix du mois de la charge reprise | maquette seulement (la règle décrit la nouvelle charge) |
| 12 | même page, « Corriger avec un motif » | Fenêtre de correction d'une charge validée (extourne et nouvelle charge) | maquette seulement (charges-et-tva.md, ligne « Validée, elle ne se modifie… ») |
| 13 | Ventes (A. Morel), menu « Charges » (2) | Charges vues par un administrateur d'une sélection | maquette seulement (même écran, portée limitée) |
| 14 | TVA de M. Brunet, menu « Charges » | Charges de la Ferme du Val | maquette seulement (E10.1-charges-franchise-ou-forfait-agricole est l'équivalent) |
| 15 | TVA de S. Carpentier, menu « Charges » | Charges du Domaine des Cèdres | maquette seulement (idem) |
| 16 | F10.7, menu « Registres et occasions » (mécanique) | Écran de menu du cabinet proposé | maquette seulement (partie 12, hors partie 10) |

## Contradictions vues entre pages

- **Estimation de TVA de novembre 2027** : 11 322,73 € (Charges E10.1, crédit reporté 0 €), 10 922,73 € (TVA sans cabinet, N10.1, Trésorerie ; la ligne de report y montre 400 €), 11 242,73 € (F10.3). Même mois, même société, trois estimations ; seule E10.1 dit 0 € de crédit reporté.
- **S. Haddad avec et sans cabinet lié** : les pages E10.1, E10.3 (lignes de la CA3), N10.5 à N10.6 montrent un cabinet lié (« Validée par le cabinet », entrée « Cabinet comptable ») ; N10.1, N10.2, E10.3-tva-sans-cabinet, E10.4 et E10.5 le montrent sans cabinet. C'est le même compte `.who` : les deux familles ne se rejoignent que par le menu « Charges ».
- **Prorata** : E10.1-charges-societe-mixte-sans-prorata dit « pas encore de prorata prévisionnel », alors que N10.3-prorata-en-cours donne 92 % pour le même compte et la même année.
- **Date** : l'« À faire » de non-dépôt est de fin novembre 2027 (CA3 d'octobre), N10.1 propose septembre et octobre ; l'« À faire » de janvier est au 15/01/2028, la fiche du crédit de l'année au 10/01/2028.
- N10.1 : une CA3 de novembre notée à 10 942 € de TVA due, alors que la TVA réelle de novembre est 11 342,57 € sur E10.1.

## Résultat de `verifier.py 10`

`RÉSULTAT : OK` · 0 « à décider » · 103 pages construites · aucun lien cassé ni extérieur.

## Ce qui m'a gêné (moteur et politique)

- Les **menus** : la règle 7 exige la page du même compte, mais les menus dessinés diffèrent d'une page à l'autre (Banque, Ventes, Recettes, Trésorerie n'existent que dans leur propre famille) ; la partie reste peu reliée. Une entrée de menu d'un compte sans page dans la partie ne peut être que « hors » ou « à dessiner » (je me suis aligné sur la partie 23).
- Une clé comme `contenu|·|chadd` mêle 25 types de charge : la règle ne peut pas les séparer ; j'ai dû poser les cas par élément (1 705 entrées, `decisions.json` volumineux).
- Pas de moyen de marquer qu'un **refus laisse sur la même page** autrement que par un lien vers elle-même.

## W16 (20/12/2026)

Liens des pages nouvelles et des pages à part posés par `outils/w16.py` (entrées marquées `"lot": "W16"`) ; détail dans `../../../RAPPORT-W16.md`.
