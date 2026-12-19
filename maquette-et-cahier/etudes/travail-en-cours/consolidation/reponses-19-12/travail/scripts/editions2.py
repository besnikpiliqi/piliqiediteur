# Étape 2 : S067, micro-entrepreneur (décision de l'éditeur du 19/12/2026, note micro-note.md, partie b, relue contre les règles en place).
Q = "question posée à l'éditeur"
D = "décision de Claude, option recommandée, 19/12/2026"
DE = "décision de l'éditeur du 19/12/2026"
M = "(" + D + ", S067, " + Q + ")"

E = []


def ed(f, old, new, S, sorte='S', disparait=''):
    E.append({'f': f, 'old': old, 'new': new, 'S': S, 'sorte': sorte, 'disparait': disparait})


# ---------- comptabilite.md ----------
ed('comptabilite.md',
   "PILIQI tient toute la comptabilité générale de la société, même sans cabinet lié :",
   "PILIQI tient toute la comptabilité générale de la société, même sans cabinet lié, hors l'entreprise individuelle au régime micro "
   "(ci-dessous, « Régime micro et régime réel d'une entreprise individuelle ») :",
   ['S067'])
ed('comptabilite.md',
   "conservation (décision du 09/12/2026 ; formule : décision de l'éditeur du 18/12/2026) (" + D + ", S051).",
   "conservation (décision du 09/12/2026 ; formule : décision de l'éditeur du 18/12/2026) (" + D + ", S051 ; régime micro : " + DE + ", S067).",
   ['S067'])
ed('comptabilite.md',
   "la TVA en temps réel, la CA3 notée, les charges et la « Trésorerie » de l'Étendue marchent sans elle ; le micro-entrepreneur garde son livre des recettes "
   "(formule : décision de l'éditeur du 18/12/2026) (" + D + ", S051).",
   "la TVA en temps réel, la CA3 notée, les charges et la « Trésorerie » de l'Étendue marchent sans elle ; l'entreprise individuelle au régime micro garde "
   "ses livres du micro-entrepreneur (ci-dessous, « Régime micro et régime réel d'une entreprise individuelle ») (formule : décision de l'éditeur du 18/12/2026) "
   "(" + D + ", S051 ; régime micro : " + DE + ", S067).",
   ['S067'])
ed('comptabilite.md',
   "  - Les écritures générées s'enregistrent quelle que soit la tenue de l'exercice : en « Tenue par mon cabinet » et « Tenue hors de PILIQI », "
   "ce sont les écritures de gestion de la société, que lit l'export « hors de PILIQI », jamais son livre-journal.",
   "  - Les écritures générées s'enregistrent quelle que soit la tenue de l'exercice, et aussi au régime micro d'une entreprise individuelle : "
   "en « Tenue par mon cabinet » et « Tenue hors de PILIQI », ce sont les écritures de gestion de la société, que lit l'export « hors de PILIQI », "
   "jamais son livre-journal ; au régime micro, elles ne se montrent ni ne s'exportent, ne sont jamais un livre du micro-entrepreneur et servent à "
   "l'exercice au réel qui commence à une date passée (régime micro : " + D + ", S067, " + Q + ").",
   ['S067'])
ed('comptabilite.md',
   "- Micro-entrepreneur (décision de Claude du 12/12/2026) : ses livres obligatoires sont son livre des recettes et, s'il le doit, son registre des achats "
   "(C. com., L. 123-28 et D. 123-205-1 ; voir « E-mails, journal d'audit, téléchargements, fichiers reçus ») ; PILIQI les montre par période dans sa "
   "comptabilité ; il ne lui tient rien d'autre (ni clôture, ni inventaire, ni comptes annuels, ni liasse, ni FEC), dont la loi le dispense (L. 123-28 ; "
   "CGI, art. 50-0), dans aucune formule (" + D + ", S067, " + Q + ").",
   "- Régime micro et régime réel d'une entreprise individuelle (" + DE + ", S067) : tant qu'une entreprise individuelle est au régime micro "
   "(micro-BIC, CGI, art. 50-0 ; micro-BNC, art. 102 ter ; voir « Société et établissements », « Régime d'imposition des bénéfices »), PILIQI ne lui tient, "
   "dans chaque formule, que ses livres obligatoires, son livre des recettes et, s'il le doit, son registre des achats (C. com., L. 123-28 et D. 123-205-1 ; "
   "voir « E-mails, journal d'audit, téléchargements, fichiers reçus »), qu'il montre par période dans sa comptabilité, ni clôture, ni inventaire, ni comptes "
   "annuels, ni liasse, ni FEC, dont la loi le dispense ; dès le jour où un régime réel s'applique, PILIQI tient ce que la loi demande à ce régime, selon la "
   "formule ; le détail suit, à la fin de ce fichier (ci-dessous, « Régime micro, exercice » et les lignes qui la suivent) (décision de Claude du 12/12/2026).",
   ['S067'],
   disparait="rien : la règle devient la décision de l'éditeur (S067, option a, « jusqu'à son plafond ou jusqu'à ce qu'il change de régime ») ; son détail est écrit à la fin du fichier")

# Lignes ajoutées à la fin de comptabilite.md (après « Comptes annuels, liasse fiscale… : voir »), pour ne décaler aucun numéro.
# (texte, S, parent) : un parent porte la mention ; un enfant (« parent » faux) est couvert par celle de son parent.
AJOUTS = [('comptabilite.md', [
    ("- Régime micro, exercice : l'exercice d'une entreprise individuelle au régime micro ou à la déclaration contrôlée est l'année civile, son mois de fin "
     "d'exercice décembre, montré sans choix (BOI-BIC-DECLA-10-30, § 80 ; BOI-BNC-DECLA-20-10, § 10) " + M + ".", ['S067'], True),
    ("- Régime micro, cumuls du plafond " + M + " : au régime micro, PILIQI tient pour la société, en centimes HT, par année civile, sur les ventes de tous ses "
     "établissements, dans une table de totaux par établissement et par jour, écrite dans la transaction du document ou de l'encaissement :", ['S067'], True),
    ("  - au micro-BIC, sur chaque document émis, à sa date, avoirs déduits (créances acquises, BOI-BIC-DECLA-10-10-20, § 10), trois cumuls : toutes les ventes ; "
     "les services, hors la restauration sur place et la nuitée d'un hôtel de tourisme ; les nuitées d'un meublé de tourisme « non classé » ou « en attente de "
     "classement », d'après la nature et la catégorie de l'hébergement (voir « Hébergement, chantiers et location », « Un établissement « Hébergement » a au moins "
     "un hébergement ») ; une ligne sur la marge compte pour son chiffre d'affaires ; n'y entrent ni les débours, ni la taxe de séjour, ni les dépôts de garantie, "
     "ni une ligne « Cession d'un bien d'investissement de la société » (§ 1) ;", ['S067'], False),
    ("  - au micro-BNC, un cumul : la base HT, dans la répartition des encaissements, de chaque encaissement reçu dans l'année, remboursements notés déduits, "
     "sans les débours ni la taxe de séjour (BOI-BNC-DECLA-20-10, § 40 et 80).", ['S067'], False),
    ("- Régime micro, plafonds, dans la liste datée des seuils (voir `developpement.md`, « Seuils datés ») : pour 2026 à 2028, micro-BIC 203 100 € pour toutes les "
     "ventes, 83 600 € pour les services, 15 000 € pour les meublés de tourisme non classés ; micro-BNC 83 600 € (BOI-BAREME-000044, publié le 19/08/2026) ; "
     "l'année N se juge par le chiffre d'affaires de N-1 et de N-2 comparé aux plafonds de N (BOI-BIC-DECLA-10-10-10, § 1 et 40) " + M + " :", ['S067'], True),
    ("  - une année dépasse quand un de ses cumuls excède son plafond, un cumul égal restant dessous, chaque cumul du micro-BIC ayant son plafond "
     "(BOI-BIC-DECLA-10-10-20, § 70) ;", ['S067'], False),
    ("  - l'année du début d'activité se ramène à l'année : elle dépasse quand cumul × 365 > plafond × jours d'activité de cette année, en entiers, sans arrondi, "
     "sur 365 même une année bissextile ; elle et l'année qui suit restent toujours au micro (BOI-BIC-DECLA-10-10-20, § 30 et 35 ; BOI-BNC-DECLA-20-10, "
     "§ 132 à 135).", ['S067'], False),
    ("- Régime micro, alertes " + M + " : PILIQI ne change jamais le régime de lui-même et ne bloque rien, aucune vente ni aucun document ; il prévient, dans "
     "l'« À faire » de l'espace de la société, le propriétaire et l'administrateur qui peut modifier les réglages fiscaux, sans montant :", ['S067'], True),
    ("  - au premier dépassement d'une année, l'année d'avant restée dessous : « Le plafond du régime micro est dépassé en [année]. Si [année + 1] le dépasse "
     "aussi, le régime réel s'appliquera au 01/01/[année + 2]. » ;", ['S067'], False),
    ("  - au premier dépassement d'une année, l'année d'avant l'ayant dépassé : « [année − 1] et [année] dépassent le plafond du régime micro : si l'année finit "
     "au-delà, le régime réel s'appliquera au 01/01/[année + 1]. » ;", ['S067'], False),
    ("  - le 1er janvier de N, N-2 et N-1 ayant dépassé : « [N-2] et [N-1] ont dépassé le plafond du régime micro : le régime réel s'applique depuis le "
     "01/01/[N]. Enregistrez-le dans les réglages fiscaux. », jusqu'à ce que le régime réel soit enregistré ou que le propriétaire écrive pourquoi l'entreprise "
     "reste au micro, ce motif gardé au journal d'audit de la société ;", ['S067'], False),
    ("  - l'aide dit que PILIQI ne voit pas les ventes faites hors de PILIQI, ni, au micro-BNC, les recettes qui reviennent à l'exploitant d'une société ou "
     "d'un groupement (BOI-BNC-DECLA-10-10, § 170), que l'année de début d'activité se ramène à l'année, sauf pour une entreprise saisonnière, et que la "
     "franchise en base de TVA a ses propres plafonds.", ['S067'], False),
    ("- Régime réel, date d'effet " + M + " : le régime réel prend effet un 1er janvier (BOI-BIC-DECLA-10-30, § 80), celui qui suit deux années de suite "
     "au-delà du plafond, ou celui de l'année que vise l'option, ou le jour du début d'activité pour une option prise dès la création (§ 50 et 100) ; il "
     "s'enregistre même passé, au 1er janvier de l'année en cours ou de la précédente, ou au jour du début d'activité s'il tombe dans l'une d'elles, l'option "
     "pouvant se prendre après ce jour (§ 10 ; BOI-BNC-DECLA-10-10, § 130 et 140) ; rien d'émis ne change, et ni la règle des documents déjà émis ni celle des "
     "périodes déclarées de « TVA exigible et régimes de TVA » ne s'y appliquent.", ['S067'], True),
    ("- Régime réel, avant la date d'effet " + M + " : PILIQI montre les livres du micro-entrepreneur et les cumuls ; un régime réel enregistré pour une date à "
     "venir se montre « À venir » ; dès son enregistrement, dans la Complète, la tenue du premier exercice se choisit et son bilan d'ouverture se prépare en "
     "brouillon, qui ne se valide qu'une fois la date d'effet venue, et hors de la Complète le message de la ligne suivante s'affiche.", ['S067'], True),
    ("- Régime réel, ce qui se tient dès cette date " + M + " :", ['S067'], True),
    ("  - dans la Complète, la comptabilité générale de la société, la tenue de chaque exercice au choix du propriétaire (ci-dessus, « Dans la Complète, le "
     "propriétaire choisit »), le premier exercice s'ouvrant à la date d'effet par un bilan d'ouverture (voir « Comptabilité de la société : clôture, banque "
     "et trésorerie », « Bilan d'ouverture ») ;", ['S067'], False),
    ("  - dans les autres formules, chaque exercice est « Tenue hors de PILIQI » (ci-dessus, « Dans les autres formules ») ; la page de la comptabilité dit au "
     "propriétaire « Votre entreprise n'est plus au régime micro : la loi lui demande une comptabilité, que PILIQI tient dans la Complète. », avec « Changer "
     "votre formule et vos options » (C. com., L. 123-12, allégé au régime réel simplifié par L. 123-25 à L. 123-27 ; à la déclaration contrôlée, CGI, "
     "art. 99) ;", ['S067'], False),
    ("  - les livres du micro-entrepreneur s'arrêtent la veille ; une date d'effet passée fait lister, à qui tient la comptabilité, ou au propriétaire hors de "
     "la Complète, les livres déjà téléchargés pour des jours passés au réel.", ['S067'], False),
    ("- Régime réel, déclaration contrôlée (BNC), dans un exercice « Tenue dans PILIQI » " + M + " : PILIQI édite aussi, depuis les écritures validées, le "
     "livre-journal des recettes et des dépenses (CGI, art. 99) : chaque mouvement des comptes de trésorerie, dans l'ordre des dates, avec sa date, l'identité "
     "du client ou le fournisseur tels qu'écrits sur la pièce, la nature de l'opération, la forme du versement et le montant, les recettes de moins de 76 € "
     "payées en espèces au comptant regroupées par jour (BOI-BNC-DECLA-10-20, § 10 à 110) ; et le registre des immobilisations et des amortissements, tiré "
     "des fiches d'immobilisation (§ 480 à 540) ; ce sont des éditions, comme le grand livre, jamais des écritures ; hors de la Complète, « Recettes » de "
     "l'espace de la société dit : « Cette liste ne remplace pas votre livre-journal des recettes et des dépenses. »", ['S067'], True),
    ("- Retour au micro " + M + " : le régime micro revient le 1er janvier qui suit une année au réel de plein droit restée sous le plafond, sauf option pour "
     "le réel, ou, après une option, à sa renonciation (BOI-BIC-DECLA-10-10-10, § 50 ; BOI-BIC-DECLA-10-30, § 80 et 130 ; BOI-BNC-DECLA-20-10, § 120 ; "
     "BOI-BNC-DECLA-10-10, § 150) :", ['S067'], True),
    ("  - au 1er janvier, quand les ventes que PILIQI voit de l'année finie restent sous le plafond d'une entreprise au réel « Plafond du micro dépassé », "
     "l'« À faire » le dit, pour information : « D'après les ventes que PILIQI voit, [année] reste sous le plafond du régime micro : le régime micro "
     "s'applique au 01/01/[année + 1], sauf option pour le régime réel. » ;", ['S067'], False),
    ("  - le retour s'enregistre au 1er janvier, même passé ; le dernier exercice au réel finit le 31 décembre qui précède, raccourci s'il le faut (exercice "
     "de liaison, BOI-BIC-DECLA-10-30, § 130), et se clôture comme tout exercice, sans à-nouveaux dans l'année au micro ;", ['S067'], False),
    ("  - un exercice déjà ouvert pour l'année du retour garde ses écritures validées, lisible, sans clôture ni FEC, marqué « Exercice sans objet : régime "
     "micro depuis le 01/01/[année]. ».", ['S067'], False),
])]

# ---------- comptabilite-cloture-banque-et-tresorerie.md ----------
ed('comptabilite-cloture-banque-et-tresorerie.md',
   "et l'annexe ou les mentions qui en tiennent lieu (PCG, art. 811-7), dont il remplit ce qu'il sait et laisse le reste à saisir.",
   "et l'annexe ou les mentions qui en tiennent lieu (PCG, art. 811-7), dont il remplit ce qu'il sait et laisse le reste à saisir ; une entreprise "
   "individuelle au régime réel simplifié d'imposition des bénéfices n'a pas d'annexe, que PILIQI ne prépare pas (C. com., L. 123-25) " + M + ".",
   ['S067'])
ed('comptabilite-cloture-banque-et-tresorerie.md',
   "s'ouvre par un bilan d'ouverture égal au bilan de clôture précédent (C. com., L. 123-19) :",
   "s'ouvre par un bilan d'ouverture égal au bilan de clôture précédent (C. com., L. 123-19) ; celui d'une entreprise individuelle qui quitte le régime "
   "micro s'ouvre, à la date d'effet du régime réel, par un bilan d'ouverture de ce qu'elle possède et doit ce jour-là (ci-dessous, « une entreprise "
   "individuelle qui quitte le régime micro en a toujours un ») " + M + " :",
   ['S067'])
ed('comptabilite-cloture-banque-et-tresorerie.md',
   "  - une société dont le premier exercice est tenu dans PILIQI n'en a pas.",
   "  - une société dont le premier exercice depuis sa création est tenu dans PILIQI n'en a pas ; une entreprise individuelle qui quitte le régime micro en "
   "a toujours un, même quand toutes ses ventes ont été faites dans PILIQI : PILIQI propose ce qu'il sait au soir de la veille de la date d'effet, que qui "
   "tient la comptabilité valide ou corrige, le restant dû de chaque facture émise (`411`, par client), les crédits d'avoir restés aux clients, les acomptes "
   "reçus non imputés (`4191`), les dépôts de garantie détenus (`1651`), le restant à payer de chaque facture d'achat validée (`401`, par fournisseur, et le "
   "compte des rachats et dépôts de particuliers), l'état du stock de chaque établissement qui a coché « Revente d'articles » (`37`), les espèces des caisses "
   "(`530`) et le solde du dernier relevé importé de chaque compte bancaire ; chaque immobilisation encore affectée à l'activité s'y saisit fiche par fiche, "
   "à sa valeur d'origine, avec sa date de mise en service, sa durée et ses amortissements linéaires reconstitués jusqu'à la date d'effet, qui ne se déduisent "
   "pas (BOI-BNC-DECLA-10-20, § 500 à 520 ; BOI-BIC-AMT-10-30-30-10, § 470) ; le reste (TVA due ou crédit de TVA, emprunts, autres dettes) se saisit ; "
   "l'écart va au compte de l'exploitant, à relire (voir `lois-a-relire.md`, « compte de l'écart du bilan d'ouverture ») " + M + ".",
   ['S067'])

# ---------- societe-et-etablissements.md ----------
ed('societe-et-etablissements.md',
   "      - le régime simplifié d'imposition n'existe plus depuis le 1er janvier 2027 (loi n° 2025-127 du 14/02/2025, art. 38) et PILIQI ne l'offre pas ; "
   "une société dont l'exercice ouvert en 2026 se clôt en 2027 y reste jusqu'à cette clôture, ce que PILIQI lui dit (voir « TVA exigible et régimes de TVA », "
   "« Fin du régime simplifié ») ;",
   "      - le régime simplifié d'imposition à la TVA n'existe plus depuis le 1er janvier 2027 (loi n° 2025-127 du 14/02/2025, art. 38) et PILIQI ne l'offre "
   "pas ; une société dont l'exercice ouvert en 2026 se clôt en 2027 y reste jusqu'à cette clôture, ce que PILIQI lui dit (voir « TVA exigible et régimes de "
   "TVA », « Fin du régime simplifié ») ; le régime réel simplifié d'imposition des bénéfices demeure (CGI, art. 302 septies A bis ; BOI-BAREME-000044 ; "
   "impots.gouv.fr, actualité du 22/09/2026) (" + D + ", S067) ;",
   ['S067'])
ed('societe-et-etablissements.md',
   "      - pour une entreprise individuelle, la case datée « Micro-entrepreneur », en ajout seul, qui ouvre son livre des recettes et son registre des achats "
   "(voir « E-mails, journal d'audit, téléchargements, fichiers reçus ») ; ces réglages ne portent aucun autre régime d'imposition des bénéfices "
   "(décision de Claude, option recommandée, 13/12/2026).",
   "      - Régime d'imposition des bénéfices : pour une entreprise individuelle à l'impôt sur le revenu, réglage daté, en ajout seul, inscrit au journal "
   "d'audit de la société : micro-BIC, micro-BNC, réel simplifié (BIC), réel normal (BIC) ou déclaration contrôlée (BNC), un régime réel avec sa raison, "
   "« Plafond du micro dépassé » ou « Option pour le régime réel » ; le régime micro ouvre ses livres du micro-entrepreneur (voir « E-mails, journal "
   "d'audit, téléchargements, fichiers reçus ») et les cumuls de son plafond (voir « Comptabilité de la société », « Régime micro et régime réel d'une "
   "entreprise individuelle ») ; une autre forme n'a pas ce réglage, une EURL au régime micro comprise : la loi lui ouvre le micro (BOI-BIC-DECLA-10-20, "
   "§ 10 ; BOI-BNC-DECLA-10-10, § 90 et 170), mais elle tient ses comptes comme toute société, la dispense de comptes annuels ne valant que pour une "
   "personne physique (C. com., L. 123-28 ; BOI-CF-CPF-10, § 10 et 130), et son régime micro ne change rien à ce que PILIQI lui tient ; le réglage est "
   "indépendant du régime de TVA, la franchise en base comprise, dont les plafonds et les dates ne servent jamais au régime micro (impots.gouv.fr ; "
   "BOI-BNC-DECLA-20-10, § 1 ; BOI-BNC-DECLA-10-10, § 160) ; tant qu'il manque, l'« À faire » de l'espace de la société le demande au propriétaire, sans "
   "rien bloquer ; il prend effet un 1er janvier, ou le jour du début d'activité, même passé (voir « Comptabilité de la société », « Régime réel, date "
   "d'effet ») ; seuls le propriétaire et l'administrateur qui peut modifier les réglages fiscaux l'enregistrent, jamais le cabinet lié ni l'expert-comptable "
   "déclaré, prévenus comme de tout réglage fiscal commun (voir « Cabinets d'expertise comptable ») ; une saisie faite par erreur s'annule, avec son motif, "
   "tant que l'exercice qu'elle ouvre n'a ni bilan d'ouverture validé, ni écriture saisie validée, ni mois figé, puis seul un nouveau réglage daté corrige "
   "(décision de Claude, option recommandée, 13/12/2026) (" + D + ", S067, " + Q + ").",
   ['S067'],
   disparait="« la case datée « Micro-entrepreneur » » et « ces réglages ne portent aucun autre régime d'imposition des bénéfices » : remplacés par le réglage daté du régime d'imposition des bénéfices (S067, décision de l'éditeur : micro jusqu'au plafond ou au changement de régime)")

# ---------- tva-exigible-et-regimes.md ----------
ed('tva-exigible-et-regimes.md',
   "(régime, rythme, option pour les débits, motifs, franchise, TGCA, fin d'exercice, assujetti unique, micro-entrepreneur) ou annuler une saisie demande un "
   "code de la double authentification, même sur un appareil de confiance, et le mot de passe à un compte qui ne l'a pas.",
   "(régime, rythme, option pour les débits, motifs, franchise, TGCA, fin d'exercice, assujetti unique, régime d'imposition des bénéfices d'une entreprise "
   "individuelle) ou annuler une saisie demande un code de la double authentification, même sur un appareil de confiance, et le mot de passe à un compte "
   "qui ne l'a pas (régime d'imposition des bénéfices : " + D + ", S067, " + Q + ").",
   ['S067'])
ed('tva-exigible-et-regimes.md',
   "  - PILIQI n'offre pas le régime simplifié d'imposition, supprimé au 01/01/2027,",
   "  - PILIQI n'offre pas le régime simplifié d'imposition à la TVA, supprimé au 01/01/2027 (le régime réel simplifié d'imposition des bénéfices demeure, "
   "voir « Société et établissements », « le régime réel simplifié d'imposition des bénéfices ») (" + D + ", S067),",
   ['S067'])

# ---------- emails-audit-fichiers.md ----------
ed('emails-audit-fichiers.md',
   "  - Pour un micro-entrepreneur, PILIQI produit de lui-même, depuis ses ventes et ses achats, son livre des recettes (chronologique, les ventes au détail "
   "et services à des particuliers de moins de 76 € regroupés par jour) et, s'il vend des marchandises ou de l'hébergement ou s'il est en franchise en base, "
   "son registre des achats, par période, en PDF et en tableur (décision du 08/12/2026) (" + D + ", S161).",
   "  - Pour une entreprise individuelle au régime micro, pour les jours où elle y est, PILIQI produit de lui-même, depuis ses ventes et ses achats, son livre "
   "des recettes (chronologique, les ventes au détail et services à des particuliers de moins de 76 € regroupés par jour) et, s'il vend des marchandises ou "
   "de l'hébergement ou s'il est en franchise en base, son registre des achats, par période, en PDF et en tableur ; une période qui chevauche le début d'un "
   "régime réel finit la veille (voir « Comptabilité de la société », « Régime micro et régime réel d'une entreprise individuelle ») (décision du 08/12/2026) "
   "(" + D + ", S161 ; régime micro : " + DE + ", S067).",
   ['S067'])
ed('emails-audit-fichiers.md',
   "    - Le livre des recettes distingue les règlements en espèces des autres règlements et donne la référence de chaque pièce ; le registre des achats",
   "    - Le livre des recettes distingue les règlements en espèces des autres règlements et donne la référence de chaque pièce ; il distingue les ventes des "
   "prestations de services quand l'entreprise fait les deux, et se totalise à la fin de chaque trimestre et de l'année (BOI-BIC-DECLA-30-30, § 20 et 30 ; "
   "BOI-CF-CPF-10, § 130) ; au micro-BNC, chaque recette porte aussi l'identité du client telle qu'écrite sur le document (BOI-BNC-DECLA-10-20, § 10 à 30) ; "
   "le registre des achats",
   ['S067'])
ed('emails-audit-fichiers.md',
   "le montant (Code de commerce, L. 123-28 et D. 123-205-1) (décision de Claude du 10/12/2026).",
   "le montant (Code de commerce, L. 123-28 et D. 123-205-1) (décision de Claude du 10/12/2026) (trimestre, ventes et services, identité du client : "
   + D + ", S067, " + Q + ").",
   ['S067'])

# ---------- abonnements-formules.md ----------
ed('abonnements-formules.md',
   "le rythme de la CA3 et son alerte font partie des réglages fiscaux et sont dans chaque formule :",
   "le rythme de la CA3 et son alerte, le régime d'imposition des bénéfices d'une entreprise individuelle, les cumuls du plafond du régime micro et leurs "
   "alertes font partie des réglages fiscaux et sont dans chaque formule :",
   ['S067'])
ed('abonnements-formules.md',
   "réglages fiscaux : " + D + ", S141).",
   "réglages fiscaux : " + D + ", S141 ; régime micro : " + D + ", S067, " + Q + ").",
   ['S067'])
ed('abonnements-formules.md',
   "les écritures se font toujours et s'exportent au format du FEC, le micro-entrepreneur garde son livre des recettes et le régime de TVA reste dans chaque "
   "formule (voir « Comptabilité ») (décision de l'éditeur du 18/12/2026 ; comptable : " + D + ", QM156).",
   "les écritures se font toujours et s'exportent au format du FEC, l'entreprise individuelle au régime micro garde ses livres du micro-entrepreneur, dans "
   "chaque formule, et le régime de TVA reste dans chaque formule ; après le régime micro, sa comptabilité suit la formule comme celle de toute société "
   "(voir « Comptabilité ») (décision de l'éditeur du 18/12/2026 ; comptable : " + D + ", QM156 ; livres du régime micro : " + DE + ", S067 ; "
   "après le régime micro : " + D + ", S067, " + Q + ").",
   ['S067'])

# ---------- isolation-espace-de-la-societe.md ----------
ed('isolation-espace-de-la-societe.md',
   "    - à l'étape 5, les écritures et les documents de tous ses établissements, pour la comptabilité de la société et son export, par qui les tient ou les lit "
   "(voir « Comptabilité de la société ») ;",
   "    - à l'étape 5, les écritures et les documents de tous ses établissements, pour la comptabilité de la société et son export, par qui les tient ou les lit "
   "(voir « Comptabilité de la société ») ; pour le bilan d'ouverture d'une entreprise individuelle qui quitte le régime micro, ce que PILIQI propose de tous "
   "ses établissements (restants dus, crédits d'avoir, acomptes, dépôts de garantie, restants à payer, état du stock, espèces des caisses), lu par qui tient "
   "la comptabilité, par une requête filtrée par la société (voir « Comptabilité de la société : clôture, banque et trésorerie », « Bilan d'ouverture ») " + M + " ;",
   ['S067'])
ed('isolation-espace-de-la-societe.md',
   "les cumuls ne se lisent que dans l'espace de la société, par qui y voit la TVA de la société (voir « Société et établissements », « Plafonds de la franchise en base ») ;",
   "les cumuls ne se lisent que dans l'espace de la société, par qui y voit la TVA de la société (voir « Société et établissements », « Plafonds de la franchise en base ») ; "
   "au régime micro d'une entreprise individuelle, les cumuls de son plafond (toutes les ventes, services et meublés de tourisme non classés au micro-BIC, "
   "encaissements au micro-BNC) de tous ses établissements, sur l'année en cours et les deux précédentes, lus dans leur table de totaux par une requête filtrée "
   "par la société : dans l'« À faire » de l'espace de la société, pour le propriétaire et l'administrateur qui peut modifier les réglages fiscaux, le seul fait "
   "d'un dépassement, sans montant ; ces cumuls ne se lisent que dans l'espace de la société, par les mêmes personnes, rien dans un établissement (voir "
   "« Comptabilité de la société », « Régime micro, cumuls du plafond ») " + M + " ;",
   ['S067'])

# ---------- developpement.md ----------
ed('developpement.md',
   "(plafonds de la franchise, seuils du rythme de la CA3,",
   "(plafonds de la franchise, plafonds du régime micro, seuils du rythme de la CA3,",
   ['S067'])
ed('developpement.md',
   "un seuil annuel se lit pour l'année qu'il juge, et une version qui le change ajoute une ligne datée.",
   "un seuil annuel se lit pour l'année qu'il juge, et une version qui le change ajoute une ligne datée (régime micro : " + D + ", S067).",
   ['S067'])

# ---------- lois-a-relire.md (sans journal) ----------
LOIS = [
    ("- **S172** ·",
     "- **S067** · CGI, art. 50-0 (1, 3, 4 et 5), 102 ter (1 et 5), 96, 96 B, 99, 93 A, 155, 302 septies A bis (III et VI), 302 septies A ter et 302 septies "
     "A ter A (Légifrance) : régime micro, plafonds, sortie, option et retour, lus sur le BOFiP le 19/12/2026 (BOI-BAREME-000044, BOI-BIC-DECLA-10-10-10, "
     "BOI-BIC-DECLA-10-10-20, BOI-BIC-DECLA-10-30, BOI-BNC-DECLA-20-10, BOI-BNC-DECLA-10-10), Légifrance n'ayant pas répondu ; à relire aussi : le délai de "
     "l'option d'un micro-entrepreneur, qui ne dépose pas de déclaration de résultats (n° 2042-C-PRO) ; l'entreprise dont le siège est à Saint-Martin, à "
     "Saint-Barthélemy ou à Saint-Pierre-et-Miquelon ; l'entreprise saisonnière sans prorata ; la catégorie du micro-BIC des natures d'hébergement autres que "
     "l'hôtel, le meublé de tourisme et la chambre d'hôtes ; le mélange d'activités BIC et BNC (CGI, art. 96 B et 155) ; les plafonds de 2029 ; "
     "BOI-BAREME-000044, § 60 (« Supérieur à 66 000 € ») ; la page de l'Urssaf sur la sortie du régime micro-social. Règles : `societe-et-etablissements.md`, "
     "« Régime d'imposition des bénéfices » ; `comptabilite.md`, « Régime micro et régime réel d'une entreprise individuelle », « Régime micro, cumuls du "
     "plafond » et « Régime réel, date d'effet ». Aussi L28 et le lot de la comptabilité de la société."),
    ("- **S161** (source non officielle) ·",
     "- **S067** · BOI-BNC-DECLA-20-30 (bofip.impots.gouv.fr) : livre des recettes du micro-BNC d'un professionnel tenu au secret, un renvoi à la place du nom "
     "du client ; le trimestre, la distinction des ventes et des services et l'identité du client sont lus sur le BOFiP (BOI-BIC-DECLA-30-30, § 20 et 30 ; "
     "BOI-CF-CPF-10, § 130 ; BOI-BNC-DECLA-10-20, § 10 à 30). Règle : `emails-audit-fichiers.md`, « Le livre des recettes distingue »."),
    ("- **S089** ·",
     "- **S067** · Code de commerce, L. 123-12, L. 123-19, L. 123-25 à L. 123-28, R. 123-203, R. 123-204 et R. 123-208 (Légifrance) : comptabilité après le "
     "régime micro, allègements du régime réel simplifié, annexe ; PCG (règlement ANC n° 2014-03) : compte de l'écart du bilan d'ouverture d'une entreprise "
     "individuelle (`101` ou `108`) ; BOI-BIC-AMT-10-30-30-10, § 470, appliqué au passage du micro au réel en BIC. Règles : "
     "`comptabilite-cloture-banque-et-tresorerie.md`, « une entreprise individuelle qui quitte le régime micro en a toujours un » et « Il prépare, en PDF et "
     "en tableur » ; `comptabilite.md`, « Régime réel, ce qui se tient dès cette date »."),
]
