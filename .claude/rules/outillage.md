---
paths:
  - "composer.json"
  - "composer.lock"
  - "package.json"
  - "phpunit.xml"
  - "phpstan.neon"
  - "config/**"
  - ".github/**"
  - "database/**"
  - "tests/**"
  - "routes/console.php"
  - "app/Domain/Calendrier/**"
  - "**/*{Calendrier,Fuseau,Horodat,Planificat,Schedule,Naf}*"
  - "**/*{Calendrier,Fuseau,Horodat,Planificat,Schedule,Naf}*/**"
---
# Outillage

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Décisions de l'éditeur

- Outillage : aucun paquet inutilisé.
  - Ajout de paquets :
    - tout paquet ou toute extension utile à la sécurité, à la fiabilité, à la qualité ou aux performances s'ajoute sans attendre l'accord de l'éditeur, s'il est maintenu, compatible, sans faille connue et sous une licence compatible avec un logiciel propriétaire ;
    - les outils de développement vont en dépendances de développement ; chaque ajout est justifié dans le compte rendu et le README ;
    - restent soumis à l'éditeur un paquet ou un service payant et un service extérieur qui recevrait des données de PILIQI ;
    - chaque service extérieur du cahier (signature électronique eIDAS, agrégateur bancaire, OCR, réception d'e-mails, plateformes agréées autres que SUPER PDP, authentification unique SSO, API publique REST avec webhooks et OAuth 2.0) se soumet à l'éditeur, un par un, avant le début du code (le plan de construction en tient la liste) ; un service non accepté reste hors de PILIQI, simulé seulement dans la maquette ; le site de chaque service accepté s'inscrit dans la règle des formulaires (`ecrans.md`).
  - Outils Node (décision de l'éditeur du 09/12/2026) : Vite, Vue et Inertia pour les écrans (voir « Développement », « Écrans et données dans le navigateur »), Playwright pour les tests en navigateur ; aucun autre sans sa raison écrite au compte rendu.
  - Tests : PHPUnit pour les tests Feature et Unit, Pest seulement pour les tests en navigateur, tous sous Chromium, plus un petit groupe sous Firefox et WebKit, dans la CI.
  - Chaque test de PILIQI est décrit en entier dans le cahier des tests (`cahier/7-tests-de-piliqi/`) avant d'être écrit (décision du 08/12/2026) ; chaque lot écrit d'abord ses tests tels que ce cahier les décrit, puis le code qu'ils protègent.
  - Licence propriétaire.
  - Extensions PHP gd, openssl, pdo_pgsql, sodium (signatures Ed25519 des journaux chaînés) et zip, déclarées dans composer.json.
  - Programmes du système : qpdf, qui lit les PDF reçus (son absence se dit d'entrée, avec QPDF_BINAIRE à écrire, à `caisse:diagnostiquer`), et ClamAV en production.
  - Poste de l'éditeur sous Windows (XAMPP) : aucun code ni aucune commande n'y exige un programme Unix (`cp`, `sh`).
    - Cette règle vise PILIQI, pas la maquette, qui se construit et se teste sur la machine de Claude.
  - Domaines réservés : en production, le site réel refuse les adresses sur un domaine réservé (`example.com`, `example.net`, `example.org`, `.example`, `.test`, `.invalid`, `.localhost`).
  - PHP 8.5 et PostgreSQL 18 en production, en développement et pour les tests, aucun autre moteur ni aucune autre version ; la CI passe la suite complète sur PHP 8.5 et PostgreSQL 18, et seulement sur eux.
  - Collation : la base PostgreSQL est en UTF8 avec la collation déterministe C.UTF-8, en production comme en test et en CI ; l'ordre binaire est stable et un contenu signé ne change jamais d'ordre ; les tris d'affichage restent ceux du code.
  - Instants et jours :
    - les instants (horodatages) s'enregistrent, se comparent et se calculent en UTC, fuseau de l'application et de la session PostgreSQL, sans aucune heure par défaut en base ;
    - un jour (échéance, journée de caisse, validité, date d'un règlement, clôture) est une date « AAAA-MM-JJ » de son calendrier, et il s'affiche tel quel, sans fuseau ;
    - seule la classe Calendrier connaît un fuseau : chaque calendrier porte le sien et donne le jour, l'année, minuit, les décalages en jours (la même heure murale n jours plus tard) et l'affichage dans ce fuseau.
  - Heure des territoires :
    - chaque établissement suit l'heure locale de son territoire (journée de caisse et clôture à minuit local, date de ses documents, année de ses numéros, échéances) : la métropole et la Corse suivent l'heure de Paris (`Europe/Paris`), et chaque territoire d'outre-mer accepté la sienne (décision du 08/12/2026) : la Guadeloupe (`America/Guadeloupe`), la Martinique (`America/Martinique`), la Guyane (`America/Cayenne`), La Réunion (`Indian/Reunion`), Mayotte (`Indian/Mayotte`), Saint-Martin (`America/Marigot`), Saint-Barthélemy (`America/St_Barthelemy`) et Saint-Pierre-et-Miquelon (`America/Miquelon`), seul d'entre eux à changer d'heure, aux dates de l'Amérique du Nord ;
    - la société, ses courriers et ses e-mails, le journal d'audit, l'éditeur et les tâches techniques suivent l'heure de Paris ;
    - une page qui montre des heures de plusieurs calendriers prend Paris pour référence et nomme toute autre heure (« 20:00 (heure de la Martinique) » ; « heure de Saint-Martin », « heure de Saint-Barthélemy », « heure de Saint-Pierre-et-Miquelon »).
  - Codes d'activité (décision du 08/12/2026) : une table du site (référentiel, sans société) tient, versionnés, les codes des deux nomenclatures que donne le répertoire Sirene, la NAF rév. 2 et la NAF 2025 (sa référence au 01/01/2027) : pour chaque code, sa nomenclature, son libellé, la version de l'INSEE dont il vient, ses dates de validité, et, pour un code de la NAF rév. 2, son ou ses codes de la NAF 2025.
    - Ses lignes viennent des fichiers publiés par l'INSEE (structure de chaque nomenclature et table de correspondance), gardés dans le dépôt avec leur version, et sont écrites par sa migration de création ; aucun appel au réseau ne la remplit, ni à l'exécution ni dans les tests.
    - Les activités qu'un code propose à un établissement et ses avertissements (voir « Société et établissements ») se lisent dans cette table, un code de la NAF rév. 2 par ses codes de la NAF 2025 ; un code absent se garde tel que le répertoire le donne, sans activité proposée ni avertissement.
    - Chaque nouvelle version de la NAF ou de ses correspondances se relit sur insee.fr à chaque relance de la campagne de tests et avant la mise en production.
  - Heure répétée : le journal des événements et le journal d'audit ajoutent « (heure d'été) » ou « (heure d'hiver) » à une heure répétée au passage à l'heure d'hiver (à Paris, de 02:00 à 02:59 le dernier dimanche d'octobre ; à Saint-Pierre-et-Miquelon, de 01:00 à 01:59 le premier dimanche de novembre), et aucun autre affichage ne le fait.
  - Planificateur : il suit l'heure de Paris, sans tâche quotidienne entre 2 h et 3 h ; les tâches du calendrier des établissements (clôture du jour et caisses personnelles, passage en retard, expiration des devis, relances) passent toutes les heures et ne traitent que ce que le calendrier de chaque établissement rend dû.
  - Le contenu signé garde ses dates avec le décalage de leur calendrier et son horodatage en UTC.
  - Tests sans hasard ni heure réelle :
    - aucun test ne dépend du hasard ni de la date ou de l'heure réelles : Faker est semé par test, toute heure écrite dans un test porte son fuseau, toute attente liée au calendrier fige le temps à un instant écrit avec son fuseau, aucun voyage dans le temps ne part de l'heure réelle (sauf pour suivre l'horloge du serveur de base que lit un déclencheur) ;
    - la suite passe aussi, sur PostgreSQL, sous faketime au changement d'année, aux changements d'heure (ceux de Paris et les deux de Saint-Pierre-et-Miquelon, le deuxième dimanche de mars et le premier dimanche de novembre) et la nuit, quand le jour de Paris ou d'un territoire d'outre-mer n'est pas celui de l'UTC (README).
  - Horloge des serveurs : chaque serveur qui écrit au registre fiscal est à l'heure exacte (NTP), contrôlée par `caisse:diagnostiquer` ; une opération horodatée avant le dernier verrou de son établissement est refusée, et une horloge partie en avance ne se corrige jamais en réécrivant l'heure du registre.
  - Paquets : pendant le développement, aucune mise à jour, sauf à la demande de l'éditeur ; seuls `composer install` et `npm ci` servent, jamais `composer update` ni `npm update`, et un `composer.lock`, un `package-lock.json` ou des fichiers publiés d'un paquet changés par l'environnement se remettent tels qu'ils sont commités.
  - Une CI rouge ne se répare que si elle vient du code de PILIQI : la faille d'un paquet laisse « Audit des dépendances » rouge, comme alerte, sans réparation ni blocage, et chaque compte rendu la signale en une ligne.
  - Dependabot est arrêté (`open-pull-requests-limit: 0`). À la mise en production, chaque paquet passe à sa dernière version, version majeure comprise, après l'analyse de ce qui change, et la CI passe tout ; ensuite, les paquets restent toujours à jour : faille corrigée aussitôt, Dependabot remis en route.
  - La CI tourne une seule fois par envoi (`push`, jamais `pull_request`).
  - Avant la mise en production : hébergement en France ou dans l'Union européenne, pour les données comme pour les sauvegardes ; TLS 1.2 au moins en transit, AES-256 au repos ; sauvegardes chiffrées sur un second site, perte de données d'une heure au plus (RPO), reprise en 4 heures au plus (RTO), test de restauration chaque trimestre ; le choix de l'hébergeur, payant, se soumet à l'éditeur.
  - Aucune action manuelle à retenir pour la production : tout ce qui doit être fait au déploiement est automatisé (migration, commande vérifiée) ou fait échouer le déploiement de façon visible.
  - Réversibilité : à la demande de départ d'une société ou d'un cabinet, PILIQI livre l'export complet dans les 30 jours, avec les archives signées de la caisse de chaque établissement (clôtures, journal des événements, de quoi vérifier les signatures), puis une attestation de départ qui dit, pour chaque catégorie, ce qui est effacé, ce qui est gardé, pourquoi et jusqu'à quand.
  - Les mentions des factures citent les articles du CIBS depuis le 01/01/2027 (ordonnance n° 2025-1247, date reportée par l'ordonnance n° 2026-671) ; les anciennes références du CGI restent tolérées sur les factures jusqu'au 30/06/2028, sans que PILIQI s'en serve. Le Journal officiel (décrets des mentions des factures, dont celui de l'article L. 216-33 du CIBS, et des taux de la Corse) et les articles du CIBS cités dans les mentions se relisent sur Légifrance à chaque relance de la campagne de tests et avant la mise en production.
