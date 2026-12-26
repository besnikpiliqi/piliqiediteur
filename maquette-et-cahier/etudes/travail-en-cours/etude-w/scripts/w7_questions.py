"""Questions QM210 à QM222 des lots W7 et W8 (19/12/2026), et pages relues sans changement.

QUESTIONS : {numéro: {titre, option_a, autres, pages, marque}} ; « marque » est le texte cherché dans les changements du plan
(scripts/faire_plan_w7.py y met les identifiants Z des changements qui le portent), « autres » les autres options.
PAGES_RELUES : [{page, raison}] des pages lues pour les lots W7 et W8 et laissées sans changement.
"""

QUESTIONS = {
    'QM210': {
        'titre': 'Compte Stripe propre d’un établissement : où il se connecte, se coupe et se reconnecte',
        'option_a': 'dans « Intégrations » de l’espace de la société, par le propriétaire seul, avec la double authentification '
                    '(nouvel écran N23.12-compte-d-un-etablissement) ; la page « Paiement en ligne » d’un établissement (N23.1, ses copies '
                    'de images-module-1d/, N23.9) ne lit que l’état du compte, sans geste : pour le propriétaire, « Ce compte se connecte, '
                    'se coupe et se reconnecte dans Intégrations, dans l’espace de la société. » et le lien « Ouvrir Intégrations » ; pour '
                    'un autre compte, « Seul le propriétaire connecte, coupe et reconnecte ce compte. » ; les cinq fenêtres N23.6, dessinées '
                    'sur le panneau de l’établissement, sont retirées (pages_retirees du plan) ; « Intégrations » (N23.5) ouvre la ligne de '
                    'chaque compte',
        'autres': ['b : garder sur la page « Paiement en ligne » de l’établissement les boutons du propriétaire, renommés « Connecter '
                   'votre compte Stripe » et « Couper le compte », et redessiner les fenêtres N23.6 ; contraire à '
                   'integrations-et-paiement-en-ligne.md, « Le compte Stripe (décision », qui les met dans « Intégrations » de l’espace '
                   'de la société'],
        'pages': 'N23.1 ×8 et leurs 7 copies de images-module-1d/, N23.9, N23.5 ×2 et la copie de images-module-1c/ (lot W7) ; N23.12 '
                 '(lot W8) ; N23.6 ×5 et leurs copies retirées',
        'marque': 'QM210',
    },
    'QM211': {
        'titre': 'Onglets « Notifications » et « Versements » de la page « Paiement en ligne » d’un établissement',
        'option_a': 'retirés, avec les pages N23.1-versements, N23.2-notifications et N23.2-notifications-vide (et leurs copies) : un '
                    'écran d’un établissement ne lit que ses propres paiements pas encore versés et l’état du compte, jamais '
                    'l’identifiant Stripe ni ce qui vient des autres établissements ; les versements et les notifications du compte se '
                    'lisent dans le tableau de bord Stripe de la société, et une panne des notifications est un incident de l’éditeur',
        'autres': ['b : garder un onglet « Versements » réduit aux paiements pas encore versés de l’établissement (une page nouvelle à '
                   'dessiner)'],
        'pages': 'N23.1 ×8 (lot W7) ; N23.1-versements, N23.2 ×2 et leurs copies retirées',
        'marque': 'QM211',
    },
    'QM212': {
        'titre': 'États « poste reconnu » et « société suspendue » de la page d’un établissement',
        'option_a': 'retirés (N23.1-compte-poste-reconnu, N23.1-compte-societe-suspendue et leurs copies) : le refus d’un poste reconnu '
                    'vient du geste de connexion, qui n’est plus sur cette page, et se redessine dans l’espace de la société '
                    '(N23.8-compte-de-la-societe-poste-reconnu, lot W8) ; une société suspendue ne fait plus rien, et « Couper le compte » '
                    'reste permis dans « Intégrations »',
        'autres': ['b : garder N23.1-compte-societe-suspendue, en lecture seule, avec l’état du compte et le bandeau de la suspension'],
        'pages': 'N23.1-compte-poste-reconnu et N23.1-compte-societe-suspendue retirées ; N23.8-compte-de-la-societe-poste-reconnu (lot W8)',
        'marque': 'QM212',
    },
    'QM213': {
        'titre': 'Couleur des états du compte Stripe',
        'option_a': '« Connecté » prend la couleur de « Branché » (vert) ; « À confirmer », « À compléter chez Stripe », « À reconnecter » '
                    'et « Débranché » sont orange, car chacun va à l’« À faire » du propriétaire ; « En erreur » est rouge ; « Coupé » '
                    'reste neutre ; « Non connecté » neutre ; « Abandonné » rouge, déjà au tableau. Les lignes proposées pour '
                    'etude-u/etats-et-couleurs.md sont dans donnees-fixes-w7.md, sans être écrites',
        'autres': ['b : « Débranché » neutre, comme « Coupé », dont il vient', 'c : « À compléter chez Stripe » bleu, comme « En attente '
                   'de vérification » aujourd’hui (attente d’un tiers)'],
        'pages': 'N23.1 ×8, N23.8 ×2, N23.5 ×2 (lot W7) ; N23.1-compte-debranche, N23.11, N23.12 (lot W8)',
        'marque': 'QM213',
    },
    'QM214': {
        'titre': 'Pages qui montrent, dans une liste « À faire » sur un autre sujet, l’entrée « les notifications n’arrivent plus »',
        'option_a': 'elles ne changent pas dans W7 ni W8 : l’entrée y est l’une des lignes d’une liste « À faire » dessinée pour un autre '
                    'sujet (abonnement, suspension, actes de l’éditeur) ; l’écran qui la définit, E23.9-a-faire-societe, la corrige '
                    '(« Compte Stripe de Mobile Express · Vincennes en erreur : Stripe refuse les appels de PILIQI depuis le 01/12. ») ; '
                    'les quinze pages sont dans pages_relues du plan',
        'autres': ['b : un lot W9 de ces quinze pages, chacune avec le seul changement Changé · « Compte de paiement en ligne de Mobile '
                   'Express · Vincennes : les notifications n’arrivent plus depuis le 01/12. » → « Compte Stripe de Mobile Express · '
                   'Vincennes en erreur : Stripe refuse les appels de PILIQI depuis le 01/12. » (integrations-et-paiement-en-ligne.md, '
                   '« États, chacun lu chez Stripe »), les deux copies de images-module-1c/ recopiées par script'],
        'pages': 'E24.6 ×4, E25.2 ×2, E25.7, E25.8 ×2 (pages à part de images-module-1d/) ; N24.8-changement-de-prix, '
                 'N24.8-prelevement-rejete, N24.8-sans-moyen, N24.8-suspension-annoncee ; copies de images-module-1c/ de '
                 'E24.6-a-faire-vue-de-l-administrateur et de E25.8-a-faire-actes-de-l-editeur-administrateur',
        'marque': 'QM214',
    },
    'QM215': {
        'titre': 'Entrées périmées des journaux d’audit de la société (E23.11, E24.11, E26.6)',
        'option_a': 'chaque entrée périmée se remplace à sa place, à la même date, pour garder le nombre d’entrées et la pagination : '
                    '« Secret des notifications changé » (20/11/2027 10:15) devient « Connexion d’un compte Stripe abandonnée, pas le bon '
                    'compte », compte de la société ; « Compte de paiement en ligne branché » (15/11/2027 09:02) devient « Compte Stripe '
                    'connecté et confirmé, nom lu SAS Mobile Express », compte de Montreuil · Croix-de-Chavaux',
        'autres': ['b : retirer les entrées périmées et changer les nombres d’entrées et la pagination de chaque page'],
        'pages': 'pages à part E23.11, E24.11, E26.6 de images-module-1d/ (lot W7)',
        'marque': 'QM215',
    },
    'QM216': {
        'titre': 'Nom lu chez Stripe qui ne ressemble pas à la dénomination, et fenêtre du titulaire refusé',
        'option_a': 'le nom lu différent avertit en rouge sans bloquer, la case de confirmation restant à cocher '
                    '(N23.11-confirmer-le-compte-stripe-nom-different, lot W8) ; la fenêtre N23.6-fenetre-brancher-titulaire-refuse, qui '
                    'refusait un titulaire au SIREN différent, est retirée : Stripe ne donne pas le SIREN, et aucun écran ne dit que PILIQI '
                    'l’a lu',
        'autres': ['b : redessiner la fenêtre du titulaire refusé dans l’espace de la société, avec l’avertissement à la place du refus'],
        'pages': 'N23.8 ×4 (lot W7) ; N23.11 ×2 (lot W8) ; N23.6-fenetre-brancher-titulaire-refuse retirée',
        'marque': 'QM216',
    },
    'QM217': {
        'titre': 'Sociétés des écrans du régime micro et de sa sortie',
        'option_a': 'EI Atelier Lemoine (R. Lemoine, SIREN 008 123 465, formule Essentielle, micro-BIC depuis le 01/01/2025, réel '
                    'simplifié à venir au 01/01/2028) pour E3.1, N3.12, N11.15, N11.13, C11.6 et N11.1-tenue-sortie-du-micro ; la même EI, '
                    'dans un état illustratif de la Complète, pour N11.14-bilan-d-ouverture-apres-le-micro ; EI Studio Marchal (A. Marchal, '
                    'SIREN 009 245 630, graphiste, formule Complète, déclaration contrôlée depuis le 01/01/2027 sur option) pour N11.16 et '
                    'N11.17 ; données dans donnees-fixes-w7.md',
        'autres': ['b : montrer le bilan d’ouverture après le micro avec une seconde EI fictive, en Complète, au lieu de l’état '
                   'illustratif'],
        'pages': 'lot W8, partie régime micro',
        'marque': 'QM217',
    },
    'QM218': {
        'titre': 'Page à part E3.1-parametres-fiscaux-micro-entrepreneur : de la SAS à l’entreprise individuelle',
        'option_a': 'la page à part montre EI Atelier Lemoine au lieu de SAS Lebrun Mobile : le réglage « Régime d’imposition des '
                    'bénéfices » n’existe que pour une entreprise individuelle à l’impôt sur le revenu, une SAS ne l’a jamais ; la case '
                    '« Micro-entrepreneur » devient ce réglage daté, en ajout seul',
        'autres': ['b : garder SAS Lebrun Mobile et retirer seulement la case (la page ne montrerait plus le réglage, à dessiner '
                   'ailleurs)'],
        'pages': 'images-module-1d/images-module-03-E3.1-parametres-fiscaux-micro-entrepreneur.html et N3.12 (lot W8)',
        'marque': 'QM218',
    },
    'QM219': {
        'titre': 'Alerte du plafond du micro : « À faire » seulement, sans la cloche',
        'option_a': 'l’alerte va à l’« À faire » de l’espace de la société, au propriétaire et à l’administrateur qui peut modifier les '
                    'réglages fiscaux, sans montant ; aucun état de la cloche ne se dessine, la règle ne l’y met pas',
        'autres': ['b : dessiner aussi l’alerte dans la cloche (à faire trancher par l’éditeur : la règle ne le dit pas)'],
        'pages': 'N11.15-a-faire-plafond-du-micro (lot W8)',
        'marque': 'QM219',
    },
    'QM220': {
        'titre': 'Livre des recettes : ventes et services, et totaux',
        'option_a': 'le livre des recettes distingue, ligne par ligne, les ventes de marchandises et les prestations de services, et donne '
                    'sous le tableau « Dont ventes » et « Dont services » de la période ; les totaux du trimestre et de l’année se lisent '
                    'en changeant la période, comme le dit l’aide (la période de novembre montrée n’en a pas d’autre)',
        'autres': ['b : ajouter sous le tableau les totaux du trimestre et de l’année en cours'],
        'pages': 'N11.13-livre-des-recettes, C11.6-micro-entrepreneur-livres-seulement (lot W8)',
        'marque': 'QM220',
    },
    'QM221': {
        'titre': 'Ce qui ne se dessine pas dans W7 et W8',
        'option_a': 'ne se dessinent pas : l’état de « Recettes » (N10.6) d’un BNC hors de la Complète, « Cette liste ne remplace pas… », '
                    'que la règle décrit en entier ; une fenêtre propre à la connexion du compte d’un établissement, la même que celle de '
                    'la société (N23.8), au titre près ; le retour au régime micro après un régime réel ; les sœurs vides de N11.13 '
                    '(livre-sans-recette, registre-des-achats, registre-non-demande), dont l’écran n’a pas de colonne à changer',
        'autres': ['b : les dessiner dans un lot W9'],
        'pages': '—',
        'marque': 'QM221',
    },
    'QM222': {
        'titre': 'Galeries des parties 03, 11 et 23 dans le lot, et branche « galerie » de la porte',
        'option_a': 'les trois galeries sont des pages du lot W8, de façon « galerie » : elles changent à leur place après les écrans '
                    '(chapeau, nombres, cartes retirées, titres, cartes nouvelles), sans image, sans bande et sans capture ; '
                    'verif/porte-lot-w.py reçoit la branche « galerie » de etude-abonnements/verif/porte-lot-ab.py (pas d’image, de '
                    'rapport de capture ni de ligne de bande pour cette façon), sans rien changer pour les autres lots',
        'autres': ['b : changer les galeries hors des lots, à la main, après la porte'],
        'pages': 'images-module-03/index.html, images-module-11/index.html, images-module-23/index.html (lot W8)',
        'marque': 'QM222',
    },
}

_INCIDENTES = [
    'images-module-1d/images-module-24-E24.6-a-faire-changement-de-prix.html',
    'images-module-1d/images-module-24-E24.6-a-faire-moyen-de-paiement.html',
    'images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html',
    'images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html',
    'images-module-1d/images-module-25-E25.2-societe-mise-en-demeure.html',
    'images-module-1d/images-module-25-E25.2-societe-suspension-levee.html',
    'images-module-1d/images-module-25-E25.7-etablissement-bandeau-suspendu.html',
    'images-module-1d/images-module-25-E25.8-a-faire-actes-de-l-editeur-administrateur.html',
    'images-module-1d/images-module-25-E25.8-a-faire-actes-de-l-editeur-proprietaire.html',
    'images-module-24/N24.8-changement-de-prix.html',
    'images-module-24/N24.8-prelevement-rejete.html',
    'images-module-24/N24.8-sans-moyen.html',
    'images-module-24/N24.8-suspension-annoncee.html',
    'images-module-1c/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html',
    'images-module-1c/images-module-25-E25.8-a-faire-actes-de-l-editeur-administrateur.html',
]

PAGES_RELUES = [{'page': p, 'raison': 'lot W7 (QM214, option a) : l’entrée « les notifications n’arrivent plus » de Vincennes, dans '
                 'une liste « À faire » dessinée pour un autre sujet, ne change pas ; l’écran qui la définit, E23.9-a-faire-societe, '
                 'la corrige'} for p in _INCIDENTES] + [
    {'page': 'images-module-1d/images-module-25-E25.1-journal-d-audit-actes-de-l-editeur.html',
     'raison': 'lot W7 : la page à part n’a plus les entrées « Secret des notifications changé » ni « Compte de paiement en ligne '
               'branché » de sa page d’origine ; rien à changer'},
    {'page': 'images-module-1d/images-module-25-E25.1-journal-d-audit-intervention-de-l-editeur.html',
     'raison': 'lot W7 : la page à part n’a plus les entrées « Secret des notifications changé » ni « Compte de paiement en ligne '
               'branché » de sa page d’origine ; rien à changer'},
    {'page': 'images-module-25/N25.1-connexion-cle-de-securite.html',
     'raison': 'lot W7 : « branchée » y parle d’une clé de sécurité, pas d’un compte Stripe'},
    {'page': 'images-module-11/N11.11-entrepreneur-individuel.html',
     'raison': 'lot W8 : « Micro-entreprise » y est la taille de l’entreprise (C. com., D. 123-200) d’un entrepreneur individuel au '
               'régime réel, pas le régime micro ; rien à changer'},
    {'page': 'images-module-11/N11.11-societe-micro-entreprise.html',
     'raison': 'lot W8 : « Micro-entreprise » y est la taille d’une SARL (C. com., D. 123-200), pas le régime micro ; rien à changer'},
    {'page': 'images-module-11/N11.13-livre-sans-recette.html',
     'raison': 'lot W8 (QM221) : livre vide, sans colonne « Nature » à montrer ; la distinction ventes et services se dessine sur '
               'N11.13-livre-des-recettes'},
    {'page': 'images-module-11/N11.13-registre-des-achats.html',
     'raison': 'lot W8 (QM221) : le registre des achats n’a pas la distinction des ventes et des services'},
    {'page': 'images-module-11/N11.13-registre-non-demande.html',
     'raison': 'lot W8 (QM221) : le registre non demandé ne change pas'},
    {'page': 'images-module-11/N11.1-tenue-hors-de-piliqi.html',
     'raison': 'lot W8 : page de départ de N11.1-tenue-sortie-du-micro, qui montre le cas de l’entreprise sortie du micro ; elle-même '
               'ne change pas'},
    {'page': 'images-module-1d/images-module-11-E11.6-comptabilite-tenue-hors-de-piliqi.html',
     'raison': 'lot W8 : tenue hors de PILIQI d’une SAS, sans régime micro ; le texte sur le FEC relève de la formule (S051), pas de '
               'S067'},
    {'page': 'site-public/SP5-pour-votre-activite.html',
     'raison': 'lot W8 : « PILIQI tient de lui-même votre livre des recettes et, si vous vendez des marchandises ou de l’hébergement, '
               'votre registre des achats » s’accorde avec la règle du micro ; rien à changer'},
    {'page': 'site-public/SP8-abonnements.html',
     'raison': 'lot W8 : « Micro-entrepreneur et franchise en base : livre des recettes, plafonds suivis » s’accorde avec la règle ; '
               'rien à changer'},
    {'page': 'images-module-10/N10.6-recettes-documents-et-banque.html',
     'raison': 'lot W8 (QM221) : « Recettes » d’un BNC hors de la Complète n’est pas dessiné ; les pages N10.6 ne changent pas'},
]

CONTROLES_W7 = [
    {'sorte': 'personnes', 'script': 'c-personnes.py', 'quoi': 'noms, initiales, rôle de l’en-tête',
     'a_surveiller': 'R. Lemoine (« RL », Propriétaire, EI Atelier Lemoine) sur E3.1, N3.12, N11.1-tenue-sortie-du-micro, N11.14, N11.15 ; '
                     'A. Marchal (« AM », Propriétaire, EI Studio Marchal, hors du tableau des comptes : même rôle sur N11.16 et N11.17)'},
    {'sorte': 'identifiants', 'script': 'c-identifiants.py', 'quoi': 'SIREN, sélecteur, avatar',
     'a_surveiller': 'SIREN 008 123 465 (« AT », ATELIER LEMOINE) et 009 245 630 (« ST », STUDIO MARCHAL), clés de Luhn justes ; '
                     'aucun acct_ sur une page d’un établissement'},
    {'sorte': 'calculs, totaux', 'script': 'c-calculs.py, c-totaux.py', 'quoi': 'sommes',
     'a_surveiller': 'N11.13 et C11.6 (358,30 + 677,00 = 1 035,30) ; N11.14 (11 419,60 au débit et au crédit) ; N11.16 (1 770,00 et '
                     '158,39) ; N11.17 (2 499,00, 833,00, 933,00, 1 566,00)'},
    {'sorte': 'états', 'script': 'c-etats.py', 'quoi': 'un mot, une couleur',
     'a_surveiller': 'Connecté, Non connecté, Coupé, Débranché, À reconnecter, À compléter chez Stripe, En erreur, À confirmer (QM213) ; '
                     'À venir, Brouillon'},
    {'sorte': 'dates', 'script': 'c-dates.py', 'quoi': 'dates, jour des images',
     'a_surveiller': '01/01/2028 « À venir » (E3.1, N11.1-tenue-sortie-du-micro), bilan d’ouverture du 01/01/2028 en brouillon (N11.14) ; '
                     'fins de lecture 20/02/2029, 28/02/2029, 03/03/2029'},
    {'sorte': 'documents', 'script': 'c-documents.py', 'quoi': 'numéros, dates, montants',
     'a_surveiller': 'FAC-MTR-2027-000394, 177,06 €, PS-7Q2F-0A91, REC-MTR-00671 (N23.13)'},
    {'sorte': 'stripe', 'script': 'c-stripe.py', 'quoi': 'Stripe nommé',
     'a_surveiller': 'N23.11 ×4, N23.12, N23.13 ×2, EM23.3-email-alerte-de-securite-debranche'},
]

DOUTES_W7 = [
    'Écart avec la consigne : la consigne voulait que la fenêtre du titulaire refusé devienne l’avertissement S258 ; le plan la retire '
    '(N23.6, dessinée sur le panneau de l’établissement) et dessine l’avertissement dans l’espace de la société '
    '(N23.11-confirmer-le-compte-stripe-nom-different), parce que la règle écrite met la connexion dans « Intégrations » (QM210, QM216).',
    'La porte (verif/porte-lot-w.py) ne vérifie pas les lignes « Retiré · » sans flèche : leurs textes cités ne se relisent qu’avec '
    'scripts/w7_couverture.py, qui les trouve tous au commit 150ac2d5 ; après le dessin, la relecture de ces retraits (identifiant '
    'Stripe, titulaire, dernière notification sur les pages d’un établissement) est à faire à la main ou par ce script adapté.',
    'Données d’exemple de EI Atelier Lemoine : son livre des recettes de novembre 2027 (1 035,30 €) est loin du plafond du micro, que '
    'N11.15 dit dépassé en 2026 et 2027 ; la règle « Zéro erreur » ne demande pas l’accord des données d’une page à l’autre, et '
    'N11.15 ne dit aucun montant ; un relecteur peut pourtant le relever (QM217 : une autre EI est possible).',
    'QM214 : quinze pages d’autres parties gardent l’entrée « les notifications n’arrivent plus » ; l’option b les corrige par un '
    'lot W9.',
    'La règle écrite garde « Couper le compte » permis pendant la suspension (integrations-et-paiement-en-ligne.md, « Pendant la '
    'suspension, “Couper le compte” reste permis ») : le plan la suit (QM212), sans dessiner d’état de la suspension.',
    'N11.14-bilan-d-ouverture-apres-le-micro montre EI Atelier Lemoine dans la Complète alors que ses autres pages la montrent dans '
    'l’Essentielle (QM217, état illustratif).',
    'Les lignes « Pages retirées » se lisent dans le dossier de travail par controles/pages.py : elles s’écrivent avant la porte de '
    'W7, sinon les vingt pages retirées restent suivies.',
    'Les lignes proposées pour etude-u/etats-et-couleurs.md (QM213) ne sont pas écrites : c-etats.py ne compte une pastille que dans '
    'une colonne « État » ou « Statut » ou pour un mot vu deux fois dans ces colonnes, ce qui n’arrive à aucun état du compte Stripe '
    'au commit 150ac2d5 (aucune erreur « hors tableau » à la porte de W6) ; si la porte en trouve, les lignes s’écrivent d’abord.',
]
