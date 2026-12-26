# Écrans du lot W16 : (clé, chemin sous EC sans suffixe, nouveau ?, titre, phrase), par groupe.
# Un écran montré par correction ; le lot corrige 262 pages en tout (LISEZMOI-ECH-W16a à W16h).
LOTS = [
 ("ve", "Ventes et reçus", "Les reçus prennent leur vrai numéro, et la bulle d'un paiement mène à sa page d'aide.", [
  ("N7.3-recu", "images-module-07/N7.3-modele-envoi-d-une-facture", False,
   "Numéro du reçu de paiement",
   "« REC-MTR-00665 » devient « RP-MTR-2027-000001 » : la série des reçus de paiement, par établissement et par année, comme sur la fiche de la facture. 27 pages."),
  ("E8.4-acompte", "images-module-1d/images-module-08-E8.4-fiche-facture-chantier", False,
   "Reçu de l'acompte d'un particulier",
   "« Reçu ACC… » devient « Reçu RAC-RRN-2027-000019 » : la série des reçus d'acompte."),
  ("E6.11-bulle", "images-module-1d/images-module-06-E6.11-paiement-titres-restaurant-et-bulle", False,
   "« En savoir plus » d'un paiement",
   "Le lien de la bulle de la date de réception ouvre maintenant la page d'aide « Enregistrer un paiement reçu »."),
 ]),
 ("ca", "Site public", "La page d'aide qui manquait, rangée sous « Ventes ».", [
  ("SP16-aide", "site-public/SP16-aide-enregistrer-un-paiement-recu", True,
   "Aide · Enregistrer un paiement reçu",
   "Les idées en 8 points de QW15-18 : date de réception, mode, imputation sur une ou plusieurs factures, paiement trop élevé, erreur."),
  ("SP14-aide", "site-public/SP14-aide", False,
   "Aide : la liste des pages",
   "« Enregistrer un paiement reçu » rejoint la rubrique « Ventes »."),
 ]),
 ("cb", "Code à 6 chiffres", "La phrase « Sans double authentification, PILIQI demande votre mot de passe. » quitte 89 pages : le mot de passe ne remplace jamais le code (QW16-1).", [
  ("E10.3-regime", "images-module-1d/images-module-10-E10.3-regime-sans-tva-fenetre", False,
   "Choisir un régime sans TVA",
   "La fenêtre d'un réglage fiscal commun demande le code à 6 chiffres, sans autre voie."),
  ("N24.4-resilier", "images-module-24/N24.4-resilier-fenetre", False,
   "Résilier l'abonnement",
   "Même correction sur les fenêtres de l'abonnement, de la TVA, de la facture électronique et de l'équipe."),
  ("N17.8-comptes", "images-module-17/N17.8-reglages-fiscaux-comptes-de-paiement-des-impots", False,
   "Comptes de paiement des impôts",
   "« Modifier » quitte chaque compte : un compte ne se modifie jamais ; un changement crée un nouveau compte, l'ancien restant marqué « Retiré »."),
 ]),
 ("st", "Espace du cabinet", "Les jours qui restent avant la CA3, le temps passé, la démonstration et les dépôts du client.", [
  ("R17.1-preparee", "images-module-17/R17.1-tva-preparee", False,
   "TVA : CA3 préparée",
   "« dans 18 jours » devient « dans 11 jours » : chaque état compte les jours depuis la date de son dernier geste jusqu'au 21/12/2027."),
  ("R17.1-relance", "images-module-17/R17.1-tva-relance-envoyee", False,
   "TVA : accord relancé",
   "« dans 8 jours », comme l'envoi au client le même 13/12/2027."),
  ("N17.4-temps", "images-module-17/N17.4-mon-temps-corrigee-retiree-facturee", False,
   "Mon temps",
   "Chacun saisit son temps passé, que le signataire et le chef de mission lisent pour leur dossier."),
  ("E3.5-demo", "images-module-03/E3.5-menu-du-cabinet-version-des-regles", False,
   "Menu du cabinet sans « Ouvrir ma démonstration »",
   "La démonstration propre à un cabinet n'existe plus ; celle de PILIQI est sa maquette publique."),
  ("R15.1-depots", "images-module-15/R15.1-echanges-question-close-et-fil-clos", False,
   "Dépôts du client",
   "La puce « Nouveau » passe en orange, à traiter ; le dépôt retiré par la société quitte la liste du comptable."),
 ]),
 ("mi", "Tableau de bord", "La carte « Ma démonstration » quitte 41 pages.", [
  ("N5.9-carte", "images-module-05/N5.9-carte-achats-a-verifier", False,
   "Tableau de bord sans « Ma démonstration »",
   "La carte et son geste « Créer ma démonstration » sont retirés ; les autres cartes restent à leur place."),
 ]),
 ("in", "Comptabilité", "Le bon compte des remboursements, et des travaux d'inventaire qui suivent la règle.", [
  ("N11.7-4684", "images-module-11/N11.7-remboursements-a-rapprocher", False,
   "Remboursements aux clients à rapprocher",
   "Le compte 4674 devient 4684, comme dans la règle et la fenêtre d'affectation. 18 pages."),
  ("N11.9-travaux", "images-module-11/N11.9-travaux-d-inventaire", False,
   "Travaux d'inventaire",
   "Plus de « Sans objet » sur le stock et les dotations, qui se valident ou se corrigent ; les charges constatées d'avance, sans montant proposé."),
  ("N11.9-cca", "images-module-11/N11.9-valider-une-charge-constatee-d-avance", False,
   "Charge constatée d'avance saisie à la main",
   "La fenêtre où PILIQI proposait 1 336,00 € devient « Ajouter un travail », remplie à la main : 486 au débit, 613 au crédit (QW16-2)."),
 ]),
 ("di", "Charges et stock", "Le type d'une charge importée, les deux lignes du véhicule de tourisme et l'état du stock à une date.", [
  ("N9.4-type", "images-module-09/N9.4-importer-en-charge-type", True,
   "Importer en charge : le type de la charge",
   "La fenêtre propose le type de la dernière charge validée du fournisseur ; aucune charge ne se crée sans type."),
  ("E24.7-type", "images-module-1d/images-module-24-E24.7-importer-en-charge-facture-de-piliqi", True,
   "Importer en charge la facture de PILIQI",
   "Pour toute la société, avec le type « Abonnements et logiciels » proposé."),
  ("F4.12-types", "images-module-04/F4.12-charges-aide-du-fournisseur", False,
   "Ajouter une charge : la liste des types",
   "« Véhicule de tourisme (achat, location, entretien) » devient « Location d'un véhicule de tourisme » et « Entretien d'un véhicule de tourisme ». 34 pages."),
  ("F14.9-grille", "images-module-14/F14.9-types-de-charge-montres-au-comptable", False,
   "Grille des charges",
   "La même ligne coupée en deux dans les grilles des charges du tableau de bord et du comptable."),
  ("E5.12-stock", "images-module-1d/images-module-05-E5.12-telecharger-etat-du-stock", False,
   "État du stock à une date",
   "Le PDF ou l'Excel, et non plus le CSV ; la date proposée est la fin du dernier exercice, le 31/12/2026, jamais une date à venir."),
 ]),
]
H1 = 'Lot W16 : 262 pages corrigées, dont @@NNOUV@@ écrans nouveaux, tous acceptés sauf refus'
INTRO = ('Les erreurs visibles relevées par l’étude du lot W15 sont corrigées sur chaque page qui les portait. Un écran montre chaque '
         'correction. Touchez « Je refuse cet écran » seulement si l’un ne vous va pas ; touchez une image pour l’ouvrir en grand.')
QUESTIONS = [
 {
  'id': 'QW16-1',
  'titre': 'Le mot de passe à la place du code à 6 chiffres ?',
  'contexte': ('89 fenêtres disaient « Sans double authentification, PILIQI demande votre mot de passe. », et la règle des réglages '
               'fiscaux communs (régime de TVA, rythme, franchise…) le prévoyait. Or seuls le propriétaire et l’administrateur '
               'enregistrent ces réglages, et la double authentification leur est obligatoire depuis votre décision du 10/12/2026 ; '
               'pour les autres gestes, aucune règle ne donnait le mot de passe à la place du code.'),
  'opts': [
   {'l': 'a', 'texte': 'Jamais le mot de passe à la place du code : un compte sans double authentification qui fait un geste qui '
                       'l’exige voit « Ce geste demande la double authentification : activez-la. » ; la phrase quitte les 89 fenêtres.'},
   {'l': 'b', 'texte': 'Garder le mot de passe comme secours pour un compte qui n’a pas encore activé la double authentification : '
                       'moins sûr, et sans objet pour le propriétaire et l’administrateur, qui l’ont toujours.'}],
 },
 {
  'id': 'QW16-2',
  'titre': 'Charges constatées d’avance : calculées par PILIQI ou saisies à la main ?',
  'contexte': ('Une fenêtre des travaux d’inventaire montrait PILIQI proposer une charge constatée d’avance de 1 336,00 € à valider. '
               'La règle dit que PILIQI propose seulement l’écriture du stock et les dotations aux amortissements ; les charges '
               'constatées d’avance se saisissent à la main, ou se marquent « Sans objet » avec un motif.'),
  'opts': [
   {'l': 'a', 'texte': 'Saisies à la main : la fenêtre devient « Ajouter un travail », remplie à la main pour cette charge (486 au débit, '
                       '613 au crédit) ; PILIQI n’en propose aucune.'},
   {'l': 'b', 'texte': 'PILIQI les calcule d’après les factures qui couvrent plusieurs mois et les propose à valider : une fonction de '
                       'plus, à écrire dans les règles et à coder, et des dates de période à saisir sur chaque charge.'}],
 },
]
