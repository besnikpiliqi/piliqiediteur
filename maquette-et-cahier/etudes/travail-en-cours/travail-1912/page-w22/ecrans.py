# Écrans du lot W22 : (clé, chemin sous EC sans suffixe, nouveau ?, titre, phrase), par groupe.
# Méthodes du cabinet ; règles 42f1c7ac (methodes-du-cabinet.md) ; maquette 7ad48baa.
LOT_METHODES = ("meth", "Méthodes du cabinet : une page, six onglets, réglés par le propriétaire",
  "Le propriétaire du cabinet règle une fois ses méthodes de travail ; chaque dossier les suit ensuite. La page « Plan standard » "
  "devient « Méthodes du cabinet » et garde ses deux onglets ; quatre s’ajoutent.", [
  ("plan-standard", "images-module-16/N16.7-plan-standard-du-cabinet", False,
   "Méthodes du cabinet · Plan standard",
   "Même page qu’avant, renommée, avec les six onglets ; le plan standard ne change pas."),
  ("modeles", "images-module-16/N16.7-modeles-d-ecritures", True,
   "Modèles d’écritures",
   "Les écritures qui reviennent (loyer, échéance d’emprunt) : nom, journal, nombre de lignes, version et état. Un modèle ne se supprime pas, il se désactive."),
  ("modele-nouveau", "images-module-16/N16.7-fenetre-modele-d-ecriture-vide", True,
   "Fenêtre « Nouveau modèle d’écriture »",
   "De deux à cinquante lignes : compte, sens, montant fixe ou « à saisir » ; les totaux se calculent dans la page."),
  ("modele-refus", "images-module-16/N16.7-fenetre-modele-d-ecriture-refus-montants", True,
   "Modèle refusé : montants qui ne s’équilibrent pas",
   "« Les montants fixes ne s’équilibrent pas : il manque 120,00 € au crédit. »"),
  ("regles", "images-module-16/N16.7-regles-d-affectation", True,
   "Règles d’affectation du cabinet",
   "Les règles qui proposent un compte pour une opération de banque, rangées par ordre ; en dessous, en lecture, les règles propres à chaque dossier."),
  ("regle", "images-module-16/N16.7-fenetre-regle-d-affectation", True,
   "Fenêtre « Règle d’affectation »",
   "Sens, un à trois mots du libellé, montant facultatif, compte proposé ; jamais un compte de client ou de fournisseur dans une règle du cabinet."),
  ("cycles", "images-module-16/N16.7-cycles-de-revision", True,
   "Cycles de révision",
   "Onze cycles au départ (Trésorerie, Clients, Fournisseurs…), chacun avec ses comptes et ses diligences ; en dessous, les seuils de la revue."),
  ("cycle", "images-module-16/N16.7-fenetre-cycle-de-revision", True,
   "Fenêtre « Cycle de révision »",
   "Nom, comptes du cycle et liste des diligences ; les contrôles de PILIQI rangés dans ce cycle se lisent sans se changer."),
  ("seuils", "images-module-16/N16.7-fenetre-seuils-de-revision", True,
   "Fenêtre « Seuils de la révision »",
   "Le pourcentage de variation qui demande une explication, et les bases du seuil de signification proposé (chiffre d’affaires, total du bilan, résultat)."),
  ("lettres", "images-module-16/N16.7-modeles-de-lettres-de-mission", True,
   "Modèles de lettres de mission",
   "Un ou plusieurs modèles, chacun avec ses missions, sa version et son état."),
  ("lettre", "images-module-16/N16.7-modele-de-lettre-de-mission", True,
   "Un modèle de lettre de mission",
   "Les rubriques, avec leur titre, que le cabinet remplit de ses textes ; PILIQI remplit ce que le dossier sait (identités, signataire…)."),
 ])
LOT_DOSSIER = ("dos", "Dans un dossier : écritures depuis un modèle, règles du dossier",
  "Dans chaque dossier, l’équipe se sert des méthodes du cabinet. Le chef de mission et le signataire ajoutent les règles propres "
  "au client (son bailleur, ses prélèvements), qui passent avant celles du cabinet, comme dans la pratique des cabinets.", [
  ("depuis-modele", "images-module-16/N16.11-fenetre-ecriture-depuis-un-modele", True,
   "Fenêtre « Écriture depuis un modèle »",
   "On choisit le modèle, on tape la date et les montants à saisir ; l’écriture naît en brouillard, jamais validée d’office."),
  ("regles-dossier", "images-module-16/N16.12-regles-du-dossier", True,
   "Règles du dossier",
   "Les règles propres à ce client, avec leurs gestes ; en dessous, en lecture, les règles du cabinet."),
  ("regle-operation", "images-module-16/N16.12-fenetre-regle-du-dossier-depuis-une-operation", True,
   "Règle créée depuis une opération de banque",
   "« Créer une règle » sur une opération que rien ne propose : la fenêtre s’ouvre déjà remplie du sens et du libellé."),
  ("banque", "images-module-16/R16.4-banque-tenue-par-mon-cabinet", False,
   "Banque du dossier (vue par la collaboratrice comptable)",
   "La proposition dit quelle règle l’a faite ; le lien « Règles de ce dossier » ; pas de « Créer une règle » pour elle."),
 ])
LOT_REVISION = ("rev", "La révision des comptes : feuilles, visas et seuil",
  "Pour chaque cycle, une feuille maîtresse : les comptes, leurs soldes et leurs variations, les justifications et les diligences. "
  "Elle se vise au niveau 1 par le collaborateur comptable, puis au niveau 2 par le chef de mission ; le signataire vise toute la "
  "révision au niveau 3.", [
  ("revision", "images-module-17/R17.2-revision-cycles-et-visas", False,
   "Révision de l’exercice (onglet « Contrôles »)",
   "Chaque cycle avec son état et ses visas ; la ligne du niveau 3 en tête ; la revue analytique avec le seuil de signification."),
  ("feuille", "images-module-17/N17.13-feuille-maitresse-d-un-cycle", True,
   "Feuille maîtresse du cycle Trésorerie",
   "Une ligne par compte : soldes, variation, état et justification ; les contrôles, les diligences et la conclusion ; le visa grisé tant qu’il manque quelque chose."),
  ("justifier", "images-module-17/N17.13-fenetre-justifier-une-ligne-remplie", True,
   "Fenêtre « Justifier une ligne »",
   "Le texte, les pièces jointes et les renvois (état de rapprochement, balance âgée)."),
  ("viser", "images-module-17/N17.13-fenetre-viser-la-feuille-sans-titulaire", True,
   "Viser une feuille sans collaborateur comptable",
   "Le chef de mission vise les deux niveaux et la feuille le dit : « Visée aux niveaux 1 et 2 par Paul R. : le dossier n’a pas de collaborateur comptable. »"),
  ("rouvrir", "images-module-17/N17.13-fenetre-rouvrir-la-feuille-refus-attestation", True,
   "Rouvrir une feuille : refusé après l’attestation",
   "« L’attestation est signée : la révision de 2027 ne se rouvre plus. »"),
  ("seuil", "images-module-17/N17.14-fenetre-seuil-de-signification", True,
   "Fenêtre « Seuil de signification »",
   "PILIQI propose le plus petit des montants calculés selon le réglage du cabinet ; un autre montant demande un motif."),
  ("niveau3", "images-module-17/N17.15-fenetre-viser-la-revision-niveau-3", True,
   "Viser la révision au niveau 3",
   "Par le signataire seul, quand chaque feuille est visée au niveau 2 ou sans objet, avec la note de synthèse."),
  ("preparer", "images-module-17/N17.16-fenetre-preparer-la-lettre-de-mission", True,
   "Préparer la lettre de mission d’un dossier",
   "Depuis un modèle du cabinet : repartir du modèle ou de la dernière version signée."),
  ("redaction", "images-module-17/N17.6-lettre-de-mission-modele-et-rubriques", False,
   "Rédaction de la lettre de mission",
   "Elle dit le modèle suivi ; s’ajoutent les rubriques de la norme de présentation des comptes qui manquaient."),
  ("societe", "images-module-17/N17.17-revision-vue-par-la-societe", True,
   "La révision vue par la société cliente",
   "Les feuilles, leurs soldes, leurs états, leurs visas et les questions du cabinet, avec « Répondre » ; jamais les notes de travail ni le seuil."),
 ])
LOT_CLOTURE = ("clo", "La clôture de l’exercice : les comptes s’arrêtent avant la révision visée",
  "Les étapes suivent la pratique des cabinets : contrôles, rapprochements, inventaire, puis les comptes arrêtés, puis la révision "
  "visée au niveau 3, puis la clôture définitive. Quand la lettre de mission ne prévoit pas la présentation des comptes, la "
  "révision ne bloque rien : l’étape se montre « Sans objet » (QW22-8, option a).", [
  ("comptes-arretes", "images-module-17/N17.1-cloture-etape-5-comptes-arretes", False,
   "Clôture · étape 4, comptes arrêtés",
   "Les comptes s’arrêtent d’abord ; « Étape suivante » mène à la révision visée."),
  ("revision-visee", "images-module-17/N17.1-cloture-etape-4-revision-visee", False,
   "Clôture · étape 5, révision visée",
   "La clôture attend la révision visée au niveau 3, parce que la lettre de mission signée prévoit la présentation des comptes."),
  ("sans-objet", "images-module-17/N17.1-cloture-etape-5-revision-sans-objet", True,
   "Clôture · étape 5, « Sans objet »",
   "Un dossier dont la lettre de mission ne prévoit pas la présentation des comptes : la clôture n’attend pas la révision, qui reste possible."),
 ])
LOTS = [LOT_METHODES, LOT_DOSSIER, LOT_REVISION, LOT_CLOTURE]
H1 = 'Lot W22 : les méthodes du cabinet, @@NNOUV@@ écrans nouveaux montrés, tous acceptés sauf refus'
INTRO = ('Le cabinet règle une fois ses méthodes de travail (modèles d’écritures, règles d’affectation, cycles de révision, lettres '
         'de mission), puis chaque dossier les suit. Le lot compte 88 pages nouvelles et 11 corrigées ; voici les principales. '
         'Les huit questions plus bas sont déjà réglées par l’option a.')
QUESTIONS = [
 {
  'id': 'QW22-1',
  'titre': 'Où le propriétaire règle-t-il les méthodes du cabinet ?',
  'contexte': ('La page « Plan standard du cabinet » a deux onglets (plan standard, modèle de la plaquette). Il faut y loger quatre '
               'méthodes de plus : modèles d’écritures, règles d’affectation, cycles de révision, modèles de lettres de mission.'),
  'opts': [
   {'l': 'a', 'texte': 'Une seule page, renommée « Méthodes du cabinet », avec six onglets : les six méthodes se règlent ensemble, par '
                       'le propriétaire seul, sans entrée de menu de plus.'},
   {'l': 'b', 'texte': 'Garder « Plan standard du cabinet » et ajouter une seconde page « Méthodes de travail » pour les quatre autres.'},
   {'l': 'c', 'texte': 'Une entrée de menu par méthode.'}],
 },
 {
  'id': 'QW22-2',
  'titre': 'Un dossier a-t-il ses propres règles d’affectation, et qui les règle ?',
  'contexte': ('Dans les cabinets, la plupart des libellés de banque sont propres à un client (son bailleur, ses prélèvements) ; ce '
               'sont ceux qui suivent le dossier qui les écrivent.'),
  'opts': [
   {'l': 'a', 'texte': 'Le propriétaire règle les règles du cabinet ; le chef de mission et le signataire règlent celles de leur '
                       'dossier, qui passent avant ; le propriétaire les lit. C’est la pratique des cabinets.'},
   {'l': 'b', 'texte': 'Le propriétaire règle tout : le chef de mission lui propose une règle du dossier, qui attend son accord.'},
   {'l': 'c', 'texte': 'Seulement des règles du cabinet ; les libellés propres à un client s’affectent à la main.'},
   {'l': 'd', 'texte': 'Comme a, et le collaborateur comptable règle aussi les règles du dossier.'}],
 },
 {
  'id': 'QW22-3',
  'titre': 'Un modèle d’écriture peut-il se répéter seul chaque mois ?',
  'contexte': ('Certains logiciels créent d’eux-mêmes l’écriture du loyer chaque mois. Dans PILIQI, une écriture saisie naît en '
               'brouillard et ne se valide qu’avec sa pièce.'),
  'opts': [
   {'l': 'a', 'texte': 'Non : un modèle s’applique d’un geste, une date à la fois, et donne un brouillard. Les prélèvements qui '
                       'reviennent passent par la banque, que les règles d’affectation traitent déjà.'},
   {'l': 'b', 'texte': 'Oui : un modèle reçoit un rythme et des dates ; chaque mois, un brouillard « Pièce à indiquer » se crée seul.'},
   {'l': 'c', 'texte': 'Un geste « Répéter » crée d’un coup un brouillard par période choisie (les douze échéances d’un emprunt).'}],
 },
 {
  'id': 'QW22-4',
  'titre': 'Les modèles et les règles du cabinet servent-ils aussi dans la comptabilité d’une société en « Tenue dans PILIQI » ?',
  'contexte': ('En « Tenue dans PILIQI », le cabinet tient la comptabilité de la société elle-même, avec le plan de la société, qui '
               'n’est pas le plan standard du cabinet.'),
  'opts': [
   {'l': 'a', 'texte': 'Non : ils ne servent que dans la comptabilité d’un dossier tenu par le cabinet. La révision, elle, sert partout '
                       'où le cabinet tient la comptabilité. Chaque comptabilité garde son plan.'},
   {'l': 'b', 'texte': 'Oui : un compte du cabinet y prend le compte de la société qui lui correspond.'}],
 },
 {
  'id': 'QW22-5',
  'titre': 'Une même personne peut-elle viser deux niveaux d’une même feuille ?',
  'contexte': ('La revue demande deux regards. Dans un petit cabinet, une même personne peut tenir les deux rôles.'),
  'opts': [
   {'l': 'a', 'texte': 'Chaque niveau se vise par le titulaire de son rôle ; sans titulaire, par le rôle au-dessus, et la feuille le '
                       'dit. Deux regards quand l’équipe les a, aucun dossier bloqué sinon.'},
   {'l': 'b', 'texte': 'Tout rôle vise les niveaux en dessous du sien, sans condition.'},
   {'l': 'c', 'texte': 'Jamais deux niveaux par la même personne ; sans titulaire, la feuille attend.'}],
 },
 {
  'id': 'QW22-6',
  'titre': 'Que lit la société cliente de la révision ?',
  'contexte': ('La feuille porte des notes de travail du cabinet (justifications, diligences, conclusion, note de synthèse) et le '
               'seuil de signification, que les cabinets ne communiquent pas.'),
  'opts': [
   {'l': 'a', 'texte': 'Les feuilles (comptes, soldes, variations, états), les visas et les questions posées ; jamais les notes de '
                       'travail ni le seuil.'},
   {'l': 'b', 'texte': 'Tout, sauf ce que le cabinet coche « Note interne », texte par texte.'},
   {'l': 'c', 'texte': 'Seulement l’état de chaque feuille et les visas.'}],
 },
 {
  'id': 'QW22-7',
  'titre': 'PILIQI écrit-il les textes des lettres de mission ?',
  'contexte': ('Les modèles de l’Ordre des experts-comptables sont réservés à ses membres ; le cabinet répond de son contrat.'),
  'opts': [
   {'l': 'a', 'texte': 'Non : PILIQI donne les rubriques avec leur titre, vides, et remplit ce que le dossier sait (identités, '
                       'signataire…). Le cabinet écrit ses textes.'},
   {'l': 'b', 'texte': 'PILIQI livre un texte de départ pour chaque rubrique, écrit par l’éditeur, que le cabinet adapte.'},
   {'l': 'c', 'texte': 'Comme a, et PILIQI remplit les mentions minimales de la norme, avec ses mots, s’il a le droit de les reproduire.'}],
 },
 {
  'id': 'QW22-8',
  'titre': 'La clôture d’un exercice attend-elle la révision visée au niveau 3 ?',
  'contexte': ('L’attestation l’attend déjà. Mais un dossier sans présentation des comptes (tenue ou déclarations seules) n’a souvent '
               'pas de révision formalisée. Dans tous les cas, les comptes s’arrêtent d’abord et le niveau 3 se donne ensuite.'),
  'opts': [
   {'l': 'a', 'texte': 'Oui quand la lettre de mission signée prévoit la présentation des comptes ; ailleurs, la révision est possible '
                       'et ne bloque rien (l’étape se montre « Sans objet »).'},
   {'l': 'b', 'texte': 'Toujours.'},
   {'l': 'c', 'texte': 'Jamais : seule l’attestation l’attend.'}],
 },
]
