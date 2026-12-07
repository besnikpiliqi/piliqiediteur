# A · Cabinets et isolation : contradictions entre les règles et la maquette « Version 31 »

> Écrit avant le renommage du 07/12/2026 : « magasin » s'y lit « établissement ». Les citations restent telles qu'elles étaient.

Relevé du 07/12/2026. Lecture seule : aucun autre fichier n'a été modifié.

Sources comparées :
- Règles : `/home/user/piliqiediteur/.claude/rules/cabinets.md`, `/home/user/piliqiediteur/.claude/rules/isolation-et-lectures.md`, `/home/user/piliqiediteur/CLAUDE.md` (protocole, point 2 ; « Produit » ; « Décisions de l'éditeur » ; « Le nouveau PILIQI »), et un passage de `comptes-et-equipe.md`.
- Référence : `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier` (cahier/1 à 4, ETAT.md, README.md, COMPTES.md, ECRANS.md, en-cours/, maquette/demo/*.js).

Rappels décidés le 07/12/2026, non reposés ici : la maquette prime ; l'expert-comptable déclaré suit la règle du cabinet (ses comptes de la société, plus d'entrée dans les magasins, les huit cases, une page « Ventes et achats ») ; l'export CSV d'un journal n'a pas de case et s'inscrit au journal d'audit du client.

Le protocole de rigueur prime sur la maquette : quand il est en jeu, la nature est « Écart probable de la maquette » et la proposition le dit.

Bilan : 41 points.
- Changement voulu : 5
- Écart probable de la maquette : 7
- Fonction de PILIQI retirée : 3
- Maquette contre cahier : 12
- Point non tranché : 14

Les trois plus lourds : CAB-10 (SIREN révélé dès la création d'un dossier), CAB-21 (niveau des données de production du cabinet et fin du lien), CAB-28 (deux jeux d'autorisations du client).

---

## 1. Règles que la maquette ou le cahier contredit

### CAB-01 · Le cabinet n'entre plus dans les magasins
- Règle actuelle : `cabinets.md` — « et l'accès à chaque client et à chacun de ses magasins comme si le collaborateur y était connecté, selon les autorisations de ce client. »
- Règle actuelle : `isolation-et-lectures.md` — « pour inscrire au journal des événements des magasins d'un client les droits des comptes de son cabinet lié »
- Maquette / cahier : « le cabinet ne voit des magasins que leurs pièces comptables, dans l'onglet » (cahier/1-cahier-des-charges.md, RG-M18-07) ; « Le cabinet n'entre pas dans les magasins. » (README.md)
- Nature : Changement voulu (décision du 07/12/2026, déjà notée en tête de `cabinets.md`).
- Proposition : réécrire la règle de l'espace du cabinet : la liste de ses dossiers et, pour un client lié, l'onglet « Ventes et achats » ; aucun compte d'un cabinet n'ouvre le panneau d'un magasin, et le serveur le refuse. La lecture des pièces des magasins d'un client depuis le panneau du cabinet devient une lecture permise de `isolation-et-lectures.md` (filtrée par lien, magasins ouverts et cases). Le sort du JET est au point CAB-38.

### CAB-02 · Huit cases à la place des consultations
- Règle actuelle : `cabinets.md` — « toutes les autorisations de consultation (documents, paiements, achats, clôtures, fiches, registre et journal des événements, téléchargements » ; « La base n'accepte pour un cabinet ou pour l'expert-comptable déclaré d'une société que ces consultations » ; « sont une seule case, celles de tout le magasin. »
- Maquette / cahier : « huit lignes : factures (toutes celles du magasin), paiements, avoirs, clôtures de caisse (toutes), factures d'achat, avoirs fournisseur, charges, téléchargement par période » (cahier/2-base-de-donnees.md, referentiel\_autorisations\_cabinet) ; « 'Factures : voir toutes celles du magasin', 'Paiements : voir', 'Avoirs : voir' » (maquette/demo/app-real4.js, CONSULTATIONS_CAB)
- Nature : Changement voulu.
- Proposition : le client accorde au plus huit cases ; une case est une clé du référentiel `referentiel_autorisations_cabinet` (table du site, huit lignes), et la clé étrangère refuse toute autre valeur. Les paires actuelles (`PAIRES_DU_CABINET`) disparaissent. Défaut : tout coché sauf le téléchargement, comme aujourd'hui ; je n'ai pas trouvé dans la maquette de texte qui change ce défaut, à confirmer.

### CAB-03 · L'expert-comptable déclaré : règles à réécrire
- Règle actuelle : `cabinets.md` — « et ouvre chaque magasin de la société, présent et futur, avec les autorisations de la déclaration »
- Règle actuelle : `isolation-et-lectures.md` — « à la connexion, à l'ouverture d'un magasin et pour son nom figé dans l'historique, la déclaration à laquelle est attaché un compte d'expert-comptable d'une société » ; « de l'expert-comptable déclaré, des magasins de sa déclaration, selon ses autorisations »
- Maquette / cahier : « h: 'Déclarer votre expert-comptable' » (maquette/demo/app-real4.js : la déclaration existe ; je n'ai trouvé aucun écran de l'expert-comptable déclaré, ni de page Ventes et achats pour lui).
- Nature : Changement voulu (décision de l'éditeur du 07/12/2026, notée en tête de `cabinets.md` ; aucune question sur le principe).
- Proposition : retirer l'ouverture des magasins et la lecture « à l'ouverture d'un magasin » ; ajouter la lecture permise des pièces des magasins de la déclaration, sur la page « Ventes et achats » de l'espace de la société, pour ses seuls comptes, selon les huit cases. Écran neuf : image à faire accepter. Le sort de sa page de graphiques est au point CAB-15.

### CAB-04 · Le cabinet suit aussi des clients qui ne sont pas sur PILIQI
- Règle actuelle : `cabinets.md` — « Un cabinet ne voit que ses clients liés, et seulement ce que chacun autorise » ; « Un client est une société PILIQI de type »
- Maquette / cahier : « il a déjà saisi toutes ses coordonnées dans le dossier » (en-cours/CLIENT-PAS-SUR-PILIQI.md) ; « Dossier d'une société qui n'utilise pas Piliqi : le cabinet y travaille seul » (cahier/1, glossaire)
- Nature : Changement voulu. Le travail est marqué « Travail commencé, pas fini » dans ETAT.md (point 12).
- Proposition : un cabinet tient des dossiers par SIREN, liés ou non (`dossiers_cabinet`, portée de la société du cabinet, unique (societe_id, siren), jamais unique dans tout le logiciel). Un dossier non lié ne contient que ce que le cabinet a saisi ; il ne lit rien d'une société inscrite (voir CAB-10).

### CAB-05 · Ce que choisit le client invité
- Règle actuelle : `cabinets.md` — « En acceptant, la personne choisit son mot de passe et le type d'activité de la société dans le menu de l'inscription » ; « le propriétaire complète ce qu'ils ne donnent pas »
- Maquette / cahier : « Rien d'autre que son mot de passe : le comptable a déjà tout choisi, y compris le type d'activité dans PILIQI. » (ETAT.md, point 14) ; le correctif en cours affiche pourtant « (proposée au client) » (en-cours/client-pas-sur-piliqi.patch)
- Nature : Changement voulu, avec une question.
- Proposition : le cabinet choisit le type d'activité et coche le choix définitif ; le client ne choisit que son mot de passe ; retirer « (proposée au client) ». Question : si le type ne convient pas, le client refuse l'invitation ; le cabinet doit-il alors attendre 7 jours (règle actuelle du renouvellement) ? (a) oui, la règle reste ; (b) non, après un refus motivé « mauvais type », le cabinet réinvite aussitôt. Recommandation : (b), le refus porte sur le contenu, pas sur la relation.

### CAB-06 · Migration qui retire les autorisations enregistrées
- Règle actuelle : `CLAUDE.md` — « Aucun code, cast, règle de validation, commentaire ou test qui n'existe que pour gérer des données enregistrées avant un changement. » ; « Chaque table est définie par UNE seule migration de création qui contient directement son schéma final. »
- Maquette / cahier : « La migration retire les lignes déjà enregistrées hors de ces huit clés et l'écrit au journal d'audit de chaque client concerné. » (cahier/2-base-de-donnees.md) ; « et la migration qui retire les autres lignes. » (README.md) ; « une autorisation retirée de la page (clients, fournisseurs, produits, saisie des achats…) ne compte plus, même enregistrée avant » (maquette/demo/app-cabr.js)
- Nature : Écart probable de la maquette (le protocole prime).
- Proposition : aucune migration de reprise. La migration de création de la table des autorisations accordées reçoit la clé étrangère vers le référentiel, puis `migrate:fresh`. Rien ne s'écrit au journal d'audit pour des lignes antérieures.

### CAB-07 · Semis et tests lancés sur la machine
- Règle actuelle : `CLAUDE.md` — « Semis : arrêté. Aucun lot ne crée ni ne met à jour le semis » ; « Claude ne lance aucun test sur sa machine. »
- Maquette / cahier : « Chaque nouvelle table entre dans `app:verifier-isolation` (Laravel et SQL) et dans le semis, qui doit trouver zéro problème. » (cahier/2, RG-BD-08) ; « chaque état, chaque rôle, chaque type d'activité, sur au moins treize mois » (cahier/3-realisation.md, étape 11) ; « puis les tests ciblés, puis Pint » (cahier/3, étape 12)
- Nature : Écart probable de la maquette (le protocole prime).
- Proposition : RG-BD-08 ne garde que `app:verifier-isolation` ; l'étape 11 (semis) est retirée ; l'étape 12 devient : `migrate:fresh`, Pint, Larastan sur la machine, tests dans la CI seulement.

### CAB-08 · Liste fermée des unicités
- Règle actuelle : `CLAUDE.md` — « SIREN, SIRET réservé, identifiant de connexion, adresse e-mail de connexion d'un propriétaire, référence d'une demande de démonstration, adresse de la copie dans le registre du site de démonstration, jamais affichée »
- Maquette / cahier : « sauf la liste fermée du logiciel (SIREN, SIRET réservé, identifiant de connexion, adresse de connexion d'un propriétaire) » (cahier/2, RG-BD-06)
- Nature : Écart probable de la maquette (le protocole prime ; le cahier oublie les deux unicités de la démonstration).
- Proposition : RG-BD-06 recopie la liste du protocole mot pour mot. Le SIREN d'un dossier de cabinet n'y entre pas : il reste unique dans le cabinet seulement.

### CAB-09 · Fournisseurs rangés parmi les données d'un magasin
- Règle actuelle : `isolation-et-lectures.md` — « Les fournisseurs sont ceux de la société (`BelongsToSociete`), partagés par ses magasins » ; `CLAUDE.md` — « vers une fiche de sa société (un fournisseur), une clé composée (societe_id, …) vers une unicité (societe_id, id) »
- Maquette / cahier : « Les tables des données d'un magasin (clients, fournisseurs, produits, services, devis » ; « chacune porte magasin\_id et ses lignes visent leur document par (magasin\_id, x\_id). » (cahier/2-base-de-donnees.md)
- Nature : Écart probable de la maquette (le protocole prime).
- Proposition : retirer « fournisseurs » de cette liste ; la table des fournisseurs est de portée société ; toute ligne d'un magasin qui vise un fournisseur le fait par (societe_id, fournisseur_id).

### CAB-10 · Un SIREN déjà inscrit révélé dès la création d'un dossier
- Règle actuelle : `CLAUDE.md` — « À l'invitation d'un cabinet d'expertise comptable, le fait que le SIREN invité est déjà inscrit »
- Règle actuelle : `isolation-et-lectures.md` — « l'existence d'une autre inscription (sans jamais son identité), y compris pour le cabinet qui invite ce SIREN »
- Maquette / cahier : « Si la société a déjà un espace Piliqi, proposer la liaison plutôt que de recréer ses données. » (cahier/1, EF-M01-01) ; « sur PILIQI mais pas relié : on demande le rattachement, on n'invite pas » (en-cours/CLIENT-PAS-SUR-PILIQI.md, état `autonome`)
- Nature : Écart probable de la maquette (le protocole prime : l'exception 2 ne vaut qu'au geste d'inviter).
- Proposition : créer un dossier ne lit jamais les sociétés inscrites ; il naît à l'état `hors`. Le fait que le SIREN est inscrit ne s'apprend qu'au geste « Inviter sur PILIQI », qui devient alors une demande de rattachement (règle actuelle (b)). Une société qui s'inscrit seule ne change pas l'état d'un dossier `hors`, et n'apprend pas qu'un cabinet tient un dossier à son SIREN.

### CAB-11 · Une société non reliée voit le cabinet qui tient son dossier
- Règle actuelle : `isolation-et-lectures.md` — « Seules lectures permises hors du magasin ou de la société courants, chacune explicite, filtrée, limitée aux champs nécessaires et testée »
- Maquette / cahier : « Demander une invitation au Cabinet Exemple » (maquette/demo/app-soc.js ; image drak/07, un médecin non relié) ; contre « un dossier autonome n'affiche aucun menu » (cahier/1, RG-M18-04)
- Nature : Écart probable de la maquette (le cahier et l'isolation vont dans le même sens).
- Proposition : une société non reliée ne voit d'un cabinet que ce que montre la recherche des cabinets vérifiés ; pas de menu « Mon cabinet » avant le lien ou une invitation reçue ; le bouton devient « Désigner un cabinet » (règle actuelle de la désignation).

### CAB-12 · L'écran « Cabinet comptable » liste tout le cabinet
- Règle actuelle : `isolation-et-lectures.md` — « son n° d'inscription à l'Ordre et le nom des personnes du cabinet qui ont accès à la société »
- Maquette / cahier : « const qui = Object.values(PER).filter(x => x.sp === 'cab').map(x => x.n); » (maquette/demo/app-real4.js) ; l'équipe de Lebrun Mobile est « dir: 'nlebrun', team: { ec: 'claire', cm: 'paul', col: 'ines', jur: 'marc' } » (maquette/demo/app-fin.js), mais l'image 103 nomme aussi Sarah V. ; et « les personnes affectées à son dossier et leur rôle » (maquette/demo/app-cab.js)
- Nature : Écart probable de la maquette (écran recopié du PILIQI actuel).
- Proposition : l'écran 103 liste les seules personnes de l'équipe du dossier, avec leur rôle sur ce dossier ; la lecture permise ajoute « et leur rôle sur ce dossier ».

---

## 2. Fonctions de PILIQI que la maquette retire

À signaler : rien n'est retiré sans l'accord de l'éditeur.

### CAB-13 · Consultations retirées au cabinet
- Règle actuelle : `cabinets.md` — « fiches, registre et journal des événements, téléchargements »
- Maquette / cahier : « Votre cabinet ne voit que les pièces comptables de vos magasins : jamais vos clients, vos fournisseurs ni vos produits » (maquette/demo/app-real4.js) ; « Il n'ouvre ni leurs écrans, ni la liste de leurs clients, ni celle de leurs fournisseurs » (cahier/1, RG-M18-07)
- Nature : Fonction de PILIQI retirée.
- Proposition : retirer pour le cabinet et l'expert-comptable déclaré : fiches clients, fournisseurs, produits et valeur du stock, services, devis, registre et journal des événements de la caisse sécurisée (`CLIENT_VIEW`, `FOURNISSEUR_VIEW`, `PRODUIT_VIEW`, `PRODUIT_VOIR_VALEUR_STOCK`, `SERVICE_VIEW`, `DEVIS_VIEW`, `CAISSE_SECURISEE_CONSULTER` de `PermissionRegistry::consultations()`). Les tickets restent visibles : dans PILIQI, ils relèvent de `FACTURE_VIEW` (aucune autorisation propre aux tickets dans `PermissionRegistry`), donc de la case « Factures ».

### CAB-14 · Achats et stock ajoutés par le client, retirés
- Règle actuelle : `cabinets.md` — « en ajoute parmi celles des achats et du stock (factures d'achat, avoirs fournisseur, fournisseurs, inventaires, et la création des produits qu'ils font naître »
- Maquette / cahier : « Les autorisations du client au cabinet se limitent à huit cases, et la saisie d'achats par le cabinet est retirée. » (ETAT.md) ; « cons: fall(f, 'cons'), achats: [], dl: fall(f, 'dl') » (maquette/demo/app-real4.js)
- Nature : Fonction de PILIQI retirée (le cahier la dit décidée le 6 décembre 2026 : « huit cases gardées le 6 décembre 2026 »).
- Proposition : retirer `ajoutablesAuCabinet()` et la phrase de la règle ; la base refuse toute écriture d'achat, de fournisseur, d'inventaire ou de produit par un compte d'un cabinet ou d'un expert-comptable de la société.

### CAB-15 · Chiffres clés et graphiques du client retirés au cabinet
- Règle actuelle : `cabinets.md` — « Les chiffres clés et les graphiques du tableau de bord du client s'ouvrent, sans case à eux, au cabinet lié »
- Règle actuelle : `isolation-et-lectures.md` — « dans l'espace d'un cabinet vérifié et actif, sur la page d'un client lié, pour son propriétaire et le collaborateur à qui ce client est confié, des magasins que le client lui ouvre »
- Maquette / cahier : « plus de fiche client à part, ni de pages » (maquette/demo/app-cabcli.js, suivi de « Graphiques », « Charges ») ; « Les graphiques ne s'affichent que pour le propriétaire, ou pour un administrateur ou un responsable autorisé. » (README.md)
- Nature : Fonction de PILIQI retirée.
- Proposition : question. (a) Retirer les graphiques au cabinet et à l'expert-comptable déclaré ; la synthèse du dossier lit la comptabilité préparée par le cabinet, pas les ventes des magasins. (b) Les garder sans case, sur le dossier. Recommandation : (a), conforme à la maquette ; la page « Tableau de bord de la société » de l'expert-comptable déclaré disparaît aussi.

---

## 3. Contradictions entre la maquette et le cahier

### CAB-16 · Les rôles du cabinet
- Règle actuelle : `cabinets.md` — « Un cabinet n'a ni magasin, ni administrateur, ni membre : il a son propriétaire, qui voit tous ses clients, et ses collaborateurs. »
- Maquette / cahier : « Neuf rôles couvrent les besoins : un droit se donne par rôle et par dossier » ; « | Administrateur cabinet | Associé ou responsable informatique | Paramètres, plans standards, utilisateurs et droits | » ; « | Assistant | Pré-comptabilisation | Collecte, tri des pièces, saisie simple | » (cahier/1)
- Maquette / cahier : « const ROLE = { ec: 'Expert-comptable signataire', cm: 'Chef de mission', col: 'Comptable au quotidien' » (maquette/demo/app-cab.js) ; « ROLE.acc = 'Accès au dossier'; » (maquette/demo/app-cabcli.js) ; « claire: { n: 'Claire D.', r: 'Expert-comptable associée' » (maquette/demo/app-core.js)
- Nature : Maquette contre cahier.
- Proposition : question. (a) Rôles de la maquette : le propriétaire et ses collaborateurs, un rôle par dossier (signataire, chef de mission, comptable au quotidien, paie, juriste, accès au dossier). (b) Les neuf rôles du cahier, avec un administrateur du cabinet distinct du propriétaire, un assistant et un lecteur externe. Recommandation : (a) ; le cahier se réécrit (« Collaborateur comptable » devient « Comptable au quotidien » ; « Administrateur cabinet » devient le propriétaire).

### CAB-17 · Qui gère les comptes et les droits du cabinet
- Règle actuelle : `cabinets.md` — « Le propriétaire du cabinet seul crée, suspend, réactive, retire et réintègre les comptes des collaborateurs »
- Maquette / cahier : « | Gérer les utilisateurs et les droits | Non | Non | Non | Oui | Non | » (cahier/1, colonne Administrateur seule)
- Maquette / cahier : « Seule Claire D., associée, peut modifier les droits. » (maquette/demo/app-cab.js) ; « const PROPRIETAIRE_CAB = 'claire'; » (maquette/demo/app-cabr.js) ; « Seul le propriétaire du cabinet compose l’équipe d’un client. » (maquette/demo/app-cabcli.js)
- Nature : Maquette contre cahier.
- Proposition : garder la règle actuelle, conforme à la maquette : le propriétaire seul gère les comptes, les droits et l'équipe de chaque dossier ; la matrice du cahier se corrige.

### CAB-18 · Qui invite un client, du côté du cabinet
- Règle actuelle : `cabinets.md` — « Du côté du cabinet, seul son propriétaire voit les invitations et les demandes, invite, demande, accepte, retire une invitation ou une demande et met fin à un lien. »
- Maquette / cahier : « | Proposer une liaison cabinet–société | Non | Oui | Oui | Oui | Oui | » (cahier/1) ; « le mot de passe du collaborateur ; une seule invitation ouverte par SIREN » (en-cours/CLIENT-PAS-SUR-PILIQI.md)
- Maquette / cahier : la maquette se contredit : « (prop ? fiBtn('Inviter par SIREN', 'cabinviter' » (maquette/demo/app-cabcli.js, propriétaire seul) contre « Votre rôle ne permet pas d’inviter un client. » (maquette/demo/app-cab.js, tout rôle qui a `invite`) et « chef de mission, vous a envoyé une invitation » (maquette/demo/app-soc.js)
- Nature : Maquette contre cahier.
- Proposition : question. (a) Le propriétaire seul invite (règle actuelle, bouton « Inviter par SIREN »). (b) Le propriétaire, les signataires et les chefs de mission (cahier, ancien geste de la maquette). Recommandation : (a) ; retirer l'ancien geste et corriger le texte « chef de mission » de l'espace de la société.

### CAB-19 · Qui accepte une demande et met fin au lien, du côté du cabinet
- Règle actuelle : `cabinets.md` — « le lien naît quand le propriétaire du cabinet accepte, dans les 7 jours. » ; « l'accès s'arrête aussitôt, chaque session ouverte le perdant dès sa requête suivante »
- Maquette / cahier : « | Accepter une liaison et choisir ce qui est partagé | Non | Non | Non | Non | Oui (administrateur de la société) | » (cahier/1 : aucun rôle du cabinet n'accepte) ; « | Mettre fin à une liaison | Non | Non | Oui | Oui | Oui (administrateur de la société) | » (cahier/1)
- Maquette / cahier : « bloc('Demandes reçues des clients' » et le bouton « Mettre fin au lien », montrés au seul propriétaire (maquette/demo/app-cabcli.js)
- Nature : Maquette contre cahier.
- Proposition : garder la règle actuelle, conforme à la maquette : le propriétaire du cabinet seul accepte une demande et met fin au lien ; la matrice du cahier se corrige.

### CAB-20 · Qui décide du lien, du côté du client
- Règle actuelle : `cabinets.md` — « Du côté du client, seul son propriétaire désigne, déclare, accepte, règle et met fin au lien. »
- Maquette / cahier : « la liaison n'existe qu'après acceptation par un administrateur de la société. » (cahier/1, RG-LI-01) ; « sont réservés au propriétaire et à l'administrateur de tous les magasins » (cahier/1, EF-M18-16) ; « son administrateur accepte et partage factures, justificatifs et banque » (cahier/1, R25)
- Maquette / cahier : « il ne donne pas l'accord au cabinet ; il ne vend pas » (COMPTES.md, administrateur de tous les magasins) ; contre « Le dossier tenu par le cabinet est réservé au propriétaire et aux administrateurs de toute la société. » (maquette/demo/app-fin2.js) et « const d = PER[S.per].d, k = el.dataset.k, on = el.checked » (maquette/demo/app-soc.js : les partages basculent sans contrôle de rôle ; l'écran 099 est ouvert à lfontaine, administrateur de tous les magasins)
- Nature : Maquette contre cahier (la maquette se contredit aussi).
- Proposition : question. (a) Le propriétaire seul accepte, règle les cases et les partages, et met fin ; l'administrateur de tous les magasins voit « Mon cabinet » en lecture. (b) L'administrateur de tous les magasins le fait aussi. Recommandation : (a), règle actuelle et COMPTES.md ; ajouter le contrôle du rôle au geste des partages.

### CAB-21 · Niveau des données de production du cabinet, et fin du lien
- Règle actuelle : `cabinets.md` — « aucune donnée d'un client n'est jamais visible d'un autre client » ; « l'accès s'arrête aussitôt, chaque session ouverte le perdant dès sa requête suivante »
- Règle actuelle : `isolation-et-lectures.md` — « à la fin d'un lien, les clients confiés de ce lien, effacés depuis le contexte du client »
- Maquette / cahier : « | 5 · Dossiers du cabinet et production comptable | dossiers et exercices du client, écritures préparées, rapprochements, questions au client | Lien | » (cahier/2) ; contre « Nouvelle table au niveau du cabinet, par exemple » (en-cours/CLIENT-PAS-SUR-PILIQI.md)
- Maquette / cahier : « les pièces et écritures déjà saisies par le cabinet sont rattachées à l'espace société » (cahier/1, RG-LI-08) ; contre « dans la nouvelle société à l'activation, jamais partagées entre les deux niveaux (isolation stricte) » (en-cours)
- Maquette / cahier : « le cabinet garde en lecture seule son dossier de révision et les livrables qu'il a produits » (cahier/1, RG-LI-10) ; « S.L[d].st = 'autonome'; S.L[d].fin = TODAY; » (maquette/demo/app-cabr2.js : le dossier reste chez le cabinet, qui lit encore l'identité de la société par `rsClient`) ; « L’accès à ce client s’arrête aussitôt pour tout le cabinet, vous compris » (maquette/demo/app-cabr.js)
- Nature : Maquette contre cahier.
- Proposition : question. (a) La production (dossiers, exercices, écritures, rapprochements, révision, livrables, équipe du dossier) est de la société du cabinet ; le client ne la lit que par le lien (vue miroir de RG-M18-01, nouvelle lecture permise) ; à l'activation, copie, jamais partage ; à la fin du lien, le cabinet garde son dossier en lecture, sans plus rien lire du client (son identité figée dans le dossier) ; le nouveau cabinet ne voit rien de l'ancien (RG-LI-09). (b) Niveau « Lien », comme le cahier/2 : impossible pour un dossier non lié, qui n'a pas de lien. Recommandation : (a). L'équipe d'un dossier remplace les « clients confiés » et n'est plus effacée à la fin du lien.

### CAB-22 · Le mot « autonome »
- Règle actuelle : aucune (nouveauté).
- Maquette / cahier : « Dossier d'une société qui n'utilise pas Piliqi : le cabinet y travaille seul » (cahier/1, glossaire « Dossier autonome ») ; contre « sur PILIQI mais pas relié : on demande le rattachement, on n'invite pas » (en-cours) ; et « S.L[d].st = 'autonome'; » à la fin d'un lien (maquette/demo/app-real4.js)
- Nature : Maquette contre cahier.
- Proposition : un mot par état : `hors` (pas de lien, ce que le cabinet sait), `inv` (invitation ou demande de rattachement en cours), `liee`, `fin` (lien terminé). Plus d'état « sur PILIQI mais pas relié » appris d'avance (voir CAB-10). Le glossaire se corrige.

### CAB-23 · Le livre de police et les registres vus par le cabinet
- Règle actuelle : `cabinets.md` — « Un cabinet ne voit que ses clients liés, et seulement ce que chacun autorise »
- Maquette / cahier : « Il n'ouvre ni leurs écrans, ni la liste de leurs clients, ni celle de leurs fournisseurs ; un nom n'apparaît que tel qu'il est écrit sur la pièce. » (cahier/1, RG-M18-07) ; contre « Espace cabinet, dossier, Stock, Livre de police, en lecture ; aucun bouton d'écriture » (cahier/1, section 4.7) et « Registres tenus dans Piliqi par la société, consultables par le cabinet et contrôlés chaque mois » (cahier/1, EF-M18-17)
- Maquette / cahier : « { h: 'Vendeur', k: y => y.v.pro ? vendeurProHtml(y) : vendeurPartHtml(y) }, » (maquette/demo/app-livre.js : l'identité du vendeur, sans aucune case) ; « btn('Marquer contrôlé', 'lpchk' » (maquette/demo/app-livre.js) contre « du livre devient l'état » « Traitée » (cahier/4, LP1 point 3) et la table `controles_livre_cabinet` (cahier/2) ; l'onglet est ouvert à « | claire, paul, ines, sarah, marc | » (ECRANS.md 197 à 208 : paie et juriste compris)
- Nature : Maquette contre cahier.
- Proposition : question. (a) Une neuvième case « Registres : voir », cochée par le client, sans le numéro de la pièce d'identité du vendeur, pour les seuls rôles comptables du dossier. (b) Registres visibles sans case (EF-M18-17). (c) Jamais visibles : seules les pièces (RG-M18-07). Recommandation : (a), à trancher avec la décision des huit cases ; « Marquer contrôlé » devient « Traitée » dans le suivi des pièces, et `controles_livre_cabinet` disparaît alors.

### CAB-24 · Double authentification
- Règle actuelle : `comptes-et-equipe.md` — « collaborateurs d'un cabinet) seulement avec leur identifiant et leur mot de passe »
- Maquette / cahier : « la double authentification est obligatoire pour tous les rôles du cabinet. » (cahier/1, RG-DR-02) ; « et obligatoire pour signer ou gérer la liaison » (cahier/1, RG-M18-03) ; « Double authentification pour le cabinet ; SSO SAML ou OpenID Connect en option » (cahier/1, ENF-08). Je n'ai trouvé aucune double authentification dans la maquette.
- Nature : Maquette contre cahier.
- Proposition : question. (a) Obligatoire pour tout compte d'un cabinet et pour le propriétaire d'une société qui gère le lien (cahier). (b) Proposée seulement. (c) Aucune (règle actuelle). Recommandation : (a), avec un écran à faire accepter ; SSO hors du périmètre tant que l'éditeur ne le demande pas.

### CAB-25 · La case des charges : saisir ou seulement valider
- Règle actuelle : `cabinets.md` — « qu'il retire à son gré et qu'aucun compte de la société ne reçoit jamais »
- Maquette / cahier : « 'Charges : voir, ajouter, saisir et valider'] » (maquette/demo/app-real4.js) ; contre « Il ne saisit rien dans un magasin : la société saisit ses factures d'achat, le cabinet les lit. » (cahier/1, RG-M18-07) et « Ce que la société saisit dans ses charges part chez le comptable, qui le valide ou le lui renvoie. » (cahier/1, EF-M18-14)
- Nature : Maquette contre cahier.
- Proposition : question. (a) La case garde « voir, ajouter, saisir et valider » (maquette, règle actuelle). (b) Elle devient « voir, valider ou renvoyer » (cahier). Recommandation : (a), libellé de l'écran accepté ; RG-M18-07 se lit « rien dans les écrans d'un magasin ».

### CAB-26 · Où se rangent les invitations dans le menu du cabinet
- Règle actuelle : aucune.
- Maquette / cahier : « 6. Liaisons : invitations envoyées et reçues, sociétés liées (E-M18-03). » (cahier/1) ; contre « les invitations et les demandes de liaison sont rangées dans » « Clients » (maquette/demo/app-cabcli.js)
- Nature : Maquette contre cahier.
- Proposition : suivre la maquette (dans « Clients », pour le seul propriétaire) ; le cahier se corrige.

### CAB-27 · Données du cabinet supprimées à son départ
- Règle actuelle : `CLAUDE.md` (Rappels, décisions de l'éditeur, pas le protocole) — « documents, registres et journaux se conservent 10 ans, sans aucune purge, hors les effacements listés » ; « une société et un magasin ne se suppriment jamais »
- Maquette / cahier : « Export de tout le cabinet en une fois, livré dans les 30 jours de la demande ; données supprimées ensuite avec une attestation. » (cahier/1, réversibilité) ; contre « le cabinet garde en lecture seule son dossier de révision et les livrables qu'il a produits, pour ses obligations de conservation. » (cahier/1, RG-LI-10)
- Nature : Maquette contre cahier (le cahier se contredit ; l'obligation légale de conserver est en jeu).
- Proposition : question. (a) L'export de tout le cabinet reste ; seul ce que la loi n'oblige pas à garder se supprime ; l'attestation dit ce qui est conservé et jusqu'à quand. (b) Tout se supprime après l'export (cahier, réversibilité). Recommandation : (a), conforme à RG-LI-10 et à la conservation de 10 ans.

---

## 4. Points que ni la maquette ni le cahier ne tranchent

### CAB-28 · Deux jeux d'autorisations du client
- Règle actuelle : `cabinets.md` — « elle refuse toute autre autorisation pour eux »
- Maquette / cahier : « la société ne coche que des pièces : factures, paiements, avoirs, clôtures de caisse, factures d'achat, avoirs fournisseurs, charges, et le téléchargement par période » (cahier/1, RG-M18-07) ; contre « choisir ce qui est partagé : factures, justificatifs, banque, documents juridiques. » (cahier/1, EF-M18-02)
- Maquette / cahier : écran 103 (huit cases) ; et « const SHK = [['banque', 'Compte bancaire, en lecture seule' » (maquette/demo/app-soc.js, écran 099 « Liaison et partage »)
- Nature : Point non tranché.
- Proposition : question. (a) Deux jeux, deux pages : les huit cases pour les pièces des magasins ; les partages du dossier (banque, justificatifs déposés, factures électroniques reçues, paie, juridique) pour le reste ; chacun en table de la société cliente, avec son référentiel fermé. (b) Un seul jeu : les partages entrent dans le référentiel, qui passe à plus de huit lignes. Recommandation : (a) ; le référentiel des partages et sa table s'ajoutent au cahier/2.

### CAB-29 · Droits globaux et rôle par dossier
- Règle actuelle : `cabinets.md` — « Il confie chaque client lié à ses collaborateurs. »
- Maquette / cahier : « un droit = un rôle appliqué à une liste de dossiers (portefeuille). Un utilisateur peut cumuler plusieurs rôles. » (cahier/1, RG-DR-01)
- Maquette / cahier : « claire: { prod: 2, edi: 1, sign: 1, paie: 2, jur: 2, team: 1, invite: 1, valid: 1 }, » (maquette/demo/app-core.js, droits globaux) et le rôle de chacun sur un dossier (écran « Gérer l'équipe »)
- Nature : Point non tranché.
- Proposition : question. (a) Un geste est permis si la personne a le droit global et le rôle qui le porte sur ce dossier. (b) Le rôle seul compte. (c) Plusieurs rôles par personne et par dossier (RG-DR-01). Recommandation : (a), avec un seul rôle par personne et par dossier.

### CAB-30 · Le signataire, toujours le propriétaire ?
- Règle actuelle : `cabinets.md` — « à un collaborateur actif, aux mêmes conditions qu'à un administrateur »
- Maquette / cahier : « team: { ec: 'claire', cm: v.cm, col: v.col } » (maquette/demo/app-fin4.js) ; contre « | Expert-comptable signataire | Professionnel inscrit à l'Ordre | » et « Affecter l'équipe : collaborateur, chef de mission, expert-comptable signataire. » (cahier/1)
- Nature : Point non tranché.
- Proposition : question. (a) Le signataire est toujours le propriétaire, et la propriété ne passe qu'à une personne inscrite à l'Ordre. (b) Plusieurs signataires, choisis par dossier parmi les personnes inscrites à l'Ordre, chacune avec son numéro. Recommandation : (b) ; la transmission de la propriété garde ses règles, et l'ancien propriétaire garde ses dossiers.

### CAB-31 · « Une invitation ouverte par SIREN »
- Règle actuelle : `isolation-et-lectures.md` — « pour les rendre caduques, les invitations ouvertes d'autres cabinets pour un SIREN désormais inscrit (identifiant et cabinet seulement) »
- Maquette / cahier : « (societe\_id, invitee\_par) → users ; une invitation ouverte par SIREN » (cahier/2, invitations\_cabinet) ; « une seule invitation ouverte par SIREN » (en-cours)
- Nature : Point non tranché (portée de l'unicité non dite).
- Proposition : une invitation ouverte par cabinet et par SIREN, jamais dans tout le logiciel : une unicité globale apprendrait à un cabinet qu'un autre invite ce SIREN, hors de la liste fermée.

### CAB-32 · Coordonnées saisies par le cabinet ou lues aux registres
- Règle actuelle : `cabinets.md` — « le propriétaire complète ce qu'ils ne donnent pas »
- Maquette / cahier : « L'identité légale est toujours relue au répertoire Sirene et au registre national des entreprises. » ; contre « Les coordonnées sont **copiées** » (en-cours/CLIENT-PAS-SUR-PILIQI.md)
- Nature : Point non tranché.
- Proposition : question. (a) Les registres l'emportent sur l'identité légale ; la saisie du cabinet ne remplit que ce qu'ils ne donnent pas (e-mail, téléphone, capital s'il manque), montrée au client, qui la corrige ensuite dans sa société. (b) La saisie du cabinet l'emporte. Recommandation : (a).

### CAB-33 · Un cabinet non vérifié, suspendu ou résilié, et ses dossiers non liés
- Règle actuelle : `cabinets.md` — « Tant que le cabinet n'est pas validé, contrôlé 69.20Z, vérifié à l'Ordre et actif, il n'invite, ne lie, ne voit ni n'ouvre aucun client »
- Maquette / cahier : « avant d’inviter ou de lier un client. » (maquette/demo/app-cabr.js : rien sur les dossiers non liés)
- Nature : Point non tranché.
- Proposition : question. (a) Aucun dossier avant la vérification ; suspendu ou résilié, ses dossiers en lecture seule. (b) Il crée et travaille ses dossiers non liés dès sa validation ; seuls l'invitation et le lien attendent la vérification. Recommandation : (a), la plus prudente.

### CAB-34 · Un dossier au SIREN d'un cabinet
- Règle actuelle : `cabinets.md` — « Un cabinet n'est jamais le client d'un autre cabinet. »
- Règle actuelle : `isolation-et-lectures.md` — « quand ce SIREN est celui d'une société inscrite comme cabinet, à la place, le seul fait qu'il l'est »
- Maquette / cahier : « Créer un dossier depuis le SIREN : raison sociale, adresse, forme juridique, code APE et date de création récupérés par l'API Sirene de l'INSEE. » (cahier/1, EF-M01-01 ; rien sur ce cas)
- Nature : Point non tranché.
- Proposition : le dossier se crée sans rien lire de PILIQI (CAB-10) ; l'invitation reçoit le refus prévu (« Ce SIREN ne peut pas être invité par votre cabinet. ») et le dossier reste non lié.

### CAB-35 · L'export comptable de l'étape 5
- Règle actuelle : `cabinets.md` — « Les calculs détaillés (écritures, export comptable, état de TVA, marges, rapports) s'y afficheront avec les étapes 5 et 6. » ; « à l'étape 5, l'export comptable de la société, chaque export inscrit au journal d'audit. »
- Règle actuelle : `isolation-et-lectures.md` — « à l'étape 5, les écritures et les documents de tous ses magasins, pour l'export comptable de la société »
- Maquette / cahier : « Chaque journal suit ce que la société partage ; export CSV par journal » (cahier/1, EF-M18-18) ; « Exporter le FEC | Non | Oui | Oui | Non | Oui » (cahier/1, matrice)
- Nature : Point non tranché.
- Proposition : question. (a) L'export comptable de l'étape 5 reste pour le propriétaire et l'expert-comptable déclaré ; le cabinet produit lui-même ses écritures et son FEC dans le dossier, et exporte les journaux en CSV. (b) Il disparaît pour tous. (c) Il reste aussi pour le cabinet. Recommandation : (a).

### CAB-36 · Portée des tables « Lien et magasin »
- Règle actuelle : `CLAUDE.md` — « vers une fiche de sa société (un fournisseur), une clé composée (societe_id, …) vers une unicité (societe_id, id) »
- Maquette / cahier : « Jamais de deux niveaux à la fois. » (cahier/2, RG-BD-01) ; contre « | suivis\_pieces\_cabinet | Lien et magasin | » (cahier/2) ; « sont, dans le code, des tables de portée société » (cahier/3) ; « posee\_par → users du cabinet » (cahier/2 : clé simple vers les comptes du cabinet)
- Nature : Point non tranché.
- Proposition : portée de la société cliente (`BelongsToSociete`), toute lecture filtrée en plus par les magasins ouverts au lien ; clés (societe_id, magasin_id) → magasins, (magasin_id, x_id) → la pièce, (cabinet_id, user_id) → users (societe_id, id) ; RG-BD-01 dit qu'une table de lien peut viser des lignes de magasin.

### CAB-37 · Suivi des pièces et questions pour l'expert-comptable déclaré
- Règle actuelle : `cabinets.md` — « L'expert-comptable déclaré par une société suit la même règle : il garde ses comptes de la société, n'entre plus dans les magasins, a les huit mêmes cases et lit les pièces sur une page »
- Maquette / cahier : « Elle porte `societe_id` (le client), `cabinet_id` et `lien_id`, avec deux clés composées vers liens\_cabinet » (cahier/2, RG-BD-04 ; une déclaration n'a pas de cabinet dans PILIQI)
- Nature : Point non tranché (conséquence de la décision du 07/12/2026, pas une question sur elle).
- Proposition : question. (a) Sa page « Ventes et achats » est en lecture seule, sans suivi ni questions. (b) Il a le suivi et les questions ; ces tables visent alors la déclaration par (societe_id, declaration_id). Recommandation : (a), la plus simple.

### CAB-38 · Le JET d'un magasin et le cabinet (caisse sécurisée)
- Règle actuelle : `cabinets.md` — « et au JET 130 de chaque magasin ajouté ou retiré. »
- Maquette / cahier : « Il lit les pièces de son client seulement par le lien, l'autorisation accordée et le magasin ouvert (RG-BD-05). » (README.md ; rien sur le JET)
- Nature : Point non tranché (caisse sécurisée : à soumettre à l'éditeur, je ne tranche pas).
- Proposition : question. (a) Le JET n'inscrit plus rien du cabinet, qui n'ouvre plus le magasin. (b) Il inscrit encore chaque magasin ouvert ou retiré au cabinet, qui lit toujours ses clôtures. Recommandation prudente : (b), à faire relire par le relecteur TVA et caisse.

### CAB-39 · Le lecteur externe
- Règle actuelle : `cabinets.md` — « n'entre chez un client que par le lien de son cabinet »
- Maquette / cahier : « Lecteur externe | Commissaire aux comptes, banquier, vérificateur, sur invitation » ; « un lecteur externe reçoit un accès nominatif, en lecture seule, qui expire à la date fixée. » (cahier/1). Je n'ai trouvé aucun lecteur externe dans la maquette.
- Nature : Point non tranché.
- Proposition : question. (a) Pas de lecteur externe dans cette version. (b) Un compte du cabinet, limité à des dossiers et à une date. (c) Un compte de la société cliente, créé par son propriétaire. Recommandation : (a) tant que la maquette n'a pas d'écran.

### CAB-40 · Qui répond aux questions du cabinet, côté société
- Règle actuelle : aucune.
- Maquette / cahier : « réponse, repondue\_par → (societe\_id, user\_id) users du client ; visible des deux côtés » (cahier/2, questions\_pieces)
- Nature : Point non tranché.
- Proposition : le propriétaire, l'administrateur dont la portée couvre le magasin de la pièce et le responsable de ce magasin ; jamais un vendeur ; un compte ne voit que les questions des magasins qu'il voit.

### CAB-41 · Une société sans magasin qui vend
- Règle actuelle : `cabinets.md` — « avec ou sans magasin »
- Maquette / cahier : « ses ventes, ses achats, sa banque, ses finances » ; « Ce point est encore ouvert » (COMPTES.md)
- Nature : Point non tranché (relève aussi d'autres thèmes).
- Proposition : à trancher avant tout code : où vivent les ventes d'une société sans magasin, avec quelle portée (`BelongsToSociete`) et quelles pièces le cabinet en lit.

---

## 5. Nouveautés sans règle

- `dossiers_cabinet` : dossier par SIREN, unique dans le cabinet seulement.
- `suivis_pieces_cabinet` : état d'une pièce (à traiter, question, traitée).
- `questions_pieces` : questions du cabinet sur une pièce, réponse de la société.
- Export CSV d'un journal : inscrit au journal d'audit du client (décidé).
- Lecture des pièces de plusieurs magasins depuis le panneau du cabinet.
- Banque partagée (DSP2), en lecture seule.
- Justificatifs et factures électroniques reçues partagés.
- Vue miroir : la société lit le travail du cabinet (RG-M18-01).
- Messagerie et demandes de documents entre cabinet et société.
- Accord de la société sur la TVA préparée par le cabinet.
- Rôles par dossier (signataire, chef de mission, comptable au quotidien, paie, juriste, accès).
- Droits globaux par personne (« Équipe et droits »).
- Lecteur externe.
- Double authentification.
- Numéro d'inscription à l'Ordre de chaque signataire.
- Signature électronique de la lettre de mission.
- Vigilance LCB-FT, privée au cabinet.
- Données de paie et du foyer fiscal (RG-DR-09).
- `controles_livre_cabinet`, ou l'état « Traitée » du livre.
- Livre de police et registres lus par le cabinet.
