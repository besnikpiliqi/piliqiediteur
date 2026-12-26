import re, sys, io
BASE = "/tmp/claude-0/s/776445562285/scratchpad/verif7/etat-complet"
OUT = "/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W31-meme-travail/releve-A.tsv"
NOMS = {
 "C": "cabinets.md", "CS": "cabinets-suite.md", "MI": "missions-du-cabinet.md",
 "H": "cabinet-hors-des-etablissements.md", "E": "equipe-du-cabinet.md",
 "ME": "methodes-du-cabinet.md", "CE": "comptes-et-equipe.md", "CO": "connexion-et-securite.md",
 "AB": "abonnements-formules.md", "P": "place-des-documents.md", "T": "tableau-de-bord.md", "CL": "CLAUDE.md"}
def chemin(k):
    n = NOMS[k]
    return BASE + ("/CLAUDE.md" if k == "CL" else "/.claude/rules/" + n)
LIGNES = {k: io.open(chemin(k), encoding="utf-8").read().split("\n") for k in NOMS}
J, CP, TP, A1, A2, EC = "juste", "copie", "table à part", "différence admise 1", "différence admise 2", "écart"
R = []
def r(f, n, ancre, sorte, chg, raison, long=280):
    R.append((f, n, ancre, sorte, chg, raison, long))
RIEN = "Rien."

# ---------------- cabinets.md
r("C",6,"**/*{Cabinet",J,RIEN,"Motif de chemins (chargement du fichier), aucune règle.")
r("C",7,"**/*{Cabinet",J,RIEN,"Motif de chemins (chargement du fichier), aucune règle.")
r("C",15,"l'un et l'autre ont les mêmes droits sur la société",J,"Rien : c'est la règle de départ. La garder et l'étendre à tout ce qui suit.","Conforme à la consigne : mêmes droits, seule la place change.")
r("C",15,"dans le cabinet lié, chaque membre exerce ces droits selon ses rôles",A2,RIEN,"Les rôles du dossier sont un outil interne du cabinet.")
r("C",15,"La double authentification reste offerte dans les deux cas",EC,"Rendre la double authentification obligatoire aussi pour les comptes de l'expert-comptable déclaré (ou soumettre la différence à l'éditeur).","Obligatoire pour l'un, seulement proposée à l'autre : ni un cabinet vérifié ni un outil interne ne l'explique.")
r("C",16,"N'existent qu'avec un cabinet lié",A1,"Rien pour la « Tenue par mon cabinet » et la télétransmission.","Elles exigent un espace de cabinet vérifié et un signataire vérifié.")
r("C",16,"l'équipe et les rôles du dossier, sa production et sa vue miroir",A2,"Rien pour l'équipe, les rôles et la vue miroir. Préciser « sa production » : la préparation de la CA3, les échéances et l'estimation d'impôt ne doivent pas devenir un second rangement.","Outils internes du cabinet ; « sa production » est trop large pour être admise en bloc.")
r("C",16,"l'expert-comptable déclaré note, quand le client a « TVA en temps réel », les CA3",A1,"Rien pour le déclaré. À confirmer avec le domaine TVA : un cabinet lié ne peut noter aucune CA3 déposée hors de PILIQI (declaration-de-tva.md l. 52-53), alors que le déclaré le peut ; les notes déjà faites restent sur la société.","Noter remplace la télétransmission faute de cabinet vérifié ; le point du cabinet qui ne note rien est à soumettre à l'éditeur.")
r("C",16,"les échanges avec la société (messages, demandes de documents, questions du dossier) existent avec l'un comme avec l'autre",J,"Rien ici ; les ranger une seule fois (tables communes), voir echanges-cabinet-client.md l. 23-24.","Même fonction pour les deux.")
r("C",22,"il garde la copie (PDF) de la page de l'annuaire",J,RIEN,"Copie d'une preuve pour vérifier un cabinet, sans rapport avec un client ni avec le rattachement.")
r("C",30,"créer ses membres et déclarer ses experts-comptables",J,RIEN,"Il s'agit des experts-comptables membres du cabinet (qualités), pas de la déclaration.")
r("C",35,"rattachement d'une déclaration, ajout de « Votre comptable »",J,RIEN,"Le rattachement est une simple naissance de lien, comme les autres.")
r("C",37,"Un expert-comptable accède à un client par le lien de son cabinet ou",J,RIEN,"Deux façons d'ouvrir l'accès ; le compte de société n'existe que faute de cabinet vérifié.")
r("C",40,"entrées de la comptabilité de ses clients",J,RIEN,"Accueil du cabinet ; le déclaré a l'équivalent sur sa page « Bonjour » (l. 80).")
r("C",41,"n'a qu'un cabinet à la fois, lié ou déclaré",J,RIEN,"Même règle d'unicité pour les deux.")
r("C",42,"Une société a au plus un lien actif ou une déclaration en cours",J,"Rien : la déclaration et le lien dans la même table permettent d'accrocher les tables communes à une seule référence.","Une seule ligne ouvre l'accès.")
r("C",52,"Si la société accepte la demande de rattachement d'un autre cabinet",J,RIEN,"« Rattachement » au sens d'une demande de lien, pas d'une déclaration.")
r("C",53,"l'invitation devient une demande de rattachement",J,RIEN,"Autre sens : demande de lien à une société inscrite.")
r("C",54,"Une demande de rattachement reçue par une société",J,RIEN,"Autre sens : demande de lien.")
r("C",55,"peut aussi désigner lui-même un cabinet vérifié",J,RIEN,"Désigner un cabinet ou le déclarer sont deux entrées du même accès (mais voir l. 74 pour la société non validée).")
r("C",56,"Un rattachement ne valide jamais une société qui attend son code",J,RIEN,"Autre sens : demande de lien ; aucune copie.")
r("C",59,"seul son propriétaire désigne, déclare, accepte, règle",J,RIEN,"Même décideur pour les deux.")
r("C",60,"il n'accorde jamais au cabinet ni à l'expert-comptable déclaré",J,RIEN,"Mêmes interdits pour les deux.")
r("C",61,"La base n'accepte pour un cabinet ou pour l'expert-comptable déclaré",J,RIEN,"Mêmes huit cases et mêmes refus.")
r("C",62,"choisit aussi les établissements que voit son cabinet ou l'expert-comptable qu'il a déclaré",J,RIEN,"Même choix d'établissements. Le journal du cabinet n'existe que s'il y a un cabinet.")
r("C",63,"Le partage « banque en lecture seule »",J,RIEN,"La règle vaut pour le partage, quel que soit le comptable.")
r("C",64,"Pour un cabinet comme pour l'expert-comptable déclaré",J,RIEN,"Identique.")
r("C",66,"Chaque action d'un compte du cabinet ou d'un expert-comptable de la société chez un client",A1,"Rien ; les actions passées gardent leur auteur « expert-comptable déclaré » après le rattachement.","Sans cabinet vérifié, l'auteur ne peut pas être présenté comme un cabinet.")
r("C",67,"se signale par un message de PILIQI dans le fil de son dossier",EC,"Le même message va dans le fil commun du client, lien ou déclaration, en plus de l'« À faire » de chacun.","Le cabinet lié a un message gardé dans le fil, le déclaré seulement une entrée d'« À faire » : après le rattachement, l'historique manque.")
r("C",68,"Le propriétaire du client ou celui du cabinet met fin au lien quand il veut",EC,"Dire si l'expert-comptable déclaré peut lui aussi mettre fin de son côté (comme le cabinet), ou soumettre la différence à l'éditeur (voir l. 88).","Le cabinet peut se retirer ; la déclaration ne finit que par le propriétaire du client. Écart mineur.")
r("C",69,"La confirmation de la fin, des deux côtés, et celle qui lie ou déclare un autre cabinet",J,"Rien ; la même liste de ce que chacun garde vaut pour la fin d'une déclaration.","Parle du cabinet quitté ; la société garde pièces et comptabilité.")
r("C",70,"en liant ou en déclarant un autre cabinet compris",EC,"Prévenir de même les personnes de l'expert-comptable déclaré à la fin de la déclaration (retrait ou remplacement).","Le cabinet quitté est prévenu ; rien ne le dit pour le déclaré. Écart mineur.")
r("C",71,"Aucun geste de PILIQI ne lie un accès, une remise, une copie",A2,RIEN,"Honoraires du cabinet (outil interne) ; « copie » désigne ici les copies remises, sans lien avec le rattachement.")
r("C",72,"Dans la transaction de la fin du lien ou de la déclaration",J,RIEN,"Même effet pour les deux.")
r("C",73,"l'invite par e-mail à en créer un ou, une fois validée, le déclare",J,RIEN,"La déclaration ouvre l'accès faute d'espace de cabinet.")
r("C",74,"Seul le propriétaire de la société déclare, en redonnant son mot de passe",EC,"Déclarer et gérer la déclaration demandent le code de la double authentification, comme « gérer le lien avec un cabinet » (connexion-et-securite.md l. 33 et 47).","Le même accès s'ouvre avec le seul mot de passe pour l'un, avec la double authentification pour l'autre.")
r("C",74,"dans une société validée qui a « Votre comptable »",EC,"Aligner : ou bien la désignation d'un cabinet exige aussi la société validée, ou bien la déclaration est permise comme elle ; à soumettre à l'éditeur.","Une société qui attend son code peut avoir un cabinet lié (l. 57) mais ne peut pas déclarer.")
r("C",75,"Le SIREN déclaré doit exister, être actif",J,RIEN,"Contrôle d'ouverture de l'accès ; un cabinet vérifié est en plus revérifié parce qu'il est inscrit dans PILIQI.")
r("C",76,"Le SIREN d'un cabinet déjà vérifié dans PILIQI ne se déclare pas",J,RIEN,"Évite deux chemins pour le même cabinet.")
r("C",77,"Déclarer remplace, après une confirmation",J,RIEN,"Même règle du comptable unique.")
r("C",78,"Pour chaque personne, le propriétaire crée",J,"Rien (table comptes_expert_comptable à garder).","Ces comptes existent faute de cabinet, pas à cause du rattachement.")
r("C",79,"n'ouvre de l'espace de la société que ses pages",J,"Rien ; les pages doivent lire les mêmes tables que le dossier d'un cabinet lié.","Seule la place change.")
r("C",80,"Sa page « Bonjour », où il arrive",EC,"Ajouter à son « À faire » les échéances passées sans dépôt, que le chef de mission lit (tableau-de-bord.md l. 50).","La liste donnée ne contient pas les échéances passées ; la page « Impôts et taxes » les montre seulement si on l'ouvre.")
r("C",81,"Il ouvre aussi la page « Échanges » de l'espace de la société",J,"Rien ; la page lit les tables d'échanges communes.","Même travail, autre place.")
r("C",82,"la même que celle du dossier d'un cabinet lié",J,RIEN,"Même page « Pièces » pour les deux.")
r("C",83,"comme le cabinet lié a l'échéancier et les contrôles du dossier",TP,"Une seule liste d'échéances et de dépôts par société cliente, que le déclaré écrit et que le dossier du cabinet lit et complète (echeances_dossier aujourd'hui dans les tables du cabinet).","Le déclaré note dans la société, le cabinet tient l'échéancier dans son dossier puis le remet : ce que le déclaré a noté n'y apparaît pas.")
r("C",84,"ce qu'il y a déposé ou noté reste à la société",J,RIEN,"Déjà rangé une seule fois, sur la société (paie et juridique).")
r("C",85,"PILIQI ne présente jamais une personne déclarée comme inscrite",A1,RIEN,"Sa qualité n'est pas vérifiée : il ne signe, n'atteste ni ne vise.")
r("C",87,"Tant que la déclaration attend son cabinet",J,RIEN,"Gestion des comptes qui n'existent que faute de cabinet.")
r("C",88,"La déclaration naît avec sa première personne et prend fin",J,"Rien ici (voir l. 68 pour la fin du côté du comptable).","Cycle de vie de l'accès.")
r("C",89,"la déclaration devient d'elle-même son lien avec la société",J,"Préciser « avec les mêmes cases, les mêmes établissements et les mêmes partages » ; rien d'autre ne change.","Le rattachement ne doit changer que la place : les autorisations ne disent rien des établissements ni des partages.")
r("C",90,"le propriétaire le place dans l'équipe du dossier de ce client",A2,"Préciser que les questions, demandes et brouillards ouverts par les comptes retirés reviennent au chef de mission ou au signataire, comme pour un membre retiré.","L'équipe du dossier est un outil interne ; sans cette précision, les réponses n'ont plus de destinataire.")
r("C",91,"fait ce même rattachement, avec les autorisations qu'il valide",J,RIEN,"Autre chemin vers le même lien.")
r("C",92,"À ce rattachement, le dossier du client dans le cabinet reçoit une copie",CP,"Retirer la copie : le cabinet ouvre par le lien la comptabilité, les charges et la TVA de la société, rangées une seule fois ; la tenue de l'exercice reste au choix du propriétaire.","N'existe qu'à cause du rattachement ; un cabinet lié dès le premier jour n'a aucune copie.")
r("C",93,"La copie d'un exercice « Tenue dans PILIQI » est une archive",CP,"Retirer l'archive et sa mention « Copie du JJ/MM/AAAA ».","N'existe qu'à cause du rattachement.")
r("C",93,"un exercice que le propriétaire confie ensuite en « Tenue par mon cabinet » part des à-nouveaux",J,"À garder, comme règle générale de tout exercice confié au cabinet (dans comptabilite.md si elle n'y est pas).","Ne dépend pas du rattachement.")
r("C",94,"aucune société n'apprend qu'une autre l'a déclaré",J,RIEN,"Isolation entre sociétés.")
r("C",95,"La déclaration prend fin aussi, ses comptes retirés",J,"Rien (voir cabinets-suite.md l. 38 pour la résiliation).","Retrait et révocation finissent les deux accès.")
r("C",97,"invité ou venu par la déclaration de son expert-comptable, paie son propre abonnement",J,RIEN,"Même abonnement pour les deux.")
r("C",102,"ni le lien avec un cabinet ou un expert-comptable déclaré pour lui-même",J,RIEN,"Parle du cabinet en tant que société : ni l'un ni l'autre.")

# ---------------- cabinets-suite.md
r("CS",6,"**/*{Cabinet",J,RIEN,"Motif de chemins, aucune règle.")
r("CS",7,"**/*{Cabinet",J,RIEN,"Motif de chemins, aucune règle.")
r("CS",15,"qu'avec ses clients liés",J,RIEN,"Facturation propre du cabinet.")
r("CS",16,"né par « Votre comptable » ou du rattachement d'une déclaration",J,RIEN,"Le rattachement donne un client lié ordinaire.")
r("CS",18,"Garde « client lié »",A2,RIEN,"Facturation et honoraires du cabinet.")
r("CS",19,"Fiche d'un client lié",A2,RIEN,"Fiche de facturation du cabinet ; « recopie du SIREN » sans lien avec le rattachement.")
r("CS",21,"la garde ne lit que les dossiers et les liens du cabinet",A2,RIEN,"Facturation du cabinet.")
r("CS",22,"Seul un client lié à votre cabinet",A2,RIEN,"Facturation du cabinet.")
r("CS",30,"l'invitation devenant alors une demande de rattachement",J,RIEN,"Autre sens : demande de lien.")
r("CS",31,"Si vous retirez « Votre comptable » ou changez de cabinet",J,RIEN,"Texte de l'invitation d'un cabinet.")
r("CS",35,"le lien ou la déclaration d'un autre cabinet",J,"Rien ici ; les causes de fin doivent valoir aussi pour la déclaration (voir l. 38).","Liste des causes de la fin d'un lien.")
r("CS",38,"la déclaration d'un expert-comptable hors de PILIQI n'est pas un lien et continue en lecture dans une société résiliée",EC,"La résiliation met fin à la déclaration comme au lien (comptes retirés), ou bien la différence est soumise à l'éditeur.","Après une résiliation, le déclaré lit encore et le cabinet lié non : ni cabinet vérifié ni outil interne ne l'explique.")
r("CS",39,"le lien ou la déclaration d'un autre cabinet",J,"Rien ici (voir cabinets.md l. 70).","Message au cabinet quitté.")
r("CS",43,"la société reçoit la copie de ses échanges",CP,"Avec des échanges rangés une seule fois, la société les relit dans la table commune et le cabinet dans son dossier au lien terminé : retirer la copie remise à la fin du lien.","La fin d'une déclaration ne fait aucune copie (la société relit ses lignes) ; la copie ne vient que du rangement chez le cabinet.")
r("CS",48,"Verrous du départ",J,RIEN,"Départ d'un cabinet : hors de ce relevé ; « rattachement » n'y est qu'un chemin de naissance d'un lien.")
r("CS",52,"la page de rattachement",J,RIEN,"Départ : hors de ce relevé ; autre sens (page de la demande de lien).")
r("CS",53,"toutes les copies de fin de lien remises",CP,"Si les copies de fin de lien sont retirées, retirer aussi cette condition (à signaler au travail sur le départ).","Dépend de la copie des échanges ; le départ lui-même n'est pas relevé.")
r("CS",62,"devenue demande de rattachement",J,RIEN,"Test ; autre sens (demande de lien).")
r("CS",64,"une facture du cabinet permise au dernier instant du jour d'effet",J,RIEN,"Test du départ : hors de ce relevé.")
r("CS",65,"le dossier : rattachement d'une déclaration quand le cabinet n'a aucun établissement ouvert",J,"Ajouter les tests du rattachement sans copie : après lui, mêmes écrans et mêmes données qu'un cabinet lié dès le premier jour, aucune ligne recopiée.","Le test cité porte sur l'établissement de facturation ; aucun test ne prouve que tout reste pareil.")
r("CS",66,"rattachement d'une déclaration, ajout de « Votre comptable »",J,RIEN,"Test de concurrence du départ : hors de ce relevé.")
r("CS",68,"la page de rattachement",J,RIEN,"Test en navigateur ; autre sens (demande de lien).")

# ---------------- missions-du-cabinet.md
r("MI",15,"leur page ne s'ouvre qu'aux rôles qui les lisent",A2,RIEN,"Onglets et rôles du dossier, outils internes du cabinet.")
r("MI",15,"seulement quand la lettre de mission signée prévoit la mission",A1,"Rien à retirer, mais à dire à l'éditeur : après le rattachement, « Paie et DSN », « Juridique » et « Conseil et IS » attendent la lettre signée, les données restant sur la société.","La lettre de mission est signée par le signataire vérifié du cabinet et un cabinet lié dès le premier jour l'attend aussi ; la consigne ne la nomme pas.")
r("MI",17,"sous le mandat spécial que porte la lettre de mission se note dans le dossier",A1,RIEN,"Le mandat est donné à un cabinet vérifié.")
r("MI",18,"sont des lignes de la société cliente",J,"Rien : modèle à suivre (rangé une seule fois, le lien ou la déclaration ouvre l'accès).","Paie et vie sociale rangées sur la société pour les deux.")
r("MI",18,"Les travaux du cabinet (estimations de l'impôt sur les sociétés, projets d'actes, notes de conseil) sont sa production",TP,"Sortir l'estimation d'impôt de la « production » : elle se range sur la société, comme celle notée par le déclaré (voir l. 45).","La même estimation est rangée à deux endroits selon qui la fait.")
r("MI",19,"la paie se fait dans le logiciel du cabinet, de l'expert-comptable ou du prestataire",J,RIEN,"Identique.")
r("MI",21,"l'un et l'autre comptable seulement pour un établissement que le lien ou la déclaration ouvre",J,RIEN,"Mêmes dépôts ; les rôles côté cabinet sont internes.")
r("MI",24,"l'expert-comptable déclaré la lit sous le partage « paie »",J,RIEN,"Même lecture.")
r("MI",29,"par l'expert-comptable déclaré (« Noté par [nom], expert-comptable déclaré »)",A1,RIEN,"Même geste ; le cabinet le fait au titre du mandat d'un signataire vérifié.")
r("MI",33,"les écrivent le propriétaire, l'expert-comptable déclaré sous le partage « juridique »",J,RIEN,"Même écriture, sur la société.")
r("MI",34,"le projet que prépare le cabinet est sa production, remis en copie",J,"Rien ; le déclaré joint son projet à un échange ou dépose la décision signée.","La copie est une remise de livrable, sans rapport avec le rattachement.")
r("MI",35,"le propriétaire et le juriste du dossier lisent",EC,"Ajouter l'expert-comptable déclaré qui a le partage « juridique ».","tableau-de-bord.md l. 53 lui donne cette alerte ; les deux textes se contredisent.")
r("MI",43,"Dans le dossier, le collaborateur comptable ou le chef de mission la prépare",EC,"Offrir au déclaré la même feuille d'estimation, rangée sur la société (estimations_is_societe), ou soumettre à l'éditeur de réserver la feuille au cabinet.","Le déclaré ne peut que noter des montants ; la feuille n'est pas dans les outils internes admis.")
r("MI",45,"l'expert-comptable déclaré y note la sienne",EC,"Une seule estimation rangée sur la société ; le dossier du cabinet lit aussi celles notées par le déclaré.","Le cabinet lié dès le premier jour aurait toutes les estimations dans son dossier ; après le rattachement, celles du déclaré n'y sont pas.")
r("MI",46,"rattaché au dossier d'un client lié",A2,RIEN,"Foyer fiscal : dossier du cabinet, rien de la société ne s'y lit ; « rattaché » au sens de classement.")
r("MI",48,"ne sont que des échéances du dossier",TP,"Ranger ces échéances avec celles de la société (voir cabinets.md l. 83), lisibles et notables par le déclaré.","Échéances tenues dans le dossier du cabinet d'un côté, notées sur la société de l'autre.")
r("MI",49,"l'alerte d'approbation des comptes reste au propriétaire et au juriste",EC,"Ajouter l'expert-comptable déclaré qui a le partage « juridique » (comme tableau-de-bord.md l. 53).","Le déclaré fait le juridique comme le cabinet lié mais n'est pas cité.")

# ---------------- cabinet-hors-des-etablissements.md
r("H",6,"**/*{Cabinet",J,RIEN,"Motif de chemins, aucune règle.")
r("H",7,"**/*{Cabinet",J,RIEN,"Motif de chemins, aucune règle.")
r("H",15,"aucun compte d'un cabinet ni de l'expert-comptable déclaré n'ouvre le panneau",J,RIEN,"Même interdit.")
r("H",16,"Les huit cases, clés d'un référentiel fermé",J,RIEN,"Mêmes cases (l. 37).")
r("H",17,"Ils ne voient ni les fiches",J,RIEN,"« Ils » vaut pour les deux.")
r("H",18,"Ils voient dans leur espace tous les documents",J,RIEN,"« Ils » vaut pour les deux ; le stock s'ouvre par le lien ou la déclaration.")
r("H",19,"ils ne voient ni la page du livre",J,RIEN,"Même interdit.")
r("H",20,"le comptable est alerté aussi quand le contrat de dépôt signé manque",J,RIEN,"« Le comptable » vaut pour les deux.")
r("H",21,"Ils ne saisissent rien dans un établissement",J,RIEN,"Même interdit.")
r("H",22,"Ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés",J,RIEN,"Identique.")
r("H",23,"« Ventes et achats » du dossier a trois vues",J,"Rien ; le déclaré a la même page (l. 37).","Même écran, les droits suivant le rôle.")
r("H",28,"il se fait par le propriétaire, le signataire, le chef de mission et le collaborateur comptable",A2,RIEN,"Répartition par rôles du dossier ; le déclaré exporte aussi (l. 37).")
r("H",31,"« Réponse de [nom] sur [pièce] », pour qui a posé la question",J,"Préciser qu'après le rattachement la réponse à une question posée par un compte retiré va au chef de mission ou au signataire.","La règle est la même pour les deux, mais le destinataire disparaît au rattachement (cabinets.md l. 90).")
r("H",33,"pour la seule déclaration, dans une société résiliée",EC,"La résiliation met fin de même à la déclaration ; retirer l'exception.","Différence à la résiliation que ni (1) ni (2) n'explique.")
r("H",35,"au rattachement, qui garde la même ligne, ils continuent tels quels",J,"Rien : c'est le modèle à étendre aux échanges, à la comptabilité, aux charges et à la TVA.","Aucune copie : la même ligne continue.")
r("H",36,"Répond à une question du cabinet lié ou de l'expert-comptable déclaré",J,RIEN,"Identique.")
r("H",37,"L'expert-comptable déclaré par une société suit la même règle",J,RIEN,"Même page, mêmes cases.")
r("H",38,"les partages de son dossier avec son cabinet lié ou son expert-comptable déclaré",J,"Rien ; les dépôts listés sur « Justificatifs » doivent être les mêmes lignes pour les deux.","Mêmes partages.")
r("H",39,"la lit en lecture seule, sur les mêmes écrans (vue miroir)",A2,RIEN,"La vue miroir est un outil du cabinet.")
r("H",39,"Un livrable remis au client se copie dans la société",J,RIEN,"Copie de remise pour la garde après la fin du lien, sans rapport avec le rattachement ; le déclaré travaille déjà dans la société.")
r("H",40,"les écritures que le cabinet passe sont celles de la société",J,"Rien : avec cette règle, l'archive du rattachement (cabinets.md l. 92-93) est inutile.","La comptabilité de la société est rangée une seule fois.")
r("H",41,"Messagerie et autres échanges entre le comptable et la société",J,"Rien ici ; le changement est dans echanges-cabinet-client.md l. 23-24 (tables communes).","Simple renvoi.")
r("H",42,"Comptabilité des dossiers du cabinet",J,"Rien ici ; retirer l'archive dans production-comptable-du-cabinet.md l. 16.","Simple renvoi.")
r("H",44,"sont au propriétaire du client, à l'expert-comptable déclaré et au cabinet lié",A1,RIEN,"Mêmes droits ; seule la « Tenue par mon cabinet » est propre au cabinet vérifié.")

# ---------------- equipe-du-cabinet.md
r("E",31,"sans signataire valable, rien ne part ni ne se note",A1,RIEN,"Mandat d'un signataire vérifié.")
r("E",36,"qui copie chaque livrable dans la société",J,RIEN,"Copie de remise d'un livrable, sans rapport avec le rattachement.")
r("E",45,"Le client lié ne lit du temps passé que son total",A2,RIEN,"Temps passé, outil interne.")
r("E",50,"Pour un client lié, le signataire reprend d'un geste",A2,RIEN,"Vigilance, outil interne.")
r("E",59,"un cabinet ne tient de dossier que d'une société qui est ou a été son client lié",A2,RIEN,"Le dossier est l'outil du cabinet ; « se rattache » vise le foyer.")
r("E",60,"l'invitation devenant alors une demande de rattachement",J,RIEN,"Autre sens : demande de lien.")
r("E",61,"acceptation d'une demande ou rattachement d'une déclaration",J,RIEN,"Le dossier naît comme pour tout lien, sans rien recevoir de la société.")
r("E",63,"pour le rattachement d'une déclaration, le siège du cabinet s'il est ouvert",A2,RIEN,"Règle d'honoraires du cabinet, nécessaire faute de fenêtre où choisir ; aucun état ni copie sur la société.")
r("E",68,"elle se fige avec l'empreinte de son PDF et se copie dans la société",J,RIEN,"Copie d'un contrat signé, sans rapport avec le rattachement.")
r("E",69,"seul le propriétaire du client la signe, dans « Mon cabinet »",A1,RIEN,"Contrat signé avec le signataire vérifié.")
r("E",71,"un compte de l'expert-comptable déclaré se désignent par leur uuid",J,RIEN,"Sécurité des fiches.")
r("E",72,"sans plus aucun accès aux pièces ni aux partages du client",J,"Préciser que le cabinet au lien terminé garde la lecture des lignes d'échanges communes de son lien.","Chacun doit relire ses échanges ; avec une table commune, la phrase les fermerait.")
r("E",75,"Les échanges avec le client (fils, messages, demandes, questions du dossier",J,"Rien sur la durée ; les lignes communes portent la référence du lien ou de la déclaration pour qu'un nouveau cabinet ne lise pas les précédentes.","La règle de garde reste, le rangement change.")

# ---------------- methodes-du-cabinet.md
r("ME",21,"aucune méthode n'existe pour l'expert-comptable déclaré",A2,"Rien ; après le rattachement, la révision des exercices déjà tenus est ouverte au cabinet.","Les méthodes sont un outil interne du cabinet.")
r("ME",55,"Dans la vue miroir de « Mon cabinet »",A2,RIEN,"Vue miroir et notes internes.")
r("ME",60,"puis copie dans la lettre les textes de la version en vigueur",J,RIEN,"Copie d'un modèle dans une lettre du cabinet, pas entre la société et un dossier.")
r("ME",61,"y recopie les textes du modèle en vigueur",J,RIEN,"Même chose : copie d'un modèle.")

# ---------------- comptes-et-equipe.md
r("CE",17,"les comptes d'expert-comptable qu'une société crée",J,RIEN,"Comptes de société faute de cabinet.")
r("CE",27,"sur la page et dans l'e-mail du lien de l'expert-comptable de la société",J,RIEN,"Information sur les données personnelles à la création du compte.")
r("CE",48,"Expert-comptable de la société : seul le propriétaire le déclare",J,RIEN,"Gestion des comptes qui n'existent que faute de cabinet.")
r("CE",51,"cabinet lié et expert-comptable de la société",J,RIEN,"Droit de la société, fermé au responsable pour les deux.")
r("CE",58,"réservée au cabinet lié et à l'expert-comptable déclaré",J,RIEN,"Identique.")
r("CE",60,"jamais à un compte d'un cabinet ni à un expert-comptable de la société",J,RIEN,"Même refus.")
r("CE",64,"Finances, TVA de la société et « Mon cabinet »",J,RIEN,"« Mon expert-comptable » s'ouvre de même (l. 67).")
r("CE",65,"l'expert-comptable déclaré ouvre « Rémunérations » sous le partage « paie »",J,RIEN,"Mêmes partages.")
r("CE",66,"seul le propriétaire accepte le lien, règle ses cases",J,RIEN,"Même décideur pour la déclaration (cabinets.md l. 59).")
r("CE",67,"« Mon expert-comptable », où la société échange avec son expert-comptable déclaré",J,"Les deux pages lisent les mêmes tables d'échanges ; « Mon cabinet » a en plus la vue miroir, les livrables et la lettre.","Seule la place change.")
r("CE",68,"Dans l'un et l'autre, seul le propriétaire écrit au comptable",J,RIEN,"Identique.")
r("CE",69,"Répond à une question du cabinet sur une pièce",J,"Écrire « du cabinet ou de l'expert-comptable déclaré », comme cabinet-hors l. 36.","Rédaction incomplète, la règle complète est ailleurs.")
r("CE",77,"un compte d'expert-comptable de la société ne change jamais de rôle",J,RIEN,"Règle de ses comptes.")
r("CE",92,"jamais un expert-comptable de la société",J,RIEN,"Ni l'un ni l'autre ne vend.")
r("CE",96,"préparée par le cabinet lié",A1,RIEN,"La télétransmission demande un signataire vérifié.")
r("CE",98,"la lettre de mission de son cabinet lié",A1,RIEN,"Contrat avec un cabinet vérifié.")

# ---------------- connexion-et-securite.md
r("CO",16,"un expert-comptable de la société le découvre sur la page du lien",J,RIEN,"Compte de société, jamais un mot de passe égal à l'identifiant.")
r("CO",17,"jamais celui d'un autre administrateur, du propriétaire ni d'un expert-comptable",J,RIEN,"Protection de son identifiant.")
r("CO",21,"experts-comptables de la société, membres du cabinet",J,RIEN,"Même connexion.")
r("CO",24,"Exception voulue, l'expert-comptable de la société : son adresse professionnelle",J,RIEN,"Nécessaire pour un compte créé par la société.")
r("CO",33,"obligatoire pour le propriétaire, pour tout administrateur et pour tout compte d'un cabinet, proposée aux autres",EC,"Ajouter les comptes de l'expert-comptable de la société à la liste des obligatoires.","Ils lisent les mêmes données qu'un membre de cabinet.")
r("CO",33,"pour gérer le lien avec un cabinet, et pour clôturer un exercice",EC,"Ajouter « et déclarer un expert-comptable ou gérer la déclaration ».","La déclaration ouvre le même accès que le lien.")
r("CO",34,"tout autre compte d'un cabinet la met en service de même",EC,"Même mise en service à la première connexion pour le déclaré.","Suite de la l. 33.")
r("CO",35,"Chaque membre d'un cabinet voit une fois",A2,"Rien ; à dire à l'éditeur que le déclaré, tenu au même secret, ne voit pas ce rappel.","Rappel porté sur la fiche du membre, gestion de l'équipe du cabinet.")
r("CO",38,"un membre du cabinet de même, en présence de qui la redonne",J,RIEN,"Le déclaré suit la règle des comptes de la société.")
r("CO",47,"lien avec un cabinet",EC,"Ajouter « ou la déclaration » aux gestes où le code se redemande.","Même point que cabinets.md l. 74.")
r("CO",54,"la nouvelle adresse d'un expert-comptable de la société",J,RIEN,"Sécurité de son adresse.")
r("CO",56,"hors l'adresse d'un expert-comptable de la société",J,RIEN,"Gestion de son compte.")
r("CO",61,"premier mot de passe d'un expert-comptable de la société : 7 jours",J,RIEN,"Gestion de son compte.")
r("CO",69,"un compte d'expert-comptable de la société n'a jamais son identifiant pour mot de passe",J,RIEN,"Même niveau qu'un membre de cabinet (l. 74).")
r("CO",74,"Un membre du cabinet n'ouvre jamais son compte avec son identifiant",J,RIEN,"Même niveau que pour le déclaré (l. 69).")
r("CO",81,"pour un expert-comptable de la société, à qui le propriétaire envoie à la place un nouveau lien",J,RIEN,"Gestion de son compte.")

# ---------------- abonnements-formules.md
r("AB",22,"ou par son cabinet lié",A1,RIEN,"Le circuit de la CA3 télétransmise demande un cabinet vérifié ; les lignes préparées de la page « TVA » se lisent aussi par le déclaré, qui note le dépôt.")
r("AB",23,"ou « Tenue par mon cabinet » avec « Votre comptable »",A1,"Écrire « avec un cabinet lié » : le déclaré a « Votre comptable » sans cette tenue.","La « Tenue par mon cabinet » exige un cabinet.")
r("AB",27,"ce qu'il dépose chez un client compte dans la place de ce client",J,RIEN,"Abonnement gratuit du cabinet.")
r("AB",28,"ajoute le cabinet lié ou l'expert-comptable déclaré",J,RIEN,"Une seule fonction pour les deux.")
r("AB",28,"copie à la fin du lien",CP,"Retirer la « copie à la fin du lien » : les échanges communs restent lisibles.","La fin d'une déclaration n'en fait pas.")
r("AB",29,"la résiliation, le jour où elle prend effet, met fin au lien, la déclaration continuant en lecture",EC,"Même sort pour la déclaration que pour le lien.","Différence à la résiliation.")
r("AB",30,"l'entrée « Cabinet comptable » ne se montre qu'avec « Votre comptable »",J,RIEN,"Menu de la société ; il couvre les deux.")
r("AB",30,"tant qu'elle a quelque chose à lire (charges, CA3, comptabilité, copie des échanges)",CP,"Remplacer « copie des échanges » par « échanges ».","Suite du retrait de la copie.")
r("AB",31,"dans l'espace du cabinet comme pour l'expert-comptable déclaré",J,RIEN,"Même garde des fonctions.")
r("AB",32,"le cabinet lié ne prépare et ne télétransmet la CA3 qu'avec",A1,RIEN,"Cabinet vérifié ; la préparation va avec le circuit de télétransmission.")
r("AB",32,"« Mon cabinet » n'a les écritures et leur révision qu'avec « Comptabilité »",A2,RIEN,"Vue miroir et révision.")
r("AB",37,"ni le cabinet lié, ni l'expert-comptable déclaré",J,RIEN,"Aucun des deux ne compte comme compte payant.")
r("AB",44,"sans « Votre comptable », le lien du cabinet finit le jour où le retrait prend effet, avec la copie des échanges",CP,"Retirer « avec la copie des échanges » et dire que la déclaration finit le même jour.","Copie née du seul rangement chez le cabinet ; la phrase oublie aussi la déclaration.")
r("AB",45,"avec tous les effets d'une fin décidée du côté du client (copie des échanges",CP,"Retirer « copie des échanges » de la liste.","Même raison.")
r("AB",46,"ne fait revivre ni lien, ni déclaration, ni tenue",J,"Rien ; « hors celles des exercices clos » reste.","Même reprise pour les deux.")
r("AB",53,"jamais d'un dépôt de son cabinet lié ou de son expert-comptable déclaré",J,RIEN,"Identique.")
r("AB",56,"jamais ceux de son cabinet lié ou de son expert-comptable déclaré",J,RIEN,"Identique.")

# ---------------- place-des-documents.md
r("P",13,"son cabinet lié et son expert-comptable déclaré, et qui se rangent dans ses tables",J,RIEN,"Mêmes dépôts comptés.")
r("P",13,"échanges avec l'expert-comptable déclaré) ; les pièces jointes que ses comptes mettent dans un fil, un message",TP,"Une seule règle « pièces jointes des échanges du client », rangées sur la société cliente, sans « ligne d'envoi » ni rangement chez le cabinet.","Deux rangements et deux façons de compter pour le même échange.")
r("P",14,"la copie figée des échanges remise à la fin d'un lien",CP,"Retirer cette exception avec la copie.","La copie disparaît avec les tables communes.")
r("P",16,"un envoi du cabinet lié ou de l'expert-comptable déclaré ne se refuse jamais",J,RIEN,"Identique.")
r("P",17,"la ligne d'envoi gardée d'une pièce jointe qu'un compte de la société a mise dans un échange du dossier de son cabinet",TP,"Retirer la ligne d'envoi : la pièce jointe s'efface et se décompte comme toute ligne de la société.","Mécanisme né du seul rangement chez le cabinet, sans équivalent avec le déclaré.")
r("P",21,"ou au premier envoi du cabinet lié ou de l'expert-comptable déclaré",J,RIEN,"Mêmes alertes, même message « votre comptable ».")
r("P",22,"quand la société a un cabinet lié ou un expert-comptable déclaré",J,"Rien ; la page de l'invitation ne concerne qu'un cabinet.","Même phrase pour les deux.")
r("P",23,"hors un envoi du cabinet lié ou de l'expert-comptable déclaré",J,RIEN,"Identique.")
r("P",24,"ni par son cabinet lié ou son expert-comptable déclaré",J,RIEN,"Identique.")
r("P",25,"les pièces jointes de ses échanges, jamais celles qu'y mettent ses clients",TP,"Choisir une seule règle de compte pour les pièces jointes du comptable dans un échange (lié ou déclaré) et la faire trancher par l'éditeur ; les retirer de la place propre du cabinet si elles sont rangées chez le client.","La pièce du cabinet compte chez le cabinet, celle du déclaré chez le client.")
r("P",26,"la pièce jointe d'un compte de la société dans un fil, un message, une demande ou une question du dossier de son cabinet",TP,"Réécrire ces tests (ligne d'envoi, échange « Paie ») pour une seule table d'échanges et un seul compte de la place.","Les tests figent les deux rangements.")

# ---------------- tableau-de-bord.md
r("T",33,"un compte d'un cabinet lié, qui n'entre jamais dans un établissement d'un client, et un expert-comptable de la société",J,RIEN,"Identique.")
r("T",48,"Avec un expert-comptable déclaré actif ou un cabinet lié qui tient la comptabilité",EC,"Une seule condition : « un expert-comptable, lié ou déclaré, qui tient la comptabilité ».","Le déclaré « actif » reçoit les entrées même si sa déclaration n'ouvre pas la comptabilité (comptabilite.md l. 19-20). Écart mineur.")
r("T",50,"lit chaque échéance passée sans dépôt",EC,"Donner au déclaré la même entrée « échéance passée sans dépôt » (les CA3 rejetées, la lettre et le budget de temps restent au cabinet).","Le déclaré suit les échéances mais son « À faire » ne les rappelle pas.")
r("T",50,"la lettre de mission non signée des deux côtés",A2,RIEN,"Lettre, temps passé et honoraires du cabinet ; CA3 rejetée propre à la télétransmission.")
r("T",52,"dans la page « Bonjour » de l'expert-comptable déclaré qui a le partage « paie »",J,RIEN,"Mêmes entrées.")
r("T",53,"à l'expert-comptable déclaré qui a le partage « juridique »",J,"Rien ici ; aligner missions-du-cabinet.md l. 35 et 49.","Mêmes entrées.")
r("T",59,"demande de rattachement sans « Votre comptable »",J,RIEN,"Autre sens : demande de lien.")
r("T",84,"à un compte d'un cabinet ni à l'expert-comptable déclaré",J,RIEN,"Identique.")

# ---------------- CLAUDE.md
r("CL",49,"Cabinets d'expertise comptable et expert-comptable déclaré",J,RIEN,"Ligne du sommaire.")
r("CL",55,"échanges de l'expert-comptable déclaré, conservation, copie à la fin du lien",TP,"Retirer « échanges de l'expert-comptable déclaré » et « copie à la fin du lien » quand les tables sont communes.","Le sommaire annonce un régime à part.")


# ---------------- lignes du cabinet seul, relevées pour la couverture
r("C",26,"La fiche client de son établissement ne naît que du dossier d'un client lié",A2,RIEN,"Facturation des honoraires du cabinet.")
r("C",27,"Reprendre l'identité du dossier",A2,RIEN,"Fiche de facturation du cabinet ; « recopie » de l'identité légale, sans lien avec le rattachement.")
r("C",31,"Un cabinet validé n'a, avant sa première vérification",J,RIEN,"Condition de vérification du cabinet.")
r("C",38,"Un cabinet ne lit d'une société inscrite que ce qu'un client lié autorise",J,RIEN,"Isolation ; les rôles sont internes.")
r("C",39,"L'espace du cabinet est un panneau à lui",J,RIEN,"La place seule change.")
r("CS",59,"la garde « client lié » : fiche et facture permises",A2,RIEN,"Tests de la facturation du cabinet.")
r("CS",60,"la fiche d'un client lié : dénomination",A2,RIEN,"Tests de la fiche de facturation du cabinet.")
r("MI",23,"Les variables du mois se demandent et se reçoivent par un échange « Paie »",J,"Rien ; cet échange vit dans les tables communes, lien ou déclaration.","Même échange pour les deux.")
r("MI",50,"Le menu de l'espace du cabinet a, après « Portefeuille », une entrée « Juridique »",A2,RIEN,"Menu propre au cabinet, qui réunit plusieurs dossiers.")
r("E",18,"Qualité d'un membre du cabinet ou du propriétaire",A2,RIEN,"Qualités des membres, pas la déclaration.")
r("E",19,"Le propriétaire la déclare avec le n° d'inscription",A2,RIEN,"« Déclare » au sens de la qualité d'un membre.")
r("E",22,"Une qualité déclarée et non vérifiée ne sort jamais du cabinet",A2,RIEN,"Qualités des membres.")
r("E",26,"Signataire : un seul par dossier",A1,RIEN,"Qualité vérifiée exigée pour signer.")
r("E",49,"l'expert-comptable la fait lui-même, hors de PILIQI",A2,RIEN,"Vigilance, outil interne.")
r("E",55,"ses membres du cabinet actifs non inscrits",A2,RIEN,"Gestion de l'équipe.")
r("E",66,"Ce client avait un autre expert-comptable",J,"Préciser qu'après un rattachement la case à cocher est « n'avait pas d'autre expert-comptable » (c'est la même personne).","Lettre du cabinet ; la phrase n'envisage pas le rattachement.")
r("E",76,"copies et extraits, niveau de risque",A2,RIEN,"Vigilance ; « copies » désigne des pièces d'identification.")
r("T",85,"une période déclarée au montant de sa CA3 déposée",J,RIEN,"« Déclarée » vise la période de TVA, pas un expert-comptable.")
r("CL",39,"fiche client d'un cabinet reliée à son dossier",J,RIEN,"Ligne du sommaire.")
r("CL",42,"lectures permises aux cabinets et entre cabinets et sociétés",J,RIEN,"Ligne du sommaire.")
r("CL",56,"Production comptable du cabinet",J,RIEN,"Ligne du sommaire ; le rattachement n'y est pas nommé.")
r("CL",61,"éco-contribution et copie privée",J,RIEN,"Faux ami : « copie privée » est une taxe.")

def trouve(f, n, debut_ancre):
    c = [i for i, x in enumerate(R) if x[0] == f and x[1] == n and x[2].startswith(debut_ancre)]
    assert len(c) == 1, (f, n, debut_ancre, len(c))
    return c[0]
def mod(f, n, anc, sorte=None, chg=None, raison=None):
    i = trouve(f, n, anc)
    x = list(R[i])
    if sorte: x[3] = sorte
    if chg: x[4] = chg
    if raison: x[5] = raison
    R[i] = tuple(x)

# CA3 : preparation et note
mod("C",16,"l'équipe et les rôles", chg="Rien pour l'équipe, les rôles et la vue miroir.", raison="Outils internes du cabinet.")
r("C",16,"sa production et sa vue miroir",EC,"Dire que la préparation de la CA3, les échéances et l'estimation d'impôt ne sont pas réservées au cabinet lié : mêmes données, rangées sur la société.","« Sa production » est trop large : la préparation n'est pas la télétransmission.")
mod("C",16,"l'expert-comptable déclaré note", chg="Rien pour le déclaré.", raison="Noter remplace la télétransmission faute de cabinet vérifié.")
r("C",16,"l'expert-comptable déclaré note, quand le client a « TVA en temps réel », les CA3",EC,"Permettre aussi au cabinet lié (et au propriétaire) de noter une CA3 déposée hors de PILIQI, ou soumettre à l'éditeur ; aujourd'hui declaration-de-tva.md l. 52-53 la réserve à la société sans cabinet lié.","Le déclaré peut noter, le cabinet lié non : après le rattachement ce geste disparaît.")
mod("AB",22,"ou par son cabinet lié", sorte=EC, chg="Une seule préparation de la CA3 pour les deux : le déclaré voit et prépare les mêmes lignes que le cabinet lié ; seule la télétransmission reste au cabinet (aligner declaration-de-tva.md l. 24 et 27).", raison="declaration-de-tva.md l. 27 : sans cabinet lié, la CA3 ne se prépare pas dans PILIQI, alors que cette ligne annonce des lignes préparées ; la préparation n'est pas une différence admise.")
mod("AB",32,"le cabinet lié ne prépare", sorte=EC, chg="Ouvrir la préparation de la CA3 au déclaré aux mêmes conditions (fonctions prises) ; ne réserver au cabinet que la télétransmission.", raison="La préparation est réservée au cabinet lié ; seule la télétransmission est admise.")
r("AB",32,"et ne télétransmet la CA3 qu'avec",A1,RIEN,"La télétransmission demande un cabinet et un signataire vérifiés.")
r("E",32,"La CA3 passe par le partenaire EDI de PILIQI",A1,RIEN,"Télétransmission sous lettre de mission signée par un signataire vérifié.")
r("E",70,"aucune CA3 ne se télétransmet",EC,"Tant que la télétransmission attend la lettre signée, laisser noter une CA3 déposée hors de PILIQI (à soumettre à l'éditeur).","Entre le rattachement et la signature, la CA3 ne peut être ni télétransmise ni notée dans PILIQI, alors que le déclaré pouvait la noter.")

# reclassements
mod("C",89,"la déclaration devient", sorte=EC)
mod("C",90,"le propriétaire le place", chg="Rien pour le placement dans l'équipe.", raison="L'équipe du dossier est un outil interne du cabinet.")
r("C",90,"Si ce lien prend fin ensuite, rien ne revit",J,RIEN,"Même fin qu'un lien ordinaire.")
r("C",90,"L'expert-comptable entre désormais par l'espace de son cabinet",EC,"Ajouter que les questions, demandes et brouillards ouverts par les comptes retirés reviennent au chef de mission ou au signataire, comme pour un membre retiré.","Les comptes se ferment et rien ne dit qui reprend leur travail en cours.")
mod("C",93,"un exercice que le propriétaire confie", chg="Rien à retirer : à garder comme règle générale de tout exercice confié au cabinet (la reporter dans comptabilite.md si l'archive disparaît).")
mod("CS",65,"le dossier : rattachement", sorte=EC, raison="Aucun test ne prouve qu'après le rattachement tout reste pareil.")
mod("H",31,"« Réponse de [nom]", sorte=EC)
mod("E",66,"Ce client avait un autre", chg="Rien.", raison="Lettre de mission du cabinet, identique pour tout lien ; pour un rattachement, il n'y a pas d'autre expert-comptable.")
mod("E",72,"sans plus aucun accès", sorte=EC)
mod("E",75,"Les échanges avec le client", sorte=TP, chg="Ranger ces échanges avec la société cliente, avec la référence du lien ou de la déclaration, lisibles par l'équipe du dossier après la fin du lien et jamais par un nouveau cabinet.", raison="Les échanges sont ici gardés du côté du cabinet, ceux du déclaré du côté de la société.")
mod("CE",67,"« Mon expert-comptable »", chg="Rien ici : les deux pages doivent lire les mêmes tables (echanges-cabinet-client.md l. 23) ; « Mon cabinet » a en plus la vue miroir, les livrables et la lettre.")
mod("CE",69,"Répond à une question", sorte=EC, raison="Le déclaré est oublié ; cabinet-hors l. 36 donne la règle complète. Écart mineur de rédaction.")
mod("ME",21,"aucune méthode", chg="Rien.")
mod("MI",34,"le projet que prépare", chg="Rien.", raison="La copie est une remise de livrable du cabinet, sans rapport avec le rattachement ; la décision signée se dépose par les trois.")
mod("MI",45,"l'expert-comptable déclaré y note", sorte=TP)
mod("AB",23,"ou « Tenue par mon cabinet »", chg="Rien sur le fond ; préciser « avec un cabinet lié » (le déclaré a « Votre comptable » sans cette tenue).")

# couverture « comptable » et « declaration » seuls
r("C",46,"une invitation acceptée par une société qui n'a pas pris « Votre comptable »",J,RIEN,"Invitation d'un cabinet.")
r("C",48,"« Votre comptable » cochée d'office",J,RIEN,"Invitation d'un cabinet.")
r("MI",16,"ni mission comptable ni accompagnement",A2,RIEN,"Avertissement de la lettre de mission du cabinet.")
r("E",42,"« rôles qui lisent les pièces » et « rôles comptables »",A2,RIEN,"Rôles du dossier.")
r("CO",41,"pour signer une lettre de mission, du côté du cabinet comme du client",A1,RIEN,"Contrat avec un cabinet vérifié.")
r("AB",19,"« Votre comptable », 15 €",J,RIEN,"Même fonction et même prix pour les deux.")
r("AB",42,"« Votre comptable » cochée d'office",J,RIEN,"Invitation d'un cabinet.")
r("T",46,"aucun dépôt n'est encore enregistré dans PILIQI",J,RIEN,"Alerte de la société, quel que soit son comptable ; « déclaration » vise la TVA.")

r("CL",111,"un cabinet ne travaille et ne facture dans PILIQI qu'avec ses clients liés",J,RIEN,"Facturation propre du cabinet ; « Votre comptable » au sens de la fonction.")

# ---------------- construction et controle
def norm(s): return s.replace("\u2019", "'")
def extrait(f, n, ancre, long):
    ligne = LIGNES[f][n-1]
    i = norm(ligne).find(norm(ancre))
    if i < 0:
        return None
    fin = i + long
    if fin < len(ligne):
        c = ligne.rfind(" ", i + len(ancre), fin + 1)
        if c > 0: fin = c
    e = ligne[i:fin].replace("\t", " ").strip()
    return e[:300]
SORTES = {J, CP, TP, A1, A2, EC}
erreurs, sorties = [], []
ordre = list(NOMS)
for k, (f, n, a, s, chg, rai, long) in enumerate(R):
    e = extrait(f, n, a, max(long, len(a)))
    if e is None:
        erreurs.append("ANCRE %s:%d %s" % (NOMS[f], n, a)); continue
    assert s in SORTES
    ligne = LIGNES[f][n-1]
    if e not in ligne: erreurs.append("EXTRAIT %s:%d" % (NOMS[f], n))
    champs = [NOMS[f], str(n), e, s, chg, rai]
    if any("\t" in c or "\n" in c for c in champs): erreurs.append("TAB %s:%d" % (NOMS[f], n))
    sorties.append((ordre.index(f), n, k, champs))
sorties.sort(key=lambda x: (x[0], x[1], x[2]))
FAUX = re.compile(r"[Cc]abinets? d'expertise comptable|experts-comptables|Production comptable du cabinet|collaborateur comptable|mission comptable|travaux comptables|référentiel comptable|rôles comptables|comptabilit|[Dd]éclarations? (de TVA|de la TVA|fiscales|complémentaires|sociales|2777|de dépassement|de revenus|préalable|de soupçon|contrôlée|trimestrielle)|les déclarations (que le cabinet|et leurs comptes)|simple déclaration|devant la déclaration d'une propriété|du guichet unique|« Déclaration de TVA|Déclaration de TVA")
large = re.compile(r"\bcomptables?\b|\bdéclarations?\b|déclaré|rattach|copie|expert[- ]comptable|cabinet lié|client lié|Mon cabinet|comptable déclar|le comptable|du comptable|_declaration|Repris par|la déclaration (prend|naît|devient|dure)|lien ou (de )?la déclaration|de la déclaration", re.I)
couvertes = {(f, n) for f, n, *_ in R}
manque = []
for f in NOMS:
    for i, l in enumerate(LIGNES[f], 1):
        if (f, i) not in couvertes:
            m = large.search(FAUX.sub(' ', norm(l)))
            if m:
                manque.append("%s:%d [%s] %s" % (NOMS[f], i, m.group(0), m.string[max(0, m.start()-80):m.end()+120]))
if erreurs:
    print("\n".join(erreurs))
with io.open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\t".join(["fichier", "ligne", "extrait", "sorte", "ce qui doit changer pour que tout soit pareil", "raison"]) + "\n")
    for *_, c in sorties:
        fh.write("\t".join(c) + "\n")
import collections
print("lignes", len(sorties), "erreurs", len(erreurs))
print(collections.Counter(c[3] for *_, c in sorties))
print("NON COUVERTES", len(manque))
print("\n".join(manque))
