# Points à soumettre à l'éditeur (QL1, QL3, QL4, QL6, QL8)

Préparé le 15/12/2026. Les lignes de `regles-proposees.md` prennent chaque fois l'option recommandée (a) ; rien n'est écrit dans les règles. Un point se soumet quand aucune règle ni aucune loi lue ne le tranche : un calcul, un arrondi, ou un choix qui touche une obligation.

## QL6 · Indemnités kilométriques

Lois lues : CGI, annexe IV, art. 6 B ; BOFiP BOI-BAREME-000001 (version du 20/07/2023) ; impots.gouv.fr, « Frais de transport ». Le barème donne une formule par an, pour tous les kilomètres de l'année ; il ne dit pas comment payer trajet par trajet.

1. **Montant d'un trajet et arrondi.**
   - a (recommandée) : B(cumul après) − B(cumul avant), chaque B arrondi au centime ; les trajets d'une année font en tout B(kilomètres de l'année), au centime près, même quand un trajet passe d'une tranche à l'autre.
   - b : kilomètres du trajet × coefficient de la tranche du moment ; plus simple, mais faux au passage d'une tranche (la somme fixe de la tranche 5 001 à 20 000 km n'est jamais payée).
   - c : un seul calcul en fin d'année ; rien n'est remboursé avant.
2. **Ordre du cumul.** a (recommandée) : l'ordre des validations, sous verrou ; b : l'ordre des dates des trajets, qui obligerait à recalculer des trajets déjà validés, ce que les règles refusent (« rien d'enregistré ne se recalcule »).
3. **Majoration de 20 % des véhicules 100 % électriques.** a (recommandée) : sur chaque B, avant l'arrondi ; b : sur le montant du trajet, après l'arrondi (écart possible d'un centime par trajet).
4. **Barème publié en cours d'année.** Le barème de l'année se publie souvent au printemps. a (recommandée) : le dernier barème publié à la date du trajet ; l'état annuel montre l'écart avec le barème de l'année, réglé avec le comptable, sans recalcul ; b : bloquer les trajets jusqu'à la publication ; c : recalculer à la publication, ce que les règles refusent.
5. **Écart après un trajet corrigé.** « Corriger » extourne le trajet et en crée un nouveau ; les trajets validés après lui ne changent pas. a (recommandée) : l'état annuel montre l'écart, sans rien recalculer ; b : PILIQI propose une ligne de régularisation à valider.
6. **Une personne qui a deux comptes dans la même société** (par exemple un compte d'administrateur et un compte de vendeur) a deux cumuls pour le même véhicule, ce qui fait payer trop : a (recommandée) : le cumul suit le compte et le véhicule, l'aide le dit, et les kilomètres saisis hors de PILIQI servent à corriger ; b : un véhicule ne se déclare que sur un compte de la société, ce qu'il faudrait contrôler par l'immatriculation dans la société.
7. **Carte grise exigée pour valider.** a (recommandée) : oui, elle prouve la puissance et que le véhicule est personnel ; b : facultative, au risque d'un barème appliqué à une puissance non prouvée. Aucune loi lue n'exige cette pièce : c'est un choix de preuve.
8. **Compte au crédit.** Les règles mettent toute note de frais en `4216` (`comptabilite.md` l. 47). Pour un dirigeant non salarié, un cabinet passe souvent par `455` (la ligne 100 des données fixes : `455000` pour J. Morel). a (recommandée) : `4216` pour tous, le cabinet reclasse s'il le veut ; b : `455` d'office pour un dirigeant associé, ce qui suppose que PILIQI sache qui est associé.
9. **Entrepreneur individuel pour lui-même.** a (recommandée) : exclu ; ses frais de véhicule sont des frais de son entreprise, au barème ou au réel, choix fait avec son comptable pour l'année ; b : permis, avec le compte de l'exploitant `108` au crédit. C'est un choix de conception, pas une obligation : la loi n'oblige pas PILIQI à calculer ces frais.

## QL3 · Paiement d'un achat

10. **« Noter le paiement » sans écriture.** a (recommandée) : la facture d'achat se dit payée, sans écriture ni lettrage, et la mention se retire tant qu'aucune opération de banque ne l'a confirmée ; l'écriture ne naît que de la banque (`comptabilite.md` l. 94) ; b : écrire tout de suite `401` au débit contre le compte du mode (`5116` virement, `5112` chèque, `530` espèces, `comptabilite.md` l. 42 et 57), au risque de doubler l'écriture que fera l'opération de banque ; c : ne rien permettre sans la banque. La société qui n'importe pas ses relevés voit avec a ses achats payés, sans comptabilité fausse.

## QL8 · Remise de fidélité

Lois lues : CGI, art. 267, II, 1° ; BOI-TVA-BASE-10-10-30 (une remise acquise au client et chiffrée à la vente réduit la base de la TVA).

11. **Qui l'applique.** a (recommandée) : seul un compte qui a « Ventes : accorder des remises et fixer le prix d'un service » ; un vendeur au modèle du vendeur (`referentiels.js` l. 29 : décochée) la voit proposée sans l'appliquer ; b (écartée) : appliquée d'office à tout vendeur, ce qui ferait d'une remise un geste sans l'autorisation des remises.
12. **Seuil en HT ou en TTC.** a (recommandée) : HT, parce que `totaux_clients_jour` est en HT net (`developpement.md` l. 48) et qu'un seuil TTC changerait avec les taux ; b : TTC, plus parlant pour le client, mais il faudrait un total TTC par client.
13. **Départ du cumul.** a (recommandée) : le lendemain de la dernière vente qui a porté une remise de fidélité, à défaut la date d'effet du réglage ; b : l'année civile ; c : les douze derniers mois glissants. Avec b ou c, une remise peut revenir à chaque vente une fois le seuil atteint.

## QL4 · Commande au fournisseur

14. **Fenêtre des ventes de « Proposer depuis le stock bas ».** a (recommandée) : les 28 jours qui finissent la veille, soit quatre semaines entières, lus dans `totaux_produits_jour` ; b : 30 jours ; c : un nombre de jours réglé par l'établissement (le délai de livraison du fournisseur), ce qui ajoute un réglage.

## QL1 · Factures répétées

15. **Période à échoir ou échue.** a (recommandée) : le modèle choisit ; à échoir, la facture se prépare au début de la période (forfait payé d'avance) ; échue, à sa fin au plus tard (CGI, art. 289, I, 3) ; la période s'imprime « du … au … » comme date de la prestation, ce que permet déjà `documents-de-vente.md` l. 39 et 40 (« pour une prestation de plusieurs jours, une période », imprimée quand elle n'est pas le jour de l'émission, art. 242 nonies A de l'annexe II au CGI), sans exiger une période passée ; b : échue seulement, plus simple, mais un abonnement payé d'avance ne pourrait pas se répéter.

## Hors règles : données fixes et maquette (pour décision de Claude, signalés seulement)

- La formule de SAS Mobile Express n'était écrite dans aucune ligne des données fixes ; N24.1 la facture 49,00 € HT par établissement, le prix de la Complète : `donnees-fixes.md` l'écrit, ce qui ouvre QL3, QL4 et QL8.
- F5.9 donne Caisse Pro Solutions pour fournisseur de SD-128 sans aucun achat, et la liste des fournisseurs lui donne « Achats en 2027 0,00 € » : l'écart est déjà dans la maquette ; N5.13 suit F5.9.
- A. Morin, seul vendeur actif de Paris 11e dans `m01.js`, ne s'est jamais connecté (l. 128) : ses refus sur N6.13 à N6.15 sont des états illustratifs, et N19.14 montre K. Benali.
- N. Roux paraît sur N10.4 sans être dans `m01.js` : `donnees-fixes.md` propose une ligne pour le tableau « Comptes que la base n'a pas ».
