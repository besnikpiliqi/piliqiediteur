---
paths:
  - "app/Domain/Facturation/**"
  - "app/Domain/CaisseSecurisee/**"
  - "app/Domain/Achats/**"
  - "tests/Feature/Facturation/**"
  - "tests/Feature/Achats/**"
  - "**/*{Prix,Tva,Taux,Arrondi,Remise,Montant,Bareme,Calcul,Exoneration,Detaxe,Export,Vies,Nature}*"
  - "**/*{Prix,Tva,Taux,Arrondi,Remise,Montant,Bareme,Calcul,Exoneration,Detaxe,Export,Vies,Nature}*/**"
---
# Prix et TVA des ventes, ventes hors de France

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Façon de travailler

- Lois fiscales : tout code de fiscalité, de finances ou de TVA suit les lois en vigueur, cherchées sur Internet (Légifrance, BOFiP, impots.gouv.fr), avec la source citée dans le plan.
  - Une loi à venir déjà publiée s'applique d'elle-même à sa date (table datée).

## Décisions de l'éditeur

- Prix et TVA des ventes : seul le prix de vente TTC est un prix arrondi, une seule fois, quand la facture d'achat ou l'inventaire d'ouverture enregistre le produit.
  - Arrondi du prix de vente
    - Le barème de l'établissement (Paramètres, « Prix de vente ») peut ramener ce prix à un prix rond, selon la formule que l'établissement choisit quand il coche « Arrondir le prix de vente », décochée au départ : un prix en 9 (la dizaine d'euros la plus proche, moins 1 €), l'euro le plus proche ou le multiple de 5 € le plus proche.
    - La formule se calcule sur le prix exact (le prix d'achat au dix-millième plus le bénéfice, fois 1 + TVA), jamais sur le prix déjà arrondi au centime ; le milieu monte.
    - Ces trois formules restent celles du nouveau PILIQI (décision du 07/12/2026) ; le bouton « Essayer le barème » montre le prix obtenu avant tout enregistrement, sans rien écrire.
    - Un prix qui deviendrait 0 € (pour un prix en 9, un prix sous 5 €) reste tel quel.
  - Taux de TVA
    - Le taux de TVA se saisit librement, 20 % par défaut (8,5 % pour un établissement dont le territoire est la Guadeloupe, la Martinique ou La Réunion).
    - Une ligne de produit prend le taux de sa fiche.
  - Remises et prix dérogatoires
    - Accorder une remise, fixer le prix d'un service (son prix de référence au catalogue comme celui d'une ligne) et fixer le prix d'une ligne de produit différent de sa fiche exigent l'autorisation « accorder des remises et fixer le prix d'un service ».
    - Les responsables de l'établissement et le propriétaire l'ont toujours (le propriétaire, qui ne vend pas, pour le prix de référence d'un service et les lignes d'un devis).
    - Elle est précochée pour les administrateurs, pour qui elle ne vaut sur une ligne de ticket ou de facture que si le propriétaire leur a aussi coché la vente.
    - Elle n'est jamais précochée pour les vendeurs et les observateurs, à qui le propriétaire ou un responsable de l'établissement peut la cocher ; un cabinet lié ne l'a jamais.
    - Changer le produit, la quantité ou le prix d'une ligne qui porte une remise ou un prix dérogatoire exige la même autorisation.
    - Sans elle, une ligne de produit prend le PU TTC de sa fiche, une ligne de service le prix de référence de sa fiche, et un service sans prix de référence ne se vend pas.
  - Calcul d'une vente
    - Toute vente, à un particulier comme à un professionnel, ticket, facture, avoir ou devis, se calcule une seule fois, à son enregistrement, depuis les prix TTC, ligne par ligne.
    - Le TTC de chaque ligne est quantité × PU TTC, remise déduite, la remise arrondie une fois au centime ; le TTC payé est la somme des lignes.
    - La TVA de chaque ligne est son TTC × taux ÷ (1 + taux), arrondie une fois au centime le plus proche (un demi-centime exact s'arrondit au centime supérieur) ; son HT est son TTC moins cette TVA : chaque ligne retombe pile sur son TTC.
    - Pour chaque taux, la TVA du taux est celle du TTC de ses lignes, arrondie de même, et non son TTC moins son HT arrondi : un article seul à 9,99 € fait 8,32 € HT, comme son PU HT affiché.
    - Quand la somme des TVA des lignes d'un taux s'écarte de celle du taux, l'écart se corrige d'un centime par ligne au plus, sur autant de lignes qu'il faut.
      - Une somme trop haute retire un centime de TVA (un centime de HT en plus) à la ligne dont la TVA arrondie dépasse le plus sa TVA exacte.
      - Une somme trop basse en ajoute un à celle dont la TVA arrondie est la plus en dessous.
      - À égalité, la ligne au plus gros TTC, puis la première dans l'ordre du document.
    - La TVA de chaque taux s'écarte ainsi de sa base HT × le taux d'un demi-centime × (1 + taux) au plus, 0,6 centime à 20 % (8,32 € HT × 20 % = 1,664 € pour 1,67 € de TVA).
    - Exemples : 9,99 € TTC à 20 % font 1,67 € de TVA et 8,32 € HT ; 100 × 10,00 € font 166,67 € de TVA et 833,33 € HT ; un même document de 50,00 € TTC à 20 % fait 41,67 € HT et 8,33 € de TVA, en une ligne de 2 × 25,00 € comme en deux lignes de 25,00 € de deux articles différents.
    - Un même panier a les mêmes montants pour tout client.
    - Deux lignes de produits ou de services différents, ou du même service sans prix de référence à deux prix, peuvent recevoir une TVA qui s'écarte d'un centime de celle de leur prix seul (deux lignes de 25,00 € de deux articles différents : 20,84 € HT et 4,16 € de TVA, puis 20,83 € et 4,17 €).
  - PU HT enregistré
    - Le PU HT d'une ligne est son PU TTC ÷ (1 + le taux compris dans ce prix), enregistré avec au plus six décimales.
    - La quantité × le PU HT, remise déduite, s'écarte du HT de la ligne de moins de deux centimes, jusqu'à 10 000 articles, même sur une ligne qui reçoit le centime d'ajustement ; une ligne d'avoir ne reçoit le centime d'un avoir que s'il l'y garde.
    - Il reste celui de la facture électronique.
  - PU HT affiché
    - Partout où PILIQI le montre (fiches des produits et des services, caisse, lignes des formulaires de vente, où il ne se saisit jamais, fiches et listes, PDF des factures, avoirs, devis et ventes sans TVA française, page publique du devis, aides et messages), le PU HT d'une vente est celui d'un article, calculé comme la ligne d'un seul article, par une seule fonction du domaine, jamais tel qu'il est enregistré.
    - Il vaut son PU TTC moins la TVA d'un article, cette TVA étant le PU TTC × taux ÷ (1 + taux) arrondie une fois au centime le plus proche, un demi-centime exact au centime supérieur (9,99 € TTC à 20 % : TVA 1,67 €, PU HT 8,32 € ; 10,00 € : 8,33 € ; 0,99 € : 0,82 €).
    - Seul le PDF d'un document qui montre le PU HT écrit aussi en petit, sous chaque article, son « PU HT exact » enregistré, avec ses six décimales, celui de la facture électronique (modèle M6-b).
    - Tout autre prix unitaire de vente montré en lecture s'affiche arrondi au centime le plus proche, un demi-centime exact au centime supérieur ; aucun montant ne se calcule sur un prix affiché ; seul un champ où un prix se saisit le montre tel qu'il est enregistré.
    - La note de calcul imprimée sous les lignes dit que, pour chaque ligne, la TVA est le TTC × taux ÷ (1 + taux), arrondie une fois au centime, et le HT le TTC moins cette TVA, un centime pouvant être ajusté sur une ligne pour que la TVA de chaque taux soit celle de son TTC total, calculée de même, sans jamais promettre qu'elle égale sa base HT × le taux.
    - Partout où elle accompagne un PU HT (la fiche de toute vente, le PDF d'un document qui le montre), elle ajoute que ce prix est celui d'un article et que la quantité × ce prix peut différer de quelques centimes du total HT de la ligne, calculé sur toute la quantité, et, dans son PDF, que le PU HT exact écrit sous chaque article est celui de la facture électronique.
  - Retours et avoirs
    - Un retour rend, pour tous les articles d'une ligne rendus jusqu'ici, le même calcul sur leur TTC (sa TVA arrondie une fois, son HT le TTC moins cette TVA), sans jamais dépasser le HT ni la TVA de la ligne, moins ce que les retours précédents ont rendu.
    - Le retour de toute la ligne rend exactement ses montants ; un avoir qui rend toute la facture en rend exactement les montants.
    - Dans un avoir, la TVA de chaque taux se ramène vers celle de son TTC, d'un centime par ligne au plus, seulement sur une ligne rendue en partie et seulement si ce centime ne fait sortir ni la ligne de l'avoir ni ce qui reste de la ligne d'origine de leurs bornes, ni ne les en éloigne.
    - Bornes : ce qui reste garde une TVA à un centime au plus de celle de son TTC, et l'une et l'autre un HT à moins de deux centimes de leur quantité × le PU HT, remise déduite.
    - L'avoir qui solde une ligne, comme celui qui la rend en entier, en rend donc une TVA à un centime au plus de celle de son TTC.
    - Faute d'assez de lignes rendues en partie qui puissent recevoir un centime (un avoir qui ne rend que des lignes entières, par exemple), l'avoir garde les montants de ses lignes, leurs écarts s'additionnent, et la TVA d'un taux peut s'écarter de plusieurs centimes de celle de son TTC (9 articles différents à 25,00 € TTC à 20 %, dont les trois premiers ont reçu le centime à la vente, rendus en entier : 62,52 € HT et 12,48 € de TVA pour 75,00 €, dont la TVA est 12,50 €).
  - Ventes exonérées et franchise
    - Une vente exonérée (export, livraison vers un DOM, livraison intracommunautaire) se paie au prix hors taxe, calculé de la même façon, sans TVA.
    - Un établissement en franchise en base vend à 0 % au même prix TTC, avec la mention « TVA non applicable, art. 293 B du CGI ».
  - Achats
    - Un achat garde les montants qu'écrit la facture du fournisseur, seule TVA déductible : son PU HT s'enregistre avec au plus six décimales et s'affiche tel qu'il est enregistré, comme le coût unitaire d'un inventaire d'ouverture.
    - PILIQI propose le HT de chaque ligne (quantité × PU HT, remise déduite, arrondi une fois) et la TVA de chaque taux (total HT du taux × taux, arrondi une fois) ; la personne les remplace par ceux de la facture.
    - PILIQI accepte ces montants sans rien demander jusqu'à 0,02 € d'écart par ligne pour le HT et 1 centime par ligne du taux pour la TVA.
    - Au-delà, une confirmation, inscrite au journal d'audit, marque le document « TVA à vérifier », marque visible de tous ceux qui voient les achats.
    - La TVA du taux se répartit sur ses lignes par cumul, l'écart avec le calcul de PILIQI au prorata de leur HT.
    - Un avoir fournisseur garde de même les montants de la note d'avoir du fournisseur, qui prime : PILIQI propose, pour tous les articles d'une ligne retournés jusqu'ici, la TVA de leur HT moins ce que les retours précédents ont rendu, avec les mêmes tolérances, sans jamais rendre plus que la TVA restante du taux sur la facture d'achat.
  - Sommes enregistrées
    - Ensuite plus rien ne s'arrondit ni ne se recalcule : les documents affichent les montants tels qu'ils sont enregistrés.
    - Une clôture, un relevé, un tableau de bord ou une déclaration additionne les montants enregistrés de ses documents, sans jamais recalculer la TVA d'un total ; cette somme peut donc s'écarter de « TTC ÷ (1 + taux) » d'au plus un demi-centime par document et par taux (deux tickets de 25,00 € font 41,66 € HT et 8,34 € de TVA).
    - Les montants se calculent en centimes entiers, et aucun total ne s'obtient par une somme que la base de données ferait sur une colonne décimale.

- Ventes hors de France : dans une société de services, qui n'a pas d'articles, seules les natures qui ne portent pas sur des biens sont proposées et acceptées, et ni preuve d'export ou de livraison ni bordereau de détaxe n'y existe.
  - Natures d'opération
    - La nature d'opération de la facture (vente en France, export hors UE expédié par l'établissement, livraison vers un DOM, livraison intracommunautaire à un professionnel, prestation à un professionnel de l'UE en autoliquidation, prestation à un professionnel hors UE) n'exonère que si toutes ses conditions sont réunies, dont un n° de TVA de l'UE valide sur VIES le jour même, consultation conservée.
    - Sinon la vente reste à la TVA française.
  - Preuves d'export et de livraison
    - Les références des preuves d'export et de livraison sont enregistrées sur la facture, et celles qui manquent sont rappelées.
    - Une vente hors de l'Union européenne sans sa preuve de douane (MRN ou CN23) est en orange dans l'« À faire » jusqu'au 30e jour après la date de la facture, puis en rouge à partir du 31e, en jours du calendrier de l'établissement ; c'est un rappel interne, qu'aucun délai légal n'impose.
    - Sans preuve de sortie 150 jours après la vente, une vente exonérée se régularise par un avoir sans retour en stock et une facture à la TVA française au même prix TTC, sauf si le client accepte de payer la TVA en plus.
    - Noter ces preuves, comme le n° du bordereau de détaxe, exige l'autorisation « noter les preuves d'exonération et les bordereaux de détaxe ».
    - Le propriétaire et les responsables de l'établissement l'ont toujours ; elle est précochée pour les vendeurs et les administrateurs, jamais pour les observateurs, à qui le propriétaire ou un responsable de l'établissement peut la cocher ; un cabinet lié ne l'a jamais.
  - Détaxe
    - Le ticket reste à la TVA française ; on note le n° du bordereau.
    - La TVA n'est régularisée qu'après le visa, dont la date se note sur la fiche du ticket par qui note les bordereaux, une fois par bordereau, inscrite au journal d'audit.
    - Jusque-là, le ticket attend son visa dans l'« À faire ».
