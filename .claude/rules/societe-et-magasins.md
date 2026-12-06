---
paths:
  - "app/Domain/Tenancy/**"
  - "app/Filament/Societe/**"
  - "app/Filament/EspaceDeLaSociete.php"
  - "tests/Feature/Societe/**"
  - "tests/Feature/Tenancy/**"
  - "tests/Feature/Editeur/**"
  - "**/*{Societe,Magasin,Siren,Siret,Sirene,Inpi,Courrier,Inscription,Verification,Etablissement,Cession,Fermeture,Reouverture,TypeActivite,Regime,Editeur}*"
  - "**/*{Societe,Magasin,Siren,Siret,Sirene,Inpi,Courrier,Inscription,Verification,Etablissement,Cession,Fermeture,Reouverture,TypeActivite,Regime,Editeur}*/**"
---
# Société et magasins

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Décisions de l'éditeur

- Société ou magasin suspendu, fermé, résilié ou révoqué : lecture seule (consultation et téléchargements), plus aucune vente ni aucun e-mail aux clients.
  - Clôtures, statuts, déclarations et preuves d'exonération (preuves d'export ou de livraison, n° du bordereau de détaxe et date de son visa, notés par qui a l'autorisation de les noter) continuent jusqu'au bout : ces obligations survivent à la suspension, à la fermeture et à la résiliation.
  - Une société suspendue ou résiliée met tous ses magasins en lecture seule ; son espace d'administration reste consultable et son équipe gérable.
  - La société ferme elle-même un magasin et le rouvre elle-même (propriétaire ou administrateur autorisé, mot de passe redemandé), après le contrôle de son établissement au répertoire Sirene, même avant la validation de la société ; le magasin rouvert n'a alors aucune période d'activité tant qu'elle n'est pas validée. Une réouverture ne lève jamais une suspension décidée par l'éditeur.
  - Seul le propriétaire cède un magasin (nom du magasin retapé, mot de passe redemandé), une fois la société validée (avant, il se ferme pour cessation), qu'il soit ouvert ou déjà fermé, temporairement ou pour cessation, sans le rouvrir ni le recontrôler au répertoire Sirene. Un magasin cédé ne se rouvre jamais.
  - Une société et un magasin ne se suppriment jamais. Un SIRET réservé par un magasin d'une société validée ne sert jamais à un autre magasin, sauf libération par la procédure de l'éditeur d'un SIRET saisi par erreur ou usurpé, ou d'un magasin dont le territoire a été mal lu au répertoire.

- Société et établissements : chaque société (un SIREN, un seul compte PILIQI) s'inscrit avec son seul propriétaire, sans magasin.
  - Création des magasins :
    - Ils se créent dans l'espace d'administration de la société, par le propriétaire ou un administrateur autorisé ayant accès à tous les magasins, avec le SIREN de la société, que personne ne remplace : on ne saisit que le NIC.
    - Le SIRET, à clé de contrôle valide, actif et rattaché à ce SIREN au répertoire Sirene, n'est jamais celui d'un autre magasin ; un établissement fermé ou inconnu au répertoire est refusé.
    - À la création, PILIQI propose la liste des établissements actifs du SIREN lue au répertoire Sirene ; choisir un établissement préremplit son NIC, son nom et son adresse et propose un code ; la saisie du NIC reste possible.
    - Aucun magasin ne rejoint une société par la saisie d'un SIREN.
  - Une société sans magasin ne vend rien et n'est jamais facturée (étape 12), hors un cabinet d'expertise comptable, dont l'abonnement se décide à l'étape 12.
  - Une société membre d'un assujetti unique (groupe TVA, art. 256 C du CGI) le coche dans ses réglages fiscaux communs ; PILIQI refuse alors toute opération commerciale réelle (ticket, facture, avoir, encaissement, devis numéroté), et la page d'inscription le dit.
  - Régime de TVA obligatoire :
    - Tant que le régime de TVA de la société n'est pas choisi, PILIQI refuse de même toute opération commerciale réelle, la base aussi, avec « Choisissez d'abord le régime de TVA de la société dans ses paramètres fiscaux. » pour le propriétaire et l'administrateur qui peut les modifier, « Le régime de TVA de la société n'est pas encore choisi : demandez-le au propriétaire. » pour les autres.
    - L'« À faire » de l'espace de la société et celui de chaque magasin, et la liste d'étapes du propriétaire, avant le premier magasin, le demandent, jamais dans une société en lecture seule, qui ne le choisit plus.
    - Une fois choisi, il ne redevient jamais vide. La copie de démonstration n'est jamais bloquée, sa société modèle ayant déjà son régime.
  - Au trimestriel, quand le chiffre d'affaires HT de l'année civile en cours de tous ses magasins, ventes nettes des avoirs, dépasse 1 100 000 €, l'« À faire » de l'espace de la société le dit une fois par année au propriétaire et à l'administrateur qui peut modifier les réglages fiscaux, sans aucun montant et en disant que PILIQI ne voit ni les acquisitions taxables ni les ventes faites hors de PILIQI, avec « Ouvrir les réglages fiscaux » et « C'est vérifié », inscrit au journal d'audit ; rien ne se bloque.
  - Identité et réglages communs :
    - La société porte l'identité légale (raison sociale, forme juridique — SARL, EURL, SAS, SASU, SA, SCA, SE, SNC, SCS, entrepreneur individuel, micro-entrepreneur compris, ou autre —, capital social, SIREN, immatriculation, adresse du siège ou, pour un entrepreneur individuel, de l'entreprise, n° de TVA).
    - Elle porte aussi les réglages fiscaux communs : régime de TVA (réel normal, déclaration mensuelle ou trimestrielle (CA3), ou franchise en base ; le régime simplifié n'existe plus depuis le 1er janvier 2027 (loi n° 2025-127 du 14/02/2025, art. 38) et est retiré de PILIQI sans transition), option pour les débits, mois de fin d'exercice.
    - Chaque changement d'un réglage qui touche la conformité s'inscrit au journal des événements de chacun de ses magasins.
  - Magasins :
    - Chacun garde sa caisse, ses stocks, ses ventes, ses factures, ses clients, ses produits, son équipe et ses paramètres locaux (coordonnées, références d'acheteur, barème, relances, échéance et mentions des factures) ; les fournisseurs sont ceux de la société (voir « Clients, produits, fournisseurs ») ; aucun n'a de privilège sur les autres, un établissement principal peut seulement être indiqué.
    - Il a un code court, unique dans la société, définitif dès son premier document, inséré dans tous ses numéros (FAC-LYON1-2026-000001).
    - Un retour ou un paiement se fait dans le magasin qui a vendu ; aucun transfert de marchandises entre magasins.
  - SIREN : il ne change jamais.
    - Une inscription faite sous un SIREN erroné se clôt faute de code, ce qui libère ce SIREN.
    - Une erreur ou une usurpation de SIREN d'une société validée ne se traite que par la procédure exceptionnelle de l'éditeur (justificatifs, traçabilité, examen des documents concernés), qui ne modifie ni ne supprime aucun document émis : un avoir ou une facture rectificative n'est émis que si la situation juridique et fiscale l'exige, sans mouvement de stock artificiel ni encaissement ou paiement compté deux fois.
    - Cet avoir de régularisation se fait comme tout avoir et reprend l'émetteur figé de la facture d'origine (l'ancien SIREN), avec la mention « Avoir de régularisation émis après correction de l'identité du vendeur (SIREN correct : Y) ».
    - La facture rectificative, émise par un compte autorisé à vendre dans le magasin, jamais par le propriétaire, porte le nouveau SIREN ; le crédit de l'avoir est réservé à la facture qu'il régularise, puis à sa rectificative, qui ne s'émet qu'après lui, le reçoit dans la transaction signée de son émission et imprime la date de la livraison ou de la prestation d'origine.
    - La contre-passation d'un paiement de la facture régularisée reporte sur elle ce que la rectificative avait reçu de cet avoir, le dû se rouvrant sur la rectificative ; une facture régularisée ne se relance jamais, ni à la main ni d'elle-même.
  - Un changement de SIRET (déménagement) se fait par la société, contrôlé au répertoire Sirene, prend effet le jour même, garde le même magasin et son historique, et l'ancien SIRET reste réservé. Un déménagement qui change le territoire du magasin (métropole, Corse ou un département d'outre-mer), donc son taux de TVA, son heure ou son département, passe par un nouveau magasin.
  - Une activité reprise par une autre société s'ouvre dans le compte de celle-ci, qui saisit ou importe son catalogue et fait un inventaire d'ouverture. Le magasin cédé est fermé pour cession, ou passe à la cession s'il était déjà fermé ; son stock sort au coût moyen, journalisé, et cette valeur hors taxe est remise au propriétaire pour la rapprocher du prix de cession ; rien d'autre ne suit, et ni les factures, ni les paiements, ni les archives de la société d'origine ne bougent.

- Vérification de la société : un SIREN n'appartient qu'à une seule société dans tout PILIQI.
  - Une société s'inscrit avec son SIREN, son type d'activité et l'adresse e-mail et le mot de passe de son propriétaire, rien de plus.
  - Courrier recommandé :
    - Une fois l'adresse confirmée par le lien d'inscription, PILIQI contrôle par API que l'entreprise existe et est active au répertoire Sirene, lit au registre national des entreprises (INPI) le nom de son représentant légal et l'adresse officielle du siège, et envoie aussitôt, par l'API de La Poste, une lettre recommandée avec avis de réception au nom du représentant légal (une personne morale dirigeante, à l'attention de son représentant), à l'adresse officielle du siège, remise contre signature au destinataire en personne.
    - Elle porte un code unique, à usage unique, valable 30 jours, et un QR code qui ouvre la page où le saisir.
    - Un courrier ne part qu'après la confirmation de l'adresse, une seule fois par SIREN tant qu'une inscription attend, pour une entreprise active, dans la limite d'inscriptions permise par adresse IP.
    - Un seul nouveau courrier peut être demandé, au plus tôt 15 jours après le premier, le premier code ne valant plus ; ensuite, l'éditeur traite le cas à la main, sur pièces déposées dans l'application et effacées dès sa décision.
  - Validation :
    - Saisir le code valide la société qui s'inscrit elle-même : c'est la seule preuve pour elle, sans prestataire de vérification d'identité, sans accord d'un dirigeant, sans pièces ni connexion à la plateforme agréée.
    - La seule autre voie est l'invitation acceptée d'un cabinet d'expertise comptable vérifié pour un SIREN libre (voir « Cabinets d'expertise comptable ») : le courrier recommandé ne sert qu'aux sociétés qui s'inscrivent elles-mêmes, et un rattachement à un cabinet ne valide jamais une société qui attend son code.
    - Une inscription qui attend son code garde le SIREN 30 jours au plus après son dernier courrier, et aucune autre inscription de ce SIREN n'est acceptée, sans que la page ne révèle rien d'autre.
  - Propriétaire :
    - La personne qui saisit le code devient propriétaire et choisit alors son adresse e-mail et son mot de passe.
    - Si ce n'est pas la personne inscrite, tous les comptes créés avant, le sien compris, sont retirés de la société.
    - L'adresse qu'elle choisit est refusée si elle est déjà l'adresse de connexion d'un autre propriétaire, sans rien révéler d'autre que le refus.
    - Cette adresse ne sert à se connecter et à « Mot de passe oublié » qu'une fois confirmée par un lien envoyé à cette adresse, valable 24 heures, suivi connecté à ce compte, qui la revérifie ; d'ici là, la personne se connecte avec son identifiant et son mot de passe ; un lien expiré, ou qui n'a pas pu partir, se redemande depuis le profil.
  - Clôture de l'inscription :
    - Sans code au bout de 30 jours, ou par la procédure de l'éditeur, pour un refus ou pour un type d'activité choisi par erreur, à la demande de son propriétaire, l'inscription est close et le SIREN libéré.
    - L'adresse de son propriétaire cesse alors d'être une adresse de connexion, ce qu'un e-mail sans l'identifiant annonce à cette adresse : ce compte ne se connecte plus qu'avec son identifiant, l'adresse peut servir à une nouvelle inscription, et la propriété de l'inscription close ne se transmet plus (une transmission en attente s'annule).
  - Avant la validation, aucune opération commerciale réelle (ticket, facture, avoir, paiement, devis numéroté, PDF d'un document, e-mail à un client, transmission). La société se configure (identité, magasins, équipe, catalogue et, si elle a des articles, achats) ; un cabinet d'expertise comptable, qui n'a pas de magasin, y configure son identité et ses collaborateurs.
  - Contrôle de chaque établissement :
    - Chaque nouveau magasin, changement de SIRET ou réouverture est contrôlé au répertoire Sirene avant toute vente.
    - Le premier contrôle concluant fixe le territoire du magasin, lu à la commune de son établissement (à défaut à son code postal), qui ne change plus ; aucun document du magasin n'est numéroté avant.
    - Une revérification qui lit un autre territoire pour le même établissement alerte le propriétaire et l'éditeur.
    - Tant qu'aucun document du magasin n'est numéroté, l'éditeur corrige le territoire par sa procédure, inscrite au journal des événements du magasin et au journal d'audit ; ensuite, la société ferme l'ancien magasin pour cessation et en ouvre un nouveau sur le même établissement, dont l'éditeur libère le SIRET par sa procédure.
    - Une revérification négative après la validation alerte le propriétaire et l'éditeur sans rien bloquer ; chaque écart relevé après la validation reste, une seule fois, dans l'« À faire » de l'espace de la société jusqu'à ce que le propriétaire, ou pour l'établissement d'un magasin un administrateur qui peut rouvrir ce magasin, dise « C'est vérifié », geste inscrit au journal d'audit.
  - La même procédure postale sert à récupérer le compte du propriétaire et à libérer un SIREN ou un SIRET pris à tort ; un titulaire évincé obtient, par la procédure de l'éditeur, la révocation de la société qui a pris son SIREN.
  - Chaque fournisseur externe (INSEE, INPI, envoi recommandé, annuaire de l'Ordre des experts-comptables, SUPER PDP, antivirus) est derrière une interface, avec une implémentation factice pour les tests, le semis et le site de démonstration, qui n'en a jamais d'autre, hors l'antivirus ClamAV, local ; ses clés ne sont jamais dans le dépôt.

- Type d'activité : à l'inscription, un menu sans valeur par défaut fait choisir le type d'activité de la société.
  - Les types, dans cet ordre :
    - « Commerce ou atelier » (articles achetés et suivis en stock, services, caisse de comptoir : tout PILIQI, le choix conseillé en cas de doute) ;
    - « Services, sans vente d'articles » (services seulement, avec la caisse de comptoir, sans articles, achats, stock ni inventaire ; les métiers du bâtiment s'y inscrivent, sans règle propre) ;
    - « Cabinet d'expertise comptable » (sans magasin, code d'activité 69.20Z contrôlé avant tout courrier ; voir « Cabinets d'expertise comptable »).
  - Le choix se confirme sur la page du lien d'inscription, où il peut encore changer et où une case dit qu'il sera définitif ; il le devient à la création de la société : aucun écran ni aucune procédure de l'éditeur ne le change, d'aucun type vers aucun autre, et la base refuse toute modification.
  - Une inscription faite avec un mauvais type se clôt faute de code ou par la procédure de l'éditeur ; comme toute clôture d'une inscription, cela libère son SIREN et l'adresse de connexion de son propriétaire, dont le compte reste dans l'inscription close : la même personne s'inscrit de nouveau avec le bon type, sous un autre compte.
  - Le code d'activité lu au répertoire Sirene ne bloque que le cabinet ; pour les autres types, il n'affiche que des avertissements (type peu probable pour cette activité, activité exonérée de TVA que PILIQI ne facture pas, limites connues) et ne joue plus aucun rôle après l'inscription.
  - Société de services :
    - Les autorisations de magasin se rangent en deux familles, « articles » et « commune », portées par le référentiel en base, et les services ont les leurs.
    - Une société de services n'a ni produits, ni stock, ni achats de marchandises, ni avoirs fournisseur, ni inventaire d'ouverture, ni barème, ni vente sans stock, ni écran des fournisseurs, ni natures d'opération qui portent sur des biens : les autorisations de la famille « articles » n'existent pas dans ses magasins, et la base refuse ses produits, factures d'achat, avoirs fournisseur et inventaires d'ouverture.
  - Factures et mentions, caisse sécurisée, clôtures, e-reporting et archivage valent pour tous les types qui ont un magasin.
  - Un client invité par un cabinet choisit son type à l'acceptation, jamais « Cabinet d'expertise comptable ».
  - Le type ne se lit que pour la société courante ou celle du magasin courant, hors les lectures d'un cabinet d'expertise comptable listées dans « Produit » (type de chacun de ses clients liés, type de la société qui tient un SIREN qu'il invite, jamais montré, hors le refus d'inviter le SIREN d'un cabinet inscrit) ; le mot « magasin » reste celui de tous les écrans.
