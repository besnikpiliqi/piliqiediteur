# Écrans du lot W21 : (clé, chemin sous EC sans suffixe, nouveau ?, titre, phrase), par groupe.
# Réponses aux remarques de l'éditeur du 19 et du 20/12/2026 ; règles 86f71c60 et b9e711da.
LOT_PLAN = ("plan", "Partie 11 : le plan de comptes de la société",
  "Votre question sur N11.3 : oui, les experts-comptables ont besoin de comptes à eux. La loi (plan comptable général, art. 1121-1) "
  "laisse chaque entreprise ouvrir les subdivisions dont elle a besoin. La société garde la liste entière de PILIQI et y ajoute ses "
  "propres comptes, ouverts par qui tient sa comptabilité.", [
  ("plan-page", "images-module-11/N11.4-plan-de-comptes-de-la-societe", True,
   "Plan de comptes de la société",
   "La liste de PILIQI, gardée entière, avec les subdivisions de la société, le compte choisi pour les écritures générées et les subdivisions archivées."),
  ("plan-ouvrir", "images-module-11/N11.4-fenetre-ouvrir-une-subdivision", True,
   "Fenêtre « Ouvrir une subdivision »",
   "Numéro de chiffres seulement, 12 au plus ; le compte parent se lit du numéro ; intitulé de 100 caractères au plus."),
  ("plan-ouvert", "images-module-11/N11.4-fenetre-ouvrir-une-subdivision-apres", True,
   "Subdivision ouverte",
   "Le compte 512400 entre dans le plan, sous 512 Banques."),
  ("plan-designer", "images-module-11/N11.4-fenetre-designer-une-subdivision", True,
   "Fenêtre « Désigner une subdivision »",
   "Les écritures générées d’un compte de PILIQI prennent la subdivision choisie à partir d’une date, sans changer aucune écriture déjà enregistrée."),
  ("plan-designe", "images-module-11/N11.4-fenetre-designer-une-subdivision-apres", True,
   "Subdivision désignée",
   "401100 devient le compte des écritures générées de 401, « À venir » jusqu’à sa date."),
  ("saisie-ouvrir", "images-module-11/N11.3-saisie-compte-nouvelle-subdivision", True,
   "Saisie : un compte pas encore au plan",
   "Le numéro tapé prolonge un compte du plan : PILIQI propose de l’ouvrir sur place, avec son intitulé."),
  ("saisie-ouvert", "images-module-11/N11.3-saisie-compte-nouvelle-subdivision-apres", True,
   "Saisie : compte ouvert",
   "La ligne garde le nouveau compte et l’écriture continue."),
  ("saisie-refus", "images-module-11/N11.3-saisie-compte-hors-plan", False,
   "Saisie : numéro refusé",
   "Seul un numéro qui ne prolonge aucun compte du plan comptable est refusé (ici 9010), avec la raison."),
  ("grand-livre", "images-module-11/N11.4-grand-livre", False,
   "Grand livre",
   "Nouveau bouton « Plan de comptes »."),
  ("bilan-ouverture", "images-module-11/N11.14-bilan-d-ouverture-compte-inconnu", False,
   "Bilan d’ouverture : compte inconnu",
   "Un compte importé qui prolonge un compte du plan s’ouvre comme subdivision ; un autre se range sur un compte choisi."),
  ("plan-standard", "images-module-16/N16.7-plan-standard-du-cabinet", False,
   "Plan standard du cabinet",
   "Il ne dit plus que la société garde un plan figé ; onglets « Plan standard » et « Modèle de la plaquette »."),
 ])
LOT_INTEGRITE = ("integ", "Parties 6 et 11 : les alertes d’intégrité",
  "Votre remarque sur N11.5 : la société n’a pas à savoir que l’éditeur est averti. Ces écrans disent ce qui se passe et que rien n’est "
  "à faire de son côté ; l’éditeur l’apprend par ses propres alertes. Un écart de totaux ne vient que d’une erreur de PILIQI : les "
  "totaux se refont la même nuit depuis les documents et les écritures, qui ne changent jamais.", [
  ("balance-refaite", "images-module-11/N11.5-balance-ecart", False,
   "Balance : totaux refaits cette nuit",
   "Message d’information sur l’écart corrigé, pendant 30 jours ; la balance est équilibrée."),
  ("balance-encours", "images-module-11/N11.5-balance-correction-en-cours", True,
   "Balance : correction en cours",
   "Si la reprise de la nuit échoue : « Contrôle échoué », téléchargements fermés jusqu’à la correction."),
  ("cloture-rupture", "images-module-06/N6.5-fiche-d-un-mois-rupture-trouvee", False,
   "Clôture du mois : rupture trouvée",
   "« PILIQI en recherche la cause : rien n’est à faire de votre côté. »"),
  ("archive-echec", "images-module-06/N6.6-archives-echec", False,
   "Archive qui ne se vérifie pas",
   "Même message, sans parler de l’éditeur."),
  ("registre-rompu", "images-module-1d/images-module-06-E6.8-registre-chaine-rompue", False,
   "Registre : chaîne rompue (correction de l’écran E6.8)",
   "Même message ; l’écran d’origine reste tel quel."),
 ])
LOT_PLAQUETTE = ("plaq", "Partie 17 : la plaquette composée, comme dans les cabinets",
  "Votre remarque sur QW13-3 : je suis la pratique des cabinets. La plaquette se compose dossier par dossier, avec un aperçu page "
  "par page, et le cabinet règle son modèle une fois pour toutes. Aucune section ne change un montant.", [
  ("composer", "images-module-17/N17.3-fenetre-composer-la-plaquette", True,
   "Fenêtre « Composer la plaquette »",
   "Couverture, sommaire, attestation, comptes annuels, puis le détail N/N-1, les soldes intermédiaires de gestion et une page de commentaires, au choix."),
  ("livrables", "images-module-17/N17.3-livrables-composer-et-attestation", False,
   "Livrables : plaquette en projet",
   "La plaquette reste un projet tant que l’attestation n’est pas signée."),
  ("modele", "images-module-16/N16.7-modele-de-la-plaquette", True,
   "Modèle de la plaquette du cabinet",
   "Réglé par le propriétaire du cabinet : couverture et sections cochées d’office."),
  ("modele-ok", "images-module-16/N16.7-modele-de-la-plaquette-apres", True,
   "Modèle enregistré",
   "Le modèle sert à chaque nouvelle composition."),
 ])
LOTS = [LOT_PLAN, LOT_INTEGRITE, LOT_PLAQUETTE]
H1 = 'Lot W21 : vos remarques en attente, @@NNOUV@@ écrans nouveaux, tous acceptés sauf refus'
INTRO = ('Sept de vos remarques attendaient ma réponse. Voici les écrans qui en sortent : le plan de comptes propre à chaque société, '
         'des alertes d’intégrité qui ne parlent plus de l’éditeur, et la plaquette composée comme dans les cabinets.')
QUESTIONS = []
