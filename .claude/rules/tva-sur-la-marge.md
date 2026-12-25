---
paths:
  - "app/Domain/Facturation/**"
  - "app/Domain/CaisseSecurisee/**"
  - "app/Domain/Achats/**"
  - "tests/Feature/Facturation/**"
  - "tests/Feature/Achats/**"
  - "**/*{Prix,Tva,Taux,Arrondi,Remise,Montant,Bareme,Calcul,Exoneration,Marge,Occasion,DepotVente,Acompte}*"
  - "**/*{Prix,Tva,Taux,Arrondi,Remise,Montant,Bareme,Calcul,Exoneration,Marge,Occasion,DepotVente,Acompte}*/**"
---
# TVA sur la marge

Suite de « Prix et TVA des ventes » (`prix-et-tva.md`), partagée le 19/12/2026 pour rester sous 40 000 caractères : les références à ce thème valent pour les deux fichiers, et ses règles sont de celles-là. Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change, sans la discussion qui l'a amenée.

## Décisions de l'éditeur

- Prix et TVA des ventes, suite :
  - TVA sur la marge (biens d'occasion)
    - Hors franchise en base, se taxent de plein droit sur la marge la revente d'un objet d'occasion acheté à un particulier, à un assujetti qui n'est pas redevable de la TVA ou à un assujetti-revendeur qui a lui-même appliqué la marge, et la vente d'un objet reçu en dépôt-vente.
    - Taux : celui que le bien aurait neuf dans le territoire de l'établissement, pris dans la liste des taux (le taux normal par défaut, 5,5 % pour un livre en métropole), jamais le taux réduit des objets d'art, qui ne vaut pas sur la marge.
    - Base, objet par objet : la marge d'une ligne est son TTC, remise déduite, moins le prix d'achat de l'objet.
      - Le prix d'achat est celui que facture le vendeur ou qu'inscrit le livre de police (pour un objet d'un lot, sa part du prix : voir « Achats et stock »), transport compris s'il est stipulé « franco » ; ni les frais de remise en état (qui portent leur propre TVA, déductible), ni les commissions, ni les frais financiers de l'achat ne s'en déduisent.
      - Une marge négative donne une base nulle et ne réduit la marge d'aucune autre ligne.
      - Un objet dont le prix d'achat n'a aucune pièce justificative se vend au régime général, TVA sur le prix total.
    - Calcul : la ligne se calcule une seule fois, à son enregistrement, sur sa marge.
      - Sa TVA est sa base (sa marge, zéro si elle est négative) × taux ÷ (1 + taux), division exacte, jamais les coefficients arrondis du BOFiP, arrondie une fois au centime le plus proche (un demi-centime exact au centime supérieur) ; son HT est cette base moins cette TVA ; sa part hors marge est son TTC moins cette base.
      - Les lignes sur la marge se totalisent à part, par taux : elles n'entrent ni dans la TVA d'un taux des lignes au régime général, ni dans son ajustement d'un centime.
      - Exemples à 20 % en métropole : acheté 120,00 €, vendu 180,00 € : marge 60,00 €, TVA 10,00 €, HT 50,00 €, hors marge 120,00 € ; acheté 100,00 €, vendu 127,03 € : TVA 4,51 € ; acheté 50,00 €, vendu 40,00 € : TVA 0, hors marge 40,00 €. Un livre acheté 3,00 €, vendu 8,00 € à 5,5 % : TVA 0,26 €. À La Réunion, 120,00 € puis 180,00 € à 8,5 % : TVA 4,70 €.
    - La ligne garde sa marge, son taux, sa TVA, son HT et sa part hors marge. Un objet étant unique (quantité 1), un avoir rend sa ligne entière, ces montants à l'identique, sans les bornes ni le centime d'un retour partiel. Clôture, TVA à payer, CA3 et e-reporting additionnent ces montants enregistrés.
    - Son chiffre d'affaires hors taxe est son TTC moins la TVA de sa marge, soit le HT de sa marge plus sa part hors marge, en centimes, gardé sur la ligne à son enregistrement et rendu à l'identique par un avoir ; il sert aux totaux des ventes, à la marge brute (ce chiffre d'affaires moins le prix d'achat de l'objet, négative quand la marge l'est), au compte de produit et au seuil du rythme de la CA3, jamais la seule marge, comme pour les plafonds de la franchise en base (BOI-TVA-DECLA-40-10-10, § 250) (décision de Claude).
    - Ne se vendent jamais sur la marge, et restent au régime général (voir « Livre de police et objets d'occasion ») : l'objet acheté pour sa matière, métal précieux ou objet qui ne garde que les propriétés de son métal ou de sa pierre, quand un bijou qui garde sa fonction reste un bien d'occasion (BOI-TVA-SECT-90-10, § 60 à 95) ; l'objet rénové ou transformé (§ 20 à 40) ; un bien neuf jamais utilisé n'étant pas non plus un bien d'occasion (§ 15), PILIQI avertit quand un objet est inscrit à cet état (décision de Claude).
    - Hors de France, voir « Territoires et ventes hors de France » : une ligne sur la marge vendue à un client d'un autre pays de l'Union reste une vente en France, taxée sur sa marge (BOI-TVA-SECT-90-60, § 10 et 30) (décision de Claude).
    - Option pour le régime général : la case « TVA sur le prix total » d'une ligne de vente la sort de la marge, opération par opération ; la ligne suit alors le calcul ordinaire, depuis son TTC.
    - Aucun document que voit le client ne montre la TVA ni le HT d'une ligne sur la marge (voir « Documents de vente »).
    - Dépôt-vente : un objet déposé se vend seulement au nom de l'établissement, sur la marge, jamais au nom du déposant à la commission ; sa marge est le prix de vente moins la somme nette due au déposant, connue à la vente, même versée plus tard (vendu 100,00 €, 70,00 € dus : marge 30,00 €, TVA 5,00 €, HT 25,00 €, hors marge 70,00 €).
      - La somme nette due au déposant, montant du contrat ou pourcentage du prix de vente calculé une fois à la vente au centime le plus proche, est le prix d'achat de l'objet, que porte la facture d'achat « Créée par le dépôt-vente » (voir « Livre de police et objets d'occasion » ; BOI-TVA-SECT-90-20-20, § 10 et 200) (décision de Claude).
    - Globalisation : un réglage daté de la société, facultatif, qui prend effet le premier jour d'une période de déclaration.
      - La ligne n'a alors ni marge ni TVA propres.
      - À la clôture de la période, un relevé de la marge globale, document numéroté qui ne change plus, calcule une seule fois, par taux, (ventes TTC de la période − achats de la période − excédent reporté) × taux ÷ (1 + taux), arrondi une fois, la TVA d'un taux que deux territoires partagent se répartissant entre eux selon leurs ventes sur la marge à ce taux, au centime, le reste au plus grand (décision de Claude, option recommandée) ; un résultat négatif donne zéro, et l'excédent d'achats passe à la période suivante.
      - Régularisation annuelle du stock : la variation de la valeur d'achat du stock sur la marge entre le début et la fin de l'année corrige les achats du premier relevé de l'année suivante, une baisse s'y ajoutant, une hausse les réduisant d'autant, sans rien changer à l'excédent reporté ; le relevé de décembre ne la comprend pas (BOI-TVA-SECT-90-20-20, § 320) (décision de Claude, option recommandée).
      - C'est une des exceptions écrites à la règle qui interdit de recalculer la TVA d'un total (voir « Sommes enregistrées »).
      - Le réglage se tient dans les réglages fiscaux de la société (`BelongsToSociete`), en ajout seul, un par date d'effet, par le propriétaire ou l'administrateur qui modifie les réglages fiscaux, au journal d'audit ; il vaut pour tous les objets sur la marge de la société, quand la loi permet aussi de globaliser une partie seulement des ventes, ce que PILIQI n'offre pas (BOI-TVA-SECT-90-20-20, § 240, 250 et 260) (décision de Claude).
      - La période du relevé est celle de la CA3 de la société, le mois ou le trimestre (§ 280 à 310) ; il compte, par taux du bien neuf, les ventes TTC sur la marge de tous les établissements de la société situés dans un territoire de la TVA, les prix d'achat des objets entrés sur la marge dans la période et l'excédent reporté ; la valeur d'achat d'un objet exporté, ou vendu « TVA sur le prix total », se retire des achats, pas celle d'un objet vendu sur sa marge dans l'Union (§ 340 et 370) ; un excédent d'achats ne donne jamais de restitution, même à la cessation (§ 330) ; un relevé par société et par période (`societe_id`, période) (décision de Claude).
      - Le relevé ne se voit que par qui voit la TVA de la société, et la CA3 de sa période le reprend comme une vente sur la marge (voir « Charges et TVA ») ; au dernier jour de la période, sa TVA s'écrit au débit du compte des ventes de marchandises (`707`) et au crédit de `44571` de son territoire et de son taux (décision de Claude, option recommandée) ; le calcul de la régularisation du stock, la sortie de la globalisation et l'e-reporting des ventes globalisées (TMA1) se relisent au lot qui les code (décision de Claude).
    - L'option pour le régime général et la globalisation se codent avec le registre des objets et le dépôt-vente (partie 7 de la base de données) ; d'ici là, PILIQI calcule objet par objet.
