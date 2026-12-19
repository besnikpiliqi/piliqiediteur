# Données fixes proposées par l'étude W

Lignes à ajouter à la fin de `EC/donnees-fixes-des-images.md` (194 lignes au 15/12/2026). Aucune ligne existante ne se réécrit. Les lignes n'ont pas de numéro : Claude les numérotera. Chaque ligne dit ce qu'elle complète ou précise.

- **W1** · Formule de chaque société montrée (étude W ; QM143, décision de Claude, option recommandée ; complète la l. 188 sans la réécrire ; `abonnements.md` l. 26, l. 31, l. 41 et l. 42) :
  - Dans la **Complète** (49,00 € HT par établissement et par mois, sans limite de factures) :
    - SAS Mobile Express (l. 188) ;
    - SAS Atelier Morel (N24.1-abonnement-resiliee, N24.1-abonnement-suspendue-* et N24.5) ; sa date de validation est l'objet de QM152, et cette ligne n'en fixe aucune ;
    - SAS Maison Ferrand (E24.5) ;
    - SARL Troc Multimédia (E24.10 : 29,40 € TTC = 24,50 € HT, soit la moitié d'un mois de la Complète, 4 900 ÷ 2 = 2 450 centimes) ;
    - SAS Brasserie du Quai : la Légère s'applique sans choix depuis son inscription du 03/12/2027 à 09:41. Le même jour, pendant ses premières étapes, É. Garnier choisit la Complète (N24.11 ; N24.10-fenetre-choisir-la-formule-avant-la-validation la montre cliquée, pas encore validée). La société est validée le 06/12/2027 dans la Complète (l. 162 ; E24.1) ;
    - Cabinet Exemple : sa ligne « Espace du cabinet » est au prix d'un établissement de sa formule, 49,00 € HT, sans supplément (N24.1-abonnement-cabinet*).
  - Dans la **Légère**, puis l'**Étendue** : SARL Hôtel des Tilleuls (ligne W2), dans la Légère sans choix de sa validation jusqu'au 02/12/2027, dans l'Étendue à partir du 03/12/2027.
  - Aucune image ne montre la formule de SAS Lebrun Mobile, de Dr A. K. ni de L. Marchand : elle n'est pas fixée ici.
  - Le prix reste marqué « Prix fictif » jusqu'à l'accord écrit de l'éditeur (`abonnements.md` l. 15, Q24.1).

- **W1b** · Échéance des autres achats de Montreuil montrés par la fiche d'achat (étude W ; QM153 et QM154, décisions de Claude, options recommandées ; `prix-et-tva-des-achats.md` l. 22 et `achats-et-stock.md` l. 28 ; précise la l. 178 sans la réécrire) :
  - ACH-MTR-2027-000089 (Reconditionneur Atlantique, n° F63759 du 22/11/2027, en France, 2 143,97 € TTC, sans avoir fournisseur ; E5.6-fiche-achat-frais et F20b.3) a pour échéance le 15/12/2027. Il n'est pas payé au 03/12/2027 : son restant à payer est son TTC, 2 143,97 €.
  - Les 3 914,20 € d'achats de la semaine du 13/12 au 19/12/2027 (l. 178) sont donc 864,76 € de ACH-MTR-2027-000088, 2 143,97 € de ACH-MTR-2027-000089 et 905,47 € d'autres achats, qu'aucune image ne nomme. Aucun total de la l. 178 ne change.
  - ACH-MTR-2027-000092 (Distrimobile France, bon de livraison BL-4471, facture à recevoir ; E5.6-fiche-achat-a-recevoir et E5.6-joindre-la-facture) n'a ni échéance ni restant à payer, et n'est pas un achat à payer, tant que sa facture n'est pas jointe (QM154).

- **W2** · Abonnement de SARL Hôtel des Tilleuls (étude W ; QM141, décision de Claude, option recommandée ; `abonnements.md` l. 26 à l. 31, l. 54 et l. 55) :
  - **Société et compte** :
    - validée le 06/02/2027 (`m01.js` l. 58 : 300 jours avant l'ancrage du 03/12/2027) ;
    - un seul établissement, Hôtel des Tilleuls (HTL, Métropole, TVA 20 %, `m01.js` l. 94), ouvert tous les jours ;
    - S. Renaud, propriétaire, est le seul compte qui lit l'abonnement, à l'adresse s.renaud@hotel-des-tilleuls.example (`m01.js` l. 118). La société n'a pas d'administrateur de tous les établissements : les alertes de la limite ne vont qu'à lui (`abonnements.md` l. 30) ;
    - l'en-tête de son espace montre « SR », « S. Renaud », « Propriétaire · SARL Hôtel des Tilleuls », « HO » et « HOTEL DES TILLEULS » (l. 156), et « SIREN 002 233 443 » ;
    - adresse : 3 place des Tilleuls, 21200 Beaune ; n° de TVA FR66 002 233 443, dont la clé vaut (12 + 3 × (2 233 443 mod 97)) mod 97 = 66.
  - **Paiement** :
    - prélèvement SEPA, IBAN ••••2718, mandat (RUM) PLQ-HT-000436, signé le 06/02/2027 ;
    - conditions acceptées : la version du 15/12/2026.
  - **Factures de PILIQI**, série P8T3LQ6V2HZD9K4W (aucune autre société ne l'a), une par mois, sans aucun avoir :
    - -000001 du 01/03/2027 : février, 23 jours sur 28, 12,32 € HT (1 500 × 23 ÷ 28 = 1 232,14, arrondi à 1 232 centimes), TVA 2,46 €, 14,78 € TTC ;
    - -000002 à -000009, du 01/04/2027 au 01/11/2027 : de mars à octobre, chaque mois sous la limite, 15,00 € HT, 3,00 € de TVA, 18,00 € TTC, chacune payée le 15 de son mois d'émission. -000009, du 01/11/2027, porte octobre : 46 factures, payée le 15/11/2027 ;
    - -000010 du 01/12/2027 : novembre, 80 factures FAC-HTL-2027, dont 30 au-delà de la limite. 15,00 + 30 × 0,20 = 21,00 € HT, TVA 4,20 €, 25,20 € TTC. Le plafond de 29,00 € HT, le prix de l'Étendue, n'est pas atteint. Prélèvement prévu le 15/12/2027 ;
    - -000011 du 01/01/2028 : décembre, deux formules (ligne W4).
  - **Décembre 2027** : 5 factures FAC-HTL-2027 émises les 01/12 et 02/12, dans la Légère.
  - Ces données ne servent qu'aux écrans de la partie 24 et aux e-mails EM24.13 à EM24.15. Aucun écran de l'établissement HTL ne montre l'abonnement (`abonnements.md` l. 48).

- **W3** · Trésorerie à venir de SAS Mobile Express (étude W ; QM147, décision de Claude, option recommandée ; précise la l. 178 sans la réécrire) :
  - Le solde bancaire du relevé du 02/12/2027 est de 198 490,13 €, comme sur N10.5 et les dix autres pages qui l'écrivent au centime. Il n'est pas de « 198 490,00 € » : E10.4 l'arrondit à « 198 490 € ».
  - Le départ est donc de 201 774,13 € (198 490,13 + 3 284,00 de caisses).
  - Les soldes en fin de semaine sont de 199 871,53 € ; 196 841,53 € ; 191 967,33 € ; 181 044,60 € ; 180 037,60 €, puis le même jusqu'à la semaine du 21/02 au 27/02/2028.
  - Les sorties de la semaine du 13/12 au 19/12/2027 sont de 6 854,20 € (3 914,20 d'achats + 2 940,00 de CFE).
  - Les entrées et les autres sorties restent celles de la l. 178.

- **W4** · États illustratifs de la limite de la Légère de SARL Hôtel des Tilleuls (étude W ; QM142, décision de Claude, option recommandée ; `abonnements.md` l. 28, l. 30, l. 31 et l. 55 ; complète la l. 162 sans la réécrire). Toutes ces dates sont à inscrire au registre des dates du contrôle `dates` :
  - **19/11/2027** : 40e facture du mois de HTL, soit 80 % de 50. Pages : N24.1-abonnement-limite-proche, l'e-mail EM24.13-email-limite-proche et la première ligne de N24.12. Montant prévu : 15,00 € HT, 3,00 € de TVA, 18,00 € TTC.
  - **24/11/2027** : 50e facture, la limite. Elle donne la deuxième ligne de N24.12. Aucun e-mail n'est dessiné pour ce seuil.
  - **25/11/2027** : 51e facture, la première au-delà. Pages : N24.1-abonnement-au-dela-de-la-limite, EM24.14-email-limite-depassee et la troisième ligne de N24.12. Montant prévu : 15,20 € HT, 3,04 € de TVA, 18,24 € TTC.
  - **03/12/2027 à 10:20** : S. Renaud passe à l'Étendue, la double authentification redemandée. N24.10-fenetre-changer-de-formule-monter montre la fenêtre juste avant ; EM24.15-email-formule-changee part le jour même. Le 03/12/2027 compte à l'Étendue.
  - **01/01/2028** : facture P8T3LQ6V2HZD9K4W-000011 (N24.6-facture-de-piliqi-deux-formules-dans-le-mois) :
    - décembre : 2 jours à la Légère et 29 jours à l'Étendue, (1 500 × 2 + 2 900 × 29) ÷ 31 = 2 809,68, arrondi à 28,10 € HT ;
    - TVA 5,62 €, 33,72 € TTC ;
    - aucun supplément : décembre reste sous les limites ;
    - prélèvement prévu le 15/01/2028.

- **W5** · Changement de formule illustratif de SAS Mobile Express (étude W ; `abonnements.md` l. 31, l. 32 et l. 35) :
  - Le 03/12/2027, S. Haddad programme le passage de la Complète à l'Étendue à la fin du 31/12/2027 (N24.10-fenetre-changer-de-formule-descendre, pas encore validée).
  - N24.1-abonnement-changement-de-formule-a-venir montre la page « Abonnement » une fois le changement programmé :
    - décembre reste à la Complète, et la facture du 01/01/2028 garde son montant prévu, 278,57 € TTC ;
    - le paiement des factures par un lien avec Stripe se coupe le 01/01/2028, mais les liens déjà envoyés restent payables (l. 170) ;
    - les semaines à venir de la « Trésorerie », les quantités proposées et la remise de fidélité restent dans l'Étendue.
  - Aucune autre image ne suit ce changement : toutes gardent SAS Mobile Express dans la Complète (l. 188).

- **W6** · Autres états illustratifs des écrans des fonctions QL (étude W ; complète les l. 175 à 189 sans les réécrire) :
  - **N5.13-proposer-depuis-le-stock-bas-formule-legere** : la nouvelle commande de Montreuil telle qu'elle serait si SAS Mobile Express était dans la Simple ou l'Essentielle. Le lien « Proposer depuis le stock bas » n'y est pas, et aucune phrase ne le remplace (QM140, `abonnements-formules.md` l. 24, l. 36 et l. 42). L'état ne change pas la formule de la société, la Complète (l. 188).
  - **N19.14-choix-de-la-declinaison-a-la-caisse-refus-sans-stock** : à Paris 11e, la déclinaison Bleu de « Coque cuir iPhone 15 » est vue après la vente de ses 3 unités, que montre seulement cet état : « Plus de stock pour cette déclinaison dans l'établissement. » Le stock de la l. 177 (Noir 6, Marron 4, Bleu 3) reste celui de toute autre image.
  - **N24.10-fenetre-choisir-la-formule-avant-la-validation** et **N24.11** : SAS Brasserie du Quai le 03/12/2027, pendant ses premières étapes (ligne W1).
  - **N6.16-remise-de-fidelite-proposee-vendeur** : R. Diallo, vendeur de Montreuil (`m01.js` l. 129), encaisse Lucas Bernard. Il n'a pas l'autorisation d'accorder des remises : la remise de fidélité lui est seulement signalée (`prix-et-tva.md` l. 65).
  - **N10.9-mes-vehicules** : il se dessine depuis `images-module-2/P9-profil-membre` (profil d'un membre d'un établissement), avec l'en-tête et le menu de N. Roux (l. 189). Son profil dit « Vendeur · Montreuil · Croix-de-Chavaux », son identifiant de connexion est 61 847 302 (vérifié libre le 15/12/2026 dans `m01.js` et dans toutes les pages), et sa dernière connexion est le 03/12/2027 à 18:05, juste avant le dépôt de son trajet à 18:10 (l. 182). La page à part de P15 (C. Ferrand, propriétaire de SAS Maison Ferrand) reçoit seulement la carte « Mes véhicules » vide.
  - **N19.14-choix-de-la-declinaison-a-la-caisse** : la caisse de K. Benali à Paris 11e n'a aucune vente en attente (« En attente (0) ») ; les deux ventes en attente de E6.1-caisse-remise-et-attente sont celles de Montreuil et y restent.

- Note du 19/12/2026 : la ligne W3 est reprise dans la ligne K23 du plan des caisses (etude-caisses/donnees-fixes-proposees.md), qui donne aussi les soldes des semaines suivantes ; seule K23 s’écrit dans donnees-fixes-des-images.md.
