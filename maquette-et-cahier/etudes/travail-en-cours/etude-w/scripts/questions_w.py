"""Questions de l'étude W (QM140 à QM154), relues le 15/12/2026. Chacune : titre, contexte, options (a d'abord : décision de
Claude, option recommandée, appliquée par le plan), ce qu'elle change dans le plan. QM146 est tranchée par la règle écrite
(abonnements.md l. 34) : rien ne se demande à l'éditeur (clé « tranchee »). Lu par faire_plan_w.py."""

QUESTIONS = [
    {
        'id': 'QM140',
        'titre': '« Proposer depuis le stock bas » dans la formule Légère (N5.13)',
        'contexte': [
            'Les quantités proposées depuis le stock bas ne sont que dans l’Étendue et la Complète (abonnements.md l. 33).',
            'Le brouillon des écrans (etudes/logiciels-comparables/regles/ecrans.md, N5.13) voulait, dans la Légère, une phrase qui dit la formule qui a ce geste.',
            'Mais N5.13 est un écran du panneau de l’établissement de Montreuil, vu par H. Perrin, responsable. Aucun écran d’un établissement ne montre l’abonnement (abonnements.md l. 48).',
        ],
        'options': [
            'le lien « Proposer depuis le stock bas » n’est pas dans « Nouvelle commande », et aucune phrase ne le remplace. L’état N5.13-proposer-depuis-le-stock-bas-formule-legere est illustratif : il montre la nouvelle commande sans le lien (données fixes proposées W6). SAS Mobile Express reste dans la Complète (l. 188).',
            'une phrase sans le nom de la formule, par exemple « Ce geste n’est pas ouvert dans cet établissement. ». Elle laisse deviner l’abonnement, ce que l. 48 ne permet pas.',
        ],
        'plan': 'N5.13 (lot W2), état -formule-legere',
    },
    {
        'id': 'QM141',
        'titre': 'Société des états de la limite de factures',
        'contexte': [
            'Les alertes de la limite (80 %, la limite, la première facture au-delà) vont à « À faire », au bandeau de la page « Abonnement » et par e-mail (abonnements.md l. 30). Le supplément s’imprime sous la ligne de l’établissement (l. 55).',
            'Il faut une société dans une formule qui a une limite, la Légère ou l’Étendue. Or chaque société que montrent les pages de l’abonnement est dans la Complète (QM143).',
            'Le brouillon des formules parlait d’une « Boutique du port », que ni m01.js ni les données fixes ne connaissent.',
        ],
        'options': [
            'SARL Hôtel des Tilleuls (dossier 0512), dans la Légère. Elle a un seul établissement, Hôtel des Tilleuls (HTL), et S. Renaud en est la propriétaire (m01.js l. 57, l. 94 et l. 118). Elle n’est montrée que dans l’espace du cabinet, qui ne montre jamais la formule d’une société (abonnements.md l. 42). Données fixes proposées W1, W2 et W4.',
            'L. Marchand, boulangère (EI, franchise en base, m01.js l. 82) : elle est dans peu de pages, mais une boulangerie émet surtout des tickets, qui ne comptent pas (l. 27), et peu de factures.',
            'une société nouvelle, à ajouter aux données fixes et au registre des contrôles.',
        ],
        'plan': 'N24.1 (deux états), N24.12, N24.6 (deux états), N24.10-fenetre-changer-de-formule-monter, EM24.13 à EM24.15 (lots W4 et W5)',
    },
    {
        'id': 'QM142',
        'titre': 'Dates des états de la limite',
        'contexte': [
            'Le jour des images est le 03/12/2027 (controles/LISEZMOI.md, contrôle « dates »). Le compte des factures repart le 1er du mois (abonnements.md l. 27).',
            'Le 03/12/2027, SARL Hôtel des Tilleuls n’a que 5 factures en décembre : aucune alerte n’y est possible.',
        ],
        'options': [
            'des jours illustratifs de novembre 2027 : la 40e facture le 19/11, la 50e le 24/11, la 51e le 25/11. Puis la facture du 01/12/2027 avec le supplément, le passage à l’Étendue le 03/12/2027, et la facture du 01/01/2028 avec deux formules. Chaque date s’inscrit au registre des dates (données fixes proposées W4).',
            'tout au 03/12/2027 : 40 factures émises entre le 01/12 et le 03/12. Cela ne permet de montrer ni la facture avec le supplément ni celle de deux formules.',
        ],
        'plan': 'mêmes écrans que QM141',
    },
    {
        'id': 'QM143',
        'titre': 'Formule des sociétés que montrent les pages',
        'contexte': [
            'Toutes les pages de l’abonnement montrent 49,00 € HT par établissement et par mois, c’est-à-dire le prix de la Complète (abonnements.md l. 26). C’est le cas pour SAS Mobile Express (l. 188), SAS Atelier Morel (N24.1-abonnement-resiliee, N24.5, E24.3), SAS Maison Ferrand (E24.5, E24.9), SARL Troc Multimédia (E24.10 : 29,40 € TTC, la moitié d’un mois de la Complète), SAS Brasserie du Quai (E24.1) et Cabinet Exemple (N24.1-abonnement-cabinet).',
            'Aucune ligne des données fixes ne dit encore la formule de ces sociétés, sauf la l. 188.',
        ],
        'options': [
            'toutes ces sociétés sont dans la Complète. Aucun montant d’aucune page ne change ; chaque page nomme la formule là où elle montre le prix (données fixes proposées W1). Seule SARL Hôtel des Tilleuls est dans la Légère, puis l’Étendue (QM141).',
            'des formules variées, une par société. Il faut alors recalculer les montants d’une trentaine de pages, y compris des factures et des avoirs déjà émis.',
        ],
        'plan': 'en-tête de 24 pages N24.1, N24.3, N24.4 et N24.5 et de leurs copies (lots W4 et W5) ; E24.1, E24.5, E24.6, E24.9, N24.6, N24.8, N25.4, N25.16, EM24.11 (lot W5)',
    },
    {
        'id': 'QM144',
        'titre': 'Nombre de factures du mois sur la page « Abonnement » d’une formule sans limite',
        'contexte': [
            'Les factures se comptent par établissement et par mois (abonnements.md l. 27). Les alertes ne parlent que d’une limite (l. 30).',
            'Aucune règle ne dit si la page « Abonnement » montre ce nombre quand la formule n’a pas de limite.',
        ],
        'options': [
            'non : la colonne « Factures du mois » ne paraît que pour une formule qui a une limite (« 40 sur 50 »). Les pages de la Complète ne changent pas.',
            'oui, toujours : une colonne « Factures du mois » sur les 24 pages de la Complète, avec un nombre par établissement qu’aucune donnée fixe ne donne.',
        ],
        'plan': 'N24.1-abonnement-limite-proche et -au-dela-de-la-limite (lot W4)',
    },
    {
        'id': 'QM145',
        'titre': 'Formule de la société qui se réactive',
        'contexte': [
            'Une société résiliée et non effacée reprend son abonnement le jour même (abonnements.md l. 90). La règle ne dit pas dans quelle formule.',
            'Le propriétaire change de formule seul, quand il veut (l. 31).',
        ],
        'options': [
            'la société reprend sa dernière formule, que la fenêtre nomme : « Votre abonnement reprend aujourd’hui dans la formule Complète, votre dernière formule : … Vous en changerez ensuite depuis la page Abonnement. » (N24.5-reactiver-fenetre, SAS Atelier Morel).',
            'la fenêtre fait choisir la formule. Elle devient plus longue, et un choix y est exigé alors qu’un clic suffit aujourd’hui.',
        ],
        'plan': 'N24.5-reactiver-fenetre (lot W5)',
    },
    {
        'id': 'QM146',
        'titre': '« Lien ouvert le … » (abonnements.md l. 33 et l. 34)',
        'tranchee': 'tranché par la l. 34 de abonnements.md (« ne se fait dans aucune formule ») : rien ne se demande à l’éditeur',
        'contexte': [
            'abonnements.md l. 33 range encore « Lien ouvert le … » parmi les fonctions de chaque formule.',
            'La l. 34 dit qu’il ne se fait dans aucune formule : PILIQI ne mesure aucune ouverture, et un tel relevé demande le consentement du client (loi n° 78-17, art. 82 ; QL16 ne se fait pas).',
            'La l. 34, la règle la plus précise, tranche : ce n’est pas une question pour l’éditeur.',
        ],
        'options': [
            'rien ne se dessine, et SP8 ne nomme pas « Lien ouvert le … ».',
        ],
        'plan': 'aucune page ; SP8 (lot W5) n’en parle pas',
    },
    {
        'id': 'QM147',
        'titre': 'Solde de la banque de SAS Mobile Express : 198 490,13 € ou 198 490,00 €',
        'contexte': [
            'Données fixes l. 178 (QL3) : « banque 198 490,00 € au relevé du 02/12/2027 », départ 201 774,00 €.',
            'Onze pages écrivent le solde au centime : « 198 490,13 € » (N10.5-banque-comptes-et-operations et dix autres). E10.4 l’arrondit à « 198 490 € ».',
        ],
        'options': [
            '198 490,13 €, celui des onze pages. N10.7 part de 201 774,13 € et finit à 180 037,60 € ; les autres soldes de fin de semaine gagnent aussi 0,13 €. La l. 178 est précisée sans être réécrite (données fixes proposées W3).',
            '198 490,00 €, celui de la l. 178. Les onze pages changent leur solde et leurs lignes de relevé.',
        ],
        'plan': 'N10.7 (lot W6)',
    },
    {
        'id': 'QM148',
        'titre': 'N10.5 : une opération de banque proposée contre une facture d’achat',
        'contexte': [
            'Une opération se propose contre une facture d’achat validée et son restant à payer (isolation-espace-de-la-societe.md l. 73).',
            'Le brouillon voulait montrer cette proposition sur N10.5. Mais aucune opération des relevés de N10.5 ne paie un achat des données fixes. ACH-MTR-2027-000088 n’est pas payé au 03/12/2027 (l. 179).',
        ],
        'options': [
            'N10.5 ne change pas maintenant. La proposition contre un achat se dessinera avec la page de la banque, quand ses relevés auront un tel paiement.',
            'inventer une opération, par exemple un virement de 864,76 € à Mobilteile Großhandel GmbH. Le solde de la banque, N10.7 et les données fixes l. 178 et l. 179 changent alors.',
        ],
        'plan': 'N10.5 est relue, sans changement',
    },
    {
        'id': 'QM149',
        'titre': 'Colonne des échéances dans la liste des factures d’achat (E5.4)',
        'contexte': [
            'Une facture d’achat porte, facultative, l’échéance qu’écrit la facture du fournisseur (prix-et-tva-des-achats.md l. 22).',
            'La liste de Montreuil (E5.4) montre neuf achats. Les données fixes ne donnent l’échéance que de ACH-MTR-2027-000088 (l. 179). La l. 178 dit pourtant qu’aucun achat à payer de la société n’est sans échéance.',
            'Une colonne vide pour sept achats validés contredirait donc la l. 178.',
        ],
        'options': [
            'pas de colonne. L’échéance se voit sur la fiche de l’achat (E5.6) et dans les semaines à venir (N10.7) ; E5.4 reçoit seulement le bouton « Commandes ».',
            'une colonne « Échéance », avec des échéances à inventer pour sept achats, à écrire dans les données fixes.',
        ],
        'plan': 'page à part de E5.4 (lot W1)',
    },
    {
        'id': 'QM150',
        'titre': '« Modèles répétés » et « À émettre (n) » dans « Factures » (E6.2)',
        'contexte': [
            'Le brouillon voulait deux onglets de plus dans « Factures ».',
            'Mais les onglets de E6.2 (« Tout 872 », « Factures 12 », « Tickets 860 ») sont ceux des types de documents. Pour le contrôle des compteurs, « Tout » vaut leur somme.',
            'La tuile « À émettre 2 » y compte déjà les brouillons.',
            'Pour les contrats de location, « À émettre (n) » est un bouton de leur liste (hebergement-chantiers-location.md l. 114 ; N8.7).',
        ],
        'options': [
            'un bouton « Modèles répétés » à gauche de « Nouvelle facture ». « À émettre (n) » est un bouton de la liste des modèles (N6.13), comme sur N8.7. Montreuil n’a aucun modèle répété : la tuile, la liste et les compteurs de E6.2 ne changent pas.',
            'deux onglets, à part des onglets de types : « Tout » ne vaudrait plus la somme des onglets, et le contrôle des compteurs devrait l’apprendre.',
        ],
        'plan': 'page à part de E6.2 (lot W6, à revérifier après les lots K)',
    },
    {
        'id': 'QM151',
        'titre': '« Changer de formule » pour une société suspendue, résiliée ou dont la résiliation est à venir',
        'contexte': [
            'Le propriétaire change de formule « comme il résilie » (abonnements.md l. 31).',
            'Une suspension a les effets de toute suspension, c’est-à-dire la lecture seule (l. 79). Ni un impayé, ni une suspension, ni une limite ne bloque ce que la l. 83 liste : changer de formule n’y est pas.',
            'Les pages N24.1-abonnement-suspendue-* montrent « Résilier l’abonnement », qui mène au départ, lui aussi de la l. 83.',
            'La règle ne dit rien de la résiliation à venir.',
        ],
        'options': [
            'pas de bouton sur une société suspendue (par l’éditeur ou pour impayé) ni résiliée. Pas de bouton non plus quand la résiliation est à venir : le propriétaire annule d’abord la résiliation (l. 47). Le bouton paraît partout ailleurs où le propriétaire voit « Résilier l’abonnement ».',
            'le bouton aussi sur une société suspendue et quand la résiliation est à venir. La l. 83 devrait alors nommer ce geste.',
        ],
        'plan': 'N24.1, N24.3 et N24.4 (lots W4 et W5)',
    },
    {
        'id': 'QM152',
        'titre': 'Date de validation de SAS Atelier Morel : 11/01/2027 (pages) ou 02/01/2027 (m01.js)',
        'contexte': [
            'Cinq pages de l’abonnement de SAS Atelier Morel (N24.1-abonnement-resiliee, N24.1-abonnement-suspendue-par-l-editeur, N24.1-abonnement-suspendue-pour-impaye, N24.5-reactiver-fenetre, N24.5-reactiver-refus-societe-revoquee) montrent « Début 11/01/2027, à la validation de la société ».',
            'Les pages du cabinet disent « Lié depuis le 11/01/2027 » pour le dossier 0427 (R24.1, R24.2, R16.*, R14.*).',
            'Mais m01.js l. 54 donne à la société `age: 335`, soit, depuis le 03/12/2027 de l’ancrage, une validation le 02/01/2027 (le calcul vaut pour SAS Mobile Express : `age: 329`, validée le 08/01/2027).',
            'Aucune ligne des données fixes ne dit la date de validation de SAS Atelier Morel, et aucun contrôle ne la compare.',
            'Le plan W n’a besoin de cette date que pour dire sa formule (données fixes proposées W1) : aucun montant ni aucune page du plan n’en dépend.',
        ],
        'options': [
            'les pages font foi : SAS Atelier Morel est validée le 11/01/2027, jour où elle se lie à Cabinet Exemple. La ligne W1 renvoie à cette question, sans autre date. m01.js, base arrêtée, garde `age: 335`, et l’écart est signalé à l’éditeur. Aucune page ne change.',
            'm01.js fait foi : la validation est le 02/01/2027. Les cinq pages de l’abonnement passent à « Début 02/01/2027, à la validation de la société » (lots W4 et W5) ; « Lié depuis le 11/01/2027 » reste, le lien venant neuf jours après.',
            'laisser la date à l’éditeur : W1 ne dit rien de la date, et aucune page ne change avant sa réponse.',
        ],
        'plan': 'aucune page ; données fixes proposées W1 (renvoi à QM152)',
    },
    {
        'id': 'QM153',
        'titre': 'Échéance et paiement de ACH-MTR-2027-000089 (Reconditionneur Atlantique)',
        'contexte': [
            'Deux pages de la fiche d’achat montrent ACH-MTR-2027-000089 : E5.6-fiche-achat-frais (page à part) et F20b.3-E5.6-fiche-achat-frais-piece-ouvrable. Facture F63759 du 22/11/2027, en France, validée le 24/11/2027, 2 143,97 € TTC, sans avoir fournisseur.',
            'La page du plan du même écran (ACH-MTR-2027-000088) reçoit « Échéance », « Restant à payer » et « Noter le paiement » (prix-et-tva-des-achats.md l. 22 ; donnees-fixes-des-images.md l. 179).',
            'Aucune donnée fixe ne dit l’échéance de 000089 ni s’il est payé. La l. 178 dit seulement qu’aucun achat à payer n’est sans échéance et met 3 914,20 € d’achats dans la semaine du 13 au 19/12/2027, dont 864,76 € de 000088.',
        ],
        'options': [
            'non payé au 03/12/2027, échéance le 15/12/2027, dans la semaine du 13 au 19/12/2027 : 3 914,20 € = 864,76 € (000088) + 2 143,97 € (000089) + 905,47 € d’autres achats, et aucun total de la l. 178 ne change. Les deux pages reçoivent « Échéance 15/12/2027 », « Restant à payer 2 143,97 € » avec sa bulle (son TTC, qu’aucun avoir fournisseur ne réduit) et « Noter le paiement » (données fixes proposées W1b).',
            'payé le 30/11/2027 par virement : les deux pages reçoivent une échéance et « Payée le 30/11/2027 », sans restant à payer ni « Noter le paiement ». Il faut alors une échéance qu’aucune page ne montre encore.',
        ],
        'plan': 'E5.6-fiche-achat-frais et F20b.3-E5.6-fiche-achat-frais-piece-ouvrable (lot W1b) ; données fixes proposées W1b',
    },
    {
        'id': 'QM154',
        'titre': 'Facture à recevoir : échéance, restant à payer et « Noter le paiement » avant « Joindre la facture »',
        'contexte': [
            'Une facture d’achat porte, facultative, l’échéance qu’écrit la facture du fournisseur, et son restant à payer part de ce que demande cette facture (prix-et-tva-des-achats.md l. 22).',
            'Une « Facture à recevoir » se valide sur le bon de livraison, avant que la facture arrive ; « Joindre la facture » recopie ensuite son numéro, sa date et ses montants (achats-et-stock.md l. 28).',
            'Aucune règle ne dit si une facture à recevoir est un achat à payer, ni si « Joindre la facture » reçoit l’échéance. La l. 178 des données fixes dit qu’aucun achat à payer n’est sans échéance.',
            'Pages : E5.6-fiche-achat-a-recevoir et E5.6-joindre-la-facture (ACH-MTR-2027-000092, BL-4471), E5.5-facture-a-recevoir et sa page F20b.2.',
        ],
        'options': [
            'une facture à recevoir n’a ni échéance, ni restant à payer, ni « Noter le paiement », et n’entre pas dans les achats à payer, tant que sa facture n’est pas jointe ; la fenêtre « Joindre la facture » reçoit le champ facultatif « Échéance » après « Date de la facture du fournisseur ». E5.6-joindre-la-facture reçoit ce champ ; E5.6-fiche-achat-a-recevoir ne change pas ; E5.5-facture-a-recevoir et F20b.2 n’ont pas le champ « Échéance ».',
            'elle entre dans les achats à payer dès sa validation, son restant à payer partant du TTC attendu : « Noter le paiement » s’y ouvre, et une échéance saisie sur le bon de livraison serait à ajouter. Cette échéance n’est pas celle qu’écrit la facture du fournisseur (l. 22).',
        ],
        'plan': 'E5.6-joindre-la-facture (lot W1b) ; E5.6-fiche-achat-a-recevoir sans changement ; E5.5-facture-a-recevoir et F20b.2-E5.5-facture-a-recevoir-piece sans le champ « Échéance » (lot W1b)',
    },
]
