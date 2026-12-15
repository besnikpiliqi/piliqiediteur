import sys
D='/tmp/claude-0/s/776445562285/scratchpad/comparaison/logiciels/regles/'
def rep(path, pairs):
    s=open(D+path).read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: sys.exit(f'{path}: {n} fois : {a[:80]}')
        s=s.replace(a,b)
    open(D+path,'w').write(s)
E=[
("Préparé le 15/12/2026. Rien n'est dessiné", "Préparé le 15/12/2026, corrigé le même jour d'après la relecture (`revue.md`). Rien n'est dessiné"),
("Les numéros de lignes des règles nouvelles sont ceux qu'elles auront une fois collées (`regles-proposees.md`) ; les autres sont ceux du commit 7fa07931.",
 "Les numéros de lignes des règles sont ceux du commit 72d0745e, où les règles QL relues sont collées (commit 7ce99960) ; QL16 est retiré (`revue.md`, L28 ; `abonnements.md` l. 34)."),
("rempli : le modèle de SAS Nettoyage Pro Est, rythme mensuel, le 3, à échoir, sans fin, 94,80 € TTC, ses factures (FAC-PAR-2027-000303) ;",
 "rempli : le modèle de SAS Nettoyage Pro Est, rythme mensuel, le 3, à échoir (la période commence à la date prévue, imprimée « du 03/11/2027 au 02/12/2027 » sur sa première facture), sans fin, 94,80 € TTC, ses factures (FAC-PAR-2027-000303), boutons « Suspendre » et « Arrêter », aucun « Supprimer » ;"),
("`hebergement-chantiers-location.md` l. 114 (précédent de « À émettre ») ;",
 "`hebergement-chantiers-location.md` l. 114 (précédent de « À émettre ») ; `outillage.md` l. 64 (tâches du calendrier, toutes les heures) ;"),
("rempli : départ 201 774,00 €, treize semaines du 29/11/2027 au 27/02/2028, solde de 180 037,47 € en fin de période ;",
 "rempli : départ 201 774,00 € (dernier relevé de chaque compte et espèces des caisses, aucune remise de carte), treize semaines du lundi au dimanche, du 29/11/2027 au 27/02/2028, la semaine en cours d'abord, le retard compté dans elle, des montants par semaine seulement, sans nom, sans numéro de document et sans aucun montant saisi à la main, solde de 180 037,47 € en fin de période ;"),
("vide : fenêtre ouverte, date et mode à choisir ; rempli : ACH-MTR-2027-000088, 864,76 € restant à payer, le 03/12/2027, virement, pas encore confirmée ;",
 "vide : fenêtre ouverte, date à choisir et mode parmi virement, prélèvement, chèque ou carte, jamais espèces ; rempli : ACH-MTR-2027-000088, 864,76 € restant à payer, le 03/12/2027, virement, fenêtre remplie et pas encore validée, avec la phrase « Une fois noté, l'achat est payé le 03/12/2027, sort des achats à payer et reste proposé à la banque, qui confirmera le paiement ; « Retirer » le remet tant qu'aucune opération ne l'a confirmé. » ;"),
("`comptabilite.md` l. 94 et l. 106 (nouvelles), l. 91 (banque) et l. 103 (« Trésorerie ») ;",
 "`comptabilite.md` l. 94 et l. 106 (nouvelles), l. 92 (banque) et l. 105 (« Trésorerie ») ; `caisse-et-clotures.md` l. 27 (aucune espèce sortie d'une caisse pour un achat) ; `developpement.md` l. 37 (tables de totaux) ;"),
("estimation 170,04 € « calculée à la validation » ;",
 "estimation 170,04 € « calculée à la validation », sur le cumul de 2027 de l'immatriculation GE-418-KT (4 800 km) ;"),
("rempli : Peugeot 208, automobile, 5 CV, non électrique, GE-418-KT, carte grise déposée ;",
 "rempli : Peugeot 208, automobile, 5 CV, non électrique, GE-418-KT, carte grise déposée, bouton « Remplacer » (un véhicule qui porte un trajet validé ne change plus) ;"),
("rempli : 2027, 4 800 + 320 km, barème appliqué à 5 120 km 3 222,84 €, écart 0,00 € ;",
 "rempli : 2027, GE-418-KT, 4 800 km indemnisés hors de PILIQI et 320 km de trajets, 170,04 € de trajets, barème appliqué aux 5 120 km 3 222,84 €, écart 0,00 €, avec la phrase « Le barème des kilomètres de 2027 se publie au printemps 2028 ; d'ici là, l'écart se lit au dernier barème publié. » ;"),
("rempli : client Lucas Bernard, cumul 512,50 € HT depuis le 01/11/2027, seuil 500,00 €, « Appliquer 5 % » sur 59,80 €, total 56,81 € ; vide : client sous le seuil, rien de proposé, la fiche dit « encore 17,50 € HT » ;",
 "rempli : client Lucas Bernard, cumul 512,50 € HT depuis le 01/11/2027, seuil 500,00 €, « Appliquer 5 % » sur 59,80 €, total 56,81 €, la remise marquée « Fidélité » ; vide : Inès Garnier, sous le seuil, rien de proposé, la caisse dit sous son nom « Fidélité : encore 17,50 € HT », rien sur sa fiche ;"),
("Bande : `catalogue.md` l. 83 (nouvelle), l. 26 et l. 59 ;", "Bande : `catalogue.md` l. 83 (nouvelle), l. 26 et l. 60 ;"),
("SAS Nettoyage Pro Est et son adresse,", "SAS Nettoyage Pro Est et l'adresse de sa fiche, 34 rue du Commerce, 93100 Montreuil (la facture n'a pas d'adresse de livraison distincte),"),
("Bande : `documents-de-vente.md` l. 129 (nouvelle) ;", "Bande : `documents-de-vente.md` l. 129 (nouvelle) et l. 19 (adresse de livraison) ;"),
("`emails-audit-fichiers.md` l. 86 (nouvelle), l. 93 et l. 99 ;", "`emails-audit-fichiers.md` l. 86 (nouvelle), l. 95 et l. 101 ;"),
("rempli : étapes, renvois, « Écrire à l'éditeur » en pied ;", "rempli : étapes, renvois, « Écrire à l'éditeur » en pied, « Texte à jour au 03/12/2027 », le jour des images, comme SP10 ;"),
("### QL10 et QL16\n\nAucun écran nouveau : ils changent des pages existantes (ci-dessous).",
 "### QL10\n\nAucun écran nouveau : il change des pages existantes (ci-dessous). QL16 (« Lien ouvert le … ») est retiré : ni écran ni page changée (`revue.md`, L28 ; `abonnements.md` l. 34)."),
("## B. Pages existantes à changer (25 lignes, 32 fichiers)", "## B. Pages existantes à changer (23 lignes, 30 fichiers)"),
("| QL16 | `images-module-07/E7.2-fiche-devis-envoye-envois.html` | part, nouvelle page à part `images-module-1d/images-module-07-E7.2-fiche-devis-envoye-envois.html` | colonne « Lien ouvert le » : « 23/11/2027 à 10:21 » sur l'envoi du 23/11/2027, avec sa bulle « i » |\n", ""),
("| QL16 | `images-module-07/N7.2-envois.html` | claude | même colonne |\n", ""),
("Les 25 lignes ci-dessus", "Les 23 lignes ci-dessus"),
("32 fichiers en tout : 13 originaux corrigés sur une page à part nouvelle", "30 fichiers en tout : 12 originaux corrigés sur une page à part nouvelle"),
("et 10 pages de Claude.", "et 9 pages de Claude."),
]
rep('ecrans.md', E)
F=[
("# Lignes de données fixes proposées (QL1 à QL10 et QL16)", "# Lignes de données fixes proposées (QL1 à QL10)"),
("Les lignes ne sont pas numérotées : **à numéroter après celles du plan U**.",
 "Corrigé le même jour d'après la relecture (`revue.md`) ; QL16 est retiré (L28). Collées dans l'ordre ci-dessous après la dernière ligne du plan U (l. 174, commit 026b7aa7), elles prennent les l. 175 à 189, ou les suivantes si le plan U en ajoute d'ici là."),
("la ligne de N. Roux se colle dans le tableau « Comptes que la base n'a pas ».",
 "la ligne de N. Roux se colle aussi à la fin, en puce (l. 189), et non dans le tableau « Comptes que la base n'a pas », pour ne décaler aucune ligne déjà citée."),
("Le brouillon du 03/12/2027 (période du 03/12/2027 au 02/01/2028, 94,80 €), préparé par la tâche de la nuit,",
 "Le brouillon du 03/12/2027 (période du 03/12/2027 au 02/01/2028, 94,80 €), préparé le 03/12/2027 par la tâche du calendrier de Paris 11e, qui passe toutes les heures (`outillage.md` l. 64),"),
("prochaine date le 03/01/2028 (N6.13,", "prochaine date le 03/01/2028 ; le modèle n'a jamais été suspendu ni arrêté (N6.13,"),
("caisses 3 284,00 €, cartes en cours 0,00 €, E10.4).", "caisses 3 284,00 €, E10.4 ; aucune remise de carte n'entre dans l'onglet)."),
("puis le même jusqu'à la semaine 13, du 21 au 27/02/2028 (N10.7 ;",
 "puis le même jusqu'à la semaine 13, du 21 au 27/02/2028 ; l'onglet ne montre que ces montants par semaine, sans nom, sans numéro de document ni montant saisi à la main : les numéros ci-dessus disent seulement d'où viennent les totaux, lus dans `totaux_a_encaisser` et `totaux_a_payer` (N10.7 ;"),
("N5.10 montre la fenêtre « Noter le paiement » remplie par H. Perrin (03/12/2027, virement), pas encore confirmée",
 "N5.10 montre la fenêtre « Noter le paiement » remplie par H. Perrin (03/12/2027, virement), pas encore validée : l'achat reste à payer, comme dans N10.7"),
("montant 170,04 € = 3 222,84 € (5 120 km × 0,357 + 1 395) − 3 052,80 € (4 800 km × 0,636), calculé à la validation",
 "montant 170,04 € = 3 222,84 € (5 120 km × 0,357 + 1 395) − 3 052,80 € (4 800 km × 0,636), sur le cumul de 2027 de l'immatriculation GE-418-KT, chaque B arrondi au centime le plus proche (aucun demi-centime ici), calculé à la validation"),
("un barème publié ensuite pour 2027 ne change pas ces images, dessinées avec les chiffres connus",
 "un barème publié ensuite ne change pas ces images, dessinées avec les chiffres connus ; N10.10 dit que celui des kilomètres de 2027 se publie au printemps 2028 et que l'écart se lit d'ici là au dernier publié"),
("Câble USB-C 1 m 10 et Coque silicone iPhone 15 8, sans les frais de port (un service) ;",
 "Câble USB-C 1 m 10 et Coque silicone iPhone 15 8, sans les frais de port (un service) ; la facture n'a pas d'adresse de livraison distincte : le bon imprime celle de la fiche de SAS Nettoyage Pro Est, 34 rue du Commerce, 93100 Montreuil (l. 117) ;"),
("a acheté pour 512,50 € HT sur des tickets de novembre non montrés, sans remise de fidélité ;",
 "a acheté pour 512,50 € HT sur des tickets de novembre non montrés, sans remise de fidélité : son cumul part de la date d'effet du réglage, le 01/11/2027 ;"),
("reçoit la proposition de 5 %, 2,99 €, total 56,81 € ;", "reçoit la proposition de 5 %, 2,99 €, total 56,81 €, marquée « Fidélité » sur le ticket une fois encaissé ;"),
("rien n'est proposé, « encore 17,50 € HT » ;", "rien n'est proposé, la caisse dit sous son nom « Fidélité : encore 17,50 € HT », rien sur sa fiche ;"),
("SP15 est « Émettre les factures répétées », texte à jour au 14/12/2026, comme SP10",
 "SP15 est « Émettre les factures répétées », « Texte à jour au 03/12/2027 », le jour des images, comme SP10 (contrôle des dates, genre « jour de référence », J09)"),
("- « Lien ouvert le … » (QL16) : le lien de l'envoi du 23/11/2027 à 10:14 de DEV-MTR-2027-000074 (SAS Nettoyage Pro Est) est ouvert le 23/11/2027 à 10:21 (E7.2-fiche-devis-envoye-envois, N7.2 ; décision de Claude, option recommandée, 14/12/2026, QL16).\n", ""),
("## Ligne à ajouter au tableau « Comptes que la base n'a pas »\n\n| N. Roux | SAS Mobile Express | Vendeur de Montreuil · Croix-de-Chavaux | modèle du vendeur | N10.4, N10.8 à N10.11 |\n\nN. Roux paraît déjà sur N10.4 sans être dans `m01.js` ni dans ce tableau ; la ligne le fixe pour les images de QL6 (décision de Claude, option recommandée, 14/12/2026, QL6).",
 "## Ligne de N. Roux, à coller à la fin, après les autres\n\n- Compte que la base n'a pas (QL6) : N. Roux, SAS Mobile Express, vendeur de Montreuil · Croix-de-Chavaux, modèle du vendeur, pages N10.4 et N10.8 à N10.11 ; il paraît déjà sur N10.4 sans être dans `m01.js` ni dans le tableau « Comptes que la base n'a pas », que cette ligne complète sans le changer (décision de Claude, option recommandée, 14/12/2026, QL6)."),
]
rep('donnees-fixes.md', F)
print('ok')
