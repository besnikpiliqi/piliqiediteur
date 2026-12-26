"""Écrit etude-w16/classement.json et etude-w16/citations.json (étude W16, 20/12/2026).

citations.json :
- « citees » : chaque renvoi aux règles que l'étude, les consignes et le classement donnent pour juste,
  « fichier:ligne » → fragment (ou liste de fragments) recopié de cette ligne ;
- « perimees » : chaque renvoi que W16 corrige (vieux numéro de ligne d'une page), avec ce que dit
  aujourd'hui sa ligne (« dit ») et les renvois justes qui le remplacent (« se_lit »).

Lancer : python3 -I outils-etude/ecrire_classement.py (écrit seulement ces deux fichiers).
"""
import json
import os

ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CITEES = {
    "abonnements-formules.md:36": "l'établissement compris se fixe chaque jour : c'est le siège",
    "achats-et-stock.md:83": "donne en PDF et en Excel, à la date choisie (la fin du dernier exercice proposée, jamais une date à venir)",
    "cabinet-hors-des-etablissements.md:22": "Ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques du tableau de bord de leur client",
    "cabinets.md:24": "un cabinet naît avec au moins un établissement (son siège, et ses bureaux s'il en a plusieurs)",
    "cabinets.md:30": "une liste d'étapes (saisir le code du courrier, faire vérifier l'inscription à l'Ordre, créer ses membres et déclarer ses experts-comptables, inviter ses clients, composer l'équipe de chaque dossier)",
    "cabinets.md:40": "Accueil : un seul pour tout compte du cabinet",
    "cabinets.md:43": "seul son propriétaire voit les invitations et les demandes",
    "cabinets.md:44": "Il invite depuis le dossier du client, uniquement par son SIREN",
    "cabinets.md:45": "Une invitation ou une demande sans réponse expire 7 × 24 heures après son envoi",
    "cabinets.md:46": "Une invitation que PILIQI rend caduque se montre au cabinet « Close », sans la raison",
    "cabinets.md:96": "Au plus 50 invitations et demandes de lien par cabinet sur les 24 heures glissantes",
    "caisse-et-clotures.md:19": "Les titres-restaurant et les chèques-vacances sont des modes de paiement de tout établissement",
    "caisse-et-clotures.md:21": "PILIQI ne contrôle pas les produits payés en titres-restaurant",
    "caisse-et-clotures.md:120": "Registre signé",
    "charges-et-tva.md:32": [
        "« Location d'un véhicule de tourisme » `6135`, « Entretien et réparations » `615`, « Entretien d'un véhicule de tourisme » `6155`",
        "« Indemnités kilométriques » `6251`",
        "ce dernier ne se choisissant qu'au dépôt d'un trajet",
    ],
    "comptabilite-cloture-banque-et-tresorerie.md:30": "l'écriture du stock et les dotations proposées se valident ou se corrigent, jamais « Sans objet »",
    "comptabilite-cloture-banque-et-tresorerie.md:31": [
        "datée du dernier jour de l'exercice",
        "elle ne s'extourne jamais, la clôture suivante l'annulant comme stock initial",
    ],
    "comptabilite-cloture-banque-et-tresorerie.md:33": "les charges et produits constatés d'avance et les provisions se saisissent en écritures d'inventaire, PILIQI n'en calculant aucun",
    "comptabilite.md:17": "« Tenue par mon cabinet », seulement quand le lien ouvre au cabinet tous les établissements",
    "comptabilite.md:62": "`4684` « Remboursements aux clients à rapprocher » par chèque ou par virement",
    "comptabilite.md:68": "`4684` « Remboursements aux clients à rapprocher »",
    "comptes-et-equipe.md:51": "Il n'a jamais les droits de la société (identité et réglages fiscaux",
    "connexion-et-securite.md:33": "obligatoire pour le propriétaire, pour tout administrateur et pour tout compte d'un cabinet",
    "connexion-et-securite.md:34": "Le propriétaire et l'administrateur la mettent en service à leur première connexion",
    "connexion-et-securite.md:45": "« Ce geste demande la double authentification : activez-la. »",
    "declaration-de-tva.md:36": "le chef de mission le relance à la main, une fois par jour au plus et par CA3, ce qui renvoie au propriétaire le même avis, par la cloche et par un e-mail sans contenu ; aucune relance ne part d'elle-même",
    "demonstration.md:17": "La démonstration de PILIQI est sa maquette, pour toujours",
    "demonstration.md:18": "elle remplace le site de démonstration (copies, bases modèles, lien de chaque société",
    "documents-de-vente.md:32": [
        "« RP » : reçus de paiement",
        "« RAC » : reçus d'acompte",
        "« ACC » : acceptations en ligne",
    ],
    "documents-de-vente.md:34": "« TK-MTR-2027-000123 »",
    "documents-de-vente.md:110": "un reçu d'acompte numéroté à un particulier",
    "documents-de-vente.md:111": "le reçu d'acompte a sa série « RAC »",
    "echanges-cabinet-client.md:28": "il quitte les listes et les nombres du comptable, reste dans « Vos dépôts » de la société",
    "ecrans.md:17": "Les écrans venus avec la maquette unique ne se touchent pas",
    "ecrans.md:43": [
        "une page publique par geste, rangée comme les menus",
        "elle ne montre ni droits ni rôles",
    ],
    "ecrans.md:65": "chaque état a une couleur et un mot",
    "emails-audit-fichiers.md:77": "les éditions et les listes s'exportent en CSV et en XLSX",
    "equipe-du-cabinet.md:43": "chacun saisit son temps passé, que le signataire et le chef de mission lisent pour leur dossier",
    "equipe-du-cabinet.md:60": "Créer un dossier ne lit jamais les sociétés inscrites",
    "equipe-du-cabinet.md:61": "Un dossier est non lié, en invitation, lié ou au lien terminé",
    "equipe-du-cabinet.md:63": "Chaque dossier porte un établissement de facturation du cabinet",
    "facture-electronique.md:45": [
        "ouvre une fenêtre qui demande le type de la charge, sans lequel elle ne se crée pas",
        "« Abonnements et logiciels » pour une facture de PILIQI ; sinon le type de la dernière charge validée du même fournisseur",
        "porte son jeton, et la facture reçue passe à « Importée en charge »",
    ],
    "facture-electronique.md:50": [
        "en charge « à valider » de « Toute la société »",
        "le geste porte son jeton et la facture passe à « Importée en charge »",
    ],
    "isolation-cabinets.md:75": "un compte de paiement des impôts ne se modifie jamais : un changement crée un nouveau compte",
    "nouveau-piliqi.md:35": "Menus des images de la maquette",
    "organisation-du-travail.md:20": "tout le reste : Sonnet 5.5, high",
    "nouveau-piliqi.md:36": "le zéro erreur vaut pour le code, pas pour la maquette",
    "paiements-et-avoirs.md:14": "le montant d'un paiement est égal au total imputé",
    "paiements-et-avoirs.md:16": "Une vente se règle en un ou plusieurs modes",
    "paiements-et-avoirs.md:17": "Les titres-restaurant et les chèques-vacances sont des modes de tout établissement",
    "paiements-et-avoirs.md:19": "leur somme ne dépasse jamais le restant dû",
    "paiements-et-avoirs.md:21": "Un paiement a une date de réception, au plus tard le jour de sa saisie",
    "paiements-et-avoirs.md:22": "Date de réception de chaque mode",
    "paiements-et-avoirs.md:26": "Une vente dont le TTC dépasse 1 000,00 € ne se paie pas en espèces",
    "paiements-et-avoirs.md:27": "Le plafond passe à 10 000,00 €",
    "paiements-et-avoirs.md:28": "Les deux plafonds sont des paramètres datés",
    "paiements-et-avoirs.md:29": "Les espèces restent toujours un moyen accepté",
    "paiements-et-avoirs.md:43": "Paiement reçu avant tout document de sa vente",
    "paiements-et-avoirs.md:53": "Un paiement erroné se corrige par une contre-passation",
    "paiements-et-avoirs.md:55": "Une contre-passation saisie par un compte porte un motif",
    "paiements-et-avoirs.md:56": "Sa date est celle du rejet",
    "societe-et-etablissements.md:96": "l'écran disant « établissement principal », jamais « siège » : il ne change ni le siège lu au répertoire Sirene, ni le territoire du siège",
    "tva-exigible-et-regimes.md:74": "et le mot de passe à un compte qui ne l'a pas",
}

R133 = ["cabinets.md:43", "cabinets.md:44", "cabinets.md:45", "cabinets.md:46", "cabinets.md:96"]
PERIMEES = {
    "cabinets.md:24": {"dit": "Établissement et honoraires", "se_lit": ["cabinet-hors-des-etablissements.md:22"]},
    "cabinets.md:70": {"dit": "À toute fin d'un lien décidée du côté du client", "se_lit": R133},
    "cabinets.md:71": {"dit": "Aucun geste de PILIQI ne lie un accès, une remise, une copie ni la fin d'un lien au paiement des honoraires", "se_lit": R133},
    "cabinets.md:72": {"dit": "les téléchargements prêts qu'ils servaient deviennent « Expiré »", "se_lit": R133},
    "comptabilite.md:16": {"dit": "« Tenue dans PILIQI », par défaut", "se_lit": ["comptabilite.md:17"]},
    "equipe-du-cabinet.md:41": {"dit": "gestionnaire de paie : la paie, la DSN et les données des salariés du dossier", "se_lit": ["equipe-du-cabinet.md:43"]},
    "equipe-du-cabinet.md:56": {"dit": "Un membre du cabinet suspendu garde ses rôles", "se_lit": ["equipe-du-cabinet.md:60"]},
    "equipe-du-cabinet.md:57": {"dit": "Avant de valider le retrait, le propriétaire voit les dossiers", "se_lit": ["equipe-du-cabinet.md:61"]},
    "equipe-du-cabinet.md:59": {"dit": "Dossiers du cabinet : un cabinet tient ses dossiers par SIREN", "se_lit": ["equipe-du-cabinet.md:63"]},
    "nouveau-piliqi.md:34": {"dit": "Ordre de priorité", "se_lit": ["nouveau-piliqi.md:35"]},
    "tableau-de-bord.md:31": {"dit": "le stock à surveiller", "se_lit": ["cabinets.md:40"]},
}

M2FA = "Sans double authentification, PILIQI demande votre mot de passe."

CLASSEMENT = [
    {
        "num": "P01",
        "lot": "W16a",
        "element": "Numéro du reçu de paiement « REC-MTR-00665 » (et « REC-MTR-00671 », « REC-RRN-00118 », « REC-RRN-00051 ») ; reçu d'acompte « ACC-RRN-2027-000019 » d'un particulier.",
        "regle": "documents-de-vente.md:32 ; documents-de-vente.md:34 ; documents-de-vente.md:110 ; documents-de-vente.md:111",
        "deja_dessine": ["images-module-06/F6.16-fiche-facture-numero-du-recu.html"],
        "decision": "à corriger",
        "raison": "45 pages montrent un numéro « REC-… » à l'écran (hors bande ; les pages depart-* ne changent jamais) : 27 se corrigent, section W16a-1 (7 pages de Claude, 1 copie, 19 pages à part de images-module-1d) ; les 18 autres sont des écrans de la maquette unique, qui gardent leur numéro, leur page à part étant parmi les 27 (ecrans.md:17). La série des reçus de paiement est « RP », au format préfixe, code de l'établissement, année et six chiffres (documents-de-vente.md:32, documents-de-vente.md:34), comme F6.16-fiche-facture-numero-du-recu.html. Section W16a-2 : « ACC » est la série des acceptations en ligne ; le reçu d'acompte d'un particulier prend « RAC » (documents-de-vente.md:110, documents-de-vente.md:111), sur une page à part. Le point de l'étude renvoyait à caisse-et-clotures.md:120, qui est le registre signé : la série se lit dans documents-de-vente.md.",
    },
    {
        "num": "P02",
        "lot": "W16b",
        "element": "Carte « Ma démonstration » et geste « Créer ma démonstration » ; étape « Ouvrir ma démonstration » du menu du cabinet.",
        "regle": "demonstration.md:17 ; demonstration.md:18 ; cabinets.md:30",
        "deja_dessine": [
            "images-module-26/F26.17-tableau-de-bord-societe-ma-demonstration.html",
            "images-module-1d/images-module-09-E9.8-a-faire-nomination-deja-decidee.html",
            "images-module-20/N20.4-carte-apres-verifie-administrateur.html",
        ],
        "decision": "à corriger",
        "raison": "La démonstration propre à une société ou à un cabinet n'existe plus : celle de PILIQI est sa maquette (demonstration.md:17, demonstration.md:18). Section W16b-1 : la carte se retire de 41 pages (17 de Claude, 1 du cabinet, 20 pages à part, 3 copies), comme W15g-1 et W15d-4 l'ont fait sur leurs pages nouvelles ; F26.17 la montre déjà retirée. Section W16b-2 : l'étape « Ouvrir ma démonstration » n'est pas dans la liste des étapes du cabinet (cabinets.md:30), 1 page du cabinet. La partie 22 ne change pas.",
    },
    {
        "num": "P03",
        "lot": None,
        "element": "« (siège) » après le nom d'un établissement.",
        "regle": "societe-et-etablissements.md:96 ; abonnements-formules.md:36 ; cabinets.md:24",
        "deja_dessine": [],
        "decision": "laissé (pas une erreur)",
        "raison": "111 pages du commit c34554af portent « (siège) » : 25 pages depart-*, qui ne changent jamais, et 86 pages, toutes à l'écran. 47 disent « Métropole (siège) » dans la liste des établissements de l'abonnement (N24.1, ses pages à part et ses copies) : c'est le siège, établissement compris du forfait (abonnements-formules.md:36) ; 39 disent « Lyon 9e (siège) », l'établissement du cabinet Exemple qui est son siège (cabinets.md:24). Aucune ne donne l'indication de l'établissement principal, que l'écran nomme « établissement principal » ; le siège lu au répertoire Sirene et le territoire du siège restent (societe-et-etablissements.md:96). « Siège (SIE) » est le nom d'un établissement, « Siège social » une adresse.",
    },
    {
        "num": "P04a",
        "lot": "W16d",
        "element": "« Modifier » sur chaque compte de paiement des impôts (N17.8).",
        "regle": "isolation-cabinets.md:75",
        "deja_dessine": [
            "images-module-17/N17.8-retirer-un-compte-de-paiement-fenetre.html",
            "images-module-17/N17.8-compte-de-paiement-retire.html",
        ],
        "decision": "à corriger",
        "raison": "Un compte de paiement des impôts ne se modifie jamais : un changement crée un nouveau compte (isolation-cabinets.md:75). Section W16d-2 : « Modifier » se retire sur les 2 pages N17.8 qui le montrent (pages de Claude) ; « Retirer » reste, comme W15e-3 et W15e-4.",
    },
    {
        "num": "P04b",
        "lot": "W16a ; W16c ; W16d ; W16e",
        "element": "Aide « " + M2FA + " » sous le code à 6 chiffres.",
        "regle": "connexion-et-securite.md:33 ; connexion-et-securite.md:34 ; connexion-et-securite.md:45",
        "deja_dessine": [],
        "decision": "à corriger",
        "raison": "Aucune règle ne remplace le code par le mot de passe : la double authentification est obligatoire pour le propriétaire, tout administrateur et tout compte d'un cabinet (connexion-et-securite.md:33, connexion-et-securite.md:34), et un geste qui l'exige se refuse sans elle (connexion-et-securite.md:45). La phrase se retire de 88 pages, la première phrase de l'aide restant : W16a-3 (3), W16c-1 (38), W16d-1 (37), W16e-4 (10 pages à part). La partie 22 ne change pas.",
    },
    {
        "num": "P04c",
        "lot": None,
        "element": "Aide « " + M2FA + " » de la fenêtre « Choisir un régime sans TVA » (images-module-1d/images-module-10-E10.3-regime-sans-tva-fenetre.html).",
        "regle": "tva-exigible-et-regimes.md:74 ; connexion-et-securite.md:33 ; comptes-et-equipe.md:51",
        "deja_dessine": [],
        "decision": "à trancher (contradiction de règles)",
        "raison": "Enregistrer un réglage fiscal commun demande « le mot de passe à un compte qui ne l'a pas » (tva-exigible-et-regimes.md:74), quand la double authentification est obligatoire au propriétaire et à l'administrateur (connexion-et-securite.md:33), seuls à changer ces réglages (comptes-et-equipe.md:51). La page n'est dans aucun lot ; point 4 de « Pour l'appelant ».",
    },
    {
        "num": "P05",
        "lot": "W16a",
        "element": "R17.1 : « dans 18 jours » dans des états datés après le 03/12/2027 ; la bande fait de « Relancer le client » un message du dossier.",
        "regle": "declaration-de-tva.md:36 ; nouveau-piliqi.md:36",
        "deja_dessine": [],
        "decision": "à corriger",
        "raison": "Erreur visible sur un seul écran (nouveau-piliqi.md:36) : chaque état est daté de son dernier geste daté, et l'échéance vers le 21/12/2027 se compte depuis lui. Sections W16a-4 à W16a-7, 9 pages du cabinet et 1 copie : 11 jours (10/12/2027, 4 pages et la copie F14.11a), 8 jours (13/12/2027, R17.1-tva-envoyee-pour-accord.html), 7 jours (14/12/2027, 3 pages), 4 jours (17/12/2027, R17.1-tva-noter-le-depot.html). Sur R17.1-tva-envoyee-pour-accord.html, une ligne de bande dit la relance à la main, une fois par jour au plus, par la cloche et un e-mail sans contenu (declaration-de-tva.md:36). W16a-9 : R17.1-tva-relance-envoyee.html, page dessinée par W15 (état du 13/12/2027, accord relancé), passe aussi à « dans 8 jours » ; elle montre déjà la relance juste.",
    },
    {
        "num": "P06a",
        "lot": "W16a",
        "element": "N17.4 : « Chacun saisit son temps passé et ne voit que le sien (equipe-du-cabinet.md l. 41). »",
        "regle": "equipe-du-cabinet.md:43",
        "deja_dessine": [],
        "decision": "à corriger",
        "raison": "La règle (equipe-du-cabinet.md:43) ouvre le temps de chacun au signataire et au chef de mission de son dossier ; la ligne 41 parle du gestionnaire de paie et du juriste. Section W16a-8, sur N17.4-mon-temps-saisie-et-semaine.html et N17.4-mon-temps-corrigee-retiree-facturee.html (page dessinée par W15), toutes deux du cabinet et faites pour Inès B. : la phrase et son renvoi changent. Les bandes d'autres pages qui citent encore la ligne 41 sont laissées (point 10).",
    },
    {
        "num": "P06b",
        "lot": "W16g",
        "element": "R13.3-dossiers-proprietaire : renvois de la bande à des lignes qui ont bougé.",
        "regle": "equipe-du-cabinet.md:60 ; equipe-du-cabinet.md:61 ; equipe-du-cabinet.md:63 ; cabinets.md:40 ; cabinets.md:43 ; cabinets.md:44 ; cabinets.md:45 ; cabinets.md:46 ; cabinets.md:96 ; cabinet-hors-des-etablissements.md:22 ; nouveau-piliqi.md:35 ; comptabilite.md:17",
        "deja_dessine": [],
        "decision": "à corriger",
        "raison": "Section W16g-6, en bande seule, sur R13.3-dossiers-proprietaire.html et sa copie F26.22 : une ligne de bande donne, pour chaque vieux renvoi (equipe-du-cabinet.md:57, cabinets.md:70, equipe-du-cabinet.md:56, cabinets.md:24, cabinets.md:71, cabinets.md:72, equipe-du-cabinet.md:59, tableau-de-bord.md:31, nouveau-piliqi.md:34, comptabilite.md:16), la ligne où la règle se lit aujourd'hui. Rien ne change à l'écran ; les lignes d'avant de la bande restent.",
    },
    {
        "num": "P07a",
        "lot": "W16g",
        "element": "N11.9, travaux d'inventaire : bulle « s'extourne d'elle-même », « Sans objet » sur l'écriture du stock et les dotations, charge constatée d'avance calculée par PILIQI (1 336,00 €).",
        "regle": "comptabilite-cloture-banque-et-tresorerie.md:30 ; comptabilite-cloture-banque-et-tresorerie.md:31 ; comptabilite-cloture-banque-et-tresorerie.md:33",
        "deja_dessine": ["images-module-11/N11.9-valider-les-dotations.html"],
        "decision": "à corriger",
        "raison": "L'écriture du stock ne s'extourne jamais (comptabilite-cloture-banque-et-tresorerie.md:31) ; l'écriture du stock et les dotations se valident ou se corrigent, jamais « Sans objet » (comptabilite-cloture-banque-et-tresorerie.md:30) ; PILIQI ne calcule aucune charge constatée d'avance (comptabilite-cloture-banque-et-tresorerie.md:33). Sections W16g-1 (3 pages de Claude : bulle, deux menus « Sans objet » retirés, ligne des charges constatées d'avance en saisie à la main, recopiées de N11.9-valider-les-dotations.html, page de W15), W16g-2 (lecture seule et ses 2 copies) et W16g-3 (tout validé, bulle seule). Le point de l'étude ne nommait que N11.9-valider-le-stock.html : les mêmes erreurs sont sur ces 7 pages. W16g-7 : la carte N11.9-travaux-d-inventaire.html de la galerie de la partie 11 dit « les charges constatées d’avance, saisies à la main ».",
    },
    {
        "num": "P07b",
        "lot": None,
        "element": "N11.9-valider-une-charge-constatee-d-avance.html : fenêtre qui valide la charge constatée d'avance que PILIQI proposerait.",
        "regle": "comptabilite-cloture-banque-et-tresorerie.md:30 ; comptabilite-cloture-banque-et-tresorerie.md:33",
        "deja_dessine": [],
        "decision": "à trancher hors de W16",
        "raison": "Toute la fenêtre repose sur un calcul que la règle exclut (comptabilite-cloture-banque-et-tresorerie.md:33) ; aucune correction ne la garde sans inventer un écran. La laisser (page d'archive) ou la redessiner en saisie à la main se décide hors de W16 : point 3 de « Pour l'appelant ».",
    },
    {
        "num": "P08",
        "lot": "W16e ; W16g",
        "element": "Compte « 4674 » des remboursements aux clients à rapprocher.",
        "regle": "comptabilite.md:62 ; comptabilite.md:68",
        "deja_dessine": [],
        "decision": "à corriger",
        "raison": "Le compte est 4684 « Remboursements aux clients à rapprocher » (comptabilite.md:62, comptabilite.md:68). 22 pages disent « 4674 » pour ce compte. Section W16e-1, 18 pages : 12 de Claude (N11.5, N11.7, F16.12, N23.10), 2 copies, 4 pages à part (E23.7) ; les 4 écrans E23.7 de la maquette unique gardent le leur, leur page à part étant parmi les 18 (ecrans.md:17). W16g-7 : la galerie de la partie 11 dit « (compte 4674) » dans la carte de N11.7-remboursements-a-rapprocher.html, corrigé en « (compte 4684) ».",
    },
    {
        "num": "P09",
        "lot": None,
        "element": "Registre signé (images-module-1d/images-module-06-E6.8-registre-attestation-et-archives.html) : export du journal en CSV seulement.",
        "regle": "emails-audit-fichiers.md:77",
        "deja_dessine": ["images-module-1d/images-module-06-E6.8-registre-export-xlsx.html"],
        "decision": "déjà dessiné",
        "raison": "Les listes s'exportent en CSV et en XLSX (emails-audit-fichiers.md:77). W15f-4 dessine l'export XLSX sur sa page à part nouvelle, images-module-06-E6.8-registre-export-xlsx.html ; le bouton CSV de la page d'origine est incomplet, pas faux : rien ne change dans W16.",
    },
    {
        "num": "P10",
        "lot": "W16g",
        "element": "Fenêtre « État du stock à une date » (E5.12) : CSV au lieu d'Excel, date du jour au lieu de la fin du dernier exercice.",
        "regle": "achats-et-stock.md:83",
        "deja_dessine": [],
        "decision": "à corriger",
        "raison": "La fenêtre donne le PDF et l'Excel, à la fin du dernier exercice proposée, jamais une date à venir (achats-et-stock.md:83). Section W16g-4, sur la page à part images-module-05-E5.12-telecharger-etat-du-stock.html : « Excel » à la place de « CSV », 31/12/2026 proposé, aide qui le dit.",
    },
    {
        "num": "P11",
        "lot": "W16h",
        "element": "Page d'aide « Enregistrer un paiement reçu », ouverte par « En savoir plus » de la bulle de la date de réception.",
        "regle": "ecrans.md:43 ; paiements-et-avoirs.md:14 ; paiements-et-avoirs.md:16 ; paiements-et-avoirs.md:17 ; paiements-et-avoirs.md:19 ; paiements-et-avoirs.md:21 ; paiements-et-avoirs.md:22 ; paiements-et-avoirs.md:26 ; paiements-et-avoirs.md:27 ; paiements-et-avoirs.md:28 ; paiements-et-avoirs.md:29 ; paiements-et-avoirs.md:43 ; paiements-et-avoirs.md:53 ; paiements-et-avoirs.md:55 ; paiements-et-avoirs.md:56 ; caisse-et-clotures.md:19 ; caisse-et-clotures.md:21",
        "deja_dessine": [
            "site-public/SP15-aide-emettre-les-factures-repetees.html",
            "site-public/SP14-aide.html",
            "images-module-1d/images-module-06-E6.11-paiement-titres-restaurant-et-bulle.html",
        ],
        "decision": "à dessiner",
        "raison": "Une page publique par geste, rangée comme les menus, sans droits ni rôles (ecrans.md:43). Section W16h-1 : page nouvelle SP16-aide-enregistrer-un-paiement-recu.html, de l'aspect de SP15-aide-emettre-les-factures-repetees.html, avec les idées de QW15-18 (modes, date de réception de chaque mode, bornes, imputation ; mois de la TVA, plafonds des espèces, titres-restaurant, contre-passation). W16h-2 : SP14-aide.html la range sous « Ventes ». W16h-3 : « En savoir plus » de la seule page qui porte déjà ce lien (images-module-06-E6.11-paiement-titres-restaurant-et-bulle.html, page à part, images gardées) mène à SP16.",
    },
    {
        "num": "P12",
        "lot": "W16h",
        "element": "Fenêtres « Importer en charge » qui demandent le type de la charge : facture reçue de frais (N9.4) et facture de PILIQI depuis « À attribuer » (E24.7).",
        "regle": "facture-electronique.md:45 ; facture-electronique.md:50 ; charges-et-tva.md:32",
        "deja_dessine": [
            "images-module-09/N9.4-facture-recue-charge.html",
            "images-module-1d/images-module-24-E24.7-a-attribuer-facture-de-piliqi.html",
            "images-module-1d/images-module-24-E24.7-a-attribuer-importer-en-charge-de-toute-la-societe.html",
        ],
        "decision": "à dessiner",
        "raison": "« Importer en charge » ouvre une fenêtre qui demande le type, préremplie du type de la dernière charge validée du même fournisseur, ou de « Abonnements et logiciels » pour une facture de PILIQI (facture-electronique.md:45, facture-electronique.md:50) ; la liste est celle de PILIQI, sans « Indemnités kilométriques » (charges-et-tva.md:32). W16h-4 : page nouvelle N9.4-importer-en-charge-type.html ; W16h-5 : page à part nouvelle images-module-24-E24.7-importer-en-charge-facture-de-piliqi.html ; W16h-6 : galerie de la partie 9. La bande de images-module-24-E24.7-a-attribuer-importer-en-charge-de-toute-la-societe.html, antérieure à la règle, est laissée (point 6 de « Pour l'appelant »).",
    },
    {
        "num": "P13",
        "lot": "W16f ; W16g",
        "element": "Type de charge « Véhicule de tourisme (achat, location, entretien) ».",
        "regle": "charges-et-tva.md:32",
        "deja_dessine": [],
        "decision": "à corriger",
        "raison": "La liste de PILIQI a « Location d'un véhicule de tourisme » (6135) et « Entretien d'un véhicule de tourisme » (6155) ; l'achat d'un véhicule est une immobilisation (charges-et-tva.md:32). W16f-1 : 34 listes de la fenêtre « Ajouter une charge » (22 de Claude, 12 pages à part). W16g-5 : 11 grilles des charges (5 de Claude, 1 page à part, 5 copies), une ligne par type, la charge de novembre (pièce du 25/11/2027) sur l'entretien. Les types qui manquent à certaines listes (« Matières premières et fournitures », « Autres approvisionnements », « Impôts et taxes ») sont un oubli, laissé (point 7).",
    },
    {
        "num": "P14a",
        "lot": "W16e",
        "element": "Pastille « Nouveau » d'un dépôt du client en couleur d'accent (pastille--accent).",
        "regle": "ecrans.md:65",
        "deja_dessine": [],
        "decision": "à corriger",
        "raison": "Chaque état a une couleur et un mot (ecrans.md:65) ; « Nouveau », dépôt à traiter, est orange comme « Non lu » (etude-u/etats-et-couleurs.md). Section W16e-2 : pastille--attention sur 12 pages du cabinet. Les pages dessinées par W15 l'ont déjà en orange (R15.1-echanges-question-close-et-fil-clos.html) ou ne la montrent pas.",
    },
    {
        "num": "P14b",
        "lot": "W16e",
        "element": "Dépôt « Retiré par J. Morel le 30/11/2027 » encore dans la liste « Dépôts du client » du comptable.",
        "regle": "echanges-cabinet-client.md:28",
        "deja_dessine": [],
        "decision": "à corriger",
        "raison": "Un dépôt retiré quitte les listes et les nombres du comptable et ne reste que dans « Vos dépôts » de la société (echanges-cabinet-client.md:28) : la ligne le contredit. Section W16e-3, sur les 12 pages de W16e-2, et W16e-5, sur R15.1-echanges-question-close-et-fil-clos.html, page dessinée par W15 : la ligne du dépôt « Facture Brico du Parc » se retire. Ces sections peuvent se retirer si l'appelant préfère attendre l'éditeur (point 5 de « Pour l'appelant »).",
    },
]


def main():
    with open(os.path.join(ICI, "citations.json"), "w", encoding="utf-8") as f:
        json.dump({"citees": CITEES, "perimees": PERIMEES}, f, ensure_ascii=False, indent=1)
        f.write("\n")
    with open(os.path.join(ICI, "classement.json"), "w", encoding="utf-8") as f:
        json.dump(CLASSEMENT, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"citations.json : {len(CITEES)} citées, {len(PERIMEES)} périmées ; classement.json : {len(CLASSEMENT)} entrées")


if __name__ == "__main__":
    main()
