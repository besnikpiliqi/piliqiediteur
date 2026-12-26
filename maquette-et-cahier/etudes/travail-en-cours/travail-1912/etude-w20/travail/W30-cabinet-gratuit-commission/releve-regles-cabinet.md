# W30 · Cabinet gratuit et clients liés : relevé des règles du cabinet

Relevé des lignes des règles que touchent trois sujets : la fin du dossier non lié, la facturation des honoraires réservée aux clients liés, et la gratuité du cabinet, sans condition et sans limite. Aucun texte final n'y est écrit : chaque entrée dit ce qui doit changer.

## Décision et sens retenu

- Décision de l'éditeur (`../W28-abonnement/decision-editeur-23-12-gratuit-et-commission.md`, dernières sections, 23/12 et 24/12) :
  - tout PILIQI est gratuit pour un cabinet, sans condition ;
  - le cabinet ne travaille (dossiers, production, échanges) et ne facture ses honoraires dans PILIQI qu'avec ses clients liés ; un client hors de PILIQI n'y a rien : ni dossier, ni fiche client, ni facture ;
  - le prélèvement des honoraires se fait hors de PILIQI, qui note seulement le paiement ; un paiement par lien Stripe porte la commission de 0,20 € HT (relevé à part) ;
  - membres et place du cabinet sans limite : aucun envoi du cabinet ne se refuse faute de place, aucune alerte de place ne part pour lui, sa page d'abonnement garde « [x] utilisés », sans barre ;
  - 24/12 : chaque document que le cabinet dépose chez un client compte dans la place de ce client, sans jamais se refuser ; la place du client peut passer 100 % ; ce sont alors les dépôts du client qui se refusent ; ses alertes comptent ces dépôts ; l'expert-comptable déclaré suit la même règle (décision de Claude, option recommandée).
- Options a de Claude appliquées (`critique-du-releve.md`, Q8 à Q12 ; `decisions-de-claude.md`) :
  - Q8 : aucun dossier avant l'acceptation ; fenêtre « Inviter un client » (SIREN et adresse e-mail) ; invitation ouverte visible dans la liste des invitations ; dossier né à l'acceptation ; vigilance du premier contact faite hors de PILIQI, puis déposée dans le dossier ; lettre signée dans « Mon cabinet » ; le dépôt d'une lettre signée hors de PILIQI se retire ; rien ne lit les sociétés inscrites avant « Inviter » ;
  - Q9 : à la fin du lien, dossier « au lien terminé », en lecture seule, gardé dix ans ; factures d'honoraires déjà émises corrigeables par avoir, payables (paiement noté, lien Stripe) et relançables ; aucune nouvelle ;
  - Q10 : le foyer fiscal d'un dirigeant est gardé, rattaché au dossier d'un client lié, et suit son lien ;
  - Q11 : « déjà sur PILIQI » veut dire un lien actif par « Votre comptable » ; un client suspendu ou en impayé suit les règles de suspension ; la résiliation ou le retrait de « Votre comptable » finissent le lien ;
  - Q12 : les conditions générales disent que l'accès du cabinet est gratuit ; P10 : un client lié sans « Comptabilité » reste comme aujourd'hui.
- Questions d'argent P1 à P8 acceptées par l'éditeur le 24/12 (`decisions-de-claude.md`) : la commission est retenue par Stripe sur chaque paiement et facturée chaque mois, déjà réglée, sans impayé ni relance, cabinet compris. Elles s'écrivent avec le relevé de la commission ; ce relevé-ci n'en garde que l'effet sur le cabinet (C2, C10, C14, C32, C34, D13, D14, PO11).
- Lot W29 (le propriétaire vend et facture d'office, case « Je vends moi-même ici » / « Je facture moi-même ici » retirée) : chaque entrée dit si sa ligne est commune avec W29 ; tableau d'ensemble plus bas.
- `developpement.md`, l. 18 : aucune donnée réelle n'existe ; aucune migration de l'état « non lié » n'est à prévoir.

## Méthode

- Numéros de ligne au commit `3ca2e9b3` du dépôt, sans changement local.
- Fichiers relus : `CLAUDE.md`, `.claude/feuille-de-route.md` et `.claude/rules/*.md` (hors `laravel-boost/`) ; les fichiers du cabinet en entier, les autres par recherche des mots du sujet (« non lié », « liés ou non », « dossier », « foyer », « honoraires », « fiche client », « page dédiée », « abonnement à part », « fin du lien », « refus de la mission », « particulier », « signée hors de PILIQI », « Nouveau client », « nouveau dossier », etc.).
- Chaque texte cité l'est mot pour mot, copié de la ligne par un script qui a vérifié chaque citation contre le fichier : une ligne de 720 caractères au plus est citée en entier (« Ligne entière ») ; une ligne plus longue n'est citée que par ses passages touchés (« Passage touché »), sa longueur donnée. L'indentation de la ligne n'est pas reprise.
- Tailles : `LC_ALL=C.UTF-8 wc -m`, au même commit ; la limite d'un fichier de règles est de 40 000 caractères.
- Nature : « à changer », « à compléter » et « à retirer » changent le texte ; « ricochet (peut rester) » est une ligne relue que le sujet touche, à revoir en écrivant, dont le texte peut rester.
- Ce relevé remplace, pour les lignes du cabinet, l'ancien `releve-regles.md` de ce dossier, écrit sur la lecture « gratuité sous condition d'invitation », qui ne vaut plus : chaque entrée dit l'ancienne entrée qu'elle remplace ; les entrées de la commission et du paiement par lien restent à l'autre relevé.

## Comptes

- Lignes relevées (touchées) : 102, dans 28 fichiers ; plus 34 lignes vérifiées et laissées (section D).
- Par sujet : A 55 ; B 13 ; C 34.
- Par nature : à changer 59 ; à compléter 14 ; à retirer 7 ; ricochet (peut rester) 22.
- Lignes communes avec W29 : 9 changées par W29 ; 1 relevée par W29 sans changement ; 12 vérifiées et laissées par W29.
- Règles nouvelles sans ligne existante : 10 (N1 à N10). Points ouverts : 15 (PO1 à PO15), dont 4 bloquants.

## A. Fin du dossier non lié, naissance du dossier, fin du lien et foyer fiscal

### A1 · `.claude/rules/cabinets.md:26` · à changer

- Taille du fichier : 39 471 caractères.
- Ligne entière :

> - La fiche client de son établissement se crée depuis la lettre de mission du dossier, avec l'identité du client (dénomination, SIREN, adresse) lue dans le dossier et, pour un client lié, dans son identité légale, ou se tape pour un client qui n'est pas sur PILIQI. Dans un établissement du cabinet, « Nouveau client » propose d'abord « Depuis un dossier », la saisie à la main restant possible (décision de Claude, option recommandée).

- Passages touchés :

> ou se tape pour un client qui n'est pas sur PILIQI

> la saisie à la main restant possible

- Pourquoi : Un client hors de PILIQI n'a ni dossier ni fiche client ; la fiche client d'un établissement du cabinet ne naît plus que du dossier d'un client lié.
- À changer : Retirer la fiche tapée et la saisie à la main ; « Nouveau client » d'un établissement du cabinet ne propose que « Depuis un dossier », dossiers liés seulement, sous la garde « client lié » (règle nouvelle N3). Le changement raccourcit la ligne, dans le fichier le plus plein.
- Ligne commune avec W29 : non pour le texte : W29 l'a vérifiée et laissée.

### A2 · `.claude/rules/cabinets.md:30` · ricochet (peut rester)

- Taille du fichier : 39 471 caractères.
- Ligne entière :

> - Après l'inscription, le propriétaire du cabinet arrive dans l'espace du cabinet, sur une liste d'étapes (saisir le code du courrier, faire vérifier l'inscription à l'Ordre, créer ses membres et déclarer ses experts-comptables, inviter ses clients, composer l'équipe de chaque dossier) ; l'étape des experts-comptables reste tant qu'aucune qualité d'expert-comptable inscrit ou de salarié autorisé n'est vérifiée.

- Passage touché :

> inviter ses clients, composer l'équipe de chaque dossier

- Pourquoi : Liste d'étapes du cabinet après l'inscription : l'équipe ne se compose plus que sur un dossier né d'un lien accepté.
- À changer : Rien d'obligé : « inviter ses clients » ouvre la fenêtre « Inviter un client » (N2) et « composer l'équipe de chaque dossier » vise les dossiers nés des liens.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace B27 (l'ancien sens « inviter, condition de la gratuité » tombe).

### A3 · `.claude/rules/cabinets.md:31` · à changer

- Taille du fichier : 39 471 caractères.
- Ligne entière :

> - Un cabinet validé crée et travaille ses dossiers non liés avant sa vérification ; tant qu'il n'est pas validé, contrôlé 69.20Y ou 69.20Z, vérifié à l'Ordre et actif, il n'invite, ne lie ni ne lit aucun client, et son propriétaire peut seulement mettre fin à ses liens et retirer ses invitations et demandes de lien encore ouvertes. Suspendu ou fermé, il suit aussi les règles de la suspension et de la fermeture d'une société.

- Passage touché :

> Un cabinet validé crée et travaille ses dossiers non liés avant sa vérification

- Pourquoi : Le dossier non lié disparaît ; avant sa vérification, un cabinet n'invite ni ne lie personne : il n'a donc aucun dossier ni aucun client à facturer.
- À changer : Remplacer la première phrase : avant sa vérification, un cabinet validé ne tient que son équipe, ses méthodes et ses modèles (et sa propre société) ; changer aussi le titre que cite la l. 35 (« Un cabinet validé crée et travaille »).
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace C35.

### A4 · `.claude/rules/cabinets.md:35` · à changer

- Taille du fichier : 39 471 caractères.
- Ligne de 1 042 caractères ; passages touchés, mot pour mot :

> (ci-dessus, « Un cabinet validé crée et travaille »)

> « Un cabinet d'expertise comptable a son abonnement à part »

> Un lien est actif de sa naissance

- Pourquoi : Deux renvois visent des titres qui changent (l. 31, et abonnements-formules.md, l. 27) ; la définition du lien actif est la place naturelle de Q11 (« client lié » : lien actif par « Votre comptable »).
- À changer : Mettre les deux renvois à jour ; renvoyer à la définition de « client lié » (Q11, N5), écrite dans un fichier qui a de la place ; « cabinet actif » ne dépend d'aucune condition d'abonnement.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace B28.

### A5 · `.claude/rules/cabinets.md:39` · à changer

- Taille du fichier : 39 471 caractères.
- Ligne entière :

> - L'espace du cabinet est un panneau à lui, distinct de l'espace d'administration d'une société et du panneau d'un établissement, le sien compris : ses dossiers, liés ou non, avec leur production et, pour un client lié, ses pièces dans « Ventes et achats » ; un tableau de bord qui réunit ses clients liés dans la limite de ce que chacun autorise ; son équipe ; ses invitations et ses liens. Il n'ouvre jamais un établissement d'un client.

- Passage touché :

> ses dossiers, liés ou non, avec leur production et, pour un client lié, ses pièces dans « Ventes et achats »

- Pourquoi : Plus de dossier non lié : un dossier est lié ou au lien terminé.
- À changer : Retirer « liés ou non » ; « pour un client lié » reste juste pour les pièces, qui ne se lisent que le lien actif.
- Ligne commune avec W29 : non.

### A6 · `.claude/rules/cabinets.md:44` · à changer

- Taille du fichier : 39 471 caractères.
- Ligne entière :

> - Il invite depuis le dossier du client, uniquement par son SIREN et l'adresse e-mail à laquelle part le lien, en redonnant son mot de passe ; l'e-mail nomme le cabinet qui invite, et la personne qui reçoit le lien accepte ou refuse. Un cabinet a au plus une invitation ouverte par SIREN, sans aucune unicité dans tout le logiciel.

- Passage touché :

> Il invite depuis le dossier du client, uniquement par son SIREN et l'adresse e-mail à laquelle part le lien

- Pourquoi : Q8 a : aucun dossier avant l'acceptation ; l'invitation part d'une fenêtre « Inviter un client ».
- À changer : Inviter depuis la fenêtre « Inviter un client » (SIREN et adresse e-mail seulement, mot de passe redemandé), sans dossier ; l'invitation ouverte se lit dans la liste des invitations (N2).
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace C36.

### A7 · `.claude/rules/cabinets.md:51` · à changer

- Taille du fichier : 39 471 caractères.
- Ligne de 757 caractères ; passage touché, mot pour mot :

> L'e-mail et le téléphone que le cabinet a saisis dans son dossier ne remplissent que ce que ces registres ne donnent pas

- Pourquoi : Il n'existe plus de dossier avant l'acceptation : l'e-mail et le téléphone n'ont plus cette source.
- À changer : L'e-mail vient de l'adresse de l'invitation ; le téléphone se retire ou entre dans la fenêtre « Inviter un client » (point ouvert PO7). Même changement à isolation-et-lectures.md, l. 72 (A38).
- Ligne commune avec W29 : non.

### A8 · `.claude/rules/cabinets.md:52` · ricochet (peut rester)

- Taille du fichier : 39 471 caractères.
- Ligne de 2 724 caractères ; passages touchés, mot pour mot :

> Avec « Votre comptable », le lien naît dans la même transaction.

> Sans elle, la société est validée sans lien : l'invitation passe « En attente »

- Pourquoi : Le dossier naît dans la transaction où naît le lien (N1), jamais à la validation sans lien : une invitation « En attente » n'a pas de dossier.
- À changer : Rien ici si equipe-du-cabinet.md, l. 61 (A16) dit la naissance du dossier ; sinon un renvoi court (ligne de 2 845 caractères, dans le fichier le plus plein).
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace C37.

### A9 · `.claude/rules/cabinets.md:69` · ricochet (peut rester)

- Taille du fichier : 39 471 caractères.
- Ligne entière :

> - La confirmation de la fin, des deux côtés, et celle qui lie ou déclare un autre cabinet disent ce que chacun garde : le cabinet quitté perd tout accès aussitôt et garde ses propres travaux ; la société garde ses pièces, sa comptabilité tenue dans PILIQI, les livrables remis et les CA3 déposées pour elle (voir « Équipe et dossiers du cabinet ») (décision de Claude).

- Passage touché :

> le cabinet quitté perd tout accès aussitôt et garde ses propres travaux

- Pourquoi : Q9 a : « ses propres travaux » est le dossier au lien terminé, en lecture seule, gardé dix ans.
- À changer : Peut rester ; la lecture seule s'écrit à equipe-du-cabinet.md, l. 72 (A20).
- Ligne commune avec W29 : non.

### A10 · `.claude/rules/cabinets.md:71` · à compléter

- Taille du fichier : 39 471 caractères.
- Ligne entière :

> - Aucun geste de PILIQI ne lie un accès, une remise, une copie ni la fin d'un lien au paiement des honoraires : une facture d'honoraires impayée se relance comme toute facture, dans l'établissement du cabinet ; la rétention de ses travaux faute de paiement, que le cabinet ne peut envisager qu'après en avoir informé le président du conseil régional de l'ordre (décret n° 2012-432, art. 168), se règle hors de PILIQI (décision de Claude).

- Passage touché :

> une facture d'honoraires impayée se relance comme toute facture, dans l'établissement du cabinet

- Pourquoi : Q9 a : après la fin du lien, les factures d'honoraires déjà émises restent corrigeables par avoir, payables et relançables, et aucune nouvelle ne s'émet.
- À changer : Dire que la relance vaut aussi après la fin du lien ; l'interdit de toute nouvelle facture s'écrit avec N4, de préférence hors de cabinets.md (production-comptable-du-cabinet.md).
- Ligne commune avec W29 : non pour le texte : W29 l'a vérifiée et laissée.

### A11 · `.claude/rules/equipe-du-cabinet.md:16` · à changer

- Taille du fichier : 25 283 caractères.
- Ligne entière :

> - Le propriétaire seul crée, suspend, réactive, retire et réintègre les comptes des membres du cabinet et leur redonne l'accès, selon les règles des comptes de PILIQI (identifiant de 8 chiffres ; le membre choisit toujours son mot de passe en sa présence, sur l'écran du propriétaire, à la création de son compte ou quand celui-ci lui redonne l'accès, et n'ouvre jamais son compte avec son identifiant). Il déclare la qualité de chacun, donne et retire tous les rôles, crée les dossiers et compose l'équipe de chacun ; aucun rôle ne donne de rôle.

- Passage touché :

> crée les dossiers et compose l'équipe de chacun

- Pourquoi : Le propriétaire ne crée plus de dossier : chaque dossier naît d'un lien.
- À changer : Le propriétaire compose l'équipe de chaque dossier né d'un lien ; il ne le crée plus.
- Ligne commune avec W29 : non.

### A12 · `.claude/rules/equipe-du-cabinet.md:24` · ricochet (peut rester)

- Taille du fichier : 25 283 caractères.
- Ligne entière :

> - Responsable du dispositif anti-blanchiment, seul rôle donné au niveau du cabinet : un à la fois, désigné par le propriétaire parmi les membres du cabinet actifs ; tant que personne n'est désigné, c'est le propriétaire. Il lit, de tous les dossiers, la fiche (dénomination, SIREN, état du lien, signataire) et la vigilance (registre, niveaux de risque, revues échues), et rien d'autre de ces dossiers (décision de Claude, option recommandée).

- Passage touché :

> la fiche (dénomination, SIREN, état du lien, signataire)

- Pourquoi : Les états du dossier se réduisent à « lié » et « au lien terminé ».
- À changer : Peut rester.
- Ligne commune avec W29 : non.

### A13 · `.claude/rules/equipe-du-cabinet.md:30` · à compléter

- Taille du fichier : 25 283 caractères.
- Ligne de 1 170 caractères ; passage touché, mot pour mot :

> décision d'accepter ou de garder la mission ; la lettre de mission ne se signe qu'une fois l'identification et le niveau de risque enregistrés

- Pourquoi : Q8 a : la vigilance du premier contact et la décision d'accepter la mission se font hors de PILIQI, avant l'invitation, puis se déposent dans le dossier né du lien.
- À changer : Dire que l'identification, le niveau de risque et la décision d'accepter faits avant l'invitation s'enregistrent dans le dossier né du lien, avant la signature de la lettre ; l'ordre « vigilance, puis signature » reste.
- Ligne commune avec W29 : non.

### A14 · `.claude/rules/equipe-du-cabinet.md:59` · à changer

- Taille du fichier : 25 283 caractères.
- Ligne entière :

> - Dossiers du cabinet : un cabinet tient ses dossiers par SIREN, liés ou non, et, à part, le foyer fiscal d'un dirigeant, avec sa propre équipe ; seul le propriétaire crée un dossier. Le SIREN d'un dossier est unique dans le cabinet seulement, jamais dans tout le logiciel. Aucun dossier ne se crée au SIREN du cabinet lui-même, dont la comptabilité se tient dans l'espace de sa société (voir « Comptabilité de la société ») (décision de Claude, option recommandée).

- Passage touché :

> un cabinet tient ses dossiers par SIREN, liés ou non, et, à part, le foyer fiscal d'un dirigeant, avec sa propre équipe ; seul le propriétaire crée un dossier.

- Pourquoi : Plus de dossier non lié, plus de création à la main ; Q10 a : le foyer fiscal se rattache au dossier d'un client lié.
- À changer : Dossiers par SIREN nés des liens, liés ou au lien terminé ; retirer « seul le propriétaire crée un dossier » ; foyer fiscal rattaché au dossier d'un client lié (N6) ; l'unicité du SIREN dans le cabinet et le refus du SIREN du cabinet lui-même restent.
- Ligne commune avec W29 : non.

### A15 · `.claude/rules/equipe-du-cabinet.md:60` · à retirer

- Taille du fichier : 25 283 caractères.
- Ligne entière :

> - Créer un dossier ne lit jamais les sociétés inscrites : le dossier naît non lié et ne contient que ce que le cabinet saisit. Seul le geste « Inviter sur PILIQI » apprend que le SIREN est inscrit, l'invitation devenant alors une demande de rattachement ; pour le SIREN d'une société inscrite comme cabinet, l'invitation reçoit le refus « Ce SIREN ne peut pas être invité par votre cabinet. » et le dossier reste non lié.

- Pourquoi : « Créer un dossier » n'existe plus ; seul reste vrai que rien ne lit les sociétés inscrites avant le geste « Inviter ».
- À changer : Retirer la ligne ; garder, dans la règle de la fenêtre « Inviter un client » (N2), le refus d'inviter le SIREN d'un cabinet et le fait que seul ce geste apprend qu'un SIREN est inscrit.
- Ligne commune avec W29 : non.

### A16 · `.claude/rules/equipe-du-cabinet.md:61` · à changer

- Taille du fichier : 25 283 caractères.
- Ligne entière :

> - Un dossier est non lié, en invitation, lié ou au lien terminé. L'acceptation d'un lien et le rattachement d'une déclaration créent le dossier de ce SIREN, ou relient celui qui existe, sans équipe ; le propriétaire la compose.

- Pourquoi : Q8 a et Q9 a : deux états seulement, et le dossier naît à l'acceptation.
- À changer : États : « lié » et « au lien terminé » ; l'acceptation d'un lien et le rattachement d'une déclaration créent le dossier, ou relient le dossier au lien terminé du même SIREN (A50) ; c'est ici que s'écrit N1.
- Ligne commune avec W29 : non.

### A17 · `.claude/rules/equipe-du-cabinet.md:63` · à changer

- Taille du fichier : 25 283 caractères.
- Ligne entière :

> - Chaque dossier porte un établissement de facturation du cabinet, choisi par le propriétaire à la création du dossier, proposé d'office quand le cabinet n'en a qu'un, et que lui seul change ; la fiche client et chaque facture d'honoraires du dossier se font dans cet établissement ; un changement vaut pour les factures suivantes, jamais pour une facture émise, et n'ouvre à aucun membre, à ce seul titre, la caisse ni les documents de cet établissement (décision de Claude, option recommandée).

- Passage touché :

> choisi par le propriétaire à la création du dossier, proposé d'office quand le cabinet n'en a qu'un

- Pourquoi : Plus de « création du dossier » par le propriétaire : il faut dire quand et par qui se choisit l'établissement de facturation d'un dossier né d'un lien.
- À changer : Dire le moment du choix (fenêtre « Inviter un client », ou d'office à la naissance du dossier, changeable ensuite) et ce qui se passe tant qu'il manque (point ouvert bloquant PO2).
- Ligne commune avec W29 : oui : W29 l'a relevée, sans la changer dans sa proposition.

### A18 · `.claude/rules/equipe-du-cabinet.md:66` · ricochet (peut rester)

- Taille du fichier : 25 283 caractères.
- Ligne entière :

> - La lettre de mission d'un nouveau dossier porte, l'une ou l'autre exigée avant sa signature et inscrite au journal du dossier, la case « Ce client avait un autre expert-comptable : je l'ai informé de ma mission » ou « Ce client n'avait pas d'autre expert-comptable » (décret n° 2012-432, art. 163) (décision de Claude).

- Passage touché :

> La lettre de mission d'un nouveau dossier porte

- Pourquoi : « Nouveau dossier » veut dire désormais le dossier né d'un lien.
- À changer : Peut rester ; la case de l'article 163 reste exigée avant la signature.
- Ligne commune avec W29 : non.

### A19 · `.claude/rules/equipe-du-cabinet.md:69` · à retirer

- Taille du fichier : 25 283 caractères.
- Ligne entière :

> - Le signataire signe d'abord, avec la double authentification redemandée, une fois enregistrés l'identification du client, son niveau de risque et la case de l'article 163 ; puis seul le propriétaire du client la signe, dans « Mon cabinet », avec la double authentification, son nom et sa qualité (président, gérant…) tapés (« Seul le propriétaire de la société signe la lettre de mission. ») ; un client qui n'est pas sur PILIQI la signe hors de PILIQI, le signataire déposant le PDF signé et la date de cette signature, et la page dit « Signée hors de PILIQI le JJ/MM/AAAA » (signature du client : décision de Claude, option recommandée).

- Passage touché :

> un client qui n'est pas sur PILIQI la signe hors de PILIQI, le signataire déposant le PDF signé et la date de cette signature, et la page dit « Signée hors de PILIQI le JJ/MM/AAAA »

- Pourquoi : Q8 a : le client signe dans « Mon cabinet » ; le dépôt d'une lettre signée hors de PILIQI se retire.
- À changer : Retirer la clause ; voir le point ouvert bloquant PO4 pour la lettre du foyer fiscal, que W29 veut signée hors de PILIQI (missions-du-cabinet.md, l. 47).
- Ligne commune avec W29 : non.

### A20 · `.claude/rules/equipe-du-cabinet.md:72` · à compléter

- Taille du fichier : 25 283 caractères.
- Ligne entière :

> - À la fin d'un lien, le dossier et son équipe restent au cabinet, sans plus aucun accès aux pièces ni aux partages du client : le cabinet garde en lecture son dossier de révision et ses livrables, et le client garde les livrables qui lui ont été remis et les CA3 déposées pour lui (voir « Déclaration de TVA »).

- Pourquoi : Q9 a : à la fin du lien, le dossier passe « au lien terminé », en lecture seule, gardé dix ans ; les factures déjà émises restent corrigeables, payables et relançables ; aucune nouvelle.
- À changer : Compléter : lecture seule, sans geste nouveau (exceptions : note de la fin de la relation, A21 ; avoir, paiement et relance d'une facture déjà émise) ; c'est ici, ou dans production-comptable-du-cabinet.md, que s'écrit N4.
- Ligne commune avec W29 : non.

### A21 · `.claude/rules/equipe-du-cabinet.md:76` · à changer

- Taille du fichier : 25 283 caractères.
- Ligne entière :

> - La vigilance anti-blanchiment d'un dossier (identification du client et de son bénéficiaire effectif, copies et extraits, niveau de risque, revues, décisions, accords du responsable du dispositif) se garde cinq ans après la fin de la relation avec le client ou le refus de la mission, puis s'efface ; la fin de la relation est la date que le propriétaire ou le signataire note dans le dossier, et que l'« À faire » du propriétaire lui demande à la fin d'un lien (CMF, L. 561-12 ; règlement (UE) 2024/1624, art. 77, à partir du 10/07/2027 ; RGPD, art. 5, § 1, e) (décision de Claude, option recommandée).

- Passages touchés :

> cinq ans après la fin de la relation avec le client ou le refus de la mission

> et que l'« À faire » du propriétaire lui demande à la fin d'un lien

- Pourquoi : Le refus de la mission se fait avant toute invitation, hors de PILIQI : aucun dossier ne le porte. La date de la fin de la relation se note après la fin du lien, sur un dossier en lecture seule.
- À changer : Retirer « ou le refus de la mission » ; dire que la note de la fin de la relation reste permise sur un dossier au lien terminé (exception à la lecture seule de N4).
- Ligne commune avec W29 : non.

### A22 · `.claude/rules/production-comptable-du-cabinet.md:16` · à changer

- Taille du fichier : 14 818 caractères.
- Ligne entière :

> - Le cabinet tient dans le dossier la comptabilité d'un client non lié et, pour un client lié, celle d'un exercice « Tenue par mon cabinet » ; en « Tenue dans PILIQI », il tient la comptabilité de la société, sans copie de travail dans le dossier (voir « Comptabilité de la société ») ; la copie du rattachement d'un expert-comptable déclaré n'en est qu'une archive en lecture seule (voir « Cabinets d'expertise comptable ») ; en « Tenue hors de PILIQI par mon expert-comptable », il n'en tient aucune (voir « Comptabilité de la société »).

- Passage touché :

> Le cabinet tient dans le dossier la comptabilité d'un client non lié et, pour un client lié, celle d'un exercice « Tenue par mon cabinet »

- Pourquoi : Plus de client non lié : le dossier ne tient plus que la comptabilité d'un exercice « Tenue par mon cabinet ».
- À changer : Retirer la comptabilité d'un client non lié ; le reste de la ligne (« Tenue dans PILIQI », déclaration, « Tenue hors de PILIQI ») demeure.
- Ligne commune avec W29 : non.

### A23 · `.claude/rules/production-comptable-du-cabinet.md:22` · ricochet (peut rester)

- Taille du fichier : 14 818 caractères.
- Ligne entière :

> - Elle se garde dix ans à compter de la clôture de l'exercice qu'elle concerne (écritures, pièces, relevés importés, états de rapprochement arrêtés, lettrages, FEC produits et leur description), comme celle de la société (voir « Conservation et effacements »). Modèles d'écritures, règles d'affectation, cycles de révision, seuil de signification, feuilles maîtresses et visas d'un dossier : voir `methodes-du-cabinet.md` (« Méthodes du cabinet ») (décision de Claude, d'après la pratique des cabinets et NP 2300, A9).

- Passage touché :

> relevés importés

- Pourquoi : Un relevé importé dans un dossier servait surtout au client non lié ; en « Tenue par mon cabinet », la banque vient du partage de la banque.
- À changer : Peut rester ; voir le point ouvert PO8.
- Ligne commune avec W29 : non.

### A24 · `.claude/rules/production-comptable-du-cabinet.md:27` · ricochet (peut rester)

- Taille du fichier : 14 818 caractères.
- Ligne entière :

> - « Recettes et dépenses » d'un dossier au régime de la déclaration contrôlée est un outil du cabinet pour préparer la déclaration de résultats : il classe les lignes de banque, chaque classement proposé par PILIQI et validé par un rôle qui valide ; il n'est jamais le livre-journal de l'article 99 du CGI, que le client tient, et la page le dit : « Ce relevé ne remplace pas votre livre-journal des recettes et des dépenses : il ne dit ni l'identité de chaque client ni la forme de chaque versement. » ; PILIQI n'y reçoit jamais l'identité d'un patient ni d'un client du professionnel ; le document des immobilisations et des amortissements se garde dans le dossier, avec ses pièces (CGI, art. 99) (décision de Claude).

- Passage touché :

> il classe les lignes de banque

- Pourquoi : « Recettes et dépenses » d'un client lié : d'où viennent les lignes de banque (partage de la banque ou import) ?
- À changer : Peut rester ; préciser la source des lignes avec PO8.
- Ligne commune avec W29 : non.

### A25 · `.claude/rules/production-comptable-du-cabinet.md:31` · à compléter

- Taille du fichier : 14 818 caractères.
- Ligne de 765 caractères ; passage touché, mot pour mot :

> chaque dossier a ses échéances fiscales et juridiques, nées à la création de chaque exercice

- Pourquoi : Q9 a : un dossier au lien terminé n'a plus de geste nouveau.
- À changer : Dire qu'aucune échéance ne naît pour un dossier au lien terminé.
- Ligne commune avec W29 : non.

### A26 · `.claude/rules/production-comptable-du-cabinet.md:33` · à compléter

- Taille du fichier : 14 818 caractères.
- Ligne entière :

> - Passée sans dépôt, elle entre dans l'« À faire » du chef de mission du dossier, et sans lui du signataire (voir « Vendeurs et tableau de bord ») ; celles d'un client lié se remettent à sa société, qui les lit dans « Impôts et taxes » et dans « Déclarations » de « Mon cabinet », marquées « remise par [cabinet] ».

- Passages touchés :

> Passée sans dépôt, elle entre dans l'« À faire » du chef de mission du dossier

> celles d'un client lié se remettent à sa société

- Pourquoi : Q9 a : les échéances d'un dossier au lien terminé n'alertent plus ; « celles d'un client lié » vise désormais tous les dossiers liés.
- À changer : Exclure de l'« À faire » les échéances d'un dossier au lien terminé ; « celles d'un client lié » peut rester.
- Ligne commune avec W29 : non.

### A27 · `.claude/rules/missions-du-cabinet.md:15` · ricochet (peut rester)

- Taille du fichier : 19 958 caractères.
- Ligne de 1 570 caractères ; passage touché, mot pour mot :

> pour un client lié, quand il accorde le partage correspondant (paie, juridique)

- Pourquoi : Tous les dossiers sont liés ou au lien terminé.
- À changer : Peut rester.
- Ligne commune avec W29 : non.

### A28 · `.claude/rules/missions-du-cabinet.md:18` · à retirer

- Taille du fichier : 19 958 caractères.
- Ligne de 870 caractères ; passage touché, mot pour mot :

> pour un dossier non lié, la paie et la vie sociale sont des données du cabinet, avec les mêmes gestes, sans remise.

- Pourquoi : Plus de dossier non lié.
- À changer : Retirer la dernière phrase.
- Ligne commune avec W29 : non.

### A29 · `.claude/rules/missions-du-cabinet.md:46` · à changer

- Taille du fichier : 19 958 caractères.
- Ligne entière :

> - Foyer fiscal d'un dirigeant (décision de Claude ; ce que tient son dossier : décision de Claude, option recommandée) : le dossier du foyer, que le cabinet tient à part de ses dossiers par SIREN, avec sa propre équipe (voir « Équipe et dossiers du cabinet », « Dossiers du cabinet »), est une donnée du cabinet ; il se lit par les membres de cette équipe selon leurs rôles et par le propriétaire du cabinet, chaque consultation inscrite au journal d'audit du cabinet, et rien de la société ne s'y lit.

- Passages touchés :

> le dossier du foyer, que le cabinet tient à part de ses dossiers par SIREN, avec sa propre équipe

> est une donnée du cabinet

- Pourquoi : Q10 a : le foyer fiscal est gardé, rattaché au dossier d'un client lié, et suit son lien (lecture seule à la fin).
- À changer : Rattacher le foyer au dossier d'un client lié (clé vers ce dossier), qui suit son lien ; il reste une donnée du cabinet que la société ne lit jamais ; son équipe : point ouvert PO9.
- Ligne commune avec W29 : non.

### A30 · `.claude/rules/missions-du-cabinet.md:50` · ricochet (peut rester)

- Taille du fichier : 19 958 caractères.
- Ligne entière :

> - Le menu de l'espace du cabinet a, après « Portefeuille », une entrée « Juridique », la même pour chaque membre : sa page réunit l'onglet « Juridique » des seuls dossiers où le membre est juriste ou signataire et, pour le propriétaire, de tous les dossiers qui ont la mission juridique, en lecture, pour un client lié sous le partage « juridique » ; elle ne dit que « Aucun dossier » à qui n'en a pas (décision de Claude, option recommandée).

- Passage touché :

> pour un client lié sous le partage « juridique »

- Pourquoi : Tous les dossiers sont liés ou au lien terminé.
- À changer : Peut rester.
- Ligne commune avec W29 : non.

### A31 · `.claude/rules/cabinet-hors-des-etablissements.md:39` · ricochet (peut rester)

- Taille du fichier : 17 114 caractères.
- Ligne entière :

> - La production du cabinet (dossiers, exercices, écritures, rapprochements, révision, livrables, équipe du dossier) est une donnée du cabinet. Tant que le lien est actif, le client lié la lit en lecture seule, sur les mêmes écrans (vue miroir), sauf la vigilance anti-blanchiment, la rentabilité et les notes internes du cabinet ; les données de paie ne s'y lisent que par les comptes que désigne « Comptes et équipe », et le foyer fiscal d'un dirigeant, dossier du cabinet, ne s'y lit jamais (voir « Autres missions du cabinet »). Un livrable remis au client se copie dans la société du client au moment de la remise et lui reste à la fin du lien (décision de Claude, option recommandée).

- Passage touché :

> le foyer fiscal d'un dirigeant, dossier du cabinet, ne s'y lit jamais

- Pourquoi : Q10 a : le foyer se rattache au dossier, mais la vue miroir du client ne le lit toujours pas.
- À changer : Peut rester ; dire au besoin « rattaché au dossier, jamais lu par le client ».
- Ligne commune avec W29 : non.

### A32 · `.claude/rules/cabinet-hors-des-etablissements.md:40` · à changer

- Taille du fichier : 17 114 caractères.
- Ligne entière :

> - En « Tenue dans PILIQI », les écritures que le cabinet passe sont celles de la société, dans sa comptabilité (`comptabilite.md`), jamais une production du cabinet ; la production comptable du cabinet est la comptabilité de ses dossiers : dossiers non liés et exercices « Tenue par mon cabinet » d'un client lié (décision de Claude).

- Passage touché :

> dossiers non liés et exercices « Tenue par mon cabinet » d'un client lié

- Pourquoi : Plus de dossier non lié.
- À changer : La production comptable du cabinet est la comptabilité des exercices « Tenue par mon cabinet » de ses clients liés.
- Ligne commune avec W29 : non.

### A33 · `.claude/rules/isolation-cabinets.md:49` · à changer

- Taille du fichier : 28 977 caractères.
- Ligne entière :

> - Les invitations et demandes de lien sont une table du cabinet (`BelongsToSociete` sur le cabinet) : SIREN invité, `client_societe_id` quand ce SIREN est inscrit (nul sinon), sens, état, dates ; la société lit et répond aux siennes par une requête filtrée explicitement par `client_societe_id` égal à la société active, limitée aux colonnes de « Pour le propriétaire d'une société » ; au plus une demande ouverte par (cabinet, SIREN), par un index unique partiel (décision de Claude, option recommandée).

- Passage touché :

> SIREN invité, `client_societe_id` quand ce SIREN est inscrit (nul sinon), sens, état, dates

- Pourquoi : Sans dossier avant l'acceptation, l'invitation porte elle-même l'adresse e-mail, et, selon PO7 et PO2, le téléphone et l'établissement de facturation.
- À changer : Ajouter les colonnes que portait le dossier ; la lecture de la société reste limitée aux colonnes nommées.
- Ligne commune avec W29 : non.

### A34 · `.claude/rules/isolation-cabinets.md:54` · à changer

- Taille du fichier : 28 977 caractères.
- Ligne entière :

> - les données de paie, pour les seuls comptes que désigne « Comptes et équipe » ; jamais le foyer fiscal d'un dirigeant, dossier du cabinet sans lien avec la société (voir « Autres missions du cabinet ») (décision de Claude, option recommandée) ;

- Passage touché :

> jamais le foyer fiscal d'un dirigeant, dossier du cabinet sans lien avec la société

- Pourquoi : Q10 a : le foyer se rattache au dossier du client ; « sans lien avec la société » devient faux, mais la société ne le lit toujours jamais.
- À changer : Dire « jamais le foyer fiscal d'un dirigeant, rattaché au dossier du cabinet » ; le rattachement n'ouvre le foyer ni au client ni, à ce seul titre, à l'équipe du dossier.
- Ligne commune avec W29 : non.

### A35 · `.claude/rules/isolation-cabinets.md:62` · ricochet (peut rester)

- Taille du fichier : 28 977 caractères.
- Ligne entière :

> - quand un cabinet devient vérifié et actif, et chaque heure pour rattraper un rattachement manqué, les déclarations encore en attente de son SIREN dans les autres sociétés (l'identifiant de chacune et de sa société) et les demandes en cours entre chacune de ces sociétés et ce cabinet, pour rattacher chaque déclaration depuis le contexte de sa société et créer ou relier, sans équipe, le dossier de ce SIREN dans le cabinet, sans que le cabinet apprenne rien d'une société avant que son lien soit actif ni qu'une société apprenne qu'une autre a déclaré le même SIREN ;

- Passage touché :

> créer ou relier, sans équipe, le dossier de ce SIREN dans le cabinet

- Pourquoi : « Relier » vise désormais un dossier au lien terminé du même SIREN.
- À changer : Peut rester.
- Ligne commune avec W29 : non.

### A36 · `.claude/rules/isolation-cabinets.md:77` · ricochet (peut rester)

- Taille du fichier : 28 977 caractères.
- Ligne entière :

> - à la fin d'un lien décidée du côté du client, le dossier du cabinet qu'il relie (identifiant seulement), marqué « lien terminé » depuis le contexte du cabinet ;

- Passage touché :

> le dossier du cabinet qu'il relie (identifiant seulement), marqué « lien terminé » depuis le contexte du cabinet

- Pourquoi : Q9 a : l'état « au lien terminé » met le dossier en lecture seule.
- À changer : Peut rester ; le nom de l'état suit equipe-du-cabinet.md, l. 61.
- Ligne commune avec W29 : non.

### A37 · `.claude/rules/isolation-et-lectures.md:36` · à changer

- Taille du fichier : 27 061 caractères.
- Ligne entière :

> - du côté d'un cabinet : sa vérification à l'Ordre, ses invitations, la qualité de ses membres, son responsable du dispositif anti-blanchiment, ses dossiers, liés ou non, leurs équipes et leurs rôles, la vigilance anti-blanchiment et les signatures de chaque dossier, et toute sa production (exercices, écritures, révision, livrables, honoraires, temps passé, questions, demandes de documents, messages), la base refusant chacune de ces lignes dans une société qui n'est pas un cabinet ;

- Passage touché :

> ses dossiers, liés ou non

- Pourquoi : Plus de dossier non lié.
- À changer : « ses dossiers, liés ou au lien terminé » (ou « ses dossiers »).
- Ligne commune avec W29 : non.

### A38 · `.claude/rules/isolation-et-lectures.md:72` · à changer

- Taille du fichier : 27 061 caractères.
- Ligne entière :

> - l'invitation d'un cabinet que désigne son lien (le cabinet qui invite, le SIREN, les établissements et les activités que le cabinet a choisis) et, de son dossier, le seul e-mail et le seul téléphone saisis par le cabinet, copiés à l'activation dans la société qui naît ; à l'activation, le seul fait que l'adresse de l'invitation est déjà l'adresse de connexion d'un propriétaire, qui la fait refuser sans rien dire d'autre ;

- Passage touché :

> de son dossier, le seul e-mail et le seul téléphone saisis par le cabinet, copiés à l'activation dans la société qui naît

- Pourquoi : Plus de dossier avant l'acceptation (A7).
- À changer : Lire l'e-mail, et le téléphone selon PO7, dans l'invitation elle-même.
- Ligne commune avec W29 : non.

### A39 · `.claude/rules/isolation-et-lectures.md:83` · à changer

- Taille du fichier : 27 061 caractères.
- Ligne entière :

> - l'existence d'une autre inscription (sans jamais son identité), y compris pour le cabinet qui invite ce SIREN (jamais quand il crée un dossier, qui ne lit aucune société inscrite) et pour la personne qui reçoit le lien de sa demande de rattachement, la demande allant alors au propriétaire de la société inscrite, sans que le cabinet en apprenne rien d'autre tant que le lien n'est pas actif ;

- Passage touché :

> (jamais quand il crée un dossier, qui ne lit aucune société inscrite)

- Pourquoi : Le cabinet ne crée plus de dossier.
- À changer : Retirer la parenthèse, ou dire « jamais avant le geste « Inviter » ».
- Ligne commune avec W29 : non.

### A40 · `.claude/rules/facture-electronique.md:28` · à retirer

- Taille du fichier : 35 759 caractères.
- Ligne entière :

> - Le cabinet peut recevoir, pour ses dossiers non liés, les factures d'une ou de plusieurs autres plateformes agréées (UBL, CII, Factur-X).

- Pourquoi : Plus de dossier non lié : aucune facture d'une autre plateforme ne se reçoit pour lui.
- À changer : Retirer la ligne.
- Ligne commune avec W29 : non.

### A41 · `.claude/rules/declaration-de-tva.md:32` · à retirer

- Taille du fichier : 25 385 caractères.
- Ligne entière :

> - Le cabinet ne prépare pas la CA3 d'un client lié dont il ne voit pas la TVA de la société (voir « Page « TVA » ») : l'onglet « TVA » du dossier dit « Le lien ne vous ouvre pas toute la TVA de la société : la CA3 ne se prépare pas ici. Seul le propriétaire de [client] peut l'ouvrir. », et la page « TVA » de la société le dit à son propriétaire ; la CA3 d'un dossier non lié se prépare dans la comptabilité du dossier et se valide comme toute CA3, puis se dépose hors de PILIQI par la voie du cabinet, jamais par le partenaire EDI de PILIQI faute d'accord du client dans PILIQI, et le cabinet en note le dépôt et l'accusé (décision de Claude, option recommandée).

- Passage touché :

> la CA3 d'un dossier non lié se prépare dans la comptabilité du dossier et se valide comme toute CA3, puis se dépose hors de PILIQI par la voie du cabinet

- Pourquoi : Plus de dossier non lié.
- À changer : Retirer la clause et ce qui la suit sur ce dossier (dépôt et accusé notés).
- Ligne commune avec W29 : non.

### A42 · `.claude/rules/methodes-du-cabinet.md:21` · à changer

- Taille du fichier : 19 442 caractères.
- Ligne entière :

> - Les modèles d'écritures et les règles d'affectation ne valent que dans la comptabilité d'un dossier (client non lié, ou exercice « Tenue par mon cabinet »), jamais dans celle d'une société, en « Tenue dans PILIQI » comme ailleurs ; la révision vaut pour chaque exercice dont le cabinet tient la comptabilité dans PILIQI, celle de son dossier ou celle de la société ; aucune méthode n'existe pour l'expert-comptable déclaré (décision de Claude, option recommandée, d'après la pratique des cabinets et PCG, art. 1121-1).

- Passage touché :

> (client non lié, ou exercice « Tenue par mon cabinet »)

- Pourquoi : Plus de client non lié.
- À changer : « (exercice « Tenue par mon cabinet ») ».
- Ligne commune avec W29 : non.

### A43 · `.claude/rules/demandes-repetees.md:23` · à changer

- Taille du fichier : 20 627 caractères.
- Ligne de 1 282 caractères ; passage touché, mot pour mot :

> la création d'un dossier d'un cabinet

- Pourquoi : Le dossier ne se crée plus par un geste : il naît dans la transaction de l'acceptation, qui porte déjà son jeton.
- À changer : Retirer « la création d'un dossier d'un cabinet » de la liste des gestes ; dire que la naissance du dossier est protégée par l'unicité (cabinet, SIREN), dans la transaction du lien.
- Ligne commune avec W29 : non.

### A44 · `.claude/rules/demandes-repetees.md:26` · à retirer

- Taille du fichier : 20 627 caractères.
- Ligne de 1 074 caractères ; passage touché, mot pour mot :

> et le dépôt d'une lettre signée hors de PILIQI

- Pourquoi : Q8 a : ce dépôt se retire.
- À changer : Retirer la clause.
- Ligne commune avec W29 : non.

### A45 · `.claude/rules/demandes-repetees.md:27` · ricochet (peut rester)

- Taille du fichier : 20 627 caractères.
- Ligne de 1 957 caractères ; passage touché, mot pour mot :

> la création d'un dossier de foyer fiscal

- Pourquoi : Q10 a : le foyer se crée depuis le dossier d'un client lié ; le geste garde son jeton.
- À changer : Peut rester.
- Ligne commune avec W29 : non.

### A46 · `.claude/rules/emails-audit-fichiers.md:86` · à retirer

- Taille du fichier : 33 557 caractères.
- Ligne entière :

> - Sont aussi des fichiers reçus, contrôlés de même, le compte rendu du partenaire EDI d'une CA3 (rejet ou accusé), la lettre de mission signée hors de PILIQI et l'accusé ou le récépissé d'un dépôt noté (liasse, déclaration de résultats, comptes déposés au greffe) (décision de Claude).

- Passage touché :

> la lettre de mission signée hors de PILIQI

- Pourquoi : Q8 a : ce fichier reçu n'existe plus.
- À changer : Retirer ce fichier de la liste, sauf réponse contraire à PO4 pour le foyer.
- Ligne commune avec W29 : non.

### A47 · `.claude/rules/emails-audit-fichiers.md:91` · ricochet (peut rester)

- Taille du fichier : 33 557 caractères.
- Ligne entière :

> - Un relevé bancaire importé, de la société ou d'un dossier du cabinet, est un fichier texte CAMT.053, OFX, CFONB 120 ou CSV, son format lu dans son contenu ; aucun autre type ne s'accepte comme relevé (voir `comptabilite-cloture-banque-et-tresorerie.md`, « Banque ») (décision de Claude).

- Passage touché :

> de la société ou d'un dossier du cabinet

- Pourquoi : Un relevé importé dans un dossier servait surtout au client non lié.
- À changer : Selon PO8.
- Ligne commune avec W29 : non.

### A48 · `.claude/rules/ecrans.md:100` · à changer

- Taille du fichier : 35 427 caractères.
- Ligne de 931 caractères ; passage touché, mot pour mot :

> (nouveau dossier ou client, comptes des membres

- Pourquoi : « Nouveau dossier » disparaît ; la page de gestion devient « Inviter un client ».
- À changer : Remplacer « nouveau dossier ou client » par la fenêtre « Inviter un client » ; la page « abonnement » du cabinet reste (elle garde « [x] utilisés »).
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace C42 (l'ancien relevé n'y voyait que l'abonnement).

### A49 · `.claude/rules/abonnements-formules.md:28` · à changer

- Taille du fichier : 34 475 caractères.
- Ligne de 1 224 caractères ; passage touché, mot pour mot :

> le cabinet gardant son dossier, sans lien

- Pourquoi : Q9 a : le dossier passe « au lien terminé », en lecture seule.
- À changer : « le cabinet gardant son dossier, au lien terminé » ; le reste de la ligne (invitation « En attente ») demeure.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace C33.

### A50 · `.claude/rules/abonnements-formules.md:46` · ricochet (peut rester)

- Taille du fichier : 34 475 caractères.
- Ligne entière :

> - Reprendre « Votre comptable » ou « Comptabilité » ne fait revivre ni lien, ni déclaration, ni tenue : un nouveau lien naît d'une invitation, d'une demande ou d'une déclaration, relie le dossier existant du cabinet et part de pièces « À traiter », hors celles des exercices clos ; un exercice passé « Tenue hors de PILIQI » par le retrait le reste jusqu'à sa clôture (décision de Claude, option recommandée).

- Passage touché :

> relie le dossier existant du cabinet

- Pourquoi : Le dossier existant est un dossier au lien terminé du même SIREN, qui redevient lié.
- À changer : Peut rester ; dire au besoin ce que garde le dossier relié (PO10).
- Ligne commune avec W29 : non.

### A51 · `.claude/rules/conservation-et-effacements.md:34` · à changer

- Taille du fichier : 13 181 caractères.
- Ligne entière :

> - la vigilance anti-blanchiment d'un dossier d'un cabinet, cinq ans après la fin de la relation avec le client ou le refus de la mission, notée dans le dossier (voir « Équipe et dossiers du cabinet »), par une seule fonction, inscrite au journal d'audit du cabinet, la tâche planifiée qui efface filtrant explicitement par cabinet ; le reste du dossier garde ses dix ans (CMF, L. 561-12 ; règlement (UE) 2024/1624, art. 77, à partir du 10/07/2027) (décision de Claude, option recommandée) ;

- Passage touché :

> cinq ans après la fin de la relation avec le client ou le refus de la mission

- Pourquoi : Même raison que A21 : aucun dossier ne porte un refus de mission.
- À changer : Retirer « ou le refus de la mission ».
- Ligne commune avec W29 : non.

### A52 · `.claude/rules/tableau-de-bord.md:50` · à compléter

- Taille du fichier : 26 697 caractères.
- Ligne de 743 caractères ; passage touché, mot pour mot :

> au tableau de bord du cabinet, le chef de mission d'un dossier, et sans lui son signataire, lit chaque échéance passée sans dépôt

- Pourquoi : Q9 a : un dossier au lien terminé n'alerte plus.
- À changer : Exclure les dossiers au lien terminé de ces entrées de l'« À faire » (échéances, lettre non signée, budget dépassé).
- Ligne commune avec W29 : non.

### A53 · `.claude/rules/vitesse-et-tables-de-totaux.md:40` · ricochet (peut rester)

- Taille du fichier : 37 810 caractères.
- Ligne entière :

> - les nombres d'une file de travail (dossiers, invitations et demandes par état, charges à valider d'un client lié, opérations bancaires non affectées de chacun de ses comptes) se comptent sur un index partiel des seules lignes en attente, filtrés par le cabinet ou par le lien et les établissements que le lien ouvre, jamais en lisant les autres lignes (décision de Claude, option recommandée) ;

- Passage touché :

> (dossiers, invitations et demandes par état

- Pourquoi : États du dossier réduits à « lié » et « au lien terminé ».
- À changer : Peut rester ; l'index partiel suit les deux états.
- Ligne commune avec W29 : non.

### A54 · `.claude/rules/vitesse-et-tables-de-totaux.md:41` · ricochet (peut rester)

- Taille du fichier : 37 810 caractères.
- Ligne entière :

> - listes : dossiers par pages de 50, sur l'index (societe_id, etat, denomination), filtrées par établissement de facturation ; membres sur (societe_id, statut, nom) ; invitations sur (societe_id, etat, expire_le) ; journal d'audit du cabinet pour une période bornée, sur (societe_id, cree_le) ; échéances à faire des dossiers d'un membre sur un index partiel (societe_id, due_le) des seules échéances à faire, lues vingt jours par page dans l'« Échéancier », et celles d'un dossier sur (societe_id, dossier_id, due_le) ;

- Passage touché :

> dossiers par pages de 50, sur l'index (societe_id, etat, denomination), filtrées par établissement de facturation

- Pourquoi : Même raison ; l'établissement de facturation doit exister dès la naissance du dossier (PO2).
- À changer : Peut rester, selon PO2.
- Ligne commune avec W29 : non.

### A55 · `.claude/rules/vitesse-et-tables-de-totaux.md:70` · ricochet (peut rester)

- Taille du fichier : 37 810 caractères.
- Ligne entière :

> - `soldes_comptes_dossier_jour` (établissement de facturation du dossier, dossier visé par (societe_id, dossier_id), exercice, compte, compte auxiliaire, jour) : de même pour un dossier ; le changement de l'établissement de facturation du dossier y déplace ses lignes dans sa transaction ;

- Passage touché :

> établissement de facturation du dossier, dossier visé par (societe_id, dossier_id)

- Pourquoi : La table de totaux prend l'établissement de facturation pour clé : il doit exister dès la naissance du dossier.
- À changer : Peut rester, selon PO2.
- Ligne commune avec W29 : non.

## B. Honoraires facturés aux seuls clients liés

### B1 · `CLAUDE.md:96` · à changer

- Taille du fichier : 22 308 caractères.
- Ligne de 749 caractères ; passage touché, mot pour mot :

> au moins un établissement, où il facture ses honoraires, et qui suit ses clients sans jamais ouvrir leurs établissements

- Pourquoi : Le cabinet ne facture ses honoraires et ne suit, dans PILIQI, que ses clients liés ; PILIQI lui est gratuit.
- À changer : Dire qu'il y facture ses honoraires à ses clients liés et qu'il ne suit que ses clients liés ; la gratuité peut s'y dire d'un mot (section C).
- Ligne commune avec W29 : non.

### B2 · `.claude/rules/cabinets.md:24` · à changer

- Taille du fichier : 39 471 caractères.
- Ligne entière :

> - Établissement et honoraires : comme toute société, un cabinet naît avec au moins un établissement (son siège, et ses bureaux s'il en a plusieurs), sans aucune activité, et y facture ses honoraires avec le même moteur que toute vente de PILIQI (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique par sa plateforme agréée), sans caisse ni rien de ce que lui retire « Ce que voit un cabinet », ci-dessous (décision de l'éditeur, précisée par Claude, option recommandée).

- Passage touché :

> y facture ses honoraires avec le même moteur que toute vente de PILIQI

- Pourquoi : La facturation des honoraires est réservée aux clients liés.
- À changer : Ajouter « à ses seuls clients liés », ou un renvoi court à la garde N3.
- Ligne commune avec W29 : oui : W29 change cette ligne (sa proposition).

### B3 · `.claude/rules/cabinets.md:101` · à changer

- Taille du fichier : 39 471 caractères.
- Ligne de 917 caractères ; passages touchés, mot pour mot :

> notes de frais et indemnités kilométriques selon son abonnement

> paiement en ligne selon son abonnement

> dès qu'il note le paiement d'un particulier

- Pourquoi : Gratuit sans condition : le cabinet a toujours ce qui lui sert, « selon son abonnement » ne veut plus rien dire ; un cabinet ne facture plus de particulier, sauf peut-être le foyer fiscal (PO4).
- À changer : Retirer les deux « selon son abonnement » ; garder la phrase de la loi (registre et clôtures dès un paiement d'un particulier) tant que PO4 n'est pas tranché.
- Ligne commune avec W29 : non pour le texte : W29 l'a vérifiée et laissée.
- Ancien relevé : Remplace A36.

### B4 · `.claude/rules/inscription-et-verification.md:71` · à changer

- Taille du fichier : 15 943 caractères.
- Ligne entière :

> - Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, sans aucune activité, et y facture ses honoraires avec le moteur de vente de toutes les sociétés (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) ; sa page du lien d'inscription ne montre ni activité ni caisse, son étape de vente s'y appelant « Votre facturation », et qui y facture suit « Cabinets d'expertise comptable » et « Comptes et équipe » (décision de l'éditeur, précisée par Claude, option recommandée).

- Passage touché :

> y facture ses honoraires avec le moteur de vente de toutes les sociétés

- Pourquoi : La facturation des honoraires est réservée aux clients liés.
- À changer : Ajouter « à ses clients liés ».
- Ligne commune avec W29 : oui : W29 change cette ligne (sa proposition).

### B5 · `.claude/rules/equipe-du-cabinet.md:65` · à changer

- Taille du fichier : 25 283 caractères.
- Ligne entière :

> - La fiche client d'un dossier se crée par le propriétaire du cabinet ou par un membre de l'équipe du dossier qui a, dans l'établissement de facturation, l'autorisation de créer un client ; la facture d'honoraires s'émet par un compte autorisé à vendre dans cet établissement, comme toute facture (décision de Claude, option recommandée).

- Passages touchés :

> La fiche client d'un dossier se crée par le propriétaire du cabinet ou par un membre de l'équipe du dossier

> la facture d'honoraires s'émet par un compte autorisé à vendre dans cet établissement

- Pourquoi : Garde « client lié » à la création de la fiche client et à l'émission (règle nouvelle N3).
- À changer : Dire que la fiche se crée et que la facture d'honoraires s'émet seulement pour un dossier lié, la garde relue dans la transaction de l'émission.
- Ligne commune avec W29 : oui : W29 change cette ligne (sa proposition).

### B6 · `.claude/rules/equipe-du-cabinet.md:67` · à changer

- Taille du fichier : 25 283 caractères.
- Ligne de 1 348 caractères ; passage touché, mot pour mot :

> pour un client particulier le médiateur de la consommation du cabinet

- Pourquoi : Le cabinet ne facture plus que des clients liés, qui sont des sociétés ; seul le foyer fiscal ferait un client particulier (PO4). W29 ajoute à cette ligne la rétractation d'une lettre signée avec un particulier.
- À changer : Selon PO4 : retirer le médiateur, et la rétractation de W29, si le foyer n'a ni lettre ni facture dans PILIQI ; les garder sinon.
- Ligne commune avec W29 : oui : W29 change cette ligne (sa proposition).

### B7 · `.claude/rules/production-comptable-du-cabinet.md:28` · à changer

- Taille du fichier : 14 818 caractères.
- Ligne de 1 710 caractères ; passage touché, mot pour mot :

> la page « Honoraires à facturer » de l'espace du cabinet propose, depuis chaque lettre de mission signée

- Pourquoi : Rien ne se propose pour un dossier au lien terminé (Q9 a) ; « Émettre » passe par la garde N3.
- À changer : Ne proposer que pour un dossier lié ; dire ce que deviennent les lignes proposées et non facturées à la fin du lien (point ouvert bloquant PO1).
- Ligne commune avec W29 : oui : W29 change cette ligne (sa proposition).

### B8 · `.claude/rules/production-comptable-du-cabinet.md:30` · à compléter

- Taille du fichier : 14 818 caractères.
- Ligne entière :

> - Un cabinet qui prélève ses honoraires le fait hors de PILIQI, par sa banque : PILIQI note le paiement reçu au mode « prélèvement » (voir « Paiements et avoirs, demandes répétées ») ; une facture impayée se relance comme toute facture de l'établissement, sans rien bloquer (voir « Cabinets d'expertise comptable ») (décision de Claude).

- Passage touché :

> une facture impayée se relance comme toute facture de l'établissement, sans rien bloquer

- Pourquoi : Q9 a : vrai aussi après la fin du lien ; le prélèvement noté hors de PILIQI est confirmé par l'éditeur.
- À changer : Ajouter « même après la fin du lien » ; le reste demeure.
- Ligne commune avec W29 : non pour le texte : W29 l'a vérifiée et laissée.

### B9 · `.claude/rules/missions-du-cabinet.md:47` · à changer

- Taille du fichier : 19 958 caractères.
- Ligne entière :

> - Il ne tient que des pièces, des notes et des échéances (déclaration de revenus, impôt sur la fortune immobilière), datées par le calendrier fiscal ; les documents que la société remet au dirigeant (bulletins, IFU, relevés de dividendes) s'y déposent comme pièces. PILIQI n'y calcule ni l'impôt sur le revenu ni l'impôt sur la fortune immobilière, n'y fait aucun inventaire du patrimoine et ne télétransmet aucune déclaration de revenus, ce que demanderait une lettre de mission propre (décret n° 2012-432, art. 151-2).

- Passage touché :

> ce que demanderait une lettre de mission propre

- Pourquoi : W29 y ajoute une lettre de mission du foyer « signée hors de PILIQI » et des honoraires « facturés à sa fiche client de particulier, sans SIREN » : contraire à Q8 a (dépôt hors de PILIQI retiré) et à la facturation réservée aux clients liés.
- À changer : Ne pas écrire la proposition de W29 telle quelle ; trancher PO4 d'abord.
- Ligne commune avec W29 : oui : W29 change cette ligne (sa proposition).

### B10 · `.claude/rules/isolation-cabinets.md:39` · à compléter

- Taille du fichier : 28 977 caractères.
- Ligne entière :

> - dans un établissement du cabinet, pour créer la fiche client d'un client lié depuis la lettre de mission de son dossier, ou la reprendre (décision de Claude, option recommandée), son identité légale (dénomination, SIREN, n° de TVA, adresse du siège), copiée dans la fiche au moment du geste, pour le propriétaire et le membre de l'équipe de ce dossier qui le fait ;

- Passage touché :

> pour créer la fiche client d'un client lié depuis la lettre de mission de son dossier, ou la reprendre

- Pourquoi : La lecture de l'identité est déjà réservée au client lié ; la garde N3 ajoute une lecture : l'état du dossier et de son lien, depuis l'établissement du cabinet.
- À changer : Ajouter, à côté, la lecture nouvelle de N3 (état du dossier et de son lien, lu dans la société du cabinet, jamais rien d'une autre société), avec son test.
- Ligne commune avec W29 : non pour le texte : W29 l'a vérifiée et laissée.

### B11 · `.claude/rules/paiements-et-avoirs.md:48` · à changer

- Taille du fichier : 23 261 caractères.
- Ligne de 862 caractères ; passage touché, mot pour mot :

> la provision sur honoraires se reçoit sur la version en vigueur, signée, de la lettre de mission du dossier

- Pourquoi : Une provision est un encaissement d'honoraires : seulement pour un dossier lié ; aucune nouvelle après la fin du lien.
- À changer : Ajouter la garde N3 ; ce que devient une provision reçue avant la fin du lien : point ouvert bloquant PO1.
- Ligne commune avec W29 : non.

### B12 · `.claude/rules/documents-de-vente.md:109` · à changer

- Taille du fichier : 32 790 caractères.
- Ligne de 741 caractères ; passage touché, mot pour mot :

> l'acompte est la provision sur honoraires : il désigne la version signée de la lettre de mission du dossier

- Pourquoi : Même raison que B11.
- À changer : Même changement que B11 ; selon PO1.
- Ligne commune avec W29 : non.

### B13 · `.claude/rules/catalogue.md:76` · à changer

- Taille du fichier : 31 932 caractères.
- Ligne entière :

> - Import (décision de Claude, option recommandée) : les clients et les services s'importent par un fichier CSV dans un établissement, les fournisseurs dans l'espace de la société, par qui peut les créer : un modèle à télécharger, un aperçu ligne par ligne, les doublons signalés comme à la saisie, les lignes en erreur écartées avec leur raison, puis « Importer » ; le fichier suit les règles des fichiers reçus ; un produit suivi en stock ne s'importe jamais.

- Passage touché :

> les clients et les services s'importent par un fichier CSV dans un établissement

- Pourquoi : Dans un établissement d'un cabinet, une fiche client ne naît que du dossier d'un client lié : l'import de clients contournerait la garde.
- À changer : Dire que, dans un établissement d'un cabinet, seuls les services s'importent, jamais les clients.
- Ligne commune avec W29 : non.

## C. Gratuité du cabinet, sans condition et sans limite, et place des documents

### C1 · `CLAUDE.md:68` · à changer

- Taille du fichier : 22 308 caractères.
- Ligne entière :

> | Abonnements, suite : le forfait et les neuf fonctions, leurs liens et leur plafond, cabinet à part, menus et contrôle des fonctions, options (établissements, comptes, factures en plus), factures comptées et alertes, « Stockage » (la place des documents déposés : `place-des-documents.md`), ajout et retrait d'une fonction et leurs gardes, ce que cache un retrait, prix gardés, paiement à l'année, conditions générales | `abonnements-formules.md` |

- Passage touché :

> cabinet à part

- Pourquoi : Le sommaire nomme une règle qui devient « cabinet gratuit ».
- À changer : « cabinet gratuit ».
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace A43.

### C2 · `.claude/rules/abonnements-formules.md:27` · à changer

- Taille du fichier : 34 475 caractères.
- Ligne entière :

> - Un cabinet d'expertise comptable a son abonnement à part, qui suit sa page dédiée : le forfait, les fonctions, le plafond et les options de ce fichier ne valent que pour une société « Entreprise » ; un cabinet n'a jamais « Votre comptable » ; ce que paie un cabinet et comment son abonnement se compte s'écrivent avec cette page, aux prix que décide l'éditeur (décision de l'éditeur).

- Pourquoi : Décision de l'éditeur : tout PILIQI est gratuit pour un cabinet, sans condition et sans limite (membres, établissements, place, factures) ; la « page dédiée » n'a plus d'objet.
- À changer : Récrire : gratuit sans condition ; le forfait, les fonctions, le plafond et les options ne valent que pour une société « Entreprise » ; un cabinet n'a jamais « Votre comptable » ; seule la commission d'un paiement par lien Stripe le touche, retenue par Stripe et facturée chaque mois déjà réglée (P1 et P5, acceptées le 24/12 ; renvoi au fichier de la commission). Son titre est cité par cinq lignes (A4, C6, C7, C15, C20).
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace A25.

### C3 · `.claude/rules/abonnements-formules.md:31` · à changer

- Taille du fichier : 34 475 caractères.
- Ligne de 1 841 caractères ; passage touché, mot pour mot :

> tant que la page dédiée de l'abonnement d'un cabinet d'expertise comptable ne fixe pas ce qu'il prend, ni cette garde, ni les menus, ni une règle qui dit « avec » ou « sans » une fonction ne refusent ni ne cachent à un cabinet ce qui lui sert

- Pourquoi : La condition d'attente tombe : un cabinet a pour toujours tout ce qui lui sert.
- À changer : Dire que la garde des fonctions laisse toujours passer un cabinet pour ce qui lui sert, ce qu'un cabinet n'a jamais lui restant refusé.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace A26.

### C4 · `.claude/rules/abonnements-formules.md:53` · à compléter

- Taille du fichier : 34 475 caractères.
- Ligne entière :

> - Les conditions générales, acceptées avant la validation et avant tout paiement, disent dans leur partie « Abonnement » le forfait, chaque fonction et son prix HT, le plafond, les options, les factures au-delà, le devis au-delà de 500 factures par mois, la place comprise des documents déposés, le refus d'un dépôt qui la dépasserait et que rien ne s'efface, le paiement à l'année d'avance et non remboursé, la date d'effet de chaque ajout, retrait et résiliation ; tous les prix s'affichent hors taxes, PILIQI ne s'adressant qu'à des professionnels pour leur activité (C. civ., art. 1119 et 1127-1 ; C. com., L. 441-1 ; C. conso., article liminaire) (décision de l'éditeur, précisée par Claude, option recommandée).

- Passage touché :

> Les conditions générales, acceptées avant la validation et avant tout paiement, disent dans leur partie « Abonnement »

- Pourquoi : Q12 a : les conditions générales disent que l'accès du cabinet est gratuit.
- À changer : Ajouter que l'accès d'un cabinet est gratuit, sans condition ; la partie commission relève de l'autre relevé.
- Ligne commune avec W29 : non.
- Ancien relevé : Complète B4 (partie cabinet seulement).

### C5 · `.claude/rules/abonnements-formules.md:55` · à changer

- Taille du fichier : 34 475 caractères.
- Ligne de 2 239 caractères ; passage touché, mot pour mot :

> un cabinet d'expertise comptable suit sa page dédiée

- Pourquoi : Plus de page dédiée.
- À changer : Dire qu'un cabinet passe toujours la garde pour ce qui lui sert (C3).
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace la partie cabinet de A6.

### C6 · `.claude/rules/abonnements.md:15` · à changer

- Taille du fichier : 33 176 caractères.
- Ligne de 1 985 caractères ; passage touché, mot pour mot :

> un cabinet d'expertise comptable suivant sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part », abonnements-formules.md)

- Pourquoi : Plus de page dédiée ; le titre cité change.
- À changer : Dire qu'un cabinet a PILIQI gratuit, avec le renvoi au nouveau titre.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace A27.

### C7 · `.claude/rules/abonnements.md:20` · à changer

- Taille du fichier : 33 176 caractères.
- Ligne de 761 caractères ; passage touché, mot pour mot :

> un cabinet d'expertise comptable suivant sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part »)

- Pourquoi : Même raison.
- À changer : Même changement.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace A28.

### C8 · `.claude/rules/abonnements.md:23` · à compléter

- Taille du fichier : 33 176 caractères.
- Ligne entière :

> - Chaque société a un abonnement, une seule ligne en cours, de sa validation à sa résiliation ou à sa révocation ; rien n'est facturé avant la validation, et il n'y a pas de période d'essai (décision de Claude, option recommandée).

- Pourquoi : Un cabinet gratuit garde-t-il une ligne d'abonnement (sans prix) de sa validation à sa résiliation ? Elle porte aujourd'hui la résiliation, la suspension et la réactivation.
- À changer : Selon PO11 : dire qu'un cabinet a une ligne d'abonnement sans prix, qui porte sa résiliation et sa suspension, ou qu'il n'en a pas.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace C57.

### C9 · `.claude/rules/abonnements.md:28` · à changer

- Taille du fichier : 33 176 caractères.
- Ligne de 782 caractères ; passage touché, mot pour mot :

> un cabinet d'expertise comptable suit sa page dédiée

- Pourquoi : Plus de page dédiée.
- À changer : Dire qu'un cabinet ne paie aucun abonnement.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace A29.

### C10 · `.claude/rules/abonnements.md:32` · à changer

- Taille du fichier : 33 176 caractères.
- Ligne entière :

> - Chaque société paie son propre abonnement : un cabinet le sien, selon sa page dédiée ; un client invité par lui, ou venu par la déclaration de son expert-comptable, paie le sien, comme toute société ; aucune facture ne parle d'une autre société (décision de Claude, option recommandée).

- Passage touché :

> un cabinet le sien, selon sa page dédiée

- Pourquoi : Le cabinet ne paie aucun abonnement ; ses clients paient le leur ; seule la commission de ses paiements par lien lui est facturée (P5, acceptée le 24/12).
- À changer : Dire qu'un cabinet ne paie aucun abonnement, seulement la commission de ses paiements par lien ; « un client invité par lui [...] paie le sien » demeure.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace A30.

### C11 · `.claude/rules/abonnements.md:33` · à changer

- Taille du fichier : 33 176 caractères.
- Ligne entière :

> - L'abonnement commence à la validation, après l'écran « Votre abonnement commence » (celui d'un cabinet d'expertise comptable suivant sa page dédiée), qui en montre le forfait, les fonctions, la ligne du plafond s'il s'applique, le paiement, chaque ligne de prix HT et TTC par mois, ou pour l'année, les établissements et les comptes comptés dès ce jour et la date de la première facture ; l'e-mail de la validation en accuse réception, avec ce prix et la version des conditions acceptées, dont la partie « Abonnement » dit, avant tout paiement, le paiement à l'année d'avance et non remboursé ; il dure sans terme fixé (C. civ., art. 1119, 1127-1 à 1127-3) (décision de Claude, option recommandée).

- Passage touché :

> (celui d'un cabinet d'expertise comptable suivant sa page dédiée)

- Pourquoi : Un cabinet n'a ni prix ni écran « Votre abonnement commence » à montrer.
- À changer : Dire ce que voit un cabinet à sa validation (aucun écran d'abonnement, ou un écran qui dit la gratuité), selon PO11.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace A31.

### C12 · `.claude/rules/abonnements.md:34` · à changer

- Taille du fichier : 33 176 caractères.
- Ligne de 764 caractères ; passage touché, mot pour mot :

> celle d'un établissement d'un cabinet d'expertise comptable ne montrant que ce que dit sa page dédiée : « Compris dans votre forfait » s'il devient l'établissement compris ; sinon le prix d'un établissement en plus en vigueur

- Pourquoi : Un établissement d'un cabinet est gratuit et sans limite.
- À changer : Dire que la création d'un établissement d'un cabinet ne montre aucun prix.
- Ligne commune avec W29 : non pour le texte : W29 l'a vérifiée et laissée.
- Ancien relevé : Remplace C34.

### C13 · `.claude/rules/abonnements.md:38` · à changer

- Taille du fichier : 33 176 caractères.
- Ligne de 769 caractères ; passage touché, mot pour mot :

> le cabinet a son propre abonnement, dans son espace, selon sa page dédiée.

- Pourquoi : Plus de page dédiée ; le cabinet garde une page « Abonnement » qui dit « [x] utilisés ».
- À changer : Dire que le cabinet a sa page « Abonnement », gratuite, dans son espace.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace A32.

### C14 · `.claude/rules/abonnements.md:92` · à changer

- Taille du fichier : 33 176 caractères.
- Ligne entière :

> - La tâche de facturation du mois lit aussi, une société à la fois, le compte des factures de chacun de ses établissements et de la société, par jour, le nombre de ses comptes comptés par jour, les jours où la société ou chacun de ses établissements est suspendu par l'éditeur, avec le motif, jamais une facture ni un compte ; d'un cabinet d'expertise comptable, elle ne lit que ce que dira sa page dédiée, jamais une table d'un lien ni rien d'un client (décision de Claude, option recommandée).

- Passage touché :

> d'un cabinet d'expertise comptable, elle ne lit que ce que dira sa page dédiée, jamais une table d'un lien ni rien d'un client

- Pourquoi : Un cabinet ne paie aucun abonnement ; seule la facture mensuelle de ses commissions le vise (P5, acceptée le 24/12 ; relevé de la commission).
- À changer : Dire qu'elle ne lit d'un cabinet que ce que demande la facture de ses commissions ; « jamais une table d'un lien ni rien d'un client » reste vrai.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace A33.

### C15 · `.claude/rules/cabinets.md:97` · à changer

- Taille du fichier : 39 471 caractères.
- Ligne entière :

> - L'abonnement d'un cabinet suit sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part ») ; chaque client, invité ou venu par la déclaration de son expert-comptable, paie le sien ; le lien et la déclaration ne valent qu'avec « Votre comptable » du client, et un client qui la retire voit le lien finir le jour où le retrait prend effet (décision de l'éditeur, précisée par Claude, option recommandée).

- Passage touché :

> L'abonnement d'un cabinet suit sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part »)

- Pourquoi : Le cabinet a PILIQI gratuit, sans condition.
- À changer : Dire qu'un cabinet a PILIQI gratuit, avec le renvoi au nouveau titre ; le reste de la ligne (chaque client paie le sien, lien avec « Votre comptable ») demeure ; c'est la place d'un renvoi court à Q11 si A4 ne le prend pas.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace A34.

### C16 · `.claude/rules/cabinets.md:99` · ricochet (peut rester)

- Taille du fichier : 39 471 caractères.
- Ligne entière :

> - Ce que voit un cabinet (décision de l'éditeur, précisée par Claude, option recommandée) : dans l'espace du cabinet, l'espace de sa société et le panneau de ses établissements, aucun menu, aucune palette, aucun tableau de bord, aucun « À faire », aucune cloche, aucun réglage, aucune étape de l'inscription ou de la création d'un établissement et aucun choix de son abonnement ne montre une fonction qui ne sert pas à un cabinet, celles des lignes qui suivent ; sa route rend « Page introuvable. », comme celle d'une activité non cochée, son geste est refusé sans rien écrire, et la base refuse ses données dans une société de ce type.

- Passage touché :

> aucun choix de son abonnement

- Pourquoi : Un cabinet ne choisit plus rien de son abonnement.
- À changer : Peut rester (« aucun choix » reste vrai) ; retirer si aucun écran de choix ne s'ouvre plus pour un cabinet (C18).
- Ligne commune avec W29 : non pour le texte : W29 l'a vérifiée et laissée.
- Ancien relevé : Remplace C38.

### C17 · `.claude/rules/cabinets.md:100` · à changer

- Taille du fichier : 39 471 caractères.
- Ligne entière :

> - Un établissement d'un cabinet n'a ni activité, ni caisse, caisse personnelle, ticket de vente, « Ma caisse », « Les caisses » ou « Réglages de la caisse », ni « Moyens de paiement », ses moyens étant fixes (espèces, carte, chèque, virement, prélèvement et, selon son abonnement, paiement en ligne ; jamais titres-restaurant ni chèques-vacances), ni produit, article fabriqué, stock, achat de marchandises ou fiche de fournisseur, ni devis, facture répétée, remise de fidélité, variante ou bon de livraison, ni vendeur ou tableau « Vendeurs », ni poste reconnu ; son catalogue n'a que ses services, et ses autorisations ne sont que celles des fonctions qu'il garde, jamais précochées.

- Passage touché :

> et, selon son abonnement, paiement en ligne

- Pourquoi : Gratuit sans condition, et « Paiement par lien » entre dans le forfait : le paiement en ligne lui est toujours ouvert.
- À changer : Retirer « selon son abonnement ».
- Ligne commune avec W29 : non pour le texte : W29 l'a vérifiée et laissée.
- Ancien relevé : Remplace A35.

### C18 · `.claude/rules/cabinets.md:102` · ricochet (peut rester)

- Taille du fichier : 39 471 caractères.
- Ligne entière :

> - L'espace de sa société n'a ni « Les caisses », ni « Fournisseurs », ni « Achats et dépenses » ; le choix de son abonnement ne lui montre jamais les devis, le stock et la fidélité, ni le lien avec un cabinet ou un expert-comptable déclaré pour lui-même ; le tableau de bord et les graphiques de ses établissements ne comptent que ses factures, ses avoirs et ses paiements (voir « Vendeurs et tableau de bord »).

- Passage touché :

> le choix de son abonnement ne lui montre jamais les devis, le stock et la fidélité

- Pourquoi : Le cabinet n'a plus de choix d'abonnement.
- À changer : Peut rester ; retirer la clause si aucun écran de choix ne s'ouvre plus pour un cabinet.
- Ligne commune avec W29 : non pour le texte : W29 l'a vérifiée et laissée.
- Ancien relevé : Remplace C39.

### C19 · `.claude/rules/charges-et-tva.md:12` · à changer

- Taille du fichier : 27 360 caractères.
- Ligne de 895 caractères ; passage touché, mot pour mot :

> un cabinet d'expertise comptable suivant sa page dédiée

- Pourquoi : Plus de page dédiée : un cabinet a toujours « Charges » pour ce qui lui sert (notes de frais, indemnités kilométriques).
- À changer : Dire qu'un cabinet a toujours cette page.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace A37.

### C20 · `.claude/rules/societe-et-etablissements.md:54` · à changer

- Taille du fichier : 34 290 caractères.
- Ligne entière :

> - L'abonnement (étape 12) compte les établissements de toute société « Entreprise » ; celui d'un cabinet d'expertise comptable suit sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part »).

- Passage touché :

> celui d'un cabinet d'expertise comptable suit sa page dédiée (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable a son abonnement à part »)

- Pourquoi : Les établissements d'un cabinet ne se comptent pas.
- À changer : Dire qu'un cabinet ne paie aucun établissement, avec le renvoi au nouveau titre.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace A38.

### C21 · `.claude/feuille-de-route.md:27` · à changer

- Taille du fichier : 23 329 caractères.
- Ligne de 1 153 caractères ; passage touché, mot pour mot :

> un cabinet d'expertise comptable selon sa page dédiée

- Pourquoi : Étape de la facturation des sociétés : le cabinet ne paie aucun abonnement.
- À changer : Dire « un cabinet d'expertise comptable gratuitement ».
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace A40.

### C22 · `.claude/rules/place-des-documents.md:13` · à compléter

- Taille du fichier : 19 471 caractères.
- Ligne entière :

> - Comptent, seuls, les fichiers que déposent les comptes de la société et qui se rangent dans ses tables : la pièce, les pages ajoutées et les documents joints d'un achat ou d'un avoir fournisseur, « Joindre la facture » compris ; la pièce d'une charge ou d'une note de frais ; les documents d'une fiche de fournisseur ; les dépôts et les pièces jointes que la société met elle-même dans les échanges qu'elle garde (dépôts, même à l'endroit d'une demande de son cabinet, réponses aux questions sur ses pièces, échanges avec l'expert-comptable déclaré) (décision de Claude, option recommandée).

- Passage touché :

> Comptent, seuls, les fichiers que déposent les comptes de la société et qui se rangent dans ses tables

- Pourquoi : Décision du 24/12 : ce que déposent chez la société le cabinet lié et l'expert-comptable déclaré compte dans sa place.
- À changer : Ajouter ces dépôts à « Comptent », avec leur exception « jamais refusés » (C24).
- Ligne commune avec W29 : non.

### C23 · `.claude/rules/place-des-documents.md:14` · à changer

- Taille du fichier : 19 471 caractères.
- Ligne de 1 528 caractères ; passages touchés, mot pour mot :

> ce que déposent chez leur client le cabinet lié et l'expert-comptable déclaré

> déclarations et accusés, paie, décisions des associés

- Pourquoi : La première clause devient fausse (24/12). La seconde exclut pour tous des natures que dépose surtout le cabinet (paie, décisions des associés, accusés).
- À changer : Retirer la première clause ; trancher si les natures de la seconde comptent quand le cabinet les dépose (point ouvert bloquant PO3).
- Ligne commune avec W29 : non.

### C24 · `.claude/rules/place-des-documents.md:16` · à changer

- Taille du fichier : 19 471 caractères.
- Ligne de 1 849 caractères ; passage touché, mot pour mot :

> sans « Stockage », si elle la dépasse, tout l'envoi se refuse

- Pourquoi : Un dépôt du cabinet ou de l'expert-comptable déclaré ne se refuse jamais, même au-delà de la place comprise.
- À changer : Ajouter l'exception : leur envoi s'ajoute toujours à la place du client, sous le même verrou, sans refus.
- Ligne commune avec W29 : non.

### C25 · `.claude/rules/place-des-documents.md:18` · ricochet (peut rester)

- Taille du fichier : 19 471 caractères.
- Ligne de 1 317 caractères ; passage touché, mot pour mot :

> la place restante écrite « 0 Mo » dès que la place utilisée atteint ou dépasse la place comprise

- Pourquoi : La place du client peut passer au-delà de 100 % par les dépôts du cabinet ; ses propres dépôts se refusent alors.
- À changer : Peut rester ; le message du refus vaut aussi au-delà de 100 %.
- Ligne commune avec W29 : non.

### C26 · `.claude/rules/place-des-documents.md:21` · à changer

- Taille du fichier : 19 471 caractères.
- Ligne de 1 442 caractères ; passage touché, mot pour mot :

> et au premier envoi refusé faute de place

- Pourquoi : Un dépôt du cabinet peut remplir la place sans qu'aucun envoi soit refusé : l'alerte « pleine » ne partirait pas.
- À changer : Faire partir l'alerte « pleine » aussi quand un dépôt du cabinet atteint la place comprise (texte selon PO12) ; les dépôts du cabinet comptent dans le seuil de 80 %.
- Ligne commune avec W29 : non.

### C27 · `.claude/rules/place-des-documents.md:22` · à compléter

- Taille du fichier : 19 471 caractères.
- Ligne de 897 caractères ; passages touchés, mot pour mot :

> la barre change de couleur à 80 % et pleine

> « Ne comptent pas : les documents faits par PILIQI, les factures électroniques reçues et les fichiers que la loi demande, comme le livre de police. »

- Pourquoi : La barre doit montrer une place au-delà de 100 % ; la phrase « Ne comptent pas » doit rester juste.
- À changer : Dire la barre au-delà de 100 % (PO12) ; la phrase peut rester si PO3 garde les natures exclues.
- Ligne commune avec W29 : non.

### C28 · `.claude/rules/place-des-documents.md:23` · à compléter

- Taille du fichier : 19 471 caractères.
- Ligne de 1 272 caractères ; passage touché, mot pour mot :

> dès la fin de « Stockage » chaque envoi qui compte se refuse tant que la place utilisée plus l'envoi dépasse la place comprise

- Pourquoi : Même après le retrait de « Stockage », un dépôt du cabinet ne se refuse pas.
- À changer : Ajouter « hors un dépôt du cabinet ou de l'expert-comptable déclaré ».
- Ligne commune avec W29 : non.

### C29 · `.claude/rules/place-des-documents.md:25` · à changer

- Taille du fichier : 19 471 caractères.
- Ligne entière :

> - Cabinet d'expertise comptable, dont l'abonnement est à part (décision de Claude, option recommandée) : sa place se compte de même, sur sa ligne de `place_documents`, avec les fichiers rangés dans ses tables : ses propres pièces, les pièces jointes de ses échanges, celles que ses clients y mettent comprises, et les fichiers que son équipe dépose dans ses dossiers ; tant que son abonnement ne fixe pas sa place comprise, aucun de ses envois ne se refuse faute de place et aucune alerte ne part, sa page d'abonnement disant « [x] utilisés », sans barre ; ce que son équipe dépose chez un client se range chez le client et ne compte dans aucune place (ci-dessus, « Ne comptent jamais »).

- Pourquoi : Décisions des 23 et 24/12 : la place du cabinet n'a pas de limite, sans condition ; ce qu'il dépose chez un client compte chez le client, jamais refusé.
- À changer : Récrire : place du cabinet sans limite, aucun refus ni aucune alerte, page « Abonnement » avec « [x] utilisés » sans barre ; dépôts chez un client comptés chez lui (renvoi à C22 et C24) ; retirer « dont l'abonnement est à part » et « tant que son abonnement ne fixe pas sa place comprise ».
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace A39.

### C30 · `.claude/rules/place-des-documents.md:26` · à changer

- Taille du fichier : 19 471 caractères.
- Ligne de 4 249 caractères ; passages touchés, mot pour mot :

> dépôt du cabinet lié et de l'expert-comptable déclaré chez un client, sans un mot sur la place

> un cabinet d'expertise comptable au-delà de 1 Go dont chaque envoi est accepté, sans refus, sans alerte et sans barre, tant que son abonnement ne fixe pas sa place comprise

- Pourquoi : Les tests suivent la règle du 24/12 et la place sans limite du cabinet.
- À changer : Sortir le dépôt du cabinet des envois « qui ne comptent jamais » ; ajouter : un dépôt du cabinet accepté place pleine et compté chez le client, puis un dépôt du client refusé ; de même pour l'expert-comptable déclaré ; alertes de 80 % et de place pleine nées d'un dépôt du cabinet ; deux dépôts simultanés du cabinet et du client à la limite (groupe `concurrence`) ; retirer « tant que son abonnement ne fixe pas sa place comprise ».
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace C40.

### C31 · `.claude/rules/vitesse-et-tables-de-totaux.md:97` · à changer

- Taille du fichier : 37 810 caractères.
- Ligne de 2 836 caractères ; passage touché, mot pour mot :

> et rend toujours oui, sans noter de seuil, pour un cabinet d'expertise comptable tant que son abonnement ne fixe pas sa place comprise

- Pourquoi : La fonction de la base doit rendre oui pour la place du cabinet (sans limite) et, pour un dépôt du cabinet chez un client, ajouter la taille à la place du client et noter le seuil franchi.
- À changer : Récrire la clause : oui sans seuil pour la place du cabinet ; oui, compté, seuil noté, pour un dépôt du cabinet ou de l'expert-comptable déclaré chez un client.
- Ligne commune avec W29 : non.

### C32 · `.claude/rules/tableau-de-bord.md:91` · ricochet (peut rester)

- Taille du fichier : 26 697 caractères.
- Ligne entière :

> - Dans un cabinet d'expertise comptable, les entrées de l'« À faire » de l'abonnement, des données personnelles du cabinet et de l'éditeur (ci-dessus) se montrent à son propriétaire à l'accueil de l'espace du cabinet, où sont ses pages « Abonnement » et « Données personnelles » (voir « Écrans »), et non dans l'espace de sa société ; le bloc « Votre société » ne les compte pas (décision de Claude, option recommandée).

- Passage touché :

> les entrées de l'« À faire » de l'abonnement

- Pourquoi : Un cabinet gratuit n'a plus d'entrée d'abonnement liée à un paiement : la commission est retenue par Stripe et sa facture du mois est déjà réglée (P1, acceptée le 24/12) ; restent le changement de prix annoncé (P6) et les entrées qui ne parlent pas d'argent.
- À changer : Peut rester ; le tri des entrées se fait à C34 (tableau-de-bord.md, l. 59).
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace C41.

### C33 · `.claude/rules/lois-a-relire.md:203` · à changer

- Taille du fichier : 38 108 caractères.
- Ligne entière :

> - **W28-1** (source non officielle) · Ordonnance n° 45-2138 du 19/09/1945, art. 2 et 24, dans sa version d'aujourd'hui sur Légifrance (lue seulement dans sa version en vigueur au 10/01/2022) ; code de déontologie des experts-comptables (décret n° 2012-432) après les décrets n° 2025-483 et n° 2025-506 ; code de la consommation, L. 616-1 : honoraires exclusifs de toute rémunération indirecte d'un tiers, honoraire lié à un résultat, médiateur de la consommation. Règles : `production-comptable-du-cabinet.md`, « Honoraires à facturer » ; `equipe-du-cabinet.md`, lettre de mission ; et toute règle future de l'abonnement des cabinets.

- Passage touché :

> et toute règle future de l'abonnement des cabinets

- Pourquoi : Q12 a : la gratuité du cabinet est la règle à relire avec la déontologie (honoraires exclusifs de toute rémunération indirecte d'un tiers) et la question écrite à l'Ordre.
- À changer : Nommer la règle de la gratuité (abonnements-formules.md, l. 27, C2) et la question à l'Ordre ; la mention du médiateur de la consommation (code de la consommation, L. 616-1) ne sert plus que si PO4 garde un client particulier (le foyer) ; lois-a-relire.md n'aura que 389 caractères de marge après W29.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace B30.

### C34 · `.claude/rules/tableau-de-bord.md:59` · à compléter

- Taille du fichier : 26 697 caractères.
- Ligne de 1 135 caractères ; passage touché, mot pour mot :

> moyen de paiement à ajouter avant le 15, carte qui expire, mandat révoqué ou caduc, facture de PILIQI en retard, suspension annoncée

- Pourquoi : P1, acceptée le 24/12 : un cabinet n'enregistre aucun moyen de paiement et la facture de ses commissions est déjà réglée ; sans exception écrite, « moyen de paiement à ajouter » s'afficherait à tout cabinet.
- À changer : Dire que, pour un cabinet, ni moyen de paiement à ajouter, ni carte, ni mandat, ni facture de PILIQI en retard, ni suspension pour impayé n'entrent à l'« À faire » ; restent le changement de prix annoncé (de la commission) et les autres entrées de la ligne qui le concernent.
- Ligne commune avec W29 : non.
- Ancien relevé : Remplace C48.

## D. Lignes vérifiées et laissées

Relues pour les trois sujets ; leur texte reste. Chacune avec son passage, mot pour mot.

### D1 · `.claude/rules/cabinets.md:16`

> N'existent qu'avec un cabinet lié

- Pourquoi elle reste : P10 : un client lié sans « Comptabilité » reste comme aujourd'hui.
- Taille du fichier : 39 471 caractères ; ligne commune avec W29 : non.

### D2 · `.claude/rules/cabinets.md:53`

> Tant que le lien n'est pas actif, le cabinet ne connaît de cette société que le SIREN qu'il a saisi.

- Pourquoi elle reste : Reste vrai avec Q8 a.
- Taille du fichier : 39 471 caractères ; ligne commune avec W29 : non.

### D3 · `.claude/rules/equipe-du-cabinet.md:64`

> changer d'établissement crée, dans la même transaction, la fiche client dans le nouvel établissement ou reprend celle qui y existe

- Pourquoi elle reste : Reste vrai pour un dossier lié ; la garde N3 s'y applique.
- Taille du fichier : 25 283 caractères ; ligne commune avec W29 : non pour le texte : W29 l'a vérifiée et laissée.

### D4 · `.claude/rules/isolation-cabinets.md:33`

> le seul état de la société d'un client lié (active, suspendue, résiliée, close)

- Pourquoi elle reste : La gratuité sans condition ne lit rien des clients : l'ancienne lecture nouvelle tombe.
- Taille du fichier : 28 977 caractères ; ligne commune avec W29 : non.
- Ancien relevé : B29 tombe.

### D5 · `.claude/rules/isolation-cabinets.md:40`

> les factures d'honoraires de ce client dans l'établissement de facturation du dossier

- Pourquoi elle reste : Lecture gardée, en lecture seule, pour un dossier au lien terminé (Q9 a).
- Taille du fichier : 28 977 caractères ; ligne commune avec W29 : non pour le texte : W29 l'a vérifiée et laissée.

### D6 · `.claude/rules/isolation-cabinets.md:64`

> hors le refus d'inviter le SIREN d'une société inscrite comme cabinet

- Pourquoi elle reste : Reste, porté par la fenêtre « Inviter un client ».
- Taille du fichier : 28 977 caractères ; ligne commune avec W29 : non.

### D7 · `.claude/rules/isolation-et-lectures.md:51`

> la fin du lien, le retrait d'une case, d'un partage ou d'un établissement et le changement d'un rôle verrouillent la ligne du lien en écriture

- Pourquoi elle reste : La garde N3 s'appuie sur ce verrou pour la paire « fin du lien, émission ».
- Taille du fichier : 27 061 caractères ; ligne commune avec W29 : non.

### D8 · `.claude/rules/comptes-et-equipe.md:66`

> et jamais le foyer fiscal d'un dirigeant

- Pourquoi elle reste : Q10 a garde le foyer hors de la société.
- Taille du fichier : 30 115 caractères ; ligne commune avec W29 : non.

### D9 · `.claude/rules/comptes-et-equipe.md:70`

> Le foyer fiscal d'un dirigeant n'est jamais une donnée de la société et ne se lit jamais depuis une société

- Pourquoi elle reste : Même raison.
- Taille du fichier : 30 115 caractères ; ligne commune avec W29 : non.

### D10 · `.claude/rules/facture-electronique.md:63`

> le lettrage du cabinet ne sert qu'aux ventes faites hors de PILIQI

- Pourquoi elle reste : Couvre déjà les clients que le cabinet facture hors de PILIQI.
- Taille du fichier : 35 759 caractères ; ligne commune avec W29 : non.

### D11 · `.claude/rules/tva-exigible-et-regimes.md:30`

> le lettrage du cabinet ne sert qu'aux ventes faites hors de PILIQI

- Pourquoi elle reste : Même raison.
- Taille du fichier : 23 419 caractères ; ligne commune avec W29 : non.

### D12 · `.claude/rules/production-comptable-du-cabinet.md:29`

> La facture d'honoraires est une facture ordinaire de cet établissement

- Pourquoi elle reste : W30 n'y change rien ; W29 la change.
- Taille du fichier : 14 818 caractères ; ligne commune avec W29 : oui : W29 change cette ligne (sa proposition).

### D13 · `.claude/rules/abonnements.md:63`

> laissent la société sans moyen de paiement

- Pourquoi elle reste : P1, acceptée le 24/12 : la commission est retenue par Stripe ; un cabinet n'enregistre aucun moyen de paiement, et la ligne ne vise qu'un mandat ou une carte qui cesse.
- Taille du fichier : 33 176 caractères ; ligne commune avec W29 : non.
- Ancien relevé : C61 laissée.

### D14 · `.claude/rules/abonnements.md:68`

> Une facture non payée à son échéance est en retard

- Pourquoi elle reste : P1 : la facture des commissions est déjà réglée ; un cabinet n'est jamais en retard.
- Taille du fichier : 33 176 caractères ; ligne commune avec W29 : non.
- Ancien relevé : C62 : sa partie commission relève de l'autre relevé.

### D15 · `.claude/rules/abonnements-formules.md:37`

> ni le cabinet lié, ni l'expert-comptable déclaré

- Pourquoi elle reste : Les comptes du forfait sont ceux d'une société « Entreprise » (C2) ; les membres du cabinet sont sans limite.
- Taille du fichier : 34 475 caractères ; ligne commune avec W29 : non pour le texte : W29 l'a vérifiée et laissée.

### D16 · `.claude/rules/abonnements-formules.md:42`

> une société invitée par son cabinet les choisit sur la page de son invitation

- Pourquoi elle reste : Reste vrai : le client invité paie son abonnement.
- Taille du fichier : 34 475 caractères ; ligne commune avec W29 : non.

### D17 · `.claude/rules/emails-audit-fichiers.md:49`

> S'inscrivent aussi au journal d'audit de la société chaque geste de l'abonnement

- Pourquoi elle reste : Gratuité sans condition : aucune gratuité acquise ou perdue à inscrire.
- Taille du fichier : 33 557 caractères ; ligne commune avec W29 : non.
- Ancien relevé : B40 tombe pour sa partie cabinet.

### D18 · `.claude/rules/administration-de-l-editeur.md:69`

> les sociétés, cabinets, établissements

- Pourquoi elle reste : Les statistiques comptent les cabinets ; rien à changer.
- Taille du fichier : 31 528 caractères ; ligne commune avec W29 : non.

### D19 · `.claude/rules/ecrans.md:102`

> « Abonnement » ni « Assistance de PILIQI », qui ne sont que dans l'espace du cabinet

- Pourquoi elle reste : La page « Abonnement » du cabinet reste (« [x] utilisés »).
- Taille du fichier : 35 427 caractères ; ligne commune avec W29 : non.
- Ancien relevé : C43 laissée.

### D20 · `.claude/rules/echanges-cabinet-client.md:27`

> lue par l'équipe du dossier en lecture seule après la fin du lien

- Pourquoi elle reste : Déjà conforme à Q9 a.
- Taille du fichier : 9 886 caractères ; ligne commune avec W29 : non.

### D21 · `.claude/rules/catalogue.md:80`

> Une fiche de client ne se copie jamais d'un établissement à un autre

- Pourquoi elle reste : Reste vrai ; le changement d'établissement de facturation crée la fiche (equipe-du-cabinet.md, l. 64).
- Taille du fichier : 31 932 caractères ; ligne commune avec W29 : non.

### D22 · `.claude/rules/tables-de-la-base.md:47`

> Une table d'un dossier du cabinet vise ses voisines du même dossier

- Pourquoi elle reste : Reste vrai.
- Taille du fichier : 37 448 caractères ; ligne commune avec W29 : non.

### D23 · `CLAUDE.md:48`

> ce que voit un cabinet

- Pourquoi elle reste : Sommaire ; reste vrai.
- Taille du fichier : 22 308 caractères ; ligne commune avec W29 : non.
- Ancien relevé : C44 laissée.

### D24 · `CLAUDE.md:50`

> foyer fiscal

- Pourquoi elle reste : Sommaire ; reste vrai.
- Taille du fichier : 22 308 caractères ; ligne commune avec W29 : non.

### D25 · `CLAUDE.md:51`

> dossiers, établissement de facturation

- Pourquoi elle reste : Sommaire ; reste vrai.
- Taille du fichier : 22 308 caractères ; ligne commune avec W29 : non.

### D26 · `CLAUDE.md:86`

> cabinet, tests

- Pourquoi elle reste : Sommaire ; reste vrai.
- Taille du fichier : 22 308 caractères ; ligne commune avec W29 : non.
- Ancien relevé : C53 laissée.

### D27 · `.claude/feuille-de-route.md:15`

> invitation d'un client par son

- Pourquoi elle reste : Reste vrai (« invitation d'un client par son SIREN ») ; W29 change la ligne.
- Taille du fichier : 23 329 caractères ; ligne commune avec W29 : oui : W29 change cette ligne (sa proposition).

### D28 · `.claude/feuille-de-route.md:16`

> un cabinet d'expertise comptable vérifié, avec son propriétaire et deux collaborateurs, lié à deux des sociétés

- Pourquoi elle reste : Reste vrai ; W29 change la ligne.
- Taille du fichier : 23 329 caractères ; ligne commune avec W29 : oui : W29 change cette ligne (sa proposition).

### D29 · `.claude/rules/abonnements-formules.md:15`

> Décisions de l'éditeur sur le forfait, les fonctions, leurs liens et leur plafond

- Pourquoi elle reste : En-tête du fichier : il ne nomme pas aujourd'hui l'abonnement à part du cabinet, que tient la l. 27 (C2) ; la gratuité peut y rester sans être nommée, comme lui, ou s'y ajouter en deux mots si la marge le permet.
- Taille du fichier : 34 475 caractères ; ligne commune avec W29 : non.
- Ancien relevé : C1, partie cabinet ; sa partie commission reste à l'autre relevé.

### D30 · `.claude/rules/abonnements.md:43`

> aucune facture sans jour compté

- Pourquoi elle reste : Reste vrai et sert la gratuité : un cabinet n'a aucun jour compté, donc aucune facture d'abonnement ; la facture mensuelle de ses commissions (P5, acceptée le 24/12) relève de l'autre relevé.
- Taille du fichier : 33 176 caractères ; ligne commune avec W29 : non.
- Ancien relevé : B12, partie cabinet ; sa partie commission reste à l'autre relevé.

### D31 · `.claude/rules/abonnements.md:94`

> La tâche des relances et de la suspension pour impayé lit les factures de PILIQI dues par leur échéance

- Pourquoi elle reste : P1, acceptée le 24/12 : la facture des commissions est déjà réglée ; un cabinet n'a jamais de facture de PILIQI due, et cette tâche n'a rien à lire de lui.
- Taille du fichier : 33 176 caractères ; ligne commune avec W29 : non.
- Ancien relevé : C20 tombe pour le cabinet (aucun impayé de commissions).

### D32 · `.claude/rules/isolation-et-lectures.md:79`

> Abonnements (tâche de facturation du mois

- Pourquoi elle reste : La gratuité sans condition ne demande aucune lecture qui l'établisse : rien à ajouter pour le cabinet ; la lecture des commissions relève de l'autre relevé.
- Taille du fichier : 27 061 caractères ; ligne commune avec W29 : non.
- Ancien relevé : B19, partie cabinet (la lecture qui établissait la gratuité tombe).

### D33 · `.claude/rules/lois-a-relire.md:183`

> contrat d'abonnement, prix, fin, paiement et conservation

- Pourquoi elle reste : S169 garde le contrat d'abonnement ; la gratuité du cabinet se relit avec W28-1 (l. 203, C33), qui vise la déontologie.
- Taille du fichier : 38 108 caractères ; ligne commune avec W29 : non.
- Ancien relevé : B39, partie cabinet (portée par C33) ; sa partie commission reste à l'autre relevé.

### D34 · `.claude/rules/nouveau-piliqi.md:31`

> réécrit L82 (compte Stripe de la société, Stripe seul) et L83 (forfait, fonctions et plafond, options, factures comptées, place des documents déposés, paiement à l'année)

- Pourquoi elle reste : Le relevé des lots range chaque section des règles dans un lot : la gratuité du cabinet (abonnements-formules.md, l. 27) va à L83, la garde « client lié », la fenêtre « Inviter un client » et le dossier au lien terminé aux lots du cabinet ; aucun lot à nommer ici pour ce relevé.
- Taille du fichier : 15 848 caractères ; ligne commune avec W29 : non.
- Ancien relevé : B36, partie cabinet ; sa partie commission reste à l'autre relevé.
## Règles nouvelles (aucune ligne existante)

Contenu à écrire, sans le texte final ; fichier d'accueil proposé, cabinets.md évité autant que possible (517 caractères de marge après W29).

### N1 · Naissance du dossier à l'acceptation

- Fichier d'accueil proposé : equipe-du-cabinet.md, à la place des l. 59 à 61 (A14 à A16).
- Le dossier d'un SIREN naît dans la transaction qui fait naître le lien : acceptation d'une invitation avec « Votre comptable », ajout de « Votre comptable » par une société dont l'invitation est « En attente », acceptation d'une demande de rattachement, rattachement d'une déclaration ; sans équipe, que le propriétaire compose.
- S'il existe un dossier au lien terminé du même SIREN, il est relié et redevient « lié » (PO10).
- Aucun dossier ne naît d'une invitation envoyée, refusée, retirée ou expirée, ni d'une validation sans « Votre comptable » ; aucun geste ne crée un dossier à la main.
- L'unicité (cabinet, SIREN) du dossier tient la concurrence : deux transactions du même SIREN n'en créent qu'un.
- Tests : chaque voie de naissance ; chaque cas sans dossier ; acceptation et rattachement de l'heure en même temps (groupe `concurrence`) ; le dossier né ne lit que ce que le lien ouvre.

### N2 · Fenêtre « Inviter un client » et liste des invitations

- Fichier d'accueil proposé : cabinets.md, l. 44 (A6), en remplacement de même longueur, ou equipe-du-cabinet.md si la place manque.
- La fenêtre demande le SIREN et l'adresse e-mail, et, selon PO2 et PO7, l'établissement de facturation et le téléphone ; mot de passe redemandé ; l'envoi porte son jeton (demandes-repetees.md, l. 23, « l'envoi d'une invitation »).
- Seul ce geste apprend qu'un SIREN est inscrit (demande de rattachement) ; le refus d'inviter le SIREN d'un cabinet reste (isolation-cabinets.md, l. 64).
- La liste des invitations montre les invitations ouvertes et « En attente », sans dossier ; « Nouveau dossier » quitte le menu du propriétaire (ecrans.md, l. 100).
- L'écran se dessine et ne se code qu'une fois son image acceptée par l'éditeur (protocole, point 8) ; chaque geste a son test en navigateur.

### N3 · Garde « client lié » dans un établissement du cabinet

- Fichier d'accueil proposé : equipe-du-cabinet.md, l. 65 (B5), production-comptable-du-cabinet.md, l. 28 (B7), et la lecture dans isolation-cabinets.md, à côté de la l. 39 (B10).
- Toute création d'une fiche client (seulement « Depuis un dossier », jamais à la main ni par import : A1, B13), toute émission d'une facture d'honoraires et toute réception d'une provision (B11, B12) exigent une fiche reliée à un dossier lié, c'est-à-dire à un lien actif.
- La garde se lit dans la transaction de l'écriture, la ligne du lien verrouillée en partage, contre la fin du lien qui la verrouille en écriture (isolation-et-lectures.md, l. 51).
- Elle ne lit que les dossiers et les liens du cabinet, jamais une société inscrite ; son refus, clair et en français, est le même que le SIREN soit inscrit, non inscrit ou celui d'un cabinet, et ne nomme aucune autre société ; son texte s'écrit avec l'écran.
- Restent permis sur une facture déjà émise, même lien fini : avoir, paiement noté, lien de paiement Stripe, relance (Q9 a).
- Tests : facturer un client lié, permis ; un dossier au lien terminé ou une fiche sans dossier, refusé ; limite de la fin du lien (dernier instant du jour d'effet et premier du lendemain) ; fin du lien et émission en même temps, un seul ordre (groupe `concurrence`) ; même refus pour un SIREN inscrit, non inscrit et de cabinet ; isolation (fiche d'un autre établissement du cabinet, dossier d'un autre cabinet) ; gestes en navigateur.

### N4 · Dossier au lien terminé

- Fichier d'accueil proposé : equipe-du-cabinet.md, l. 72 (A20), et production-comptable-du-cabinet.md, l. 28, 31 et 33 (B7, A25, A26).
- Lecture seule, gardé dix ans : l'équipe le lit selon ses rôles ; production, livrables et copie des échanges restent lisibles.
- Refusés : tout geste de production, échéance nouvelle, ligne d'« Honoraires à facturer », nouvelle facture, nouvelle provision, dépôt, question, lettre de mission.
- Permis : note de la fin de la relation dans la vigilance (A21) ; avoir, paiement et relance des factures déjà émises.
- Aucune entrée de l'« À faire » ne naît d'un dossier au lien terminé (A52).
- Tests : chaque geste refusé et chaque geste permis sur un dossier au lien terminé ; la reprise d'un lien (N1).

### N5 · Définition de « client lié » (Q11)

- Fichier d'accueil proposé : equipe-du-cabinet.md, « Dossiers du cabinet », avec un renvoi court depuis cabinets.md, l. 35 ou l. 97 (A4, C15).
- Un client lié est une société dont le lien avec le cabinet est actif, par « Votre comptable » ; le lien né d'un rattachement de déclaration en est un.
- Un client suspendu ou en impayé garde son lien selon les règles de suspension existantes ; la résiliation ou le retrait de « Votre comptable » finissent le lien (N4).
- La garde N3 lit l'état du lien, jamais la suspension de la société cliente (PO14).

### N6 · Foyer fiscal rattaché (Q10)

- Fichier d'accueil proposé : missions-du-cabinet.md, l. 46 (A29) ; isolation-cabinets.md, l. 54 (A34).
- Le dossier du foyer se rattache au dossier d'un client lié, par une clé composée (cabinet, dossier) ; il suit son lien, en lecture seule à la fin.
- Il reste une donnée du cabinet, que la société ne lit jamais (comptes-et-equipe.md, l. 66 et 70).
- Sa lettre de mission et ses honoraires : PO4 ; son équipe : PO9.
- Tests : création depuis un dossier lié, refus depuis un dossier au lien terminé, lecture seule après la fin du lien, jamais lu par la société.

### N7 · Gratuité du cabinet, sans condition ni limite

- Fichier d'accueil proposé : abonnements-formules.md, l. 27, récrite (C2), et l. 53 pour les conditions générales (C4).
- Un cabinet a PILIQI gratuit : membres, établissements, place et factures sans limite ; toutes les fonctions qui lui servent ; aucune facture d'abonnement ; ce qu'un cabinet n'a jamais lui reste refusé (cabinets.md, l. 99 à 102).
- Seule la commission d'un paiement par lien Stripe le touche, retenue par Stripe et facturée chaque mois, déjà réglée (P1 et P5, acceptées le 24/12 ; renvoi au fichier de la commission) : il n'enregistre aucun moyen de paiement et n'est jamais en retard (C34, D13, D14).
- Les conditions générales le disent ; la question écrite à l'Ordre est conseillée à l'éditeur (Q12 ; lois-a-relire.md, l. 203, C33).
- Tests : un cabinet sans client, avec beaucoup de membres et d'établissements, sans aucune facture d'abonnement ni entrée « moyen de paiement à ajouter » ; la garde des fonctions qui le laisse passer ; ce qu'un cabinet n'a jamais, toujours refusé.

### N8 · Dépôts du cabinet chez un client, comptés et jamais refusés (24/12)

- Fichier d'accueil proposé : place-des-documents.md, l. 13, 14, 16, 21, 23, 25 et 26 (C22 à C30), et vitesse-et-tables-de-totaux.md, l. 97 (C31).
- Ce que déposent chez un client le cabinet lié et l'expert-comptable déclaré compte dans la place du client, sous le même verrou que tout envoi, et ne se refuse jamais.
- La place du client peut passer 100 % ; ses propres envois se refusent alors, jusqu'à « Stockage » ; ses alertes comptent ces dépôts ; l'alerte « pleine » part aussi quand un dépôt du cabinet atteint la place comprise.
- La place du cabinet n'a pas de limite : aucun refus, aucune alerte, « [x] utilisés » sans barre.
- Tests : C30.

### N9 · Base et contrôle de l'isolation

- Fichier d'accueil proposé : fiches des tables du cahier (`cahier/2`) et `tables-de-la-base.md` seulement si une règle générale change.
- Contrainte de contrôle nommée des états du dossier (« lié », « au lien terminé ») ; unicité (cabinet, SIREN) gardée ; colonnes nouvelles de l'invitation (A33) ; clé du foyer vers le dossier (N6).
- `php artisan app:verifier-isolation` tenu à jour pour ces tables (protocole, point 6).

### N10 · Tests d'ensemble du lot

- Fichier d'accueil proposé : chaque fichier de règles nommé ci-dessus, et le plan du lot.
- Un dossier jamais créé avant l'acceptation ; facturer un client lié, permis, et tout autre, refusé ; la garde qui ne révèle aucun SIREN inscrit ; la concurrence « fin du lien, émission » ; l'import de clients refusé dans un établissement d'un cabinet ; la place (N8) ; la gratuité (N7) ; chaque geste de la fenêtre « Inviter un client », de la liste des invitations et du dossier au lien terminé, en navigateur (`tests/Browser`).

## Lignes communes avec W29

| Entrée | Ligne | Statut W29 | Ce que fait W30 | Coordination |
|---|---|---|---|---|
| A1 | `.claude/rules/cabinets.md:26` | vérifiée et laissée par W29 | à changer | Aucun conflit de texte ; W30 écrit seul. |
| A10 | `.claude/rules/cabinets.md:71` | vérifiée et laissée par W29 | à compléter | Aucun conflit de texte ; W30 écrit seul. |
| A17 | `.claude/rules/equipe-du-cabinet.md:63` | relevée par W29, non changée | à changer | W29 n'y change rien ; W30 écrit seul. |
| B2 | `.claude/rules/cabinets.md:24` | changée par W29 | à changer | W29 ajoute « comme le font les experts-comptables » ; W30 « à ses seuls clients liés » : un seul texte final. |
| B3 | `.claude/rules/cabinets.md:101` | vérifiée et laissée par W29 | à changer | Aucun conflit de texte ; W30 écrit seul. |
| B4 | `.claude/rules/inscription-et-verification.md:71` | changée par W29 | à changer | W29 retire l'étape « Votre facturation » ; W30 ajoute « à ses clients liés » : un seul texte final. |
| B5 | `.claude/rules/equipe-du-cabinet.md:65` | changée par W29 | à changer | W29 dit qui émet (propriétaire d'office, membres avec « Facturer ») ; W30 ajoute la garde « client lié » : un seul texte final. |
| B6 | `.claude/rules/equipe-du-cabinet.md:67` | changée par W29 | à changer | Conflit : W29 ajoute la rétractation d'une lettre signée avec un particulier ; W30 n'a plus de client particulier, hors le foyer (PO4, bloquant). |
| B7 | `.claude/rules/production-comptable-du-cabinet.md:28` | changée par W29 | à changer | W29 récrit les mensualités du forfait ; W30 ajoute « dossier lié seulement » et la fin du lien (PO1) : un seul texte final. |
| B8 | `.claude/rules/production-comptable-du-cabinet.md:30` | vérifiée et laissée par W29 | à compléter | Aucun conflit de texte ; W30 écrit seul. |
| B9 | `.claude/rules/missions-du-cabinet.md:47` | changée par W29 | à changer | Conflit : W29 donne au foyer une lettre signée hors de PILIQI et une facture à un particulier ; contraire à Q8 a et à la facturation réservée aux clients liés (PO4, bloquant). |
| B10 | `.claude/rules/isolation-cabinets.md:39` | vérifiée et laissée par W29 | à compléter | Aucun conflit de texte ; W30 écrit seul. |
| C12 | `.claude/rules/abonnements.md:34` | vérifiée et laissée par W29 | à changer | Aucun conflit de texte ; W30 écrit seul. |
| C16 | `.claude/rules/cabinets.md:99` | vérifiée et laissée par W29 | ricochet (peut rester) | Aucun conflit de texte ; W30 écrit seul. |
| C17 | `.claude/rules/cabinets.md:100` | vérifiée et laissée par W29 | à changer | Aucun conflit de texte ; W30 écrit seul. |
| C18 | `.claude/rules/cabinets.md:102` | vérifiée et laissée par W29 | ricochet (peut rester) | Aucun conflit de texte ; W30 écrit seul. |
| D3 | `.claude/rules/equipe-du-cabinet.md:64` | vérifiée et laissée par W29 | laissée | Aucun conflit de texte ; W30 écrit seul. |
| D5 | `.claude/rules/isolation-cabinets.md:40` | vérifiée et laissée par W29 | laissée | Aucun conflit de texte ; W30 écrit seul. |
| D12 | `.claude/rules/production-comptable-du-cabinet.md:29` | changée par W29 | laissée | W30 n'y touche pas ; le texte de W29 s'applique. |
| D15 | `.claude/rules/abonnements-formules.md:37` | vérifiée et laissée par W29 | laissée | Aucun conflit de texte ; W30 écrit seul. |
| D27 | `.claude/feuille-de-route.md:15` | changée par W29 | laissée | W30 n'y touche pas ; le texte de W29 s'applique. |
| D28 | `.claude/feuille-de-route.md:16` | changée par W29 | laissée | W30 n'y touche pas ; le texte de W29 s'applique. |
| — | `.claude/rules/production-comptable-du-cabinet.md` (fin) | deux lignes ajoutées par W29 (débours ; montants hors taxe des honoraires) | non touchées | La ligne des montants hors taxe vise « Honoraires à facturer », que W30 réserve aux dossiers liés (B7). |
| — | `.claude/rules/lois-a-relire.md` (fin) | ajout W29-1 | C33 change la l. 203 | La marge du fichier tombe à 389 caractères après W29. |

## Tailles des fichiers

| Fichier | Taille | Marge sous 40 000 | Après W29 (proposition) | Lignes de ce relevé |
|---|---|---|---|---|
| `.claude/feuille-de-route.md` | 23 329 | 16 671 | 23 438 (marge 16 562) | C21, D27, D28 |
| `.claude/rules/abonnements-formules.md` | 34 475 | 5 525 | inchangé | A49, A50, C2, C3, C4, C5, D15, D16, D29 |
| `.claude/rules/abonnements.md` | 33 176 | 6 824 | inchangé | C6, C7, C8, C9, C10, C11, C12, C13, C14, D13, D14, D30, D31 |
| `.claude/rules/administration-de-l-editeur.md` | 31 528 | 8 472 | 32 224 (marge 7 776) | D18 |
| `.claude/rules/cabinet-hors-des-etablissements.md` | 17 114 | 22 886 | inchangé | A31, A32 |
| `.claude/rules/cabinets.md` | 39 471 | 529 | 39 483 (marge 517) | A1, A2, A3, A4, A5, A6, A7, A8, A9, A10, B2, B3, C15, C16, C17, C18, D1, D2 |
| `.claude/rules/catalogue.md` | 31 932 | 8 068 | inchangé | B13, D21 |
| `.claude/rules/charges-et-tva.md` | 27 360 | 12 640 | inchangé | C19 |
| `.claude/rules/comptes-et-equipe.md` | 30 115 | 9 885 | 30 480 (marge 9 520) | D8, D9 |
| `.claude/rules/conservation-et-effacements.md` | 13 181 | 26 819 | inchangé | A51 |
| `.claude/rules/declaration-de-tva.md` | 25 385 | 14 615 | inchangé | A41 |
| `.claude/rules/demandes-repetees.md` | 20 627 | 19 373 | inchangé | A43, A44, A45 |
| `.claude/rules/documents-de-vente.md` | 32 790 | 7 210 | inchangé | B12 |
| `.claude/rules/echanges-cabinet-client.md` | 9 886 | 30 114 | inchangé | D20 |
| `.claude/rules/ecrans.md` | 35 427 | 4 573 | inchangé | A48, D19 |
| `.claude/rules/emails-audit-fichiers.md` | 33 557 | 6 443 | 33 506 (marge 6 494) | A46, A47, D17 |
| `.claude/rules/equipe-du-cabinet.md` | 25 283 | 14 717 | 25 978 (marge 14 022) | A11, A12, A13, A14, A15, A16, A17, A18, A19, A20, A21, B5, B6, D3 |
| `.claude/rules/facture-electronique.md` | 35 759 | 4 241 | inchangé | A40, D10 |
| `.claude/rules/inscription-et-verification.md` | 15 943 | 24 057 | 16 004 (marge 23 996) | B4 |
| `.claude/rules/isolation-cabinets.md` | 28 977 | 11 023 | inchangé | A33, A34, A35, A36, B10, D4, D5, D6 |
| `.claude/rules/isolation-et-lectures.md` | 27 061 | 12 939 | 27 524 (marge 12 476) | A37, A38, A39, D7, D32 |
| `.claude/rules/lois-a-relire.md` | 38 108 | 1 892 | 39 611 (marge 389) | C33, D33 |
| `.claude/rules/methodes-du-cabinet.md` | 19 442 | 20 558 | inchangé | A42 |
| `.claude/rules/missions-du-cabinet.md` | 19 958 | 20 042 | 20 317 (marge 19 683) | A27, A28, A29, A30, B9 |
| `.claude/rules/nouveau-piliqi.md` | 15 848 | 24 152 | inchangé | D34 |
| `.claude/rules/paiements-et-avoirs.md` | 23 261 | 16 739 | 23 198 (marge 16 802) | B11 |
| `.claude/rules/place-des-documents.md` | 19 471 | 20 529 | inchangé | C22, C23, C24, C25, C26, C27, C28, C29, C30 |
| `.claude/rules/production-comptable-du-cabinet.md` | 14 818 | 25 182 | 18 081 (marge 21 919) | A22, A23, A24, A25, A26, B7, B8, D12 |
| `.claude/rules/societe-et-etablissements.md` | 34 290 | 5 710 | 34 217 (marge 5 783) | C20 |
| `.claude/rules/tableau-de-bord.md` | 26 697 | 13 303 | 26 665 (marge 13 335) | A52, C32, C34 |
| `.claude/rules/tables-de-la-base.md` | 37 448 | 2 552 | inchangé | D22 |
| `.claude/rules/tva-exigible-et-regimes.md` | 23 419 | 16 581 | inchangé | D11 |
| `.claude/rules/vitesse-et-tables-de-totaux.md` | 37 810 | 2 190 | inchangé | A53, A54, A55, C31 |
| `CLAUDE.md` | 22 308 | 17 692 | 22 430 (marge 17 570) | B1, C1, D23, D24, D25, D26 |

Le calcul « après W29 » ajoute à la taille d'aujourd'hui l'écart de longueur de chaque ligne de la proposition de W29 et chaque ligne qu'elle ajoute en fin de fichier ; il redonne les tailles que W29 annonce (`cabinets.md` 39 483, `lois-a-relire.md` 39 611).

## Anciennes entrées du relevé « condition d'invitation »

- Reprises ici (remplacées, complétées, tombées ou laissées) : A6, A25, A26, A27, A28, A29, A30, A31, A32, A33, A34, A35, A36, A37, A38, A39, A40, A43, B4, B12, B19, B27, B28, B29, B30, B36, B39, B40, C1, C20, C33, C34, C35, C36, C37, C38, C39, C40, C41, C42, C43, C44, C48, C53, C57, C61, C62.
- Hors de ce relevé : A42 (`demonstration.md:40`, la carte) et toutes les entrées de la commission et du paiement par lien, qui restent à l'autre relevé, dont celles qui nomment le cabinet sans toucher ces trois sujets : A3 (`abonnements-formules.md:26`), A24 (`vitesse-et-tables-de-totaux.md:96`), B7 (`abonnements.md:82`), B41 (`administration-de-l-editeur.md:91`), C49 (`CLAUDE.md:37`), C52 (`administration-de-l-editeur.md:39`), C59 (`abonnements.md:60`) et C63 (`abonnements.md:85`) ; les parties commission de B12, B19, B36, B39, C1 et C20 y restent aussi.

## Points ouverts

### PO1 · Fin du lien, provision et travail non facturé · bloquant

- Question : Q9 a dit « aucune nouvelle facture ». Une provision reçue avant la fin du lien ne s'impute alors sur aucune facture finale, et le travail fait avant la fin (temps passé, forfait de la dernière période) ne se facture plus.
- Recommandation : permettre, pour un dossier au lien terminé, la seule facture des honoraires des périodes et du travail antérieurs à la fin du lien, qui impute la provision, ou à défaut le remboursement noté de la provision ; à soumettre à l'éditeur, car c'est une exception à « aucune nouvelle facture ».
- Lignes : B7, B11, B12, A20.

### PO2 · Établissement de facturation d'un dossier né d'un lien · bloquant

- Question : Choisi aujourd'hui « à la création du dossier » ; quand le cabinet a plusieurs établissements, rien ne le choisit plus, alors que la fiche client, chaque facture et la table de totaux du dossier le prennent pour clé.
- Recommandation : choisi dans la fenêtre « Inviter un client », proposé d'office s'il n'y en a qu'un ; pour un dossier né d'un rattachement de déclaration, l'établissement du siège d'office, que le propriétaire change ensuite.
- Lignes : A17, A33, A54, A55.

### PO3 · Natures que la place n'a jamais comptées, déposées par le cabinet · bloquant

- Question : place-des-documents.md, l. 14, exclut pour tous les déclarations et accusés, la paie et les décisions des associés ; or le cabinet en dépose beaucoup chez son client. La décision du 24/12 dit « chaque document ».
- Recommandation : même règle par nature que pour un dépôt du client lui-même (ces natures ne comptent jamais) ; les autres dépôts du cabinet comptent. À confirmer par l'éditeur.
- Lignes : C23, C27.

### PO4 · Lettre de mission et honoraires du foyer fiscal · bloquant

- Question : W29 propose une lettre du foyer « signée hors de PILIQI » et une facture à « sa fiche client de particulier, sans SIREN » (missions-du-cabinet.md, l. 47 ; equipe-du-cabinet.md, l. 67) ; W30 retire le dépôt d'une lettre signée hors de PILIQI (Q8 a) et ne facture que les clients liés.
- Recommandation : le foyer n'a dans PILIQI ni lettre ni facture, sa mission et ses honoraires restant hors de PILIQI, comme pour tout client qui n'est pas une société liée ; sinon, une exception écrite par l'éditeur. À trancher avant d'écrire W29 et W30.
- Lignes : A19, A29, A46, B3, B6, B9, C33.

### PO5 · Taille de cabinets.md · non bloquant

- Question : 39 471 caractères, 39 483 après W29 (517 de marge).
- Les changements de W30 dans ce fichier retirent plus qu'ils n'ajoutent (A1, A3, A6, C15, C17) ; les règles nouvelles vont ailleurs ; partager le fichier seulement s'il passe 40 000.
- Lignes : A1 à A10, B2, B3, C15 à C18.

### PO6 · Cabinet avant sa vérification · non bloquant

- Question : Il n'a aucun client lié, donc aucune facture d'honoraires possible : son établissement reste sans vente jusqu'à sa vérification.
- Voulu par la décision ; le dire dans la ligne A3.
- Lignes : A3.

### PO7 · Téléphone de l'invitation · non bloquant

- Question : Le téléphone saisi « dans son dossier » n'a plus de source.
- Recommandation : le retirer (le propriétaire complète sa société à l'activation) ; sinon l'ajouter à la fenêtre et à la table des invitations.
- Lignes : A7, A33, A38.

### PO8 · Import de relevés bancaires dans un dossier · non bloquant

- Question : En « Tenue par mon cabinet », la banque vient du partage de la banque ; l'import dans un dossier servait surtout au client non lié.
- Recommandation : le garder seulement s'il sert à « Recettes et dépenses » d'un client lié sans partage de la banque ; sinon le retirer.
- Lignes : A23, A24, A47.

### PO9 · Équipe du foyer fiscal · non bloquant

- Question : Le foyer avait sa propre équipe ; rattaché au dossier, garde-t-il la sienne ?
- Recommandation : il garde sa propre équipe, que le rattachement n'élargit pas (le foyer ne s'ouvre pas à l'équipe du dossier à ce seul titre).
- Lignes : A29, A34.

### PO10 · Dossier au lien terminé relié par un nouveau lien · non bloquant

- Question : Il redevient « lié » ; garde-t-il son équipe, ses rôles et son historique ?
- Recommandation : il garde son historique et ses travaux ; l'équipe se recompose, comme à toute naissance « sans équipe ».
- Lignes : A16, A50.

### PO11 · Ligne d'abonnement d'un cabinet gratuit · non bloquant

- Question : Une ligne sans prix porte-t-elle sa résiliation, sa suspension, sa réactivation et la facture mensuelle de ses commissions (P5, acceptée) ? Quel écran à sa validation ?
- Recommandation : une ligne sans prix, qui garde ces états et porte la facture de ses commissions, sans écran « Votre abonnement commence ».
- Lignes : C8, C11, C14, C32, C34.

### PO12 · Place du client au-delà de 100 % · non bloquant

- Question : Textes de la barre, de la place restante et de l'alerte « pleine » quand la place dépasse sans refus.
- Recommandation : barre pleine, « [1,2 Go] utilisés sur [1 Go] compris », place restante « 0 Mo », alerte « pleine » envoyée au premier dépôt du cabinet qui atteint la place comprise.
- Lignes : C25, C26, C27.

### PO13 · Pièces jointes du client dans un fil du cabinet · non bloquant

- Question : Elles comptent aujourd'hui dans la place du cabinet, désormais sans limite.
- Recommandation : les laisser ainsi ; elles ne pèsent sur personne.
- Lignes : C23, C30.

### PO14 · Client lié suspendu · non bloquant

- Question : La garde N3 lit le lien ; un client suspendu garde son lien selon les règles de suspension.
- Recommandation : la suspension du client n'empêche pas le cabinet de le facturer, seule la fin du lien l'empêche.
- Lignes : N3, N5.

### PO15 · Note de la fin de la relation sur un dossier au lien terminé · non bloquant

- Question : C'est un geste sur un dossier en lecture seule.
- Recommandation : exception écrite à la lecture seule (décision de Claude, option recommandée).
- Lignes : A21, N4.

Les questions d'argent P1 à P8 sont acceptées par l'éditeur (24/12) ; elles s'écrivent avec le relevé de la commission, ce relevé-ci n'en reprenant que l'effet sur le cabinet.
