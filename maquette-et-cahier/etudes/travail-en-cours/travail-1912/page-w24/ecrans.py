# Écrans du lot W24 : (clé, chemin sous EC sans suffixe, nouveau ?, titre, phrase), par groupe.
# Espace du cabinet au modèle de la maquette unique ; plan etude-w20/etude-w24 (16 lots).
# Les groupes s'ajoutent quand chaque lot est fini (verifier.py à 0, commit).
LOT_FICHE = ("fiche", "Fiche du dossier : la grille de l’écran d’origine",
  "La fiche d’un dossier reprend la grille du modèle : Identité et Fiscalité, Mission et équipe, Social et Lien avec le client, "
  "Dossier permanent et Prochaines obligations, puis Comptabilité et Banques. Quinze pages refaites, vues par le chef de mission "
  "et par la collaboratrice comptable.", [
  ("fiche-chef", "images-module-16/R16.2-fiche-chef-de-mission", False,
   "Fiche du dossier · chef de mission",
   "Même contenu qu’avant, à la disposition du modèle ; le lien avec le client montre les huit cases cochées, les cinq partages et « Mettre fin au lien »."),
  ("fiche-collab", "images-module-16/R16.2-fiche-collaboratrice", False,
   "Fiche du dossier · collaboratrice comptable",
   "La même fiche vue par la collaboratrice comptable, à la même disposition."),
  ("fiche-troc", "images-module-26/F26.2-fiche-collaboratrice-troc-multimedia", False,
   "Fiche d’un autre dossier : code d’activité",
   "La fiche de Troc Multimédia avec son propre code d’activité, dans la même grille."),
 ])
LOT_CHARGES = ("charges", "Charges du dossier : le même écran que celui de la société",
  "Toutes les pages des charges d’un dossier suivent la page refaite à l’identique de l’écran d’origine : tuiles, « Ce qui est "
  "déjà saisi », charges du mois, « La TVA du mois ». Les gestes changent selon le rôle.", [
  ("charges-assistante", "images-module-14/R14.2-charges-assistante", False,
   "Charges · vues par l’assistante",
   "Elle ajoute, modifie et supprime une charge à valider ; ni « Valider », ni « Renvoyer », ni « Corriger », ni « Types de charge »."),
  ("charges-sans-signataire", "images-module-14/R14.2-charges-sans-signataire", False,
   "Charges · dossier sans signataire",
   "Le bandeau dit que seules la collecte des pièces, la saisie en brouillard et les questions au client sont possibles : personne ne valide ni ne corrige."),
  ("charges-sans-report", "images-module-14/R14.2-charges-sans-report-du-credit", False,
   "Charges · lien sur une partie des établissements",
   "Le signataire a « Types de charge », « Ajouter un type » et « Supprimer un type » ; le report du crédit ne se montre pas quand le lien ne compte pas tous les établissements."),
  ("charges-renvoyer", "images-module-14/R14.2-renvoyer-une-charge", False,
   "Fenêtre « Renvoyer une charge »",
   "La fenêtre ne change pas ; derrière elle, la page des charges à la disposition de l’origine."),
 ])
LOT_TVA = ("tva", "TVA du dossier : le même écran que celui de la société",
  "Les pages de la TVA d’un dossier suivent l’écran de la société : bandeau du crédit, quatre tuiles, frise des six "
  "étapes qui suit l’état de la déclaration, grille de la CA3, « Comment ce montant est calculé », « Règles appliquées », "
  "carte du crédit et tableau de l’année. Les mentions et les gestes de chaque état restent ceux d’avant.", [
  ("tva-preparee", "images-module-17/R17.1-tva-preparee", False,
   "TVA · déclaration préparée",
   "La frise est à l’étape 2 ; « Valider et envoyer au client » et « Recalculer » ; l’alerte des 5 charges à valider."),
  ("tva-accord", "images-module-17/R17.1-tva-accord-donne", False,
   "TVA · accord du client donné",
   "L’accord de J. Morel avec le télérèglement joint ; il ne reste que « Télétransmettre »."),
  ("tva-rejetee", "images-module-17/R17.1-tva-rejetee", False,
   "TVA · rejetée par la DGFiP",
   "L’étape 5 est en rouge ; le motif du rejet et « Reprendre la déclaration »."),
  ("tva-sans-signataire", "images-module-17/R17.1-tva-sans-signataire", False,
   "TVA · dossier sans signataire",
   "Le bandeau dit ce qui reste possible ; « Valider et envoyer au client » et « Télétransmettre » sont refusés."),
  ("tva-rectif", "images-module-17/R17.1-tva-rectificative-a-la-baisse", False,
   "TVA · rectificative à la baisse",
   "La CA3 déposée, la TVA nette due après correction et la différence ; le trop-versé se rembourse après validation par le service des impôts."),
  ("tva-non-lie", "images-module-17/R17.1-tva-dossier-non-lie", False,
   "TVA · dossier non lié",
   "Même disposition ; PILIQI ne télétransmet rien : le cabinet dépose la CA3 par sa propre voie, puis « Noter le dépôt » avec la date et l’accusé."),
  ("tva-trimestrielle", "images-module-17/R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union", False,
   "TVA · CA3 trimestrielle d’un autre dossier",
   "Le trimestre en cours avec ses tuiles et sa frise, puis la TVA sur la marge, les ventes dans l’Union et l’e-reporting du mois, chacun dans sa carte."),
 ])
LOT_JOURNAUX = ("journaux", "Journaux du dossier : toutes les colonnes de l’écran d’origine",
  "Les journaux d’un dossier reprennent la carte du modèle et ses onglets avec leur nombre, et toutes les colonnes de l’écran "
  "d’origine : numéro du fournisseur et pièce jointe aux achats, une ligne par journée et par mode aux encaissements, ventes "
  "nettes, encaissé et auteur de la clôture aux clôtures de caisse. Chaque tableau tient dans sa carte sur ordinateur.", [
  ("j-achats", "images-module-14/R14.1-journal-achats", False,
   "Journal des achats",
   "Rachats, factures du dépôt-vente et avoir du fournisseur dans le même journal ; le numéro du fournisseur et l’état de la pièce jointe : électronique, jointe ou manquante."),
  ("j-encaissements", "images-module-14/R14.1-journal-encaissements", False,
   "Journal des encaissements",
   "Une ligne par journée et par mode de paiement, avec le nombre de paiements et de contre-passations ; « Voir » ouvre le détail de la journée."),
  ("j-clotures", "images-module-14/R14.1-journal-clotures", False,
   "Journal des clôtures de caisse",
   "Chaque clôture avec ses ventes nettes, ses encaissements par mode et qui l’a faite, un vendeur ou automatique à minuit ; le total des quatre clôtures du mois."),
 ])
LOT_MISSION = ("mission", "Mission, Conseil et IS : la disposition de l’écran d’origine",
  "La mission d’un dossier montre à gauche la lettre de mission et celle de l’année suivante avec ses signatures, à droite le "
  "temps passé face au budget et les honoraires facturés. « Conseil et IS » montre l’estimation de l’impôt, les notes de "
  "conseil et l’historique des estimations.", [
  ("mission-chef", "images-module-17/R17.4-mission-chef-de-mission", False,
   "Mission · vue par le chef de mission",
   "Lettre 2027 signée des deux côtés, lettre 2028 signée par le cabinet et en attente du client ; 118,4 h sur 142 h budgétées, le détail par membre que le client ne voit pas ; les onze factures d’honoraires."),
  ("is-remise", "images-module-18/R18.1-conseil-et-is-estimation-remise", False,
   "Conseil et IS · estimation remise",
   "Une estimation remise ne change plus : ses champs sont en lecture seule, et « Préparer une nouvelle estimation » en commence une autre, qui la remplacera."),
  ("is-suspendue", "images-module-18/R18.1-onglets-societe-suspendue", False,
   "Conseil et IS · société suspendue",
   "Le bandeau dit que le dossier est en lecture seule : « Enregistrer l’estimation » et « Modifier les notes » sont refusés."),
 ])
LOT_MPM = ("mois-par-mois", "« Mois par mois » du dossier : les tuiles et le tableau de l’écran d’origine",
  "La vue « Mois par mois » reprend les tuiles du modèle, une carte par établissement avec ses ventes et ses achats, et le "
  "tableau des mois de l’exercice ; la vue « Exercice » fait de même pour l’année entière.", [
  ("mpm-exercice", "images-module-14/R14.1-mois-par-mois-exercice", False,
   "Mois par mois · vue de l’exercice",
   "Cinq tuiles pour l’exercice, la carte de l’établissement, les mois à vérifier, « Voir l’état du stock à une date » et « Exporter », puis le tableau des onze mois."),
  ("mpm-mois", "images-module-14/N14.1-ventes-et-achats-mois-par-mois", False,
   "Mois par mois · un mois d’un autre dossier",
   "Le mois de novembre d’un établissement, à la même disposition, avec le tableau de l’exercice dessous."),
 ])
LOT_PAIE = ("paie", "Paie et DSN du dossier : la disposition de l’écran d’origine",
  "La paie d’un dossier reprend les quatre tuiles du modèle, la DSN du mois avec sa frise de trois étapes à côté des "
  "variables du mois suivant, puis le tableau des pièces de paie avec son total et les DSN des mois passés.", [
  ("dsn-a-deposer", "images-module-18/R18.2-paie-et-dsn-dsn-a-deposer", False,
   "Paie et DSN · DSN à déposer",
   "La frise est à « À déposer avant le 15/12 » ; PILIQI ne paie rien et la DSN se dépose hors de PILIQI, puis « Noter le dépôt de la DSN »."),
  ("dsn-rejetee", "images-module-18/R18.2-paie-et-dsn-dsn-rejetee", False,
   "Paie et DSN · DSN rejetée",
   "La troisième étape de la frise devient « Rejetée », à la même disposition."),
  ("pieces-salarie", "images-module-21/N21.11-pieces-d-un-salarie-saisie-cabinet", False,
   "Paie et DSN · fenêtre « Pièces d’un salarié »",
   "Les fenêtres de la paie gardent leur contenu ; derrière elles, la page de la paie a maintenant la disposition de l’écran d’origine, ici établissement par établissement."),
 ])
LOT_JURIDIQUE = ("juridique", "Juridique du dossier : la disposition de l’écran d’origine",
  "Le juridique d’un dossier montre à gauche la vie sociale (approbation des comptes, affectation du résultat, dépôt au "
  "greffe, approbation suivante) et ses gestes, à droite la fiche juridique de la société avec son siège et ses réglages.", [
  ("juridique-approuves", "images-module-18/R18.3-juridique-comptes-approuves", False,
   "Juridique · comptes 2026 approuvés",
   "Approbation, affectation du bénéfice de 58 640,00 € et dépôt au greffe faits ; l’approbation des comptes 2027 reste « À programmer » avant le 30/06/2028."),
  ("juridique-delai", "images-module-18/R18.3-juridique-delai-passe", False,
   "Juridique · délai d’approbation passé",
   "Le même écran quand les six mois après la clôture sont passés sans approbation."),
 ])
LOT_EQUIPE = ("equipe", "Équipes des dossiers et téléchargements : la disposition de l’écran d’origine",
  "« Équipes des dossiers » reprend le tableau d’affectation du modèle, une colonne par rôle ; « Télécharger les documents » "
  "reprend ses cartes : client, période et documents, documents trouvés à cocher, format, téléchargements des sept derniers jours.", [
  ("equipes", "images-module-13/R13.4-equipes-des-dossiers", False,
   "Membres et équipes · équipes des dossiers",
   "Chaque dossier sur une ligne, une colonne par rôle avec la personne qui le tient ; Maison Ferrand est sans signataire, d’où le bandeau."),
  ("telecharger", "images-module-14/R14.4-telecharger-les-documents", False,
   "Télécharger les documents",
   "1 482 documents trouvés sur la période, trois factures d’achat cochées ; le fichier se prépare en arrière-plan et son lien vaut sept jours."),
 ])
LOT_JOURNAL = ("journal", "Journal des dossiers et « Nouveau dossier » : la disposition de l’écran d’origine",
  "Le journal montre chaque action en une phrase avec la personne, le dossier, la nature, la date et l’heure ; la fenêtre "
  "« Nouveau dossier » reprend les deux étapes du modèle et ce que PILIQI paramètre seul.", [
  ("journal", "images-module-16/R16.7-journal-des-dossiers-proprietaire", False,
   "Journal des dossiers · vu par la propriétaire",
   "Trois mois au plus par lecture, 50 lignes par page, filtres par dossier, membre et nature ; rien ne s’efface."),
  ("nouveau-dossier", "images-module-13/R13.3-nouveau-dossier", False,
   "Fenêtre « Nouveau dossier »",
   "Le cabinet saisit la société à la main, sans recherche parmi les sociétés inscrites ; pas d’honoraires ici, ils viennent de la lettre de mission."),
 ])
LOT_ACCUEIL = ("accueil", "Accueil du cabinet : le tableau des dossiers de l’écran d’origine",
  "Le bas de l’accueil devient le tableau du modèle à dix colonnes : dossier, SIREN, état de la société, fin d’exercice, "
  "établissements, factures à encaisser, charges, lié depuis, mon rôle et « Ouvrir » ; les blocs du haut ne changent pas.", [
  ("accueil", "images-module-13/R13.1-accueil-proprietaire", False,
   "Accueil · vu par la propriétaire",
   "« Vos clients » : neuf dossiers ; les factures à encaisser avec leur retard, les charges à valider en lien, et l’état d’un dossier non lié expliqué sous sa pastille."),
  ("accueil-suspendu", "images-module-13/R13.1-accueil-cabinet-suspendu", False,
   "Accueil · cabinet suspendu",
   "Le tableau se réduit au dossier, à l’état et au rôle : aucun chiffre d’un client ne se lit, mais chaque dossier s’ouvre encore."),
  ("accueil-membre", "images-module-13/R13.2-accueil-assistante-paie", False,
   "Accueil · vu par une assistante et gestionnaire de paie",
   "« Mes dossiers » : seuls ses quatre dossiers, avec ses rôles ; sans les colonnes « Factures à encaisser » ni « Charges », que son rôle ne lit pas."),
  ("accueil-fenetre", "images-module-18/N18.2-revue-annuelle-vigilance-dossier", False,
   "Accueil · fenêtre « Revue de la vigilance » ouverte",
   "La fenêtre ne change pas ; derrière elle, l’accueil a la même disposition, avec le tableau des dossiers plus bas."),
  ("accueil-connexion", "images-module-26/N26.4-connexion-cabinet-perdue", False,
   "Accueil · connexion perdue",
   "Le bandeau dit que le dernier geste n’est pas encore enregistré ; les boutons qui écrivent se montrent refusés, avec un cadenas, et « Ouvrir » reste possible."),
  ("accueil-regles", "images-module-03/R3.5-menu-du-cabinet-version-des-regles", True,
   "Menu du cabinet · version des règles (nouvelle page)",
   "Correction de E3.5, qui reste l’écran d’origine : le même menu, avec « Règles fiscales 2027.4 » en bas, sur l’accueil d’aujourd’hui."),
 ])
LOTS = [LOT_ACCUEIL, LOT_FICHE, LOT_EQUIPE, LOT_JOURNAL, LOT_JOURNAUX, LOT_MPM, LOT_CHARGES, LOT_TVA, LOT_PAIE, LOT_MISSION, LOT_JURIDIQUE]
H1 = 'Lot W24 : l’espace du cabinet à la disposition de l’écran d’origine, tous les écrans acceptés sauf refus'
INTRO = ('Les écrans de l’espace du cabinet reprennent la disposition de l’écran d’origine (maquette unique), avec tout ce que '
         'la version modernisée avait en plus et ce que les règles changent. Les six questions plus bas sont déjà réglées par l’option a.')
QUESTIONS = [
 {
  'id': 'QW24-1',
  'titre': 'Fenêtre « Nouveau dossier » : chercher la société dans le répertoire Sirene ?',
  'contexte': ('Le modèle commence par « Rechercher la société ». La règle interdit de chercher parmi les sociétés inscrites sur '
               'PILIQI quand le cabinet crée un dossier. Elle ne dit rien d’une recherche dans le répertoire public Sirene.'),
  'opts': [
   {'l': 'a', 'texte': 'Aucune recherche : le cabinet tape la dénomination et le SIREN. C’est le plus sûr pour l’isolation, et la '
                       'page est déjà faite ainsi.'},
   {'l': 'b', 'texte': 'Une recherche dans le répertoire public Sirene seulement, jamais parmi les sociétés de PILIQI.'}],
 },
 {
  'id': 'QW24-2',
  'titre': 'Menu de l’espace du cabinet : dans quel ordre ?',
  'contexte': ('Le modèle met d’abord les pages du cabinet (tableau de bord, collaborateurs, vérification, identité, clients, '
               'téléchargement, journal), puis le travail du jour, puis les dossiers. Les pages modernisées mettent d’abord le travail '
               'du jour (Accueil, Dossiers, Portefeuille, Juridique, Échéancier, Messagerie), puis les dossiers, puis les pages du cabinet.'),
  'opts': [
   {'l': 'a', 'texte': 'Garder l’ordre des pages modernisées, déjà dans des centaines de pages, avec « Juridique » après '
                       '« Portefeuille » comme le dit la règle.'},
   {'l': 'b', 'texte': 'Reprendre l’ordre du modèle : il faudrait redessiner le menu de toutes les pages de l’espace du cabinet.'}],
 },
 {
  'id': 'QW24-3',
  'titre': 'Accueil : quel titre pour le tableau des dossiers ?',
  'contexte': ('La règle nomme deux blocs : « Mes dossiers » (les dossiers où le compte a un rôle) et « Vos clients » (avec les '
               'factures à encaisser et les charges à valider). Le modèle a un seul tableau, « Vos clients ». Les pages montrent déjà '
               'l’option a : « Vos clients » pour le propriétaire, « Mes dossiers » pour un membre.'),
  'opts': [
   {'l': 'a', 'texte': 'Un seul tableau par compte, aux colonnes du modèle plus « Mon rôle » : « Vos clients » pour le propriétaire, '
                       'comme le modèle et la règle, « Mes dossiers » pour un membre.'},
   {'l': 'b', 'texte': 'Garder « Vos dossiers » pour le propriétaire.'},
   {'l': 'c', 'texte': 'Deux tableaux pour le propriétaire, « Mes dossiers » et « Vos clients ».'}],
 },
 {
  'id': 'QW24-4',
  'titre': 'Pages qui gardent la trace d’une correction passée',
  'contexte': ('Quelques pages, avec leur propre titre et leur propre bande, montrent une correction passée sur l’ancienne '
               'disposition (charges, accueil, fiche d’un dossier).'),
  'opts': [
   {'l': 'a', 'texte': 'Les redessiner à la disposition du modèle, en gardant leur titre et leur bande, avec « Corrigé le 21/12/2026 » : '
                       'aucune image ne contredit plus la décision du 20/12/2026.'},
   {'l': 'b', 'texte': 'Les laisser telles quelles, comme trace du passé.'}],
 },
 {
  'id': 'QW24-5',
  'titre': 'Pages de la TVA qui ne montrent qu’un bloc',
  'contexte': ('Quatre pages (TVA sur la marge, ventes dans l’Union et e-reporting, lien sans tous les établissements, guichet '
               'unique OSS) ne montrent qu’un ou deux blocs de l’onglet « TVA » d’un dossier ; le reste de ces dossiers n’est dessiné nulle part.'),
  'opts': [
   {'l': 'a', 'texte': 'Mettre chaque bloc dans une carte du modèle (titre, tableau à l’allure du modèle), sans redessiner tout l’onglet.'},
   {'l': 'b', 'texte': 'Redessiner tout l’onglet « TVA » de ces dossiers, avec des chiffres de CA3 inventés pour eux.'}],
 },
 {
  'id': 'QW24-6',
  'titre': 'Une page d’origine montre encore l’ancien accueil derrière le menu',
  'contexte': ('La page du menu du cabinet avec « Version des règles » montre, derrière le menu, l’ancien accueil « Bonjour Claire D. » '
               'avec « Déconnexion ». Les règles ont changé : un seul accueil, « Déconnexion » dans le menu du compte. C’est un écran '
               'd’origine, qui reste tel quel. La page à part de l’option a est faite : « Menu du cabinet · version des règles », plus haut.'),
  'opts': [
   {'l': 'a', 'texte': 'Dessiner sa correction sur une page à part, l’écran d’origine restant tel quel : le menu identique, l’accueil '
                       'refait derrière.'},
   {'l': 'b', 'texte': 'Ne rien dessiner.'}],
 },
]
