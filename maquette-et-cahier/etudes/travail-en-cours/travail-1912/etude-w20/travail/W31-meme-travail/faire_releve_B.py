import pathlib
R = pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/verif7/etat-complet/.claude/rules')
OUT = pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W31-meme-travail/releve-B.tsv')
F = {
 'E': 'echanges-cabinet-client.md', 'P': 'production-comptable-du-cabinet.md', 'C': 'comptabilite.md',
 'K': 'comptabilite-cloture-banque-et-tresorerie.md', 'M': 'regime-micro-et-reel.md', 'H': 'charges-et-tva.md',
 'R': 'prorata-et-credit-de-tva.md', 'D': 'declaration-de-tva.md', 'T': 'tva-exigible-et-regimes.md',
 'A': 'achats-et-stock.md', 'L': 'livre-de-police-et-occasion.md', 'X': 'facture-electronique.md',
}
J, CP, TP, A1, A2, EC = 'juste', 'copie', 'table à part', 'différence admise 1', 'différence admise 2', 'écart'
rows = []
def r(f, n, debut, sorte, change, raison):
    rows.append((F[f], n, debut, sorte, change, raison))

# --- Echanges
r('E',15,"Échanges entre la société et son expert-comptable, cabinet lié ou expert-comptable déclaré",J,"Rien : le titre vise les deux.","Cadre commun aux deux comptables.")
r('E',16,"Messagerie : un fil par sujet, rattaché au dossier",EC,"Rattacher le fil au lien ou à la déclaration, dans la société cliente ; le cabinet le lit par son dossier, qui tient ce lien.","Un expert-comptable déclaré n'a pas de dossier : ce rattachement oblige à une seconde table.")
r('E',16,"un compte du cabinet ne lit que les fils des dossiers qu'il voit",A2,"Rien : l'équipe du dossier reste l'outil du cabinet.","Équipe et rôles du dossier.")
r('E',16,"du côté de la société, les fils se lisent selon les droits sur « Mon cabinet »",EC,"Écrire « sur « Mon cabinet » ou « Mon expert-comptable » », avec les mêmes droits.","La règle ne nomme que la page du cabinet lié.")
r('E',17,"Les échanges sont les questions sur les pièces",J,"Rien sur la liste des échanges ni sur leurs états ordinaires.","Mêmes échanges pour les deux (voir la ligne 23).")
r('E',17,"ou, à la fin du lien, « Close, lien terminé »",EC,"Dire « à la fin du lien ou de la déclaration », avec un seul état pour les deux, jamais posé au rattachement.","La fin d'une déclaration n'a pas d'état prévu.")
r('E',18,"pour l'expert-comptable déclaré, l'avis et la relance sont des avis de PILIQI aux autres comptes de la société",EC,"Dire une seule règle d'avis et de relance pour les deux : même e-mail de PILIQI, même plafond ; « autres comptes » veut seulement dire hors l'auteur.","Les plafonds diffèrent aujourd'hui (société ou cabinet, emails-audit-fichiers.md) ; point à confirmer si la place des comptes le justifie.")
r('E',18,"après sa date attendue, l'échange passe « En retard » dans l'« À faire » de la société et à l'accueil du cabinet",EC,"Ajouter « et sur la page « Bonjour » de l'expert-comptable déclaré ».","Le déclaré n'a aucun rappel des retards, le cabinet si.")
r('E',19,"Du côté du cabinet, tout membre de l'équipe du dossier écrit des messages",A2,"Rien : les rôles du dossier restent au cabinet.","Équipe et rôles du dossier.")
r('E',19,"Du côté du cabinet, tout membre de l'équipe du dossier écrit des messages",EC,"Dire que l'expert-comptable déclaré, seul, a tous ces gestes : créer, relancer, clore et annuler une demande ou une question.","Son droit de créer, relancer et annuler n'est pas écrit dans ces lignes.")
r('E',19,"Un fil se clôt de même, du côté du comptable",J,"Rien.","Le déclaré et l'équipe du cabinet closent pareil.")
r('E',20,"Les demandes ouvertes d'un membre retiré de l'équipe restent ouvertes",A2,"Rien sur le retrait d'un membre.","Rôles du dossier.")
r('E',20,"Les demandes ouvertes d'un membre retiré de l'équipe restent ouvertes",EC,"Dire qui reprend les demandes et questions ouvertes du déclaré quand ses comptes sont retirés au rattachement : elles restent ouvertes et reviennent au chef de mission ou au signataire.","Rien ne le dit une fois la fermeture « Repris par » supprimée.")
r('E',21,"chaque pose s'inscrit au journal d'audit de la société qui tient l'échange",EC,"L'échange est toujours tenu par la société cliente : la pose s'inscrit à son journal (et à celui du cabinet quand c'est lui qui pose).","Aujourd'hui « qui tient » vaut le cabinet pour un lien et la société pour une déclaration.")
r('E',21,"un échange « Paie » et ses pièces jointes ne se lisent et ne s'écrivent, du côté du cabinet, que par le gestionnaire de paie et le signataire",A2,"Rien ; le partage manquant est relevé à la ligne 22.","Rôles propres au cabinet.")
r('E',21,"du côté de la société, ne se lisent que par le propriétaire et les comptes qui ont l'autorisation « Paie »",J,"Rien.","Même règle pour « Mon cabinet » et « Mon expert-comptable ».")
r('E',22,"L'expert-comptable déclaré lit et écrit les échanges « Paie » seulement sous le partage « paie »",EC,"Écrire la même condition pour l'expert-comptable de la société, cabinet lié ou déclaré : sans le partage « paie », pas d'échange « Paie ».","La ligne 21 ne demande pas ce partage au cabinet lié.")
r('E',23,"L'expert-comptable déclaré a les mêmes échanges que le cabinet lié",J,"Rien : la page « Échanges » dans l'espace de la société est la place du déclaré.","Seule la place change (cabinets.md, ligne 15).")
r('E',23,"gardés dans des tables de sa déclaration, données de la société",TP,"Une seule table par échange (fils, messages, demandes, questions du dossier) au niveau de la société cliente, avec (societe_id, lien_id) pour le lien ou la déclaration ; retirer les quatre tables « _declaration ». Ne pas déduire le côté de l'auteur d'un cabinet_id vide : au rattachement la même ligne de lien reçoit un cabinet.","Ces tables n'existent que parce que le cabinet lié range ses échanges ailleurs. Le modèle questions_pieces (un lien, deux côtés d'auteur) convient, hors sa contrainte et son contrôle de nuit sur cabinet_id.")
r('E',23,"la société lui répond sur « Mon expert-comptable », fait comme « Mon cabinet »",J,"Rien : après le rattachement, « Mon cabinet » montre les mêmes lignes.","Même page sous le nom de chaque cas (vue miroir du cabinet).")
r('E',23,"au rattachement de la déclaration, ses échanges se copient dans le dossier du cabinet avec son travail, et la société garde les siens",CP,"Supprimer : le cabinet lit les lignes d'origine par le lien, qui est la même ligne.","Copie qui n'existe qu'à cause du rattachement.")
r('E',24,"Au rattachement, chaque fil, demande et question du dossier ouverts de la déclaration se ferment du côté de la société",CP,"Supprimer toute la ligne : ni fermeture, ni état « Repris par », ni copie ; les fils, demandes et questions restent ouverts, avec le même uuid, et la société y répond sur « Mon cabinet ». Les auteurs gardent leur nom figé, « expert-comptable déclaré ».","État et copie nés du seul rattachement.")
r('E',25,"L'« À faire » de l'accueil du cabinet rassemble aussi les échanges des dossiers",EC,"Donner à la page « Bonjour » du déclaré les mêmes lignes (réponses reçues, demandes en retard, dépôts nouveaux, fils non lus) ; le filtre par dossier reste au cabinet.","cabinets.md, ligne 80, ne met que les « réponses reçues » sur « Bonjour ». Le regroupement de plusieurs clients seul est propre au cabinet.")
r('E',26,"Dans le panneau d'un établissement, tout compte qui voit une pièce lit",J,"Rien.","Même règle pour les deux, l'auteur nommé « votre comptable ».")
r('E',27,"la fin du lien, le retrait de la déclaration et le retrait d'un membre n'effacent rien",J,"Rien sur la durée de dix ans.","Même conservation.")
r('E',27,"chacun garde ses lignes : le cabinet sa production",TP,"Ranger les échanges une seule fois dans la société cliente : elle les lit toujours, le cabinet lit ceux de son lien, en lecture seule après sa fin, un nouveau cabinet ne lit rien (autre lien). Journal des effacements : la société cliente.","Deux rangements différents selon le comptable ; la société d'un cabinet lié ne garde pas ses fils.")
r('E',27,"au retrait de la déclaration, le propriétaire de la société lit encore ses échanges, en lecture",EC,"Écrire « à la fin du lien ou de la déclaration » : le propriétaire lit ses échanges dans les deux cas.","La lecture directe n'est donnée aujourd'hui qu'au déclaré.")
r('E',28,"Un dépôt se retire, « Retirer », tant que le comptable n'en a rien fait",J,"Rien.","Déjà une seule table (pieces_deposees) pour les deux.")
r('E',29,"À la fin du lien, une tâche de PILIQI, lancée dans la transaction de la fin, remet à la société une copie figée de ses échanges",CP,"Retirer la copie PDF : la société lit directement ses échanges et leurs pièces, comme à la fin d'une déclaration ; mettre à jour place-des-documents.md (copie figée, pièces jointes « rangées chez le cabinet »). Si l'éditeur veut un PDF, le même à la fin des deux.","Copie entre dossier et société qui n'existe que parce que les échanges sont chez le cabinet ; fin du lien, pas départ d'un cabinet.")

# --- Production comptable
r('P',15,"Comptabilité d'un dossier du cabinet",J,"Rien.","Titre.")
r('P',16,"Le cabinet tient dans le dossier la comptabilité d'un exercice « Tenue par mon cabinet »",A1,"Rien : en « Tenue dans PILIQI », il tient déjà la comptabilité de la société sans copie.","« Tenue par mon cabinet ».")
r('P',16,"la copie du rattachement d'un expert-comptable déclaré n'en est qu'une archive en lecture seule",CP,"Supprimer ce membre de phrase (avec cabinets.md, lignes 92 et 93).","Copie et archive nées du seul rattachement.")
r('P',17,"Cette comptabilité suit le même code et les mêmes règles",A1,"Rien.","Comptabilité « Tenue par mon cabinet », tenue dans l'espace du cabinet.")
r('P',18,"Son plan de comptes est le plan standard du cabinet",A2,"Rien.","Méthodes du cabinet, pour la seule tenue dans son dossier.")
r('P',19,"Le plan standard d'un cabinet part de la liste datée",A2,"Rien.","Méthodes du cabinet.")
r('P',20,"Chacun de ses mois se fige pour toujours",A1,"Rien : le verrou de travail ne touche que la comptabilité du dossier.","« Tenue par mon cabinet ».")
r('P',21,"Le nom d'un compte auxiliaire du dossier",J,"Rien.","Même règle pour le déclaré (isolation-cabinets.md).")
r('P',22,"Elle se garde dix ans à compter de la clôture",J,"Rien ; les méthodes citées sont des outils du cabinet.","Même durée que la société.")
r('P',23,"« Tenue par mon cabinet », avec « Comptabilité »",A1,"Rien.","« Tenue par mon cabinet ».")
r('P',24,"Chaque document de PILIQI que le lien ouvre donne, dans « Pièces » du dossier, une proposition",A1,"Rien.","« Tenue par mon cabinet ».")
r('P',25,"Le FEC de l'exercice passe, avant sa remise",A1,"Rien : la copie du FEC vient de la tenue au cabinet, pas du rattachement.","« Tenue par mon cabinet ».")
r('P',26,"FEC d'un dossier : il suit le tableau",A1,"Rien.","FEC de la tenue au cabinet ; le FEC à dix-huit champs de la société est à part (comptabilite.md).")
r('P',27,"« Recettes et dépenses » d'un dossier au régime de la déclaration contrôlée est un outil du cabinet",EC,"Ranger les lignes classées dans la société et ouvrir le même outil au déclaré, sous le partage de la banque ; sinon, l'éditeur le déclare outil interne du cabinet.","Travail de préparation chez le client, hors des deux sortes admises ; point à trancher.")
r('P',28,"Honoraires du cabinet",A2,"Rien.","Honoraires.")
r('P',29,"La facture d'honoraires est une facture ordinaire de cet établissement",A2,"Rien.","Honoraires.")
r('P',30,"Un cabinet qui prélève ses honoraires",A2,"Rien.","Honoraires.")
r('P',31,"chaque dossier a ses échéances fiscales et juridiques, nées à la création de chaque exercice",EC,"Faire naître les échéances dans la société cliente, une seule table, pour le cabinet lié comme pour le déclaré ; le lien ou la déclaration n'ouvre que l'accès.","Le déclaré ne les a pas : il les note à la main, et ses notes ne suivent pas au rattachement.")
r('P',32,"Chacune est « à faire », « faite »",EC,"Mêmes états et même montant pour les deux, sur la ligne d'échéance de la société.","États réservés au dossier du cabinet.")
r('P',33,"Passée sans dépôt, hors celle d'un dossier au lien terminé",EC,"Mettre l'échéance passée dans l'« À faire » du comptable des deux cas, « Bonjour » compris pour le déclaré.","Le déclaré n'a qu'un message sur la page « Impôts et taxes ».")
r('P',33,"celles d'un client lié se remettent à sa société",CP,"Retirer la remise : la société lit la ligne elle-même, avec le nom du cabinet comme auteur.","Copie entre dossier et société (échéance rangée deux fois), même hors rattachement.")
r('P',34,"Règles légales : liasse et déclaration de résultat",J,"Rien.","Règle de droit, la même pour les deux.")
r('P',36,"Ordre : les comptes arrêtés",A1,"Rien : la révision visée est une méthode du cabinet, l'attestation demande un signataire vérifié.","Attestation d'un cabinet vérifié.")
r('P',37,"« Remettre au client », par le chef de mission ou le signataire, copie dans la société chaque livrable",CP,"En « Tenue dans PILIQI », ne pas copier comptes annuels, liasse, FEC ni dépôt noté, qui sont déjà à la société : la remise ne fait que les marquer remis ; la copie ne reste que pour ce que le cabinet produit dans son dossier.","Ce qui est à la société doit être rangé une seule fois, même hors rattachement.")
r('P',37,"La plaquette est un PDF que composent",A1,"Rien.","Plaquette avec attestation, couverture et modèle du cabinet.")
r('P',38,"En « Tenue par mon cabinet », les comptes annuels et la liasse remis deviennent ceux de la société",A1,"Rien.","« Tenue par mon cabinet » et attestation.")
r('P',39,"le cabinet qui les dépose hors de PILIQI note dans le dossier",EC,"Le cabinet lié note le dépôt sur l'échéance de la société, comme le déclaré, sans note dans le dossier ni remise.","Le même geste est rangé à deux endroits.")
r('P',40,"Débours et frais d'une facture d'honoraires",A2,"Rien.","Honoraires.")
r('P',41,"Montants hors taxe des honoraires",A2,"Rien.","Honoraires.")
r('P',42,"Fin du lien et honoraires",A2,"Rien ; la partie sur le départ n'est pas relevée.","Honoraires.")

# --- Comptabilite
r('C',12,"PILIQI tient toute la comptabilité générale de la société, même sans cabinet lié",J,"Rien.","La fonction vaut avec ou sans comptable.")
r('C',13,"Tenue sans la fonction",J,"Rien.","Export ouvert au cabinet lié et au déclaré.")
r('C',14,"le FEC de la société se produit et se télécharge par le propriétaire ou par l'expert-comptable de la société",J,"Rien ; le FEC du dossier relève de la « Tenue par mon cabinet ».","Même droit pour les deux.")
r('C',15,"dans un cabinet d'expertise comptable, qui n'a ni cabinet lié ni expert-comptable déclaré",J,"Rien.","Comptabilité du cabinet lui-même.")
r('C',17,"« Tenue par mon cabinet », seulement avec « Votre comptable »",A1,"Rien.","« Tenue par mon cabinet ».")
r('C',18,"« Tenue hors de PILIQI par mon expert-comptable »",J,"Rien.","Ne distingue pas les deux comptables.")
r('C',19,"Tiennent la comptabilité d'un exercice « Tenue dans PILIQI »",J,"Rien.","Déclaré et cabinet lié au même rang.")
r('C',20,"L'expert-comptable de la société, déclaré ou cabinet lié, n'ouvre la comptabilité de la société",J,"Rien.","Mêmes accès exigés.")
r('C',21,"Dans le cabinet lié, depuis le dossier de ce client, ces gestes suivent les rôles du dossier",A2,"Rien ; le déclaré, seul, les a tous.","Rôles du dossier ; « sans signataire valable » tient au cabinet vérifié.")
r('C',23,"c'est la même page pour l'expert-comptable déclaré, dans l'espace de la société, et pour le cabinet lié",J,"Rien : la question qu'elle ouvre suit la table commune, relevée dans les échanges à la ligne 23.","Page identique.")
r('C',26,"Une écriture générée naît validée",CP,"Retirer « ou copiée » quand la CA3 sera rangée une seule fois dans la société : l'écriture naît à la CA3 notée ou acceptée.","Dépend de la copie de la CA3 (declaration-de-tva.md, ligne 28).")
r('C',27,"que son auteur modifie ou supprime et, celui d'un autre, qui peut le valider",A2,"Rien.","Seul l'assistant diffère, rôle du dossier.")
r('C',38,"Les écritures générées s'enregistrent quelle que soit la tenue de l'exercice",J,"Rien.","Ne distingue pas les deux comptables.")
r('C',39,"celui d'un dossier du cabinet le plan standard de son cabinet",A2,"Rien.","Plan standard, méthode du cabinet, pour la seule « Tenue par mon cabinet ».")
r('C',52,"déclaration de TVA notée ou copiée : son écriture de liquidation",CP,"Une seule CA3 dans la société : l'écriture se tire de la CA3 notée ou acceptée, sans « copiée ».","Dépend de la copie de la CA3.")
r('C',76,"en « Tenue par mon cabinet », le FEC remis par le cabinet se garde de même",A1,"Rien.","« Tenue par mon cabinet ».")

# --- Cloture, banque, tresorerie
r('K',16,"Les comptes annuels et la liasse préparés dans l'espace de la société, par le propriétaire ou l'expert-comptable déclaré",EC,"Dire « par qui tient la comptabilité, cabinet lié compris » : mêmes PDF sans bloc de signature.","La phrase oublie le cabinet lié, qui tient aussi la comptabilité de la société.")
r('K',16,"ne portent ni bloc de signature, ni attestation de présentation, ni visa",A1,"Rien : seule l'attestation d'un signataire vérifié s'ajoute pour le cabinet.","Attestation réservée à un cabinet vérifié.")
r('K',18,"il s'arrête quand un dépôt est noté, par le propriétaire, par l'expert-comptable déclaré ou par le cabinet lié",J,"Rien ici : le rangement du dépôt se corrige à la ligne 23 de ce fichier et à la ligne 39 de la production comptable.","Les deux comptables notent.")
r('K',20,"En « Tenue par mon cabinet », les comptes annuels et la liasse que le cabinet remet",A1,"Rien.","« Tenue par mon cabinet ».")
r('K',22,"au réel normal, par un partenaire EDI seulement",J,"Rien.","Aide sur la voie de dépôt.")
r('K',23,"dans le dossier d'un cabinet lié, le cabinet le note de même et le remet à la société",CP,"Le cabinet lié note sur la même ligne de la société que le déclaré ; retirer la remise.","Deux rangements et une copie pour le même geste.")
r('K',39,"Le partage « banque en lecture seule » ouvre ces relevés au cabinet lié et à l'expert-comptable déclaré",J,"Rien.","Même partage.")
r('K',47,"avec les contrôles du dossier d'un cabinet",A2,"Rien.","Cycles et visas : méthodes de révision du cabinet.")
r('K',51,"La page « Impôts et taxes » ne montre que les échéances notées par la société ou remises par le cabinet lié",EC,"La page montre les échéances de la société, une seule table, que le cabinet lié ou le déclaré tient.","Pour le cabinet ce sont des remises, pour le déclaré des notes.")
r('K',52,"L'expert-comptable déclaré l'ouvre aussi",EC,"Mêmes échéances, nées des régimes, mêmes états et mêmes gestes pour les deux (voir production, lignes 31 à 33).","Le déclaré note à la main ce que le cabinet reçoit tout prêt.")
r('K',53,"Elle montre aussi la dernière estimation de l'impôt sur les sociétés",EC,"Une seule table des estimations dans la société, écrite par le cabinet lié ou le déclaré, avec la même phrase et l'auteur ; retirer la remise (missions-du-cabinet.md, ligne 45).","Remise d'un côté, note de l'autre.")
r('K',54,"montre la ligne 32 de la CA3 que le cabinet lié a préparée",EC,"Montrer la ligne 32 de la CA3 préparée, par le cabinet lié ou le déclaré.","Le déclaré ne prépare pas la CA3 (declaration-de-tva.md, ligne 27).")
r('K',55,"il reste à la société à la fin d'un lien avec un cabinet",EC,"Écrire « à la fin d'un lien ou d'une déclaration ».","La fin de la déclaration n'est pas nommée.")
r('K',59,"la dernière désignation reste en vigueur à la fin d'un lien avec un cabinet",EC,"Écrire « à la fin d'un lien ou d'une déclaration ».","La fin de la déclaration n'est pas nommée.")

# --- Micro
r('M',29,"« Votre comptable » la partage avec votre comptable",J,"Rien.","Message valable pour les deux.")

# --- Charges
r('H',12,"une page « Charges » dans l'espace de la société, que l'expert-comptable déclaré y ouvre aussi",J,"Rien.","Même écran, mêmes données.")
r('H',17,"Le propriétaire ne valide que quand aucun comptable ne valide les charges",A1,"Rien : la condition du signataire valable tient au cabinet vérifié.","Signataire vérifié d'un cabinet.")
r('H',19,"Le cabinet lié et l'expert-comptable déclaré ont par défaut",J,"Rien.","Mêmes droits.")
r('H',20,"Dans le cabinet lié, les membres de l'équipe du dossier",A2,"Rien.","Rôles du dossier.")
r('H',21,"le cabinet lié et l'expert-comptable déclaré compris quand le client les leur ouvre tous",J,"Rien.","Même règle.")
r('H',31,"ou le comptable qui valide ses charges",J,"Rien.","Ne distingue pas les deux comptables.")
r('H',51,"l'expert-comptable déclaré n'en a pas dans la société qu'il suit",J,"Rien.","Ni le cabinet ni le déclaré n'ont de véhicule chez le client.")
r('H',56,"pour l'expert-comptable déclaré, en tête de la page des charges de l'espace de la société",J,"Rien ; « Bonjour » le montre aussi (cabinets.md, ligne 80). La colonne par client reste au cabinet.","Même « À faire », à la place de chacun.")
r('H',57,"« N charges renvoyées par votre comptable »",J,"Rien.","Même message.")
r('H',60,"Propositions, que le comptable corrige toujours",J,"Rien.","Les deux comptables.")
r('H',85,"le comptable qui la voit",J,"Rien.","Même condition.")
r('H',94,"sauf un cabinet lié qui n'est pas actif ou sans signataire valable",A1,"Rien.","État et signataire du cabinet vérifié.")

# --- Prorata et credit
r('R',20,"dans l'espace de la société ou le dossier du client",J,"Rien.","Place de chacun.")
r('R',22,"Régularisation annuelle à faire par votre comptable",J,"Rien.","Valable pour les deux.")
r('R',33,"une CA3 déjà déposée, notée ou copiée ne change jamais",CP,"Une seule CA3 dans la société : retirer « copiée » et « une copie qui remplace une note » ; la préparation vaut pour le cabinet lié et le déclaré.","Dépend de la copie de la CA3.")
r('R',34,"la CA3 que prépare le cabinet lié refuse une ligne 26 sous ce seuil",EC,"Refuser de même dans la CA3 préparée par le déclaré.","Préparation réservée au cabinet lié ; « copiée » dépend aussi de la copie de la CA3.")
r('R',42,"dans le cabinet lié, son propriétaire et, dans l'équipe du dossier de ce client",J,"Rien ; les rôles sont ceux du cabinet, le déclaré a le même droit.","Même droit.")
r('R',43,"Le comptable le confirme ou le corrige",J,"Rien.","Les deux comptables.")
r('R',44,"Quand la comptabilité du cabinet lié a la déclaration d'avant l'arrivée",EC,"Comparer dès que la comptabilité, de la société ou du dossier, a cette déclaration, et montrer l'écart au comptable des deux cas.","Le déclaré, qui tient la comptabilité de la société, n'a pas ce contrôle.")
r('R',45,"« à vérifier par votre comptable »",J,"Rien.","Les deux comptables.")
r('R',49,"la société et son comptable complètent le reste",J,"Rien.","Les deux comptables.")

# --- Declaration de TVA
r('D',15,"que l'expert-comptable déclaré ouvre dans l'espace de la société",J,"Rien.","Même message, à la place de chacun.")
r('D',16,"à un comptable à qui il manque un établissement",J,"Rien.","Les deux comptables.")
r('D',17,"ou de son comptable",J,"Rien.","Formulation neutre.")
r('D',20,"pour l'expert-comptable déclaré, en haut de la page TVA",J,"Rien.","Même « À faire ».")
r('D',22,"préparer, envoyer pour accord, transmettre : le cabinet",EC,"Ouvrir « préparer » et « envoyer pour accord » au déclaré sur la page « TVA », comme au cabinet dans l'onglet du dossier.","La préparation ne demande pas de cabinet vérifié.")
r('D',22,"transmettre : le cabinet ; donner son accord : la société",A1,"Rien pour la télétransmission.","Télétransmission sous mandat d'un signataire vérifié.")
r('D',23,"Un comptable, cabinet lié dans le dossier de son client ou expert-comptable déclaré",J,"Rien.","Mêmes conditions.")
r('D',24,"avec un cabinet lié, aussi la CA3 de la période",EC,"Montrer la CA3 de la période, ses lignes et ses étapes avec un comptable lié ou déclaré (sans l'étape de télétransmission pour le déclaré).","Le déclaré n'a ni CA3 préparée ni lignes expliquées.")
r('D',27,"Le cabinet lié prépare la CA3 de la société dans le dossier",EC,"Dire « l'expert-comptable de la société, cabinet lié ou déclaré, prépare la CA3 », rangée dans la société ; le déclaré la dépose hors de PILIQI puis la note.","cabinets.md, lignes 15 et 16, ne réserve au cabinet que la télétransmission.")
r('D',27,"elle se télétransmet après cet accord, au titre du mandat du signataire",A1,"Rien.","Télétransmission sous mandat d'un signataire vérifié.")
r('D',28,"PILIQI copie dans la société la CA3 que le cabinet lié a télétransmise",CP,"Ranger la CA3 une seule fois dans la société (préparation, circuit, accusé) ; le cabinet la lit par son lien, aucune copie.","Copie qui ne vient pas du rattachement, mais contraire à « rangé une seule fois » ; point à trancher avec l'éditeur.")
r('D',29,"La télétransmission passe par le partenaire EDI de PILIQI",A1,"Rien.","Télétransmission.")
r('D',30,"par la voie du cabinet ou de la société",J,"Rien.","Dépôt hors de PILIQI pour les deux.")
r('D',31,"Elle se refuse tant que la lettre de mission du dossier n'est pas signée",A1,"Rien : le refus porte sur la télétransmission.","Mandat du signataire.")
r('D',32,"Le cabinet ne prépare pas la CA3 d'un client lié dont il ne voit pas la TVA",EC,"Même garde pour la préparation par le déclaré.","Suit l'ouverture de la préparation (ligne 27).")
r('D',33,"Circuit : à préparer, préparée",EC,"Même circuit pour les deux ; pour le déclaré, après l'accord, « déposée hors de PILIQI » par la note.","Circuit réservé au cabinet lié.")
r('D',36,"Seul le propriétaire donne l'accord de la société sur une CA3 préparée par le cabinet lié",EC,"Le propriétaire donne aussi son accord, ou pose une question, sur la CA3 préparée par le déclaré.","Suit l'ouverture de la préparation (ligne 27).")
r('D',36,"le chef de mission la télétransmet dès l'accord",A1,"Rien : la télétransmission reste au cabinet.","Télétransmission.")
r('D',37,"Dans un dossier sans chef de mission, le signataire",A2,"Rien.","Rôles du dossier.")
r('D',38,"Une CA3 préparée fige ses montants",EC,"Dire « le comptable la recalcule » : même règle pour la CA3 préparée par le déclaré.","Suit l'ouverture de la préparation.")
r('D',40,"Une CA3 dont le partenaire EDI ou la DGFiP rejette la transmission",A1,"Rien.","Télétransmission.")
r('D',42,"Après cette date, la correction d'une CA3 déposée est une rectificative",A1,"Rien pour le circuit télétransmis ; le déclaré corrige par une nouvelle note.","Télétransmission.")
r('D',43,"la copie de la période dans la société devient celle-ci",CP,"La CA3 acceptée de la période est la ligne de la société elle-même ; les précédentes restent, « Remplacée ».","Dépend de la copie de la ligne 28.")
r('D',46,"le cabinet ne paie aucune dette de son client",A1,"Rien.","Télérèglement joint à une CA3 télétransmise.")
r('D',47,"jamais en entier par le cabinet lié ni par l'expert-comptable déclaré",J,"Rien.","Même masque de l'IBAN.")
r('D',47,"ils ne sont pas un réglage fiscal commun et n'entrent pas dans sa note au dossier",EC,"Signaler le changement de la même façon aux deux comptables, dans le fil commun et l'« À faire ».","cabinets.md, ligne 67, met le message dans le fil du dossier pour le cabinet, et dans le seul « À faire » pour le déclaré.")
r('D',52,"une société sans cabinet lié qui a « TVA en temps réel »",EC,"Permettre la note d'une CA3 déposée hors de PILIQI avec un cabinet lié aussi (rôles qui préparent la TVA).","Noter ne demande aucun cabinet vérifié ; point à trancher.")
r('D',53,"Seuls le propriétaire et l'expert-comptable déclaré qui voit la TVA de la société la notent",EC,"Ajouter le cabinet lié : après le rattachement, il doit pouvoir corriger par une nouvelle note la CA3 notée par le déclaré.","Après le rattachement, personne au cabinet ne peut corriger ces notes ; point à trancher.")
r('D',55,"comme une CA3 notée et même avec un cabinet lié",J,"Rien.","Suspension, sans différence entre comptables.")
r('D',66,"le total des lignes de l'annexe 3310 A que le cabinet saisit lui-même",EC,"Dire « que le comptable saisit » : cabinet lié ou déclaré.","Suit l'ouverture de la préparation.")
r('D',74,"la CA3 que prépare le cabinet lié reprend aussi les écritures de ces ventes",EC,"La CA3 préparée par l'un ou l'autre comptable reprend ces écritures, saisies et lettrées dans la comptabilité de la société ou du dossier.","Les écritures du déclaré ne sont reprises nulle part.")

# --- TVA exigible
r('T',30,"le lettrage du cabinet ne sert qu'aux ventes faites hors de PILIQI",EC,"Dire « le lettrage de qui tient la comptabilité ».","Le lettrage du déclaré, dans la société, n'est pas nommé.")
r('T',70,"ni dans une période qui a une CA3 déposée, notée ou copiée du cabinet lié",CP,"Dire « déposée ou notée » une fois la CA3 rangée une seule fois dans la société.","Dépend de la copie de la CA3.")
r('T',87,"la dernière CA12 se traite dans la comptabilité de la société ou du cabinet",J,"Rien.","Place de la comptabilité.")

# --- Achats et stock
r('A',33,"des établissements ouverts au comptable",J,"Rien.","Les deux comptables.")
r('A',68,"et un cabinet lié ne l'a jamais",EC,"Écrire « ni un cabinet lié ni l'expert-comptable de la société ne l'ont jamais ».","Seul le cabinet lié est nommé (cabinets.md, lignes 60 et 61, refuse les deux).")
r('A',72,"jamais par un compte d'un cabinet ni par un expert-comptable de la société",J,"Rien.","Même refus.")
r('A',75,"jamais un compte d'un cabinet ni un expert-comptable déclaré",J,"Rien.","Même refus.")
r('A',87,"le cabinet lié et l'expert-comptable déclaré le lisent",J,"Rien.","Même lecture.")
r('A',88,"le comptable la fixe, par une écriture de la comptabilité",J,"Rien.","Les deux comptables.")
r('A',95,"le cabinet lié et l'expert-comptable déclaré la lisant",J,"Rien.","Même lecture.")

# --- Livre de police
r('L',22,"jamais l'observateur, le cabinet lié ni l'expert-comptable déclaré",J,"Rien.","Même refus.")
r('L',75,"vérifiez son régime avec votre comptable",J,"Rien.","Message neutre.")
r('L',83,"il se lit avec elle par le cabinet lié et l'expert-comptable déclaré",J,"Rien.","Même lecture.")

# --- Facture electronique
r('X',28,"il ne lit les factures d'un client lié que par ce que le lien lui ouvre",J,"Rien ; le déclaré lit de même par ce que sa déclaration lui ouvre.","Décision de l'éditeur sur la réception par le cabinet.")
r('X',45,"le comptable confirme ou corrige la charge",J,"Rien.","Les deux comptables.")
r('X',48,"La facture d'honoraires du cabinet lié suit le même circuit",A2,"Rien.","Honoraires du cabinet inscrit.")
r('X',63,"le lettrage du cabinet ne sert qu'aux ventes faites hors de PILIQI",EC,"Dire « la CA3 du comptable » et « le lettrage de qui tient la comptabilité ».","Le déclaré n'est pas nommé.")

# --- controle et ecriture
SORTES = {J, CP, TP, A1, A2, EC}
out = [['fichier','ligne','extrait','sorte','ce qui doit changer pour que tout soit pareil','raison']]
ordre = list(F.values())
cache = {}
for f, n, debut, sorte, change, raison in sorted(rows, key=lambda x: (ordre.index(x[0]), x[1])):
    lignes = cache.setdefault(f, (R/f).read_text(encoding='utf-8').split('\n'))
    ligne = lignes[n-1]
    assert ligne.count(debut) >= 1, (f, n, debut)
    extrait = ligne[ligne.index(debut):][:300]
    assert extrait in ligne and len(extrait) <= 300 and sorte in SORTES
    champs = [f, str(n), extrait, sorte, change, raison]
    assert sorte not in (J, A1, A2) or change.startswith('Rien'), (f, n, change)
    assert all('\t' not in c and '\n' not in c for c in champs), (f, n)
    out.append(champs)
OUT.write_text(''.join('\t'.join(c) + '\n' for c in out), encoding='utf-8')
from collections import Counter
print(len(out)-1, Counter(c[3] for c in out[1:]))
for f in ordre:
    print(f, Counter(c[3] for c in out[1:] if c[0]==f))
