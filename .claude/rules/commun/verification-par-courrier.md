---
paths:
  - "app/Domain/Tenancy/**/CodeDuCourrier*"
  - "app/Domain/Tenancy/**/PieceVerification*"
  - "app/Domain/Tenancy/**/VerificationSociete*"
  - "app/Integrations/EnvoiRecommande/**"
  - "app/Filament/Societe/**/CodeDuCourrier*"
  - "app/Filament/Cabinet/Pages/Verification*"
  - "tests/**/CodeDuCourrier*"
  - "app/Http/Controllers/CodeDuCourrier*"
---

# Vérification de la société par courrier

Envoi du courrier, son code, son QR code, son destinataire et son adresse, nouveau courrier et dépôt de pièces ; validation par le code ou par l’invitation acceptée d’un cabinet, attente du SIREN, page « Vérification » ; personne qui saisit le code et adresse de connexion du propriétaire. Lu par `societe/verification`, `cabinet/verification`, `acces/inscription`, `acces/connexion`, `societe/cabinet-comptable` et `editeur/a-traiter`.

## Règles

### Inscription et vérification de la société

- [INS18] Vérification de la société : un SIREN n'appartient qu'à une seule société dans tout PILIQI, parmi les sociétés qui l'ont pris, à leur abonnement ou par l'invitation d'un cabinet (INS80, « Essai gratuit »), dont l'inscription n'est pas close et qui ne sont ni effacées ni révoquées (index unique partiel ; une inscription close libère son SIREN, INS47, « Clôture de l'inscription »).
  - [INS24] Courrier recommandé :
    - [INS25] Quand la société a payé son abonnement, pour un mois ou pour une année, jamais avant (INS80, « Essai gratuit »), PILIQI contrôle par API que l'entreprise existe et est active au répertoire Sirene, lit au registre national des entreprises (INPI) le nom de son représentant légal et l'adresse officielle du siège, et envoie aussitôt, par l'API de La Poste, une lettre recommandée avec avis de réception au nom du représentant légal (une personne morale dirigeante, à l'attention de son représentant), remise contre signature au destinataire en personne, toujours à l'adresse officielle du siège, entrepreneur individuel compris ; un lien suivi, une société créée et un essai fini n'envoient rien (courrier au seul paiement de l'abonnement : décision de l'éditeur ; le reste : décision de Claude, option recommandée).
    - [INS26] Une association que le registre national des entreprises ne connaît pas reçoit ce courrier au nom de son représentant, à l'adresse officielle de son siège lue au répertoire Sirene.
    - [INS27] Pour une unité en diffusion partielle, la page « Vérification » ne montre avant la validation que le nom du destinataire et sa commune, jamais la voie.
    - [INS28] Si aucune adresse n'est lisible, la société s'abonne et paie sans qu'aucun courrier ne parte, ce que dit la page avant le paiement : l'éditeur en est prévenu, et le dépôt de pièces s'ouvre aussitôt.
    - [INS29] Elle porte un code unique, à usage unique, valable 30 jours, et un QR code qui ouvre la page où le saisir.
    - [INS30] Elle informe le représentant légal (RGPD, art. 14 ; décision de Claude) : qui écrit et pourquoi, quelles données (nom, qualité, adresse du siège) et d'où elles viennent (registre national des entreprises, ou répertoire Sirene pour une association), combien de temps elles se gardent, ses droits, et comment signaler une inscription qu'il n'a pas demandée.
    - [INS31] Un courrier ne part qu'après la confirmation de l'adresse, une seule fois par SIREN tant qu'une inscription attend, pour une entreprise active, dans la limite d'inscriptions permise par adresse IP.
    - [INS32] Un test anti-robot calculé par le navigateur (preuve de travail de quelques secondes), servi par PILIQI lui-même, sans site tiers ni image à reconnaître, protège la demande d'inscription, « Mot de passe oublié » et la page du code du courrier ; sa bibliothèque libre s'ajoute selon la règle des paquets (« Outillage »), et rien n'est envoyé à un tiers.
    - [INS33] Un seul nouveau courrier peut être demandé, au plus tôt 15 jours après le premier, le premier code ne valant plus ; ensuite, l'éditeur traite le cas à la main, sur pièces déposées dans l'application (un extrait Kbis ou du registre national des entreprises de moins de trois mois et une pièce d'identité du représentant légal, chiffrés), effacées dès sa décision et au plus tard 30 jours après leur dépôt, hors de la conservation de 10 ans des fichiers reçus (décision de Claude). Sa procédure ne valide jamais la société : après l'examen des pièces, elle fait partir un courrier, avec un nouveau code, à l'adresse du siège que montre l'extrait, ou refuse l'inscription (décision de Claude).
      - [INS34] La file « À traiter » de l'éditeur rappelle chaque dépôt au 20ᵉ jour ; au 30ᵉ jour sans décision, les pièces s'effacent, le propriétaire est invité à les déposer de nouveau, et le SIREN reste gardé 30 jours de plus pour ce nouveau dépôt ; sans nouveau dépôt dans ces 30 jours, l'inscription se clôt comme sans code ; il n'y a qu'un seul nouveau dépôt : s'il reste lui aussi sans décision à son 30ᵉ jour, l'inscription se clôt de même (décision de Claude, option recommandée).
    - [INS35] Vers une adresse de Saint-Pierre-et-Miquelon, que la lettre recommandée en ligne de La Poste ne dessert pas, PILIQI tente l'envoi par l'interface ; si elle le refuse, la procédure de l'éditeur envoie la lettre recommandée au guichet.
  - [INS36] Validation :
    - [INS37] Saisir le code valide la société qui s'inscrit elle-même : c'est la seule preuve pour elle, sans prestataire de vérification d'identité, sans accord d'un dirigeant, sans pièces ni connexion à la plateforme agréée.
    - [INS38] La seule autre voie est l'invitation acceptée d'un cabinet d'expertise comptable vérifié pour un SIREN libre (voir « Cabinets d'expertise comptable ») : le courrier recommandé ne sert qu'aux sociétés qui s'inscrivent elles-mêmes, et un rattachement à un cabinet ne valide jamais une société qui attend son code.
    - [INS39] Une société abonnée qui attend son code garde le SIREN 30 jours au plus après son dernier courrier, ou après son abonnement si aucun courrier n'est parti, et tant que des pièces déposées attendent la décision de l'éditeur (décision de Claude) ; aucune autre inscription de ce SIREN n'est acceptée, sans que la page ne révèle rien d'autre.
    - [INS40] Plusieurs demandes et plusieurs essais du même SIREN peuvent exister, sans qu'aucun ne l'apprenne ; le premier dont le paiement réussit prend le SIREN, sous un verrou et l'index unique du SIREN ; un autre reçoit, à l'inscription ou à « S'abonner », le seul refus du SIREN déjà pris (voir « Isolation des sociétés et des établissements, lectures permises hors portée », « Le refus d'inscrire un SIREN déjà pris »), sans rien créer ni envoyer (décision de Claude, option recommandée).
    - [INS41] La page « Vérification » de la société s'ouvre en lecture à tout administrateur et, dans un cabinet, « Vérification du cabinet » à tout membre du cabinet ; leurs gestes sont au propriétaire seul (voir « Comptes et équipe », « Gestes réservés au propriétaire »), et le représentant légal garde la page publique du code du courrier. Chacun n'y voit que les établissements de sa portée, et seul le propriétaire y ouvre les pièces déposées (décision de Claude).
  - [INS42] Propriétaire :
    - [INS43] La personne qui saisit le code devient propriétaire : la personne inscrite donne l'adresse e-mail et le mot de passe de son inscription, et ses comptes restent ; toute autre choisit alors son adresse e-mail et son mot de passe.
    - [INS44] Si ce n'est pas la personne inscrite, tous les comptes créés avant, le sien compris, sont retirés de la société.
    - [INS45] L'adresse qu'elle choisit est refusée si elle est déjà l'adresse de connexion d'un autre propriétaire, sans rien révéler d'autre que le refus.
    - [INS46] Cette adresse ne sert à se connecter et à « Mot de passe oublié » qu'une fois confirmée par un lien envoyé à cette adresse, valable 24 heures, suivi connecté à ce compte, qui la revérifie ; d'ici là, la personne se connecte avec son identifiant et son mot de passe ; un lien expiré, ou qui n'a pas pu partir, se redemande depuis le profil.
