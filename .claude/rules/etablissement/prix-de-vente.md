---
paths:
  - "app/Domain/Catalogue/**/*{PrixDeVente,Arrondi,Bareme}*"
  - "app/Filament/App/**/*{PrixDeVente,Arrondi,Bareme}*"
  - "app/Policies/*{PrixDeVente,Arrondi,Bareme}*"
  - "tests/**/*{PrixDeVente,Arrondi,Bareme}*"
---

# Réglages · Prix de vente

Réglage des prix de vente de l’établissement (route `reglages/prix-de-vente`) : formules d’arrondi et essai, appliqués aux produits suivis en stock, seuil et pourcentage de la remise de fidélité (`commun/calcul-des-ventes`).

## Boutons qui l’ouvrent

- « Prix de vente » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur. Accès : selon les autorisations d’établissement cochées (« Comptes et équipe »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer | E5.9, F5.6, N6.10 | Enregistre le barème, ses paliers avec leurs mots-clés, l’arrondi et la remise de fidélité, à compter de leur date. | `reglages_dates` | `PTV24`, `PTV38`, `CAT83` |

### Sans effet

- Ajouter une ligne
- Retirer la ligne
- Retirer le mot-clé

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E5.9 | `images-module-1d/images-module-05-E5.9-essai-arrondi-au-dessus`, `images-module-1d/images-module-05-E5.9-prix-de-vente`, `images-module-1d/images-module-05-E5.9-prix-de-vente-lecture-seule` | Prix de vente ; Calculer automatiquement le prix de vente ; Bénéfice selon le prix d’achat ; Arrondir le prix de vente ; Formule d’arrondi ; Essayer le barème ; Remise de fidélité |
| F5.6 | `images-module-05/F5.6-formules-d-arrondi` | Prix de vente ; Calculer automatiquement le prix de vente ; Bénéfice selon le prix d’achat ; Arrondir le prix de vente ; Formule d’arrondi ; Essayer le barème |
| N6.10 | `images-module-06/N6.10-prix-vente-etablissement-montreuil-vu-s-haddad-p` | Prix de vente ; Calculer automatiquement le prix de vente ; Bénéfice selon le prix d’achat ; Arrondir le prix de vente ; Formule d’arrondi ; Essayer le barème |

## Boutons qui ouvrent

- « Essayer le barème » (E5.9)

## Tables

- Aucune à elle.

## Lot

- L19

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/calcul-des-ventes`, `commun/lecture-seule-et-fermeture`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Prix et TVA des ventes

- Prix et TVA des ventes (PTV22) :
  - [PTV24] Arrondi du prix de vente
    - [PTV25] Le barème de l'établissement (Paramètres, « Prix de vente ») peut ramener ce prix à un prix rond, selon la formule que l'établissement choisit quand il coche « Arrondir le prix de vente », décochée au départ : un prix en 9 (la dizaine d'euros la plus proche, moins 1 €), l'euro le plus proche ou le multiple de 5 € le plus proche.
    - [PTV26] La formule se calcule sur le prix exact (le prix d'achat au dix-millième plus le bénéfice, fois 1 + le taux de TVA que porte la vente du produit : 0 % en franchise en base, au remboursement forfaitaire agricole, en activité exonérée et hors des territoires de la TVA, jamais le taux que sa fiche garde caché), jamais sur le prix déjà arrondi au centime ; le milieu monte (décision de Claude, option recommandée).
    - [PTV27] Ces trois formules restent celles du nouveau PILIQI ; le bouton « Essayer le barème » montre le prix obtenu avant tout enregistrement, sans rien écrire.
    - [PTV28] Quand la formule donnerait 0 € ou moins (prix exact sous 5,00 € pour un prix en 9, sous 2,50 € pour le multiple de 5 €, sous 0,50 € pour l'euro), et quand « Arrondir le prix de vente » n'est pas coché, le prix de vente est le prix exact arrondi au centime le plus proche, un demi-centime exact au centime supérieur ; le seuil de revente à perte s'applique ensuite (décision de Claude, option recommandée).
    - [PTV29] Après un achat validé, un produit dont le barème donnerait un autre prix de vente porte la puce « Prix à revoir », que la liste des produits filtre ; rien ne change sans geste : « Appliquer le prix du barème », sur la fiche, par qui modifie le prix, inscrit au journal d'audit, l'enregistre et ôte la puce, que la saisie d'un prix ôte aussi (décision de Claude, option recommandée).
    - [PTV30] Le prix d'achat du barème est le coût d'entrée unitaire de la dernière ligne d'achat validée du produit, ou, sans achat validé, le coût saisi à son inventaire d'ouverture, TVA non récupérable comprise, jamais le coût moyen (voir « Achats et stock ») : qui ne peut pas déduire la TVA de ses achats vend sans TVA, et rien ne compte deux fois (décision de Claude, option recommandée).
    - [PTV31] Seuil de revente à perte (Code de commerce, L. 442-5) (décision de Claude) :
      - [PTV32] le seuil d'un produit suivi en stock est le coût d'entrée unitaire de sa dernière ligne d'achat validée, TVA non récupérable comprise, ou, sans achat validé, le coût saisi à son inventaire d'ouverture, × (1 + le taux de TVA que porte sa vente, 0 % sans TVA), arrondi au centime supérieur ; un objet d'occasion vendu sur la marge a pour seuil son prix d'achat (voir « Livre de police et objets d'occasion », « Le régime de revente ») ;
      - [PTV33] pour un produit coché « Denrée alimentaire ou aliment pour animaux de compagnie revendu en l'état au consommateur » (jamais des fruits et légumes frais ni des bananes), ce seuil est multiplié par 1,10, puis arrondi de nouveau au centime supérieur, coefficient daté, jusqu'au 15/04/2028 ;
      - [PTV34] le barème ne donne jamais un prix sous le seuil : quand sa formule y tombe, il prend le cran suivant de la même formule (l'euro suivant, le multiple de 5 € suivant, le prix en 9 de la dizaine suivante) jusqu'à ne plus y être ; sans « Arrondir », ou quand la formule donnerait 0 € ou moins (ci-dessus, « Quand la formule donnerait 0 € »), un prix sous le seuil devient le seuil ; « Essayer le barème » le montre avec « Arrondi au-dessus : le prix le plus proche serait sous votre prix d'achat. » (18,7497 € HT à 20 %, sans bénéfice : prix exact 22,49964 €, seuil 22,50 € ; 23,00 € à l'euro, 25,00 € au multiple de 5 €, 29,00 € en 9) (décision de Claude, option recommandée) ;
      - [PTV35] sur la fiche, un prix saisi sous le seuil s'enregistre après l'avertissement « Ce prix est sous votre prix d'achat : la revente à perte est interdite, sauf exceptions (fin de série, cessation d'activité…). », inscrit au journal d'audit ; PILIQI ne refuse pas, la loi ayant des exceptions qu'il ne voit pas ;
      - [PTV36] à la vente, une remise qui met une ligne d'un produit suivi en stock sous son seuil avertit, sans refuser : « Ce prix est sous votre prix d'achat. » ; la vente passe et l'avertissement donné s'inscrit au journal d'audit ; qui ne voit pas la valeur du stock ne voit jamais le coût, seulement l'avertissement (décision de Claude, option recommandée) ;
      - [PTV37] un produit coché « Prix imposé (livre) » n'est jamais tarifé par le barème : son prix de vente se saisit sur la ligne d'achat qui le crée, puis sur sa fiche (voir « Société et établissements », « Limites connues »).
    - [PTV38] Le bénéfice du barème se règle par paliers, dans les paramètres « Prix de vente » de l'établissement : chaque palier donne un bénéfice en euros HT à tout prix d'achat du barème strictement inférieur à sa borne ; le barème arrive rempli d'exemples, et l'établissement modifie, ajoute et supprime autant de paliers qu'il veut ; chaque palier a, à droite de sa ligne, un champ « Mots-clés » facultatif : vide, le palier vaut pour tous les produits ; rempli, il passe d'abord, pour les seuls produits dont le nom contient un de ses mots (décision de l'éditeur) ; un palier à mots-clés vaut de 0 € à sa borne : entre ceux dont un mot est dans le nom, la plus petite borne au-dessus du prix d'achat l'emporte, puis le premier de la liste ; quand aucun ne convient, les paliers sans mot s'appliquent ; un mot-clé se cherche par mots entiers dans le nom du produit, sans tenir compte des majuscules, des accents ni d'un « s » ou d'un « x » final, et peut compter plusieurs mots qui se suivent (« carte SIM ») ; il a de 2 à 60 caractères, vingt au plus par palier, et le même mot sur deux paliers de même borne se refuse : « Le mot « X » est déjà sur une autre ligne pour ces prix d'achat. » ; « Essayer le barème » demande aussi le nom du produit et montre le mot-clé trouvé (décision de Claude, option recommandée) ; un bénéfice au-delà du dernier palier est facultatif : sans lui, le prix de vente d'un article plus cher se saisit à la main ; il ne s'applique que si « Calculer automatiquement le prix de vente » est coché ; ses montants se saisissent au centime, et le réglage est daté, en ajout seul, donnée de l'établissement ; le prix exact vaut (prix d'achat + bénéfice) × (1 + taux de TVA de la vente), calculé en décimales exactes et jamais arrondi avant la formule (décision de Claude, option recommandée).

### Lois à relire avant leur lot · [LOI58] L19 · Inventaire d'ouverture et prix de vente

- [LOI60] **S022** (source non officielle) · Code de commerce, L. 442-5 (Légifrance), lois n° 2023-221 du 30/03/2023 et n° 2025-337 du 14/04/2025 (JO) : seuil de revente à perte, coefficient de 1,10 des denrées alimentaires et des aliments pour animaux de compagnie jusqu'au 15/04/2028, fruits et légumes frais exclus ; seuil légal minoré des autres avantages financiers, que PILIQI ne voit pas. Règle : « Prix et TVA des ventes », « Seuil de revente à perte (Code de commerce ».
