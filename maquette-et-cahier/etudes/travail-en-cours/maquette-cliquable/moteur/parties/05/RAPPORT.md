# Rapport · partie 05 (produits, stock, achats, avoirs fournisseur, inventaire d'ouverture)

Début 03:03 UTC, fin 03:16 UTC (20/12/2026) : environ 13 minutes.
Résultat de `verifier.py 05` : **RÉSULTAT : OK**, 0 « à décider ».

## Chiffres

- 94 pages courantes (18 retirées écartées), 4 083 éléments cliquables : 3 063 décidés mécaniquement (règles 2 à 7), 0 par règle `regles`, **1 020 décidés par élément** (`outils/generer.py` écrit `decisions.json` : une décision par élément, avec sa raison, une règle de choix par type de geste).
- Marques : 946 liens, **267 « Autre exemple »** (dont 310 liens « au plus proche » au total, « Fermer » et « Annuler » compris), 2 120 « hors » (grisés), **35 boutons « à dessiner » (8 écrans)**, 694 affichage, 21 sans effet.
- Pages atteignables depuis « Commencer » (`E5.1-liste-produits`, la liste des produits) par les seuls liens : **28 sur 94**. Toutes sont atteignables depuis l'index. Le reste, ce sont :
  - des états d'un même écran qu'aucun geste de lien n'ouvre (refus, avertissements, lecture seule, listes vides, saisies remplies) ;
  - les fenêtres N5.4 (douane) et N5.6 (régulariser la TVA étrangère), qu'aucun bouton dessiné n'ouvre ;
  - les 7 pages de la société de S. Haddad, car « Commencer » est dans l'espace de H. Perrin et on ne change d'espace que par le menu.
- Contrôle au pixel (E5.1-liste-produits et N5.8-etat-du-stock, 390 et 1280 px, clair et sombre) : 3 pages sur 8 différent, de 14 à 21 pixels (écart max 8), sauf `N5.8-etat-du-stock__1280__light` (21 px, écart 2). Rien de visible.
- Un parcours cliqué avec Playwright (`outils/parcours.js`, sous verrou, facteur 1) : liste des produits → « Voir Carte microSD 128 Go » (fiche) → « Modifier » → « Annuler » (fiche) → menu « Avoirs fournisseur » → « Nouvel avoir fournisseur » (fenêtre) → « Fermer » → menu « Produits » : chaque clic arrive sur la bonne page. Aucune capture gardée.

## Choix de décision

- Menu : les entrées de H. Perrin (Montreuil, Lyon, Nantes sont le même compte pour le moteur) vont aux pages de la partie ; celles de R. Diallo (vendeur) vont en « hors » (tableau de bord d'un vendeur en partie 11, caisse en partie 06).
- Produits : « Voir / Modifier » la Carte microSD 128 Go (p9) va à sa fiche et à sa modification exactes ; les neuf autres produits vont aux mêmes écrans en « Autre exemple ». Le vendeur R. Diallo va à `E5.2-fiche-produit-sans-valeur`.
- Achats : ACH-…000088 → `E5.6-fiche-achat` et ACH-…000089 → `E5.6-fiche-achat-frais` exacts ; 086, 087 et le brouillon en « Autre exemple ». « Créer un avoir fournisseur » et « Retourner ce produit » de la fiche 088 ouvrent `F5.8-avoir-numero-facultatif`, qui montre cette même facture.
- Refus : quand la page dessinée est déjà le refus du bouton (référence déjà prise, mentions manquantes, doublon refusé, numéro de note déjà noté, régularisation « Autre » sans motif), le bouton mène à la page elle-même.
- « Fermer » et « Annuler » d'une fenêtre : la page sous la fenêtre (proposition du moteur à 0,87 et plus, sinon l'état le plus proche).
- « Voir les chiffres » : affichage (`ecrans.md`) ; « Retirer », « Ajouter le lot », « Ajouter un palier », « Ajouter un produit » d'une saisie, tris, pagination, raccourcis de période : affichage.
- « Ouvrir » de la fenêtre « Achats à vérifier » : les deux lignes « Charge de la société » vont en « hors » (partie 10), les deux factures de Vincennes et de Paris à la fiche d'achat de Montreuil en « Autre exemple ».
- Le surcharge `Archivés` de `E5.1-liste-produits` (lien vers `E5.1-liste-produits-archives`) est gardée ; celle du résumé « Autres gestes de la liste » ne l'est pas : un `summary` devenu lien change l'apparence (8 000 pixels de différence), il reste donc un geste d'affichage. La page `E5.1-liste-produits-menu-ouvert` n'est donc atteignable que par l'index.

## Écrans à dessiner (8 écrans, 35 boutons)

| Écran | Page(s) / bouton | Classement |
|---|---|---|
| Liste des commandes au fournisseur | E5.4-* « Commandes » (3) | **manque pour la maquette seulement** : `achats-et-stock.md` l. 113 décrit la commande ; ses pages (N5.11 à N5.15) existent dans le dossier mais la galerie ne les liste plus |
| Reprise d'une commande au fournisseur | E5.5-* et F5.7, F5.17 « Reprendre une commande » (13) | **manque pour la maquette seulement** : même règle, même retrait |
| Fenêtre « Noter le paiement » d'une facture d'achat | E5.6-fiche-achat, E5.6-fiche-achat-frais « Noter le paiement » (2) | **manque pour la maquette seulement** : `prix-et-tva-des-achats.md` l. 22 (date, puis virement, prélèvement, chèque ou carte) ; page N5.10 retirée de la galerie |
| Rattacher une fiche de produit à un modèle (déclinaisons) | E5.2-* « Rattacher à un modèle » (4) | **manque pour la maquette seulement** : `catalogue.md` l. 52 (« les écrans viennent avec la partie 19 ») |
| Annulation de la nomination d'un administrateur | N5.9-* « Annuler la nomination » (3) | **manque pour la maquette seulement** : `comptes-et-equipe.md` l. 44 (carte « En attente »), même écran à dessiner qu'en parties 23, 24, 26 et 11 |
| Nomination d'un administrateur gardée | N5.9-* « Garder » (3) | **manque pour la maquette seulement** : même règle |
| Fichier téléchargé de l'état du stock à une date (PDF ou Excel) | E5.12-telecharger-etat-du-stock « Télécharger l'état du stock », N5.8-etat-du-stock et N5.8-etat-du-stock-societe « Télécharger » (3) | **manque pour le code** : aucune règle lue ne dit les colonnes ni la mise en page du fichier (les règles disent seulement que l'état se lit au grand livre et ne crée aucun document) |
| Fichier exporté de la liste des produits (CSV ou Excel) | E5.1-liste-produits, -archives, -menu-ouvert, -vide « Exporter (CSV ou Excel) » (4) | **manque pour le code** : aucune règle lue ne dit le contenu de cet export |

## Contradictions et points à voir

- Les 18 pages N5.10 à N5.15 (« Noter le paiement », commandes, nouvelle commande, « Proposer depuis le stock bas », fiche d'une commande, « Reprendre une commande ») sont dans le dossier mais la galerie ne les liste plus, alors que les boutons qui y mènent restent sur les pages courantes (E5.4, E5.5, E5.6). Les règles décrivent encore ces écrans (commande, paiement d'un achat). L'éditeur doit dire si ces écrans reviennent dans la galerie ou si les boutons s'enlèvent.
- Le LISEZMOI du module dit que N5.10 (étiquettes de prix) et N5.11 (réception sans facture) ne sont pas dessinés, alors que les fichiers N5.10 et N5.11 du dossier sont « Noter le paiement » et « Commandes » : même numéro, autre sujet.
- « Créer ma démonstration » : « hors » vers `26:F26.17` ici et en partie 26, mais « à dessiner » en partie 11.
- « Nouveau produit N » (route `produits/new`) reste sur les listes à côté de « Nouvel article fabriqué » (F5.1 dit que l'un remplace l'autre) : les deux vont à `N5.1-article-fabrique`.
- La fenêtre N5.3 (avoir avec retour, sans retour) est dessinée sur la liste des avoirs, alors que F5.8 la dessine sur la fiche d'achat : les boutons de la fiche ouvrent F5.8, « Continuer » de la recherche ouvre N5.3.
- Montants : la liste des achats annonce 9 factures validées (9 548,43 €) en E5.4-liste-achats mais 5 factures (4 211,76 €) sous les fenêtres N5.4 et F5.18 ; la fiche de l'avoir AVF-…000008 vise ACH-…000086, qu'aucune page ne montre en fiche.

## Ce qui a gêné dans le moteur ou la politique

- Les `summary` et les boutons d'affichage sont décidés « affichage » par la règle 5 même quand une page dessinée montre leur état (menu « ⋯ » ouvert, tuile « Archivés ») : une surcharge `elements` est possible pour la tuile, pas pour le résumé (le `<a>` remplaçant `summary` change l'apparence).
- Les tuiles de filtre de la liste des achats (« Dédouanement à compléter », « TVA étrangère à régulariser », « Facture à recevoir ») sont des filtres de liste : rien ne dit quel bouton ouvre les fenêtres N5.4 et N5.6, qui restent donc inatteignables par les liens.
- Les pages de Lyon et de Nantes portent des routes `g:MTR` dans leur menu ; le moteur voit le même compte que Montreuil, donc leurs entrées de menu mènent aux pages de Montreuil.
- `construire.py` accepte `sans_effet` sur un bouton non désactivé dans le dessin (« Retirer le palier » en lecture seule) : à relire.
- Le disque et le verrou `pw.lock` n'ont pas posé de problème.

## W16 (20/12/2026)

Liens des pages nouvelles et des pages à part posés par `outils/w16.py` (entrées marquées `"lot": "W16"`) ; détail dans `../../../RAPPORT-W16.md`.
