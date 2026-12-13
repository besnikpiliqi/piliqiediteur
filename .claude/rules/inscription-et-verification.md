---
paths:
  - "app/Domain/Tenancy/**"
  - "app/Filament/Societe/**"
  - "app/Filament/EspaceDeLaSociete.php"
  - "tests/Feature/Societe/**"
  - "tests/Feature/Tenancy/**"
  - "tests/Feature/Editeur/**"
  - "**/*{Societe,Etablissement,Siren,Siret,Sirene,Inpi,Courrier,Inscription,Verification,Etablissement,Cession,Fermeture,Reouverture,TypeActivite,Regime,Editeur,Activite,Naf,Territoire}*"
  - "**/*{Societe,Etablissement,Siren,Siret,Sirene,Inpi,Courrier,Inscription,Verification,Etablissement,Cession,Fermeture,Reouverture,TypeActivite,Regime,Editeur,Activite,Naf,Territoire}*/**"
---
# Inscription et vérification de la société

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. La société, ses établissements, leurs territoires, leurs réglages et leurs activités sont dans « Société et établissements » (`societe-et-etablissements.md`).

## Décisions de l'éditeur

- Vérification de la société : un SIREN n'appartient qu'à une seule société dans tout PILIQI.
  - Une société s'inscrit avec son SIREN, son type d'activité et l'adresse e-mail et le mot de passe de son propriétaire, rien de plus.
  - Refus à l'inscription, d'après la catégorie juridique lue au répertoire Sirene, chacun avec sa raison :
    - une personne morale de droit public soumise au droit administratif (catégorie de niveau I « 7 » : commune, établissement public administratif), dont les recettes passent par un comptable public et la comptabilité publique, que PILIQI ne tient pas ; une personne morale de droit public soumise au droit commercial (niveau I « 4 » : établissement public industriel et commercial, régie) est acceptée ;
    - un assujetti unique à la TVA (catégorie « 2800 »).
  - PILIQI garde la date de création de l'entreprise lue au répertoire Sirene, relue à chaque revérification, sans rien changer d'enregistré (décision de Claude ; elle borne la dernière CA12, voir « TVA exigible et régimes de TVA »).
  - Courrier recommandé :
    - Une fois l'adresse confirmée par le lien d'inscription, PILIQI contrôle par API que l'entreprise existe et est active au répertoire Sirene, lit au registre national des entreprises (INPI) le nom de son représentant légal et l'adresse officielle du siège, et envoie aussitôt, par l'API de La Poste, une lettre recommandée avec avis de réception au nom du représentant légal (une personne morale dirigeante, à l'attention de son représentant), remise contre signature au destinataire en personne, toujours à l'adresse officielle du siège, entrepreneur individuel compris (décision de l'éditeur du 10/12/2026).
    - Une association que le registre national des entreprises ne connaît pas reçoit ce courrier au nom de son représentant, à l'adresse officielle de son siège lue au répertoire Sirene (décision de l'éditeur du 10/12/2026).
    - Pour une unité en diffusion partielle, la page « Vérification » ne montre avant la validation que le nom du destinataire et sa commune, jamais la voie (décision de l'éditeur du 10/12/2026).
    - Si aucune adresse n'est lisible, la société se crée sans qu'aucun courrier ne parte : l'éditeur en est prévenu, et le dépôt de pièces s'ouvre aussitôt (décision de l'éditeur du 10/12/2026).
    - Elle porte un code unique, à usage unique, valable 30 jours, et un QR code qui ouvre la page où le saisir.
    - Elle informe le représentant légal (RGPD, art. 14 ; décision de Claude du 09/12/2026) : qui écrit et pourquoi, quelles données (nom, qualité, adresse du siège) et d'où elles viennent (registre national des entreprises, ou répertoire Sirene pour une association), combien de temps elles se gardent, ses droits, et comment signaler une inscription qu'il n'a pas demandée.
    - Un courrier ne part qu'après la confirmation de l'adresse, une seule fois par SIREN tant qu'une inscription attend, pour une entreprise active, dans la limite d'inscriptions permise par adresse IP.
    - Un test anti-robot calculé par le navigateur (preuve de travail de quelques secondes), servi par PILIQI lui-même, sans site tiers ni image à reconnaître, protège la demande d'inscription, « Mot de passe oublié » et la page du code du courrier ; sa bibliothèque libre s'ajoute selon la règle des paquets (`outillage.md`), et rien n'est envoyé à un tiers (décision de l'éditeur du 10/12/2026).
    - Un seul nouveau courrier peut être demandé, au plus tôt 15 jours après le premier, le premier code ne valant plus ; ensuite, l'éditeur traite le cas à la main, sur pièces déposées dans l'application (un extrait Kbis ou du registre national des entreprises de moins de trois mois et une pièce d'identité du représentant légal, chiffrés), effacées dès sa décision et au plus tard 30 jours après leur dépôt, hors de la conservation de 10 ans des fichiers reçus (décision de Claude du 09/12/2026). Sa procédure ne valide jamais la société : après l'examen des pièces, elle fait partir un courrier, avec un nouveau code, à l'adresse du siège que montre l'extrait, ou refuse l'inscription (décision de Claude du 10/12/2026).
    - Vers une adresse de Saint-Pierre-et-Miquelon, que la lettre recommandée en ligne de La Poste ne dessert pas, PILIQI tente l'envoi par l'interface ; si elle le refuse, la procédure de l'éditeur envoie la lettre recommandée au guichet (décision du 08/12/2026).
  - Validation :
    - Saisir le code valide la société qui s'inscrit elle-même : c'est la seule preuve pour elle, sans prestataire de vérification d'identité, sans accord d'un dirigeant, sans pièces ni connexion à la plateforme agréée.
    - La seule autre voie est l'invitation acceptée d'un cabinet d'expertise comptable vérifié pour un SIREN libre (voir « Cabinets d'expertise comptable ») : le courrier recommandé ne sert qu'aux sociétés qui s'inscrivent elles-mêmes, et un rattachement à un cabinet ne valide jamais une société qui attend son code.
    - Une inscription qui attend son code garde le SIREN 30 jours au plus après son dernier courrier, ou après la création de la société si aucun courrier n'est parti, et tant que des pièces déposées attendent la décision de l'éditeur (décision de Claude du 10/12/2026) ; aucune autre inscription de ce SIREN n'est acceptée, sans que la page ne révèle rien d'autre.
    - La page « Vérification » de la société s'ouvre en lecture à tout administrateur et, dans un cabinet, « Vérification du cabinet » à tout membre du cabinet ; leurs gestes sont au propriétaire seul (voir « Comptes et équipe », « Gestes réservés au propriétaire »), et le représentant légal garde la page publique du code du courrier (décision de l'éditeur du 10/12/2026). Chacun n'y voit que les établissements de sa portée, et seul le propriétaire y ouvre les pièces déposées (décision de Claude du 10/12/2026).
  - Propriétaire :
    - La personne qui saisit le code devient propriétaire et choisit alors son adresse e-mail et son mot de passe.
    - Si ce n'est pas la personne inscrite, tous les comptes créés avant, le sien compris, sont retirés de la société.
    - L'adresse qu'elle choisit est refusée si elle est déjà l'adresse de connexion d'un autre propriétaire, sans rien révéler d'autre que le refus.
    - Cette adresse ne sert à se connecter et à « Mot de passe oublié » qu'une fois confirmée par un lien envoyé à cette adresse, valable 24 heures, suivi connecté à ce compte, qui la revérifie ; d'ici là, la personne se connecte avec son identifiant et son mot de passe ; un lien expiré, ou qui n'a pas pu partir, se redemande depuis le profil.
  - Clôture de l'inscription :
    - Sans code au bout de ces 30 jours, hors des pièces qui attendent encore la décision de l'éditeur, ou par la procédure de l'éditeur, pour un refus ou pour un type d'activité choisi par erreur, à la demande de son propriétaire, l'inscription est close et le SIREN libéré.
    - L'adresse de son propriétaire cesse alors d'être une adresse de connexion, ce qu'un e-mail sans l'identifiant annonce à cette adresse : ce compte ne se connecte plus qu'avec son identifiant, l'adresse peut servir à une nouvelle inscription, et la propriété de l'inscription close ne se transmet plus (une transmission en attente s'annule).
  - Avant la validation, aucune opération commerciale réelle (ticket, facture, avoir, paiement, devis numéroté, PDF d'un document, e-mail à un client, transmission). La société se configure (identité, établissements et leurs activités, équipe, catalogue et, dans un établissement qui a coché « Revente d'articles », achats) ; un cabinet d'expertise comptable configure de même son identité, ses établissements et les membres du cabinet.
  - Contrôle de chaque établissement :
    - Chaque nouvel établissement, changement de SIRET ou réouverture est contrôlé au répertoire Sirene avant toute vente.
    - Le premier contrôle concluant fixe le territoire de l'établissement, qui ne change plus ; aucun document de l'établissement n'est numéroté avant.
      - Il se lit au code de la commune de l'établissement au répertoire Sirene, comparé en entier, à défaut à son code postal entier, jamais à ses trois premiers chiffres : Saint-Martin, commune 97801, code postal 97150 ; Saint-Barthélemy, 97701 et 97133 ; Saint-Pierre-et-Miquelon, 97501 et 97502, 97500 ; 97150 et 97133 commencent comme les codes de la Guadeloupe.
    - Une revérification qui lit un autre territoire pour le même établissement alerte le propriétaire et l'éditeur.
    - Tant qu'aucun document de l'établissement n'est numéroté, l'éditeur corrige le territoire par sa procédure, inscrite au journal des événements de l'établissement et au journal d'audit ; ensuite, la société ferme l'ancien établissement pour cessation et en ouvre un nouveau sur le même établissement, dont l'éditeur libère le SIRET par sa procédure.
    - Une revérification négative après la validation alerte le propriétaire et l'éditeur sans rien bloquer ; chaque écart relevé après la validation reste, une seule fois, dans l'« À faire » de l'espace de la société jusqu'à ce que le propriétaire, ou, pour un établissement, un administrateur qui peut rouvrir cet établissement, dise « C'est vérifié », geste inscrit au journal d'audit.
  - La même procédure postale sert à récupérer le compte du propriétaire et à libérer un SIREN ou un SIRET pris à tort ; un titulaire évincé obtient, par la procédure de l'éditeur, la révocation de la société qui a pris son SIREN.
  - Chaque fournisseur externe (INSEE, INPI, envoi recommandé, annuaire de l'Ordre des experts-comptables, SUPER PDP, antivirus) est derrière une interface, avec une implémentation factice pour les tests ; ses clés ne sont jamais dans le dépôt.
    - Le partenaire EDI par lequel un cabinet lié télétransmet la CA3 de son client est un fournisseur externe choisi par l'éditeur, partenaire EDI de la DGFiP, derrière une interface comme les autres, l'accusé de la DGFiP revenant par elle ; son nom se lit sur la page de la CA3 du dossier, dans l'accord du client, dans « Mon cabinet » et dans le modèle de lettre de mission (voir « Déclaration de TVA ») (décision de Claude, option recommandée, 13/12/2026).

- Type d'activité de la société (décision du 08/12/2026) : à l'inscription, un menu sans valeur par défaut fait choisir le type d'activité de la société.
  - Les types, dans cet ordre :
    - « Entreprise » : toute entreprise de France (commerce, artisanat, bâtiment, hôtellerie, restauration, professions libérales, services, agriculture, associations assujetties), avec l'espace de la société et ses établissements, chacun avec ses activités ;
    - « Cabinet d'expertise comptable » : la même chose, plus l'espace du cabinet ; code d'activité 69.20Y (NAF 2025) ou 69.20Z (NAF rév. 2) contrôlé avant tout courrier (voir « Cabinets d'expertise comptable »).
  - Le choix se confirme sur la page du lien d'inscription, où il peut encore changer et où une case dit qu'il sera définitif ; il le devient à la création de la société : aucun écran ni aucune procédure de l'éditeur ne le change, d'aucun type vers aucun autre, et la base refuse toute modification.
  - Une inscription faite avec un mauvais type se clôt faute de code ou par la procédure de l'éditeur ; comme toute clôture d'une inscription, cela libère son SIREN et l'adresse de connexion de son propriétaire, dont le compte reste dans l'inscription close : la même personne s'inscrit de nouveau avec le bon type, sous un autre compte.
  - Une société invitée par un cabinet est du type « Entreprise », jamais « Cabinet d'expertise comptable ».
  - Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, avec les activités qu'il choisit, et y facture ses honoraires avec le moteur de vente de toutes les sociétés (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) ; qui y vend suit « Cabinets d'expertise comptable » et « Comptes et équipe ».
  - Factures et mentions, caisse sécurisée, clôtures, e-reporting et archivage valent pour tout établissement, cabinet compris.
  - Le type ne se lit que pour la société courante ou celle de l'établissement courant, hors les lectures d'un cabinet d'expertise comptable listées dans « Produit » (type de chacun de ses clients liés, type de la société qui tient un SIREN qu'il invite, jamais montré, hors le refus d'inviter le SIREN d'un cabinet inscrit) ; le mot « établissement » reste celui de tous les écrans.
  - La page « La société » d'un établissement montre le libellé du type et, à part, le code d'activité de l'établissement lu au répertoire Sirene, avec son libellé, et ses activités cochées.

- Code d'activité :
  - PILIQI lit et garde le code d'activité de la société et de chaque établissement tel que le répertoire Sirene le donne, avec sa nomenclature (la NAF 2025 y devient la référence le 01/01/2027, la NAF rév. 2 restant lue tant qu'une unité en porte un code), d'après une table versionnée des codes des deux nomenclatures.
  - Il ne bloque que le cabinet d'expertise comptable (69.20Y ou 69.20Z exigé). Ailleurs, il propose les activités de chaque établissement, à sa création, et affiche des avertissements (activité exonérée de TVA : « Déclarez son motif dans les paramètres fiscaux. » ; limites connues), sans jouer aucun autre rôle.
