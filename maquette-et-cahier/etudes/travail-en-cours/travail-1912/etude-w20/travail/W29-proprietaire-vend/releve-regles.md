# W29 · Le propriétaire vend par défaut : relevé des règles touchées

Lu au commit `3ca2e9b3` (22/12/2026) : `CLAUDE.md`, `.claude/feuille-de-route.md` et `.claude/rules/*.md` (`laravel-boost/` exclu). Les numéros de ligne sont ceux de ce commit ; d'autres lots travaillent en même temps, ils peuvent bouger : se fier à l'extrait cité, copié mot pour mot de la ligne.

## Décision et sens retenu

Décision de l'éditeur, mot pour mot : « Nouveaux noms : « Je facture moi-même ici », ca il faut enlever car c est n importe quoi meme pour les autres societes, donc tu enleve pour tout le monde, donc le proprietaire doit pouvoir vendre par defaut et apres lui coche les autorisation pour les autres membres. et un cabinet doit facturer selon comme font tout expert comptable. »

Sens retenu :
- la case « Je vends moi-même ici » (entreprise) et « Je facture moi-même ici » (cabinet) disparaissent partout, pour toutes les sociétés, avec son geste, son mot de passe redemandé, son journal et son effet à la transmission de la propriété ;
- le propriétaire vend (ticket, facture, encaissement, bon d'avoir, vente sans stock) dans chaque établissement de sa société sans rien cocher ; dans un établissement d'un cabinet, il facture (facture d'honoraires, encaissement) sans caisse ;
- il coche les autorisations des autres comptes, comme aujourd'hui ;
- un cabinet facture ses honoraires comme le font les experts-comptables (voir E et Q10).

## Comptes

| Groupe | Ce qu'il contient | Lignes |
|---|---|---|
| A | Lignes directes : la case, son geste, son mot de passe, son journal, sa transmission | 19 |
| B | Lignes indirectes dont le texte change | 6 |
| C | Ricochets : le texte peut rester, son effet change (le propriétaire entre partout dans « un compte autorisé à vendre ou à encaisser ») | 28 |
| Total touché (A + B + C) | couples fichier:ligne distincts | **53** |
| D | Lignes vérifiées, non touchées (pour mémoire) | 22 |
| E | Ce qui répond déjà à « facturer comme tout expert-comptable » (pour mémoire) | 9 groupes |

Par fichier (A + B + C) : `comptes-et-equipe.md` 12 · `tableau-de-bord.md` 5 · `caisse-et-clotures.md` 4 · `paiements-et-avoirs.md` 4 · `equipe-du-cabinet.md` 4 · `societe-et-etablissements.md` 4 · `demonstration.md` 2 · `feuille-de-route.md` 2 · `achats-et-stock.md` 2 · un chacun : `CLAUDE.md`, `cabinets.md`, `prix-et-tva.md`, `integrations-et-paiement-en-ligne.md`, `emails-audit-fichiers.md`, `inscription-et-verification.md`, `devis.md`, `documents-de-vente.md`, `comptabilite-cloture-banque-et-tresorerie.md`, `livre-de-police-et-occasion.md`, `isolation-et-lectures.md`, `ecrans.md`, `production-comptable-du-cabinet.md`, `administration-de-l-editeur.md`.

Hors du périmètre de ce relevé (lecture seule, comptée par `grep -i "moi-même ici"`) : le plan (`plan-parties`) en a 939 occurrences dans 177 fichiers, la maquette 2 940 dans 774 fichiers, la maquette cliquable 441 dans 234 fichiers. Ils suivront les règles, par leurs propres lots.

## A. Lignes directes

### A1 · `CLAUDE.md:107`
> Le propriétaire ne vend que dans les établissements où il a coché « Je vends moi-même ici » (« Je facture moi-même ici » dans un cabinet) (`comptes-et-equipe.md`, `cabinets.md`).
- Pourquoi : rappel qui vaut partout, fondé sur la case.
- À changer : le rappel dit l'inverse : le propriétaire vend dans chaque établissement de sa société, et facture dans chaque établissement d'un cabinet, sans case. Renvois gardés.

### A2 · `.claude/rules/comptes-et-equipe.md:32`
> il y a tous les droits sans qu'aucune autorisation ne lui soit demandée, et ne vend que dans les établissements où il a coché « Je vends moi-même ici ».
- Pourquoi : définition du propriétaire, qui excepte la vente.
- À changer : la vente rejoint « tous les droits » ; la restriction s'efface.

### A3 · `.claude/rules/comptes-et-equipe.md:33`
> « Je vends moi-même ici » : il la coche seul, en redonnant son mot de passe, pour chaque établissement qu'il gère sur la page du lien d'inscription, à la création d'un établissement ou dans « Équipe de l'établissement », et la décoche quand sa caisse personnelle, s'il en a une, y est fermée ; chaque geste s'inscrit au journal d'audit et au journal des événements de l'établissement.
> Cochée, elle lui donne dans cet établissement les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d'avoir, vendre sans stock) et une caisse personnelle ; ses ventes sont à son nom, comme celles de tout vendeur, et comptent au tableau de bord « Vendeurs », hors d'un établissement d'un cabinet.
> Dans un établissement d'un cabinet d'expertise comptable, elle se dit « Je facture moi-même ici » et lui donne l'autorisation « Facturer » (créer et émettre une facture, enregistrer un encaissement), sans ticket, bon d'avoir, vente sans stock ni caisse personnelle (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de Claude, option recommandée).
- Pourquoi : c'est la règle de la case : son geste, son mot de passe redemandé, ses trois écrans (lien d'inscription, création d'un établissement, « Équipe de l'établissement »), son décochage, son journal d'audit et son journal des événements, son effet.
- À changer : le geste, le mot de passe, les trois écrans, le décochage et les deux journaux disparaissent. Restent, à garder sans les perdre : dans chaque établissement d'une entreprise, il a d'office les autorisations de vente listées et une caisse personnelle, ses ventes sont à son nom et comptent dans « Vendeurs » ; dans un établissement d'un cabinet, il a d'office « Facturer », dont la définition (créer et émettre une facture, enregistrer un encaissement, sans ticket, bon d'avoir, vente sans stock ni caisse personnelle) n'est écrite qu'ici et doit survivre, ici ou dans `cabinets.md` (voir A8, Q10). Les noms « Je vends moi-même ici » et « Je facture moi-même ici » (décision de Claude) s'effacent.

### A4 · `.claude/rules/comptes-et-equipe.md:34`
> Dans un établissement où elle n'est pas cochée, il n'y crée ni n'y émet aucun ticket ni aucune facture, n'y enregistre aucun encaissement, n'y utilise aucun bon d'avoir, n'y ouvre pas la caisse et n'y a pas de caisse personnelle.
- Pourquoi : cas du propriétaire qui ne vend pas.
- À changer : la ligne disparaît entière.

### A5 · `.claude/rules/comptes-et-equipe.md:54`
> Le propriétaire coche toutes les autorisations, y compris celles de vente, qu'il n'exerce lui-même que là où il a coché « Je vends moi-même ici », hors les graphiques du tableau de bord
- Pourquoi : le propriétaire coche les autorisations des vendeurs et des observateurs, avec la réserve de la case.
- À changer : seule la réserve « qu'il n'exerce lui-même que là où… » s'efface ; il coche toujours toutes les autorisations des autres, ce qui est la seconde moitié de la décision. Voir Q1 pour le responsable.

### A6 · `.claude/rules/comptes-et-equipe.md:92`
> le propriétaire seulement dans un établissement où « Je vends moi-même ici » était cochée au moment de la vente, jamais un expert-comptable de la société ni, dans un établissement d'un client, un compte d'un cabinet ; la base refuse toute autre vente et tout autre encaissement en leur nom.
- Pourquoi : la garde de la base sur l'auteur d'une vente se fonde sur la case cochée « au moment de la vente ».
- À changer : le propriétaire vend dès qu'il est le propriétaire de la société au moment de la vente ; la base refuse la vente au nom d'un ancien propriétaire devenu administrateur sans autorisation de vente, et garde valables ses ventes faites quand il était propriétaire. Le refus des comptes d'un cabinet chez un client et de l'expert-comptable de la société reste. Voir Q7 (concurrence avec la transmission).

### A7 · `.claude/rules/comptes-et-equipe.md:103`
> Elle attend que toutes les caisses personnelles du propriétaire soient fermées ; quand elle passe, chaque « Je vends moi-même ici » (« Je facture moi-même ici » dans un cabinet) se décoche, le nouveau propriétaire la cochant lui-même là où il vend ou facture.
- Pourquoi : la transmission de la propriété décoche la case et la fait recocher.
- À changer : la seconde moitié disparaît : le nouveau propriétaire vend, ou facture, d'office partout dès que la propriété passe. L'attente des caisses fermées reste pour une entreprise ; dans un cabinet, qui n'a pas de caisse personnelle, elle est sans objet (à dire). Voir Q6.

### A8 · `.claude/rules/cabinets.md:25`
> Y facturent son propriétaire, là où il coche « Je facture moi-même ici », et les membres du cabinet à qui il y coche l'autorisation « Facturer », sans caisse personnelle (voir « Comptes et équipe ») ; aucun compte d'un cabinet ne vend jamais chez un client (noms : décision de Claude, option recommandée).
- Pourquoi : qui facture dans un établissement d'un cabinet.
- À changer : le propriétaire y facture d'office dans chaque établissement du cabinet ; la note « noms : décision de Claude » ne vaut plus que pour « Facturer ». Les membres : selon la réponse à Q10 (« facturer comme tout expert-comptable »). « Aucun compte d'un cabinet ne vend jamais chez un client » reste.

### A9 · `.claude/rules/caisse-et-clotures.md:18`
> Le propriétaire qui a coché « Je vends moi-même ici » dans un établissement, hors d'un établissement d'un cabinet, y a une caisse personnelle à son nom, ouverte dans un seul établissement à la fois, comme un administrateur autorisé à vendre ; ses ventes et ses encaissements sont à son nom (voir « Comptes et équipe »).
- Pourquoi : la caisse personnelle du propriétaire naît de la case.
- À changer : le propriétaire a une caisse personnelle dans chaque établissement de sa société, hors d'un établissement d'un cabinet, ouverte dans un seul à la fois ; le reste de la phrase demeure. Voir Q2 et Q3.

### A10 · `.claude/rules/achats-et-stock.md:68`
> les responsables de l'établissement le sont toujours ; le propriétaire l'est dans un établissement où il a coché « Je vends moi-même ici », jamais ailleurs ;
- Pourquoi : « vendre sans stock » du propriétaire.
- À changer : le propriétaire l'est toujours, dans chaque établissement, comme les responsables ; « jamais ailleurs » s'efface.

### A11 · `.claude/rules/prix-et-tva.md:69`
> Les responsables de l'établissement et le propriétaire l'ont toujours (le propriétaire, sur une ligne de ticket ou de facture, seulement dans un établissement où il a coché « Je vends moi-même ici »).
- Pourquoi : « accorder des remises et fixer le prix d'un service » du propriétaire sur une ligne de vente.
- À changer : la parenthèse s'efface ; il l'a toujours, sur toute ligne.

### A12 · `.claude/rules/paiements-et-avoirs.md:31`
> Un compte autorisé à vendre dans l'établissement, le propriétaire seulement dans un établissement où il a coché « Je vends moi-même ici », ses paiements étant alors à son nom, comme ceux de tout vendeur ; ailleurs, il n'encaisse pas (voir « Comptes et équipe »).
- Pourquoi : qui enregistre un paiement.
- À changer : le propriétaire encaisse dans chaque établissement, ses paiements à son nom ; « ailleurs, il n'encaisse pas » s'efface. L'exception du paiement en ligne, sans vendeur, reste.

### A13 · `.claude/rules/integrations-et-paiement-en-ligne.md:34`
> Le créent et le retirent les comptes autorisés à encaisser dans l'établissement, le propriétaire seulement là où il a coché « Je vends moi-même ici » ;
- Pourquoi : qui crée et retire le lien de paiement en ligne.
- À changer : la réserve sur le propriétaire s'efface : il crée et retire le lien dans chaque établissement.

### A14 · `.claude/rules/societe-et-etablissements.md:21`
> en créer, en rouvrir ou en modifier un (paramètres, activités, « Je vends moi-même ici ») est refusé.
- Pourquoi : la case figure parmi les modifications refusées d'une société suspendue, résiliée ou révoquée.
- À changer : « « Je vends moi-même ici » » s'ôte de la parenthèse.

### A15 · `.claude/rules/societe-et-etablissements.md:103`
> La facture rectificative, émise par un compte autorisé à vendre dans l'établissement (le propriétaire seulement s'il y a coché « Je vends moi-même ici »), porte le nouveau SIREN
- Pourquoi : qui émet la facture rectificative à la cession.
- À changer : la parenthèse s'efface.

### A16 · `.claude/rules/tableau-de-bord.md:13`
> Vendeurs : les ventes sont faites par les responsables et les vendeurs, par un administrateur ou un observateur seulement si on lui a coché les autorisations de vente, et par le propriétaire seulement dans les établissements où il a coché « Je vends moi-même ici », ses ventes y comptant comme celles de tout vendeur.
- Pourquoi : qui fait les ventes que montre « Vendeurs ».
- À changer : le propriétaire vend dans chaque établissement ; ses ventes comptent comme celles de tout vendeur. Voir Q5 (sa ligne sans vente).

### A17 · `.claude/rules/tableau-de-bord.md:33`
> Le propriétaire y a les ventes et les encaissements de l'équipe à surveiller et, dans un établissement où il a coché « Je vends moi-même ici », les siens à faire, comme tout vendeur ;
- Pourquoi : ses entrées de l'« À faire » de vendeur n'existent que là où la case est cochée.
- À changer : dans chaque établissement, ses propres ventes et encaissements (à son nom) vont dans « À faire ». Voir Q4 pour ceux de l'équipe.

### A18 · `.claude/rules/demonstration.md:26`
> le propriétaire ne vendant que dans les établissements où il a coché « Je vends moi-même ici »,
- Pourquoi : la démonstration suit la règle de la case.
- À changer : la proposition s'efface (ou dit que le propriétaire vend partout) ; les données fixes de la maquette et de la démonstration suivront (hors de ce relevé).

### A19 · `.claude/rules/emails-audit-fichiers.md:38`
> réglages de la société et paramètres des établissements, leurs activités et la case « Je vends moi-même ici » du propriétaire compris)
- Pourquoi : le geste de la case s'inscrivait au journal d'audit.
- À changer : « et la case « Je vends moi-même ici » du propriétaire » s'efface ; la parenthèse finit sur « leurs activités compris ».

## B. Lignes indirectes dont le texte change

### B1 · `.claude/rules/comptes-et-equipe.md:35`
> le bon paiement étant enregistré, comme tout encaissement, par un compte autorisé à vendre dans cet établissement, lui-même s'il y vend ;
- Pourquoi : « s'il y vend » suppose un propriétaire qui peut ne pas vendre.
- À changer : « lui-même s'il y vend » devient « lui-même ou un autre compte autorisé » (sans condition).

### B2 · `.claude/rules/comptes-et-equipe.md:93`
> Caisse : un compte autorisé à vendre n'encaisse que dans un établissement à la fois ;
> un administrateur ou un membre du cabinet autorisé à vendre dans plusieurs établissements, comme le propriétaire qui vend lui-même dans plusieurs, ferme sa caisse d'un établissement avant d'encaisser dans un autre ;
- Pourquoi : « le propriétaire qui vend lui-même dans plusieurs » devient le cas de tout propriétaire d'une société de plusieurs établissements. La ligne fait aussi fermer « sa caisse » à un membre du cabinet, alors qu'un établissement d'un cabinet n'a pas de caisse personnelle (`cabinets.md:25` et `:100`) : contradiction déjà présente, sur une ligne que la décision touche.
- À changer : le propriétaire y entre d'office (« comme le propriétaire, dans chacun ») ; le membre du cabinet en sort, ou la règle dit ce qui vaut sans caisse dans un cabinet. La portée de « n'encaisse que dans un établissement à la fois » pour les paiements notés hors des caisses est à trancher (Q3).

### B3 · `.claude/feuille-de-route.md:15`
> administrateurs créés par le propriétaire, qui ne vendent que si le propriétaire le leur coche, propriétaire qui supervise sans vendre,
- Pourquoi : l'étape 1 décrit encore un propriétaire « qui supervise sans vendre ».
- À changer : « propriétaire qui supervise sans vendre » devient « propriétaire qui vend dans chaque établissement et coche les autorisations des autres » ; la partie sur les administrateurs reste.

### B4 · `.claude/feuille-de-route.md:16`
> sociétés fictives (par société 1 propriétaire, qui ne vend pas, au moins 1 administrateur sans vente et 1 administrateur autorisé à vendre dans deux établissements ;
- Pourquoi : les données de la campagne de tests prévoient un propriétaire qui ne vend pas, ce qui n'existe plus.
- À changer : « qui ne vend pas » s'efface ; la campagne doit exercer un propriétaire qui vend dans plusieurs établissements (une caisse à la fois) et le propriétaire d'un cabinet qui facture sans caisse.

### B5 · `.claude/rules/inscription-et-verification.md:71`
> sa page du lien d'inscription ne montre ni activité ni caisse, son étape de vente s'y appelant « Votre facturation », et qui y facture suit « Cabinets d'expertise comptable » et « Comptes et équipe »
- Pourquoi : l'étape « Votre facturation » de la page du lien d'inscription d'un cabinet portait la case « Je facture moi-même ici » (définie dans A3) ; l'étape de vente d'une entreprise portait « Je vends moi-même ici ».
- À changer : dire ce que devient l'étape sans la case (Q8) ; « qui y facture suit… » reste, avec les règles nouvelles.

### B6 · `.claude/rules/equipe-du-cabinet.md:65`
> la facture d'honoraires s'émet par un compte autorisé à vendre dans cet établissement, comme toute facture (décision de Claude, option recommandée).
- Pourquoi : le mot « vendre » ne vaut pas dans un cabinet, où l'autorisation s'appelle « Facturer » (`cabinets.md:25`).
- À changer : « autorisé à facturer » ; qui l'est suit la réponse à Q10 (le propriétaire d'office).

## C. Ricochets : le texte peut rester, son effet change

Partout ci-dessous, « un compte autorisé à vendre, à encaisser ou à émettre » comprend désormais le propriétaire dans chaque établissement ; chaque ligne garde son texte sauf mention, mais ses tests et ses écrans changent (le propriétaire, cas permis partout).

### C1 · `.claude/rules/comptes-et-equipe.md:38`
> Il ne vend pas, sauf si le propriétaire lui coche les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, vendre sans stock), qui ne sont jamais précochées pour lui, pas même pour l'ancien propriétaire devenu administrateur à la transmission de la propriété ; sans elles, il n'a pas de caisse personnelle.
- Effet : l'ancien propriétaire, qui vendait jusque-là partout, perd la vente à la transmission. Le texte reste. Écart déjà présent : la liste ne compte pas « utiliser un bon d'avoir », que compte celle du propriétaire (A3).

### C2 · `.claude/rules/comptes-et-equipe.md:99`
> les liens de paiement se créent et se retirent par les comptes autorisés à encaisser dans l'établissement (voir « Intégrations et paiement en ligne »)
- Effet : le propriétaire crée et retire les liens dans chaque établissement (suit A13).

### C3 · `.claude/rules/comptes-et-equipe.md:106`
> les caisses personnelles du propriétaire fermées.
- Effet : dernier contrôle de la transmission ; il touche désormais tout propriétaire d'une entreprise qui a ouvert sa caisse quelque part. Dans un cabinet, sans caisse personnelle, il est toujours vrai : à dire ou à limiter aux entreprises.

### C4 · `.claude/rules/comptes-et-equipe.md:107`
> L'ancien propriétaire devient administrateur, avec toutes les autorisations d'établissement sauf celles de vente et toutes celles de la société (dans un cabinet, membre du cabinet, qui garde ses rôles, reçoit la consultation de chaque dossier où il n'en a aucun et, dans les établissements du cabinet, toutes les autorisations d'établissement sauf celles de vente)
- Effet : passage de « vend partout » à « ne vend nulle part » pour l'ancien propriétaire. Dans un cabinet, « celles de vente » désigne « Facturer » : vocabulaire à aligner.

### C5 · `.claude/rules/caisse-et-clotures.md:40`
> Le bouton « Fermer ma caisse » reste toujours visible ; sans vente, encaissement ni mouvement d'espèces à fermer, il est grisé
- Effet : le propriétaire voit désormais ce bouton dans chaque établissement d'une entreprise, grisé là où il n'a rien vendu. Répond en partie à la question d'une caisse personnelle sans vente (Q2).

### C6 · `.claude/rules/caisse-et-clotures.md:84`
> Le menu des relevés de caisse s'appelle « Ma caisse » pour qui tient une caisse sans voir les relevés de toute l'équipe, « Les caisses » pour les autres, qui y voient aussi les caisses encore ouvertes ;
- Effet : le propriétaire a « Les caisses » ; il y faut aussi sa propre caisse (ouvrir, fermer, son relevé). Voir Q2.

### C7 · `.claude/rules/caisse-et-clotures.md:119`
> Un paiement en espèces, d'où qu'il se note (caisse, fiche d'un document, « Nouveau paiement »), exige la caisse personnelle ouverte de qui le note dans cet établissement et entre dans son relevé ; sans elle : « Ouvrez votre caisse pour noter un paiement en espèces. »
- Effet : le propriétaire peut désormais noter des espèces partout, après avoir ouvert sa caisse ; montre qu'une caisse personnelle s'ouvre par un geste (Q2). Dans un établissement d'un cabinet, la fin de la ligne (espèces notées depuis la fiche, « Hors des caisses ») vaut pour le propriétaire du cabinet, qui n'a pas de caisse.

### C8 · `.claude/rules/tableau-de-bord.md:15`
> Le relevé de caisse de chaque compte qui vend (« Fermer ma caisse »), hors d'un établissement d'un cabinet, qui n'a pas de caisse personnelle (voir « Caisse et clôtures »), sépare le TTC vendu, les encaissements par mode, le crédit d'avoir utilisé et le reste dû.
- Effet : le propriétaire a un relevé dans chaque établissement où il ouvre sa caisse.

### C9 · `.claude/rules/tableau-de-bord.md:17`
> « À faire » : ce qu'elle peut faire elle-même, avec le bouton du geste ;
- Effet : le propriétaire « peut faire lui-même » désormais tout geste de vente et d'encaissement de chaque établissement ; avec la ligne 18 (« À surveiller » : ce que son équipe doit faire, pour le propriétaire…), il faut dire où vont les ventes et les encaissements de l'équipe (Q4).

### C10 · `.claude/rules/tableau-de-bord.md:36`
> pour tout compte qui peut encaisser, même sans pouvoir contre-passer, toutes les siennes, ou toutes avec « voir celles de toute l'équipe » ;
- Effet : le propriétaire est désormais un compte qui peut encaisser partout ; la ligne 35 lui donne déjà toutes les factures à encaisser de l'établissement. Même question que C9 (Q4).

### C11 · `.claude/rules/achats-et-stock.md:20`
> Rachat à un particulier payé en espèces (livre de police) : l'argent sort de la caisse ouverte de la personne qui inscrit le rachat, par une sortie justifiée par ce rachat et comptée à la fermeture ; sans caisse ouverte, le rachat ne se paie pas en espèces.
- Effet : le propriétaire peut payer un rachat en espèces dans chaque établissement « Objets d'occasion », après avoir ouvert sa caisse.

### C12 · `.claude/rules/paiements-et-avoirs.md:63`
> en espèces, elle sort de la caisse ouverte de qui la note, dont le relevé la compte à part,
- Effet : un remboursement en espèces noté par le propriétaire sort de sa caisse personnelle, désormais possible partout.

### C13 · `.claude/rules/paiements-et-avoirs.md:83`
> il se reçoit et se rend, en un mode de règlement, par un compte autorisé à encaisser dans l'établissement, dans sa caisse ouverte, qui le compte à part (voir « Caisse et clôtures ») ;
- Effet : le propriétaire reçoit et rend un dépôt de garantie dans chaque établissement « Location ».

### C14 · `.claude/rules/paiements-et-avoirs.md:84`
> La part gardée l'est avec son motif, par un compte autorisé à encaisser, jamais au-delà de ce qui reste du dépôt :
- Effet : idem, pour la part gardée.

### C15 · `.claude/rules/devis.md:70`
> Un devis accepté se transforme en facture, une seule fois, par un compte autorisé à vendre.
- Effet : le propriétaire transforme un devis en facture dans chaque établissement.

### C16 · `.claude/rules/documents-de-vente.md:118`
> Le crée et le modifie qui peut émettre une facture dans l'établissement ;
- Effet : le propriétaire crée et modifie un modèle de facture répétée dans chaque établissement.

### C17 · `.claude/rules/comptabilite-cloture-banque-et-tresorerie.md:36`
> un virement rapproché d'une facture ouvre le geste « Encaisser » de son établissement, prérempli à la date de l'opération, pour un compte autorisé à y encaisser ;
- Effet : le propriétaire encaisse depuis le rapprochement bancaire dans chaque établissement ; ce paiement va « Hors des caisses » (`caisse-et-clotures.md:119`). Lien avec Q3.

### C18 · `.claude/rules/livre-de-police-et-occasion.md:86`
> en espèces, il sort de la caisse ouverte de qui le note et suit le plafond ci-dessus ;
- Effet : le règlement d'un déposant en espèces par le propriétaire, désormais possible partout après ouverture de sa caisse.

### C19 · `.claude/rules/isolation-et-lectures.md:67`
> Caisses : les caisses encore ouvertes d'un compte autorisé à vendre dans les autres établissements de sa société (une caisse à la fois).
- Effet : la lecture hors portée sert désormais au propriétaire dans tous les établissements de sa société ; elle reste permise et filtrée par société. Son refus (« fermez votre caisse de … ») ne nomme que des établissements qu'il voit déjà ; à vérifier au lot.

### C20 · `.claude/rules/societe-et-etablissements.md:38`
> le propriétaire coche ceux qu'il gère dans PILIQI, au moins un, le siège étant coché d'avance quand il est seul ; pour chacun, PILIQI propose un code et les activités de son code d'activité, que le propriétaire confirme ;
- Effet : la page du lien d'inscription perd, pour chaque établissement coché, la case « Je vends moi-même ici » (A3) ; le texte de cette ligne reste. Voir Q8.

### C21 · `.claude/rules/societe-et-etablissements.md:43`
> Ils se créent dans l'espace d'administration de la société, par le propriétaire ou un administrateur autorisé ayant accès à tous les établissements, avec le SIREN de la société, que personne ne remplace : on ne saisit que le NIC.
- Effet : la création d'un établissement perd la case ; le propriétaire y vend dès sa création (après le contrôle au répertoire Sirene et le régime de TVA, comme toute vente). Le mot de passe que contrôle la création (`:45`, `:46`) vaut pour la création elle-même, faite aussi par un administrateur : il reste (à confirmer sur l'écran de la maquette).

### C22 · `.claude/rules/ecrans.md:97`
> « Équipe de l'établissement » se lit, sans aucun geste, par l'observateur ; elle ne se montre pas au vendeur (décision de Claude, option recommandée).
- Effet : la page perd la case du propriétaire (A3) ; il faut dire comment elle montre le propriétaire (Q9).

### C23 · `.claude/rules/demonstration.md:25`
> dont une personne seule qui vend elle-même dans son établissement ;
- Effet : vrai désormais de tout propriétaire seul ; la formule peut rester ou devenir « un propriétaire seul » ; les autres comptes du sélecteur, dont tout propriétaire, vendent aussi.

### C24 · `.claude/rules/equipe-du-cabinet.md:15`
> Chacun travaille dans l'espace du cabinet selon ses rôles, comme dans un vrai cabinet d'expertise comptable, et, dans les établissements du cabinet, avec les autorisations d'établissement que le propriétaire lui y coche, jamais précochées.
- Effet : c'est la règle qui fait facturer un membre par une autorisation d'établissement cochée par le propriétaire ; elle est au cœur de Q10.

### C25 · `.claude/rules/equipe-du-cabinet.md:58`
> La propriété d'un cabinet se transmet comme celle d'une société, à un membre du cabinet actif, aux mêmes conditions qu'à un administrateur.
> dans les établissements du cabinet, toutes les autorisations d'établissement sauf celles de vente.
- Effet : le nouveau propriétaire du cabinet facture d'office partout ; l'ancien perd « Facturer » (« celles de vente » : vocabulaire à aligner) ; « aux mêmes conditions » ne doit pas exiger des caisses fermées, qu'un cabinet n'a pas.

### C26 · `.claude/rules/equipe-du-cabinet.md:63`
> Chaque dossier porte un établissement de facturation du cabinet, choisi par le propriétaire à la création du dossier, proposé d'office quand le cabinet n'en a qu'un, et que lui seul change ;
> n'ouvre à aucun membre, à ce seul titre, la caisse ni les documents de cet établissement (décision de Claude, option recommandée).
- Effet : le propriétaire facture désormais dans tout établissement de facturation ; le mot « caisse » ne convient pas à un établissement d'un cabinet, qui n'en a pas (vocabulaire à aligner, comme `equipe-du-cabinet.md:44` et `isolation-cabinets.md:40`).

### C27 · `.claude/rules/production-comptable-du-cabinet.md:28`
> « Émettre » ouvre la facture préremplie dans l'établissement de facturation du dossier, qu'émet un compte autorisé à y facturer, jamais seule,
- Effet : le propriétaire émet d'office ; qui d'autre émet suit Q10.

### C28 · `.claude/rules/administration-de-l-editeur.md:51`
> l'ancien propriétaire devient administrateur comme à une transmission.
- Effet : au transfert forcé, l'ancien propriétaire perd la vente partout ; la règle ne dit pas ce que deviennent ses caisses personnelles encore ouvertes, que la transmission attend (A7, C3) et que le transfert forcé n'attend pas (Q6).

## D. Lignes vérifiées, non touchées

- `.claude/rules/abonnements-formules.md:37` : le compte du propriétaire ne compte jamais parmi les comptes du forfait ; inchangé (il ne comptait déjà pas, qu'il vende ou non).
- `.claude/rules/abonnements-formules.md:20` : « la caisse personnelle de chaque vendeur » dans le forfait ; inchangé.
- `.claude/rules/abonnements.md:34` : la création d'un établissement dit son prix ; inchangé.
- `.claude/rules/administration-de-l-editeur.md:52` : le compte nouveau du transfert forcé naît administrateur sans vente, puis vend d'office une fois propriétaire ; texte inchangé.
- `.claude/rules/caisse-et-clotures.md:16-17` et `:48` : la caisse sécurisée, ses clôtures et le ticket Z sont par établissement, produits chaque jour dès la première vente, même à zéro ; aucune clôture ni aucun ticket Z n'est propre à une caisse personnelle : le droit du propriétaire de vendre partout n'en crée aucun.
- `.claude/rules/caisse-et-clotures.md:38` : la clôture du jour ferme d'office toute caisse personnelle restée ouverte, et son minuit aussi ; vaut pour celle du propriétaire.
- `.claude/rules/caisse-et-clotures.md:39` : le propriétaire ferme la caisse d'un vendeur ; inchangé.
- `.claude/rules/caisse-et-clotures.md:85` : « Les caisses » de l'espace d'administration ; inchangé (montre les caisses ouvertes, dont celle du propriétaire).
- `.claude/rules/cabinets.md:61` : la base refuse toute vente au nom d'un compte d'un cabinet chez un client ou d'un expert-comptable de la société ; inchangé.
- `.claude/rules/cabinets.md:100` : un établissement d'un cabinet n'a ni caisse, ni caisse personnelle, ni « Vendeurs » ; inchangé, et règle le cas du propriétaire d'un cabinet : il facture sans caisse.
- `.claude/rules/comptes-et-equipe.md:36` : les règles qui valent pour tous (lecture seule, validation de la société, documents émis, clôtures) s'appliquent au propriétaire ; inchangé, et borne sa vente (aucune vente avant la validation ni avant le régime de TVA).
- `.claude/rules/comptes-et-equipe.md:102` : transmission dans un cabinet « aux mêmes conditions » ; voir C25.
- `.claude/rules/connexion-et-securite.md:30` : « Rester connecté » du propriétaire, jamais sur un poste reconnu ; inchangé. Aucune règle de ce fichier ne cite la case ni son mot de passe.
- `.claude/rules/ecrans.md:103` : « Mes établissements » du membre du cabinet qui a une autorisation d'établissement ; inchangé.
- `.claude/rules/outillage.md:63` : le planificateur ferme les caisses personnelles ; inchangé.
- `.claude/rules/prix-et-tva.md:70-71` : la remise des administrateurs, des vendeurs et des observateurs ; inchangé.
- `.claude/rules/prorata-et-credit-de-tva.md:17` : « année précédente sans vente » ; sans rapport.
- `.claude/rules/tableau-de-bord.md:27` : bloc « Aujourd'hui », « Honoraires » d'un cabinet ; inchangé.
- `.claude/rules/tableau-de-bord.md:84` : graphiques ; inchangé.
- `.claude/rules/territoires-et-ventes-hors-de-france.md:90` : le propriétaire a toujours « noter les preuves d'exonération » ; inchangé.
- `.claude/rules/tables-de-la-base.md` : aucune table ni colonne de la case n'y est nommée ; l'index « mes ventes » (`:103`) et les tables de totaux par vendeur (`vitesse-et-tables-de-totaux.md:22`, `:26`, `:34`) restent.
- `.claude/rules/nouveau-piliqi.md`, `organisation-du-travail.md`, `lois-a-relire.md`, `securite-du-code.md`, `developpement.md` : aucune mention.

## E. Ce qui répond déjà à « un cabinet facture comme tout expert-comptable »

- `.claude/rules/cabinets.md:24` : le cabinet facture ses honoraires dans son établissement, avec le moteur de toute vente (numérotation, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique), sans caisse.
- `.claude/rules/cabinets.md:26-29` : la fiche client se crée depuis la lettre de mission du dossier ; la facture arrive chez le client par sa plateforme agréée ; renvoi aux honoraires.
- `.claude/rules/cabinets.md:71` : aucun accès ni aucune remise ne se lie au paiement des honoraires ; relance comme toute facture.
- `.claude/rules/cabinets.md:99-102` : ce que voit un cabinet ; ses moyens de paiement fixes, ses espèces notées depuis la facture.
- `.claude/rules/production-comptable-du-cabinet.md:28-30` : « Honoraires à facturer » depuis chaque lettre de mission signée (forfait, provision, temps passé, travail en plus, honoraire de résultat permis), « Émettre », « Mettre de côté », « Préciser et émettre » ; facture d'honoraires ordinaire, série « FAC », mention du tableau de l'Ordre ; prélèvement hors de PILIQI, noté.
- `.claude/rules/equipe-du-cabinet.md:43-46` : honoraires et rentabilité lus par le propriétaire, le signataire et le chef de mission ; factures du client dans l'onglet « Mission ».
- `.claude/rules/equipe-du-cabinet.md:63-65` : établissement de facturation de chaque dossier, son historique, la fiche client.
- `.claude/rules/isolation-cabinets.md:39-40` : lectures de l'identité du client et des factures d'honoraires.
- `.claude/rules/tableau-de-bord.md:27` : bloc « Honoraires » d'un établissement d'un cabinet.

Reste ouvert : qui, dans le cabinet, émet la facture d'honoraires (Q10).

## Questions ouvertes et conséquences que la décision ouvre

Aucune n'est tranchée ici ; chacune dit les lignes en cause.

**Q1. Le responsable vend-il toujours sans case, et coche-t-il encore les vendeurs ?** Le sens retenu dit « c'est lui [le propriétaire] qui coche les autorisations des autres membres (administrateurs, responsables, vendeurs…) ». Les règles en vigueur disent autre chose : un responsable a tous les droits dans son établissement, vente comprise, sans case (`comptes-et-equipe.md:50`, `achats-et-stock.md:68`, `prix-et-tva.md:69`, `tableau-de-bord.md:13`) ; un responsable crée les vendeurs et les observateurs et leur coche des autorisations (`comptes-et-equipe.md:53-54`, `prix-et-tva.md:71`, `territoires-et-ventes-hors-de-france.md:90`) ; pour eux, le rôle précoche des autorisations (`comptes-et-equipe.md:55`). La décision de l'éditeur (« apres lui coche les autorisation pour les autres membres ») peut se lire comme un rappel de l'existant ; à faire confirmer avant de toucher ces lignes.

**Q2. La caisse personnelle du propriétaire dans chaque établissement.** Déjà réglé par les règles : aucune clôture ni aucun ticket Z ne vient d'une caisse personnelle (D, `caisse-et-clotures.md:16-17`, `:48`) ; une caisse oubliée se ferme d'office à la clôture du jour ou à minuit (`:38`) ; « Fermer ma caisse » est grisé sans rien à fermer (`:40`) ; un paiement en espèces exige une caisse ouverte (`:119`), donc une caisse s'ouvre par un geste. Reste à dire : où le propriétaire ouvre et ferme sa propre caisse, alors que son menu est « Les caisses » (C6) ; si sa caisse ne s'ouvre qu'à son geste (ou à sa première vente à la caisse) ; si « Les caisses » et l'état des caisses du bloc « Aujourd'hui » montrent une caisse jamais ouverte (proposition à soumettre : non, seulement les caisses ouvertes et les relevés).

**Q3. « Une caisse à la fois » et les paiements notés hors des caisses.** `comptes-et-equipe.md:93` dit qu'un compte autorisé à vendre « n'encaisse que dans un établissement à la fois ». Pour un propriétaire qui vend désormais partout, cela l'empêcherait, sa caisse ouverte dans un établissement, de noter un virement ou un chèque reçu dans un autre (fiche d'une facture, rapprochement bancaire, `comptabilite-cloture-banque-et-tresorerie.md:36`), alors que ces paiements n'entrent dans aucune caisse (`caisse-et-clotures.md:119`). À trancher : la règle vise-t-elle seulement la caisse (ventes à la caisse et espèces), ou tout encaissement ?

**Q4. L'« À faire » du propriétaire.** Il peut désormais faire lui-même chaque geste de vente et d'encaissement (C9, C10). Les brouillons, les factures à encaisser et les devis de l'équipe vont-ils dans son « À faire », ou restent-ils « À surveiller » (`tableau-de-bord.md:17-18`, `:33`, `:35-36`), seuls ceux à son nom allant dans « À faire » ?

**Q5. Sa ligne dans « Vendeurs ».** Le propriétaire apparaît-il dans le tableau « Vendeurs » de chaque établissement, même sans aucune vente (ligne à zéro), ou seulement là où il a vendu (`tableau-de-bord.md:13`, `comptes-et-equipe.md:33`) ?

**Q6. Transmission et transfert forcé.** À la transmission, le nouveau propriétaire vend d'office partout, l'ancien ne vend plus nulle part (A7, C1, C4, C25). La transmission attend les caisses du propriétaire fermées (`comptes-et-equipe.md:103`, `:106`) ; le transfert forcé de l'éditeur (`administration-de-l-editeur.md:51`) ne le dit pas : ses caisses ouvertes se ferment-elles d'office, comme à la clôture du jour (« fermée automatiquement »), ou le transfert attend-il aussi ? Le nouveau propriétaire, s'il avait une caisse ouverte comme administrateur autorisé à vendre, la garde-t-il (même compte, une caisse à la fois) ?

**Q7. La garde de la base.** La base ne lit plus une case mais « le compte est le propriétaire de la société au moment de la vente » (A6) : la vente et la transmission doivent se sérialiser (verrou de la ligne de la société, ou relecture du propriétaire dans la transaction de la vente) ; une vente commencée par le propriétaire et validée après le passage de la propriété est refusée. Paire à tester dans le groupe `concurrence` (vente contre transmission, vente contre transfert forcé). Les ventes passées d'un ancien propriétaire restent valables.

**Q8. L'étape de vente de la page du lien d'inscription.** Sans la case, l'étape de vente d'une entreprise et « Votre facturation » d'un cabinet (`inscription-et-verification.md:71`) gardent-elles un contenu, ou disparaissent-elles ? Les règles ne disent pas ce qu'elles montrent d'autre ; l'écran de la maquette le dira.

**Q9. « Équipe de l'établissement » et la création d'un établissement.** Sans la case, comment la page de l'équipe montre-t-elle le propriétaire (une ligne « Propriétaire · vend ici », ou rien) ? La création d'un établissement perd sa case (C21, C22) ; le mot de passe qu'elle contrôle reste pour la création.

**Q10. « Un cabinet doit facturer selon comme font tout expert comptable ».** Ce qui existe est en E. Ce qui reste ouvert, sans le trancher :
- le propriétaire du cabinet facture d'office dans chaque établissement du cabinet, sans caisse (A3, A8) ;
- les membres : aujourd'hui, l'autorisation d'établissement « Facturer », cochée par le propriétaire, jamais précochée (`cabinets.md:25`, `equipe-du-cabinet.md:15`) ; ou bien, comme dans beaucoup de cabinets, un droit lié aux rôles du dossier (par exemple le signataire ou le chef de mission émettent les factures d'honoraires de leurs dossiers depuis « Honoraires à facturer », `production-comptable-du-cabinet.md:28`), le propriétaire gardant la main sur tout ; à soumettre à l'éditeur avec ces deux options, sans en choisir une ;
- la définition de « Facturer » (créer et émettre une facture, enregistrer un encaissement ; sans ticket, bon d'avoir, vente sans stock ni caisse personnelle) n'est écrite que dans la règle de la case (A3) : elle doit survivre à sa suppression ;
- vocabulaire à aligner dans le cabinet : « autorisé à vendre » (`equipe-du-cabinet.md:65`), « celles de vente » (`comptes-et-equipe.md:107`, `equipe-du-cabinet.md:58`), « la caisse » d'un établissement du cabinet (`equipe-du-cabinet.md:44`, `:63`, `isolation-cabinets.md:40`), le membre du cabinet qui « ferme sa caisse » (`comptes-et-equipe.md:93`).

**Q11. Tables, droits et tests (hors des règles, pour le plan).** La table ou la colonne qui garde la case (nommée dans le plan, pas dans les règles) disparaît, avec ses droits, sa sécurité au niveau des lignes et sa place dans `app:verifier-isolation` ; les entrées déjà écrites au journal d'audit, en ajout seul, restent. Les tests de la case (cocher, décocher, mot de passe, journal, transmission) s'en vont ; viennent ceux du propriétaire qui vend dans chaque établissement sans rien cocher, de l'ancien propriétaire refusé, d'une caisse à la fois sur tous les établissements, du propriétaire d'un cabinet qui facture sans caisse, de la vente contre la transmission (Q7), et chaque geste en navigateur des écrans qui perdent la case.

**Q12. Démonstration et données fixes.** Dans la maquette et la démonstration, chaque propriétaire de société fictive vend désormais partout (A18, C23) : ses ventes, sa caisse et ses relevés fixes suivent.
