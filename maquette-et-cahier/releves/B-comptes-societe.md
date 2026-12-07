# Contradictions · comptes, équipe, société et magasins, démonstration

> Écrit avant le renommage du 07/12/2026 : « magasin » s'y lit « établissement ». Les citations restent telles qu'elles étaient.

Référence lue : `maquette-et-cahier/` (maquette Version 31 et son cahier). Règles comparées : `comptes-et-equipe.md`, `societe-et-magasins.md`, `demonstration.md`, plus les rappels de `CLAUDE.md` (Produit, Décisions de l'éditeur, Le nouveau PILIQI). Quelques points touchent un autre thème (`cabinets.md`, `charges-et-tva.md`, `catalogue.md`, `tableau-de-bord.md`, `ecrans.md`) : ils le disent, pour les recouper avec l'agent de ce thème.

Chemins : `maquette/demo/…`, `cahier/…`, `COMPTES.md`, `ETAT.md`, `README.md` et `en-cours/…` sont relatifs à `maquette-et-cahier/`. Les numéros de ligne sont ceux de la Version 31.

Lecture d'ensemble : la maquette calcule beaucoup de droits par le rôle (`CROLE` dans `app-fin.js`, `droitsMag()` dans `app-mag.js`, `gereLesParametres()`, `voitLesGraphiques()`), alors que son propre écran des autorisations (`app-auts.js`, `app-real4.js`) garde les cases de PILIQI. Quand le calcul par rôle contredit l'écran des cases et la règle, le point est classé Écart probable de la maquette.

---

## A. La société sans magasin

### CPT-01 · Un espace complet pour le dirigeant d'une société sans magasin
- Règle actuelle : `societe-et-magasins.md` — « Une société sans magasin ne vend rien et n'est jamais facturée (étape 12), hors un cabinet d'expertise comptable, dont l'abonnement se décide à l'étape 12. »
- Maquette / cahier : « Le dirigeant d'une société sans magasin PILIQI (par exemple une SAS de menuiserie, un hôtel, un médecin) a seulement l'espace société. » et « ses ventes, ses achats, sa banque, ses finances (charges, TVA, trésorerie, impôts…) ; » (`COMPTES.md`, § Les sociétés sans magasin). Le même paragraphe finit par « Ce point est encore ouvert ». Le panneau porte l'étiquette « pan === 'socp' ? 'Espace client (proposé)' » (`maquette/demo/app-real.js`, ligne 196).
- Nature : Changement voulu
- Proposition : nouvelle règle : une société sans magasin a l'espace de la société (identité, comptes, banque, charges, TVA, finances et le groupe Mon cabinet) ; elle n'a ni caisse, ni stock, ni document de vente de PILIQI. Question restante : son abonnement (étape 12) ; (a) jamais facturée, comme aujourd'hui ; (b) un abonnement propre ; recommandation (b), à trancher à l'étape 12. Doute : la maquette dit le point « encore ouvert » et l'écran « proposé ».

### CPT-02 · Le dirigeant d'une société sans magasin émet des factures
- Règle actuelle : `comptes-et-equipe.md` — « Il ne vend dans aucun magasin : il n'y crée ni n'y émet aucun ticket ni aucune facture, n'y enregistre aucun encaissement, n'y utilise aucun bon d'avoir, n'y ouvre pas la caisse et n'y a pas de caisse personnelle ; aucune exception ne lui permet de vendre. » Et `comptes-et-equipe.md` — « Ventes : chaque vente enregistre le magasin où elle est faite, avec son SIRET, et le compte qui l'a faite ». Et `societe-et-magasins.md` — « Il a un code court, unique dans la société, définitif dès son premier document, inséré dans tous ses numéros (FAC-LYON1-2026-000001). »
- Maquette / cahier : page Ventes de l'espace client, avec le bouton Nouvelle facture : « Vos factures, émises par la plateforme agréée et comptabilisées automatiquement. » (`maquette/demo/app-soc.js`, ligne 489) ; à l'émission : « Facture ' + num + ' émise : votre client la reçoit » (`app-soc.js`, ligne 511). Le compte qui émet est le dirigeant, propriétaire par défaut : « Object.assign({ role: p.role || 'prop' » (`app-fin.js`, ligne 66). Contre : « Le propriétaire ne vend jamais. » (`README.md`, Les règles de PILIQI à ne jamais casser) et « une vente au nom du propriétaire, d'un compte du cabinet ou d'un compte non autorisé à vendre » (`cahier/3-realisation.md`, ligne 178, tests de refus). Pour l'hôtel, la même page dit « Factures aux entreprises et Z de caisse de l’hôtel et du restaurant. » (`app-soc.js`, ligne 489) : des Z d'une caisse hors de PILIQI.
- Nature : Maquette contre cahier
- Proposition : question. (a) Une société sans magasin n'émet rien dans PILIQI : la page Ventes ne montre que les factures émises ailleurs, reçues de sa plateforme agréée, et les Z de sa caisse externe, en lecture. (b) Émettre une facture exige un magasin (un SIRET, un code, une numérotation) et un compte autorisé à vendre, jamais le propriétaire : la société crée alors un magasin. (c) Une exception pour le dirigeant d'une société sans magasin. Recommandation : (a), qui garde « le propriétaire ne vend jamais » et la numérotation par magasin ; (b) pour qui veut facturer depuis PILIQI.

### CPT-03 · Le type d'activité d'une société sans magasin
- Règle actuelle : `societe-et-magasins.md` — « Type d'activité : à l'inscription, un menu sans valeur par défaut fait choisir le type d'activité de la société. » Et `societe-et-magasins.md` — « Factures et mentions, caisse sécurisée, clôtures, e-reporting et archivage valent pour tous les types qui ont un magasin. » Et pour un médecin : `societe-et-magasins.md` — « Le code d'activité lu au répertoire Sirene ne bloque que le cabinet ; pour les autres types, il n'affiche que des avertissements (type peu probable pour cette activité, activité exonérée de TVA que PILIQI ne facture pas, limites connues) »
- Maquette / cahier : le panneau dépend de la présence d'un magasin, pas du type : « const realSoc = d => !!(DOS[d] && DOS[d].shop); » (`maquette/demo/app-real.js`, ligne 154).
- Nature : Point non tranché
- Proposition : question. (a) Pas de nouveau type : une société Commerce ou atelier, ou Services, sans magasin a l'espace client, et l'espace de magasin s'ajoute dès son premier magasin. (b) Un quatrième type, Société sans magasin, définitif. (c) Un type choisi plus tard, au premier magasin. Recommandation : (a), qui ne touche pas au type définitif. Le cas du médecin (activité exonérée) reste à dire.

### CPT-04 · Les comptes d'une société sans magasin
- Règle actuelle : `comptes-et-equipe.md` — « Compte de membre : un compte de responsable, de vendeur ou d'observateur ne vaut que pour un magasin, qu'il ne quitte jamais. » Et `comptes-et-equipe.md` — « Après ce lien, le propriétaire arrive dans l'espace de sa société, sur une liste d'étapes (saisir le code du courrier recommandé, créer le premier magasin, ajouter l'équipe) »
- Maquette / cahier : « Utilisateur de la société | Dirigeant ou salarié de la société cliente, dans son espace Piliqi » (`cahier/1-cahier-des-charges.md`, ligne 84) ; « sa société (identité, comptes et rôles, journal d'audit). » (`COMPTES.md`) ; « if (sc.role === 'prop' || sc.role === 'admin') h += navItem('Comptes et rôles' » (`maquette/demo/app-fin2.js`, ligne 170).
- Nature : Point non tranché
- Proposition : question. Dans une société sans magasin : (a) le propriétaire et des administrateurs seulement (un membre exige un magasin) ; (b) en plus un rôle de salarié sans magasin, qui dépose des pièces ; (c) le propriétaire seul. Recommandation : (a). Préciser aussi que le dirigeant est le propriétaire (transmission comprise), et que sa liste d'étapes n'a pas « créer le premier magasin ».

## B. Le client invité par un cabinet (effets sur la société et ses comptes)

### CPT-05 · Le cabinet choisit le type d'activité du client invité
- Règle actuelle : `societe-et-magasins.md` — « Un client invité par un cabinet choisit son type à l'acceptation, jamais » ; et « Le choix se confirme sur la page du lien d'inscription, où il peut encore changer et où une case dit qu'il sera définitif » ; `cabinets.md` — « En acceptant, la personne choisit son mot de passe et le type d'activité de la société dans le menu de l'inscription »
- Maquette / cahier : « Rien d'autre que son mot de passe : le comptable a déjà tout choisi, y compris le type d'activité dans PILIQI. » (`ETAT.md`, réponse 14 du 7 décembre 2026) ; « lecture seule, avec le type d'activité choisi par le cabinet » (`en-cours/CLIENT-PAS-SUR-PILIQI.md`, point 7).
- Nature : Changement voulu
- Proposition : nouvelle règle : le cabinet choisit le type d'activité du client qu'il invite (Commerce ou atelier, ou Services, jamais Cabinet), en cochant la case du choix définitif ; le client le voit en lecture seule à l'activation et n'y choisit que son mot de passe. Le travail est en cours, pas fini (`ETAT.md`, réponse 12).

### CPT-06 · Un mauvais type choisi par le cabinet
- Règle actuelle : `societe-et-magasins.md` — « Une inscription faite avec un mauvais type se clôt faute de code ou par la procédure de l'éditeur » ; or une société invitée naît validée, sans code : `societe-et-magasins.md` — « La seule autre voie est l'invitation acceptée d'un cabinet d'expertise comptable vérifié pour un SIREN libre »
- Maquette / cahier : la page d'activation montre « le type choisi par le cabinet » et garde le refus à part (`en-cours/CLIENT-PAS-SUR-PILIQI.md`, point 3 de Ce qui change). Rien ne dit ce que fait un client qui voit un mauvais type.
- Nature : Point non tranché
- Proposition : question. (a) Le client refuse l'invitation ; le cabinet en envoie une nouvelle avec le bon type. (b) Le client peut changer le type avant d'activer. (c) Procédure de l'éditeur après l'activation. Recommandation : (a), avec une phrase sur la page : si ce type n'est pas le bon, refusez et prévenez votre cabinet. Après l'activation, le type reste définitif.

### CPT-07 · L'adresse de l'invitation devient l'adresse de connexion
- Règle actuelle : `comptes-et-equipe.md` — « L'adresse e-mail du propriétaire est son adresse de connexion : aucun autre propriétaire ne l'utilise, et elle ne sert qu'une fois confirmée par un lien envoyé à cette adresse »
- Maquette / cahier : « Le client ouvre son compte avec son adresse e-mail (celle de l'invitation) et son mot de passe. » (`ETAT.md`, réponse 14) ; « son adresse e-mail (celle de l'invitation, non modifiable) » (`en-cours/CLIENT-PAS-SUR-PILIQI.md`, point 3).
- Nature : Point non tranché
- Proposition : question. Si cette adresse est déjà l'adresse de connexion d'un autre propriétaire : (a) l'activation est refusée sans rien révéler d'autre, et le cabinet réinvite à une autre adresse ; (b) l'activation passe et le compte se connecte par son identifiant jusqu'à une autre adresse confirmée. Recommandation : (a). Préciser aussi que suivre le lien de l'invitation vaut confirmation de l'adresse.

## C. Les droits des comptes de la société

### CPT-08 · L'administrateur de tous les magasins reçoit finances, TVA et Mon cabinet par sa portée
- Règle actuelle : `comptes-et-equipe.md` — « il choisit l'accès de chacun à tous les magasins, présents et futurs, ou à une sélection de magasins, et coche ses autorisations. Un administrateur supervise et gère. » ; `comptes-et-equipe.md` — « jamais précochée ; seul le propriétaire la coche, à un administrateur, qui voit et ajoute alors les charges de »
- Maquette / cahier : « sont réservés au propriétaire et à l'administrateur de tous les magasins » (`cahier/1-cahier-des-charges.md`, EF-M18-16, pour la TVA et Mon cabinet) ; « Administrateur, tous les magasins** | tous les magasins | comme le propriétaire » (`COMPTES.md`) ; « admin: { lab: 'Administrateur, tous les magasins', fin: 1, tva: 1, cab: 1, accord: 0, chg: 'all', stock: 'all' }, » (`maquette/demo/app-fin.js`, ligne 61) ; « Réservé au propriétaire et aux administrateurs de toute la société. » (`app-fin2.js`, ligne 153).
- Nature : Changement voulu
- Proposition : nouvelle règle, comme le cahier : finances, TVA de la société et groupe Mon cabinet s'ouvrent au propriétaire et à l'administrateur de tous les magasins, par sa portée ; jamais à un administrateur d'une sélection, ni au responsable. Elle remplace, pour cet administrateur, la case d'ajout des charges de Toute la société. À recouper avec `charges-et-tva.md`.

### CPT-09 · Les trois cases réservées au propriétaire sont données par le rôle
- Règle actuelle : `comptes-et-equipe.md` — « Un responsable a tous les droits dans son magasin, sans case (ventes, remises et prix, avoirs, achats, stock, caisse et clôtures, paramètres du magasin, équipe du magasin), sauf le téléchargement des documents par période et les graphiques du tableau de bord, que seul le propriétaire lui coche. » ; `tableau-de-bord.md` — « à l'administrateur et au responsable à qui il coche la case »
- Maquette / cahier : « graph: prop || role === 'admin', dl: prop || admin || resp, charges: resp, » (`maquette/demo/app-mag.js`, ligne 180) ; « function voitLesGraphiques(d) { const sc = scope(); return sc.role === 'prop' || (sc.role === 'admin'); } » (`app-real3.js`, ligne 221) ; `COMPTES.md` donne au responsable « charges du magasin ; clôture de caisse ». Contre, dans la même maquette : « const AUT_PROPRIO = ['documents.telecharger', 'tableau_de_bord.graphiques', 'charges.ajouter']; » (`app-auts.js`, ligne 34) ; « Trois cases sont réservées au propriétaire : télécharger les documents, voir les graphiques du tableau de bord, ajouter les charges. » (`COMPTES.md`) ; « Les graphiques ne s'affichent que pour le propriétaire, ou pour un administrateur ou un responsable autorisé. » (`README.md`).
- Nature : Écart probable de la maquette
- Proposition : garder la règle : ces trois cases ne viennent que du propriétaire, compte par compte ; aucun rôle ni aucune portée ne les donne. Corriger `droitsMag()`, `voitLesGraphiques()` et la ligne du responsable de `COMPTES.md`.

### CPT-10 · Le vendeur dépose ses propres charges
- Règle actuelle : `comptes-et-equipe.md` — « ou à un responsable, qui voit et ajoute celles de son magasin, jamais à un vendeur ni à un observateur (la base le refuse). » ; `charges-et-tva.md` — « Les vendeurs et les observateurs n'ont rien ; un responsable ne voit jamais les charges de »
- Maquette / cahier : « (le vendeur : ses propres charges) » (`cahier/1-cahier-des-charges.md`, EF-M18-16) ; « vend: { lab: 'Vendeur', fin: 0, tva: 0, cab: 0, accord: 0, chg: 'own', stock: 0 }, » (`maquette/demo/app-fin.js`, ligne 64) ; « Vos dépôts de charges arrivent quand même au cabinet. » (`app-fin2.js`, ligne 153). Contre, l'écran des autorisations : « Déposer les pièces et écrire les chiffres, jamais valider. Jamais à un vendeur ni à un observateur. » (`app-auts.js`, ligne 81).
- Nature : Maquette contre cahier
- Proposition : question. (a) Garder la règle : jamais de charges pour un vendeur ni un observateur. (b) Suivre le cahier : le propriétaire peut cocher à un vendeur le dépôt de ses seules charges. (c) Un dépôt de pièce seul, sans chiffres, ouvert à tout vendeur. Recommandation : (a), que disent la règle et l'écran des autorisations ; corriger `CROLE` et EF-M18-16. À recouper avec `charges-et-tva.md`.

### CPT-11 · L'administrateur ou l'observateur qui vend
- Règle actuelle : `comptes-et-equipe.md` — « Il ne vend pas, sauf si le propriétaire lui coche les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, vendre sans stock), qui ne sont jamais précochées pour lui » ; `tableau-de-bord.md` — « par un administrateur ou un observateur seulement si on lui a coché les autorisations de vente » ; `demonstration.md` — « propriétaire, administrateur sans vente, administrateur qui vend, responsable, vendeur, observateur et expert-comptable déclaré »
- Maquette / cahier : « vente: resp || vend, » (`maquette/demo/app-mag.js`, ligne 178) ; « il ne donne pas l'accord au cabinet ; il ne vend pas » (`COMPTES.md`, les deux administrateurs) ; « consulte les fiches et les documents | ne vend rien, n'écrit rien » (`COMPTES.md`, observateur). Contre, dans la même maquette : « Jamais précochées pour un administrateur : sans elles, il n’a pas de caisse personnelle. » (`app-real4.js`, ligne 300).
- Nature : Écart probable de la maquette
- Proposition : garder la règle : le droit de vendre d'un administrateur ou d'un observateur vient des cases de vente. Corriger `droitsMag()` ; `COMPTES.md` décrit le modèle sans vente, pas une interdiction.

### CPT-12 · Paramètres et menu de l'administrateur donnés par le rôle
- Règle actuelle : `ecrans.md` — « Le menu de l'espace de la société ne montre à un administrateur que les entrées que ses autorisations lui ouvrent »
- Maquette / cahier : « const gereLesParametres = () => ['prop', 'admin'].includes(scope().role); » (`maquette/demo/app-real.js`, ligne 157), qui ouvre Identité et Paramètres fiscaux ; « h += fiNav('Charges', 'receipt', { v: 'fin', t: 'charges' }, r); » (`app-real.js`, ligne 244), sans condition. Contre, la case de société « Paramètres de la société : identité légale, siège, TVA et fin d’exercice (avec tous les magasins) » (`app-real4.js`, ligne 200).
- Nature : Écart probable de la maquette
- Proposition : garder la règle : Identité et Paramètres fiscaux suivent la case Paramètres de la société ; Charges suit la case d'ajout des charges ; le menu se construit depuis les cases.

### CPT-13 · L'observateur manque au cahier et aux rôles de la société
- Règle actuelle : `comptes-et-equipe.md` — « Vendeurs et observateurs : seuls le propriétaire et un responsable du magasin les créent pour ce magasin et leur cochent des autorisations valables pour ce magasin. »
- Maquette / cahier : « propriétaire, administrateur de tous les magasins, administrateur d'une partie des magasins, responsable de magasin, vendeur. » (`cahier/1-cahier-des-charges.md`, EF-M18-16) ; `CROLE` n'a pas d'observateur (`maquette/demo/app-fin.js`, lignes 59 à 64). Contre : « consulte les fiches et les documents | ne vend rien, n'écrit rien » (`COMPTES.md`) et « const AUT_JAMAIS_VO = ['tableau_de_bord.graphiques', 'charges.ajouter']; » (`app-auts.js`, ligne 35).
- Nature : Maquette contre cahier
- Proposition : garder l'observateur. Ajouter à EF-M18-16 : l'observateur ne voit ni charges, ni TVA, ni Mon cabinet ; ajouter un observateur à `CROLE`.

### CPT-14 · Qui accepte la liaison avec le cabinet et règle le partage
- Règle actuelle : `cabinets.md` — « Du côté du client, seul son propriétaire désigne, déclare, accepte, règle et met fin au lien. »
- Maquette / cahier : « RG-LI-01 : la liaison n'existe qu'après acceptation par un administrateur de la société. » et « L'administrateur de la société accepte et choisit ce qui est partagé (4.2). » (`cahier/1-cahier-des-charges.md`, lignes 218 et 188) ; « Oui (administrateur de la société) » (matrice des droits, lignes 107 et 108) ; « qui répond, qui signe, qui gère la liaison. » (EF-M18-11). Dans la maquette, l'espace client ouvre Liaison et partage à l'administrateur de tous les magasins : « h += navItem('Liaison et partage', 'link', { v: 'mc', t: 'liaison' }, r); » (`maquette/demo/app-fin2.js`, ligne 165), et « CH.shtog = el => { » (`app-soc.js`, ligne 444) ne contrôle aucun rôle. Mais l'espace d'une société avec magasins réserve la page au propriétaire : « if (estProprietaire()) h += fiNav('Cabinet comptable', 'briefcase', { v: 's', t: 'cab' }, r); » (`app-real.js`, ligne 237).
- Nature : Maquette contre cahier
- Proposition : question. (a) Le propriétaire seul accepte, règle et met fin ; l'administrateur de tous les magasins voit la liaison en lecture. (b) L'administrateur de tous les magasins le fait aussi, par une case de société. (c) Tout administrateur. Recommandation : (a). Doute : « administrateur de la société » du cahier désigne peut-être le dirigeant, pas le rôle d'administrateur de PILIQI. À recouper avec l'agent des cabinets.

### CPT-15 · L'accord sur la déclaration de TVA est réservé au propriétaire
- Règle actuelle : `comptes-et-equipe.md` — « Gestes réservés au propriétaire : connecter la plateforme agréée, céder un magasin, consulter le journal d'audit et transmettre la propriété. »
- Maquette / cahier : « seul le rôle qui a ce droit le donne (le propriétaire) » (`cahier/1-cahier-des-charges.md`, EF-M18-15) ; « prop: { lab: 'Propriétaire', fin: 1, tva: 1, cab: 1, accord: 1, chg: 'all', stock: 'all' }, » (`maquette/demo/app-fin.js`, ligne 60) ; « il ne donne pas l'accord au cabinet » (`COMPTES.md`).
- Nature : Changement voulu
- Proposition : allonger la liste des gestes réservés au propriétaire : donner l'accord de la société sur une déclaration de TVA préparée par le cabinet, ou poser une question à la place. Après une transmission de la propriété, l'accord passe au nouveau propriétaire.

### CPT-16 · Livre de police : qui choisit les vendeurs autorisés
- Règle actuelle : `comptes-et-equipe.md` — « Il ne crée ni ne gère jamais les vendeurs et les observateurs, sauf pour nommer responsable l'un d'eux dans son magasin » (l'administrateur) ; `comptes-et-equipe.md` — « un responsable ne coche jamais au-delà des siennes. »
- Maquette / cahier : « Choisit les vendeurs qui peuvent inscrire un rachat. » (`cahier/1-cahier-des-charges.md`, ligne 361, La société (son propriétaire)) ; « N'ouvre ni ne clôt un livre. » (ligne 362, le responsable) ; « Seuls le propriétaire et les administrateurs de toute la société saisissent ces informations » (ligne 371). Dans la maquette : « /* ouvrir un livre : le propriétaire et les administrateurs de toute la société ; le clore : le propriétaire */ » (`maquette/demo/app-livre.js`, ligne 68) et « if (!cab && !mir && ouvreLesLivres(d)) h += vendeursAutorisesHtml(d, sel); » (`app-livre.js`, ligne 106) : l'administrateur de tous les magasins coche aussi les vendeurs.
- Nature : Maquette contre cahier
- Proposition : question. (a) Le propriétaire seul (cahier, ligne 361). (b) Le propriétaire et l'administrateur de tous les magasins (maquette, cahier ligne 371). (c) En plus le responsable, pour son magasin, comme les autres cases d'un vendeur. Recommandation : (b), avec une autorisation de magasin au référentiel (inscrire un rachat), jamais précochée, que le responsable ne coche jamais ; clore un livre reste au propriétaire.

### CPT-17 · Les neuf rôles et le cumul de rôles du cahier
- Règle actuelle : `comptes-et-equipe.md` — « Changement de rôle : il garde le compte, son identifiant et son historique ; seuls son rôle et ses autorisations changent. » ; `comptes-et-equipe.md` — « Compte de membre : un compte de responsable, de vendeur ou d'observateur ne vaut que pour un magasin, qu'il ne quitte jamais. »
- Maquette / cahier : « Neuf rôles couvrent les besoins » (`cahier/1-cahier-des-charges.md`, ligne 71), dont un seul pour toute la société cliente (« Utilisateur de la société », ligne 84) ; « RG-DR-01 : un droit = un rôle appliqué à une liste de dossiers (portefeuille). Un utilisateur peut cumuler plusieurs rôles. » (ligne 115). La maquette garde pourtant les rôles de PILIQI côté société (EF-M18-16, `CROLE`).
- Nature : Point non tranché
- Proposition : nouvelle règle : les neuf rôles et leur cumul ne valent que pour les comptes d'un cabinet ; côté société, un compte a un seul rôle, parmi ceux d'EF-M18-16 et l'observateur. À recouper avec l'agent des cabinets.

### CPT-18 · Le lecteur externe (commissaire aux comptes, banquier)
- Règle actuelle : `comptes-et-equipe.md` — « Comptes et équipe : un compte appartient pour toujours à une seule société et n'en change jamais. »
- Maquette / cahier : « Lecteur externe | Commissaire aux comptes, banquier, vérificateur, sur invitation | Lecture seule, durée limitée » (`cahier/1-cahier-des-charges.md`, ligne 85) ; « RG-DR-04 : un lecteur externe reçoit un accès nominatif, en lecture seule, qui expire à la date fixée. » (ligne 118). Aucun écran de la maquette ne le montre (recherche sans résultat dans `maquette/demo/`).
- Nature : Point non tranché
- Proposition : question. (a) Un compte du cabinet, sur les dossiers qu'il choisit. (b) Un compte de la société, créé par le propriétaire, qui expire. (c) Hors de la première version. Recommandation : (c), puis (b) : un compte de la société, nominatif, en lecture seule, qui expire, inscrit au journal d'audit. Il faut un écran et une règle d'isolation.

### CPT-19 · La double authentification
- Règle actuelle : `comptes-et-equipe.md` — « tous les autres comptes (responsables, vendeurs, observateurs, administrateurs, experts-comptables de la société, collaborateurs d'un cabinet) seulement avec leur identifiant et leur mot de passe. »
- Maquette / cahier : « RG-M18-03 : la double authentification est proposée aux utilisateurs de la société, et obligatoire pour signer ou gérer la liaison. » (`cahier/1-cahier-des-charges.md`, ligne 1075) ; « RG-DR-02 : la double authentification est obligatoire pour tous les rôles du cabinet. » (ligne 116). Aucun écran de la maquette ne la montre.
- Nature : Point non tranché
- Proposition : question. (a) Une application d'authentification (codes à six chiffres) avec des codes de secours. (b) Un code par e-mail, impossible pour un compte sans adresse. Recommandation : (a). Côté société : proposée à tous, exigée pour l'accord sur la TVA et la liaison ; un accès perdu suit les règles de l'accès redonné. Il faut des écrans.

### CPT-20 · Paie et foyer fiscal du dirigeant, côté société
- Règle actuelle : `comptes-et-equipe.md` — « il y a tous les droits sans qu'aucune autorisation ne lui soit demandée, sauf celui de vendre. »
- Maquette / cahier : « RG-DR-09 : les données des salariés (M19) et le foyer fiscal du dirigeant (M22) sont réservés aux rôles habilités du cabinet et, côté société, aux personnes que l'administrateur désigne ou au dirigeant concerné. » (`cahier/1-cahier-des-charges.md`, ligne 123). La maquette montre une entrée Paie à une seule société (« if (d === '0427') h += navItem('Paie' », `maquette/demo/app-fin2.js`, ligne 160).
- Nature : Point non tranché
- Proposition : question. (a) La paie : le propriétaire, et un administrateur à qui il coche une case de société Paie ; le foyer fiscal : le propriétaire seul. (b) Le foyer fiscal visible du seul dirigeant concerné, même s'il n'est pas le propriétaire. Recommandation : (a). Doute : « l'administrateur » du cahier désigne peut-être le propriétaire.

## D. Fonctions de PILIQI retirées ou mal reprises

### CPT-21 · Une case pour archiver les fournisseurs dans un magasin
- Règle actuelle : `catalogue.md` — « elle ne l'archive ni ne la restaure jamais. » ; `catalogue.md` — « Seule elle archive et restaure. »
- Maquette / cahier : « 'fournisseur.archiver': 'Fournisseurs : archiver et restaurer' » (`maquette/demo/app-auts.js`, ligne 11), case d'un compte de magasin.
- Nature : Écart probable de la maquette
- Proposition : garder la règle : seule la page Fournisseurs de l'espace de la société archive et restaure ; retirer cette case des autorisations de magasin.

### CPT-22 · La page Fournisseurs de l'espace de la société et sa case
- Règle actuelle : `catalogue.md` — « crée, modifie, archive et restaure les fiches ; elle montre les achats et avoirs de chaque magasin, ceux des seuls magasins de sa portée pour un administrateur. Seule elle archive et restaure. »
- Maquette / cahier : la liste des cases de société n'a que cinq clés, sans les fournisseurs : « const AUTS_SOCIETE = { MAGASINS_GERER: » (`maquette/demo/app-real4.js`, ligne 200) ; le menu de l'espace de la société (`app-real.js`, lignes 233 à 247) n'a pas d'entrée Fournisseurs.
- Nature : Fonction de PILIQI retirée
- Proposition : garder la page et la case Gérer les fournisseurs de la société (fournisseurs de la société, protocole de rigueur) ; l'ajouter à la maquette. Sans doute un oubli.

### CPT-23 · Le type d'activité en texte libre sur la page La société du magasin
- Règle actuelle : `societe-et-magasins.md` — « Les types, dans cet ordre : »
- Maquette / cahier : « const ACTIVITES = { '0641': 'Vente au détail et réparation de téléphones' » (`maquette/demo/app-mag2.js`, ligne 521), affiché sous le libellé Type d’activité, avec « Commerce de détail » par défaut (ligne 524). L'espace de la société dit pourtant « fx.ph('Type d’activité', 'Commerce ou atelier', { help: 'Choisi à l’inscription, il ne change jamais.' }), » (`app-real3.js`, ligne 309).
- Nature : Écart probable de la maquette
- Proposition : la page du magasin montre le libellé du type (Commerce ou atelier, ou Services). Si l'activité lue au répertoire Sirene reste, elle a son propre libellé (activité au répertoire Sirene).

### CPT-24 · L'étape Ouvrir ma démonstration manque à la liste d'étapes d'une société
- Règle actuelle : code de PILIQI, `app/Domain/Demonstration/Services/CarteDeLaDemonstration.php` — « public const ETAPE = 'Ouvrir ma démonstration'; » (étape de la liste des premières étapes, pour la société comme pour le cabinet).
- Maquette / cahier : la liste du cabinet l'a : « demo: 'Ouvrir ma démonstration' » (`maquette/demo/app-cabr.js`, ligne 216). Celle de la société (`etapesDuProprietaire`, `app-real3.js`, lignes 150 à 164) ne l'a pas, alors que la carte « Ma démonstration » existe (`app-real3.js`, ligne 172).
- Nature : Fonction de PILIQI retirée
- Proposition : garder l'étape pour le propriétaire d'une société, comme pour le cabinet. Sans doute un oubli.

### CPT-25 · Le message à la création d'un compte de vendeur
- Règle actuelle : `comptes-et-equipe.md` — « Pour un vendeur ou un observateur, ce mot de passe n'expire pas et la personne le change quand elle le veut dans son profil »
- Maquette / cahier : « Remettez-le en main propre : la personne choisira son mot de passe à sa première connexion. » (`maquette/demo/app-mag2.js`, ligne 508), pour tout compte créé dans le magasin.
- Nature : Écart probable de la maquette
- Proposition : le texte suit le rôle. Vendeur ou observateur : remettez-le en main propre ; la personne pourra le changer dans son profil. Responsable : la phrase actuelle.

### CPT-26 · Le journal d'audit ouvert aux administrateurs
- Règle actuelle : `comptes-et-equipe.md` — « Gestes réservés au propriétaire : connecter la plateforme agréée, céder un magasin, consulter le journal d'audit et transmettre la propriété. »
- Maquette / cahier : « le propriétaire et les administrateurs : magasins, membres, journal d'audit » (`cahier/3-realisation.md`, ligne 22) ; « if (t === 'audit' && (sc.role === 'prop' || sc.role === 'admin')) » (`maquette/demo/app-fin2.js`, ligne 447, espace client). Mais l'espace d'une société avec magasins le réserve au propriétaire : « if (estProprietaire()) h += fiNav('Journal d’audit', 'clipboard', { v: 'soc', t: 'audit' }, r); » (`app-real.js`, ligne 247).
- Nature : Maquette contre cahier
- Proposition : garder la règle : le journal d'audit reste au propriétaire. Corriger la ligne 22 de `3-realisation.md` et l'espace client de la maquette.

### CPT-27 · Deux pages de comptes différentes
- Règle actuelle : `comptes-et-equipe.md` — « Administrateurs : seul le propriétaire les crée et les gère »
- Maquette / cahier : société avec magasins : « h += fiNav('Comptes', 'users', { v: 'soc', t: 'roles' }, r); » (`maquette/demo/app-real.js`, ligne 238), page complète de création et de gestion (`app-real4.js`). Espace client : « Comptes et rôles » (`app-fin2.js`, ligne 437), un tableau en lecture seule avec des colonnes Charges, TVA, Mon cabinet et Accord sur la TVA calculées par `CROLE`, sans bouton de création.
- Nature : Point non tranché
- Proposition : une seule page Comptes dans les deux espaces, celle d'`app-real4.js`. Les colonnes de droits du tableau de l'espace client s'y ajoutent, lues dans les cases, pas dans le rôle.

## E. Démonstration et semis

### CPT-28 · Les comptes de la démonstration et les bases modèles
- Règle actuelle : `demonstration.md` — « Le code de la démonstration reste tel quel » ; `demonstration.md` — « Une société modèle fictive par type d'activité » ; `demonstration.md` — « propriétaire, administrateur sans vente, administrateur qui vend, responsable, vendeur, observateur et expert-comptable déclaré »
- Maquette / cahier : la maquette ajoute la société sans magasin et son dirigeant (`COMPTES.md`, § Les sociétés sans magasin), le groupe Mon cabinet et l'accord sur la TVA ; son calcul par rôle supprime l'administrateur qui vend (`vente: resp || vend,`, `app-mag.js`, ligne 178). Le cahier ne dit rien du site de démonstration.
- Nature : Point non tranché
- Proposition : question. (a) Rien ne change tant que l'éditeur ne demande pas de travail sur la démonstration. (b) Une base modèle de plus pour une société sans magasin. (c) Les nouveaux cas dans les bases modèles existantes. Recommandation : (a) ; à la reprise, (c) pour Mon cabinet et l'accord, et décider (b) avec CPT-03. La liste des comptes du bandeau garde l'administrateur qui vend (CPT-11).

### CPT-29 · Le semis du cahier contre le semis arrêté
- Règle actuelle : `CLAUDE.md` — « Semis : arrêté. » ; `demonstration.md` — « remplie par le semis (vraies actions, fournisseurs factices) avec les cas de son type »
- Maquette / cahier : « 11. **Le semis** : chaque état, chaque rôle, chaque type d'activité, sur au moins treize mois. » (`cahier/3-realisation.md`, ligne 52) ; « 11. le semis ; » (`README.md`, ligne 116).
- Nature : Point non tranché
- Proposition : le protocole prime : aucun lot n'écrit de semis ; retirer l'étape 11 de `3-realisation.md` et du `README.md`. Question à l'éditeur : avec quoi remplir les bases modèles des nouveaux cas, le jour où la démonstration reprend ?

### CPT-30 · Fonctions de PILIQI que la maquette ne montre pas
- Règle actuelle : `ecrans.md` — « Un écran qui y figure se code comme elle, rôle par rôle, sans nouvelle image ; un écran qui n'y figure pas suit la règle ci-dessus. »
- Maquette / cahier : « Le socle existe déjà dans PILIQI et ne change pas » (`cahier/2-base-de-donnees.md`, ligne 30). Une recherche dans `maquette/demo/` ne trouve ni Mot de passe oublié, ni profil (sauf une mention dans le texte de la transmission), ni Se souvenir de moi, ni société suspendue. Le libellé Expert-comptable de la société existe (`app-real4.js`, ligne 202), mais aucun écran de ses comptes n'a été trouvé. Doute : recherche par mots, pas écran par écran.
- Nature : Fonction de PILIQI retirée
- Proposition : ces fonctions restent telles que les règles les décrivent (inscription, lien et code du courrier, choix du type, connexion, profil, mot de passe oublié, société suspendue ou close, comptes de l'expert-comptable déclaré, acceptation de la transmission). Leurs écrans gardent la règle des images de `ecrans.md`.

---

## Vérifié sans écart

- Identifiant de 8 chiffres et qui le voit : l'affichage à un administrateur est un geste inscrit au journal (`app-real4.js`, ligne 319).
- Nomination d'un responsable par un administrateur autorisé : le propriétaire est prévenu et garde ou annule (`app-real4.js`, ligne 363 ; `app-mag2.js`, ligne 498).
- Transmission de la propriété (adresse renseignée dans le profil, propriété transmise au suivi du lien), cession et fermeture d'un magasin, postes reconnus.
- Carte Ma démonstration du propriétaire, Renouveler le lien et Recommencer à zéro, dans la société comme dans le cabinet.
- Liste d'étapes du propriétaire : code, régime de TVA, crédit de départ, premier magasin, équipe.
- Les éléments propres à la démonstration de la maquette (sélecteur Qui regarde, Parcours guidé) sont déjà exclus par `ecrans.md` : rien à reprendre.

## Nouveautés du thème sans règle

- Espace de la société sans magasin : banque, trésorerie, impôts, rémunérations, associés (CPT-01).
- Droits côté société sur Mon cabinet : qui voit, répond, signe, gère la liaison (EF-M18-11).
- Accord de la société sur une déclaration de TVA, réservé au propriétaire (CPT-15).
- Accès aux données de paie et au foyer fiscal du dirigeant, côté société (CPT-20).
- Autorisation d'inscrire un rachat au livre de police, à mettre au référentiel des autorisations (CPT-16).
- Clôture d'un livre de police réservée au propriétaire (`app-livre.js`, ligne 70).
- Récépissé de la préfecture et ancien livre papier, saisis par le propriétaire et les administrateurs de toute la société (cahier, ligne 371).
- Double authentification (CPT-19).
- Lecteur externe à accès limité dans le temps (CPT-18).
- Z d'une caisse hors de PILIQI, lus dans l'espace d'une société sans magasin (CPT-02).
- Type d'activité choisi par le cabinet et activation du compte du client invité (CPT-05 à CPT-07).
