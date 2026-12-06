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
  - "**/*{Calendrier,Fuseau,Horodat,Planificat,Schedule}*"
  - "**/*{Calendrier,Fuseau,Horodat,Planificat,Schedule}*/**"
---
# Outillage

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Décisions de l'éditeur

- Outillage : aucun paquet inutilisé.
  - Ajout de paquets :
    - tout paquet ou toute extension utile à la sécurité, à la fiabilité, à la qualité ou aux performances s'ajoute sans attendre l'accord de l'éditeur, s'il est maintenu, compatible, sans faille connue et sous une licence compatible avec un logiciel propriétaire ;
    - les outils de développement vont en dépendances de développement ; chaque ajout est justifié dans le compte rendu et le README ;
    - restent soumis à l'éditeur un paquet ou un service payant et un service extérieur qui recevrait des données de PILIQI.
  - Aucun outil Node (Vite, Tailwind) tant qu'aucun thème d'écran personnalisé n'existe, sauf Playwright, qui ne sert qu'aux tests en navigateur.
  - Licence propriétaire.
  - Extensions PHP gd, openssl, zip, pdo_pgsql et sodium (signature Ed25519 des messages vers le site de démonstration), déclarées dans composer.json.
  - Programmes du système : qpdf, qui lit les PDF reçus (son absence se dit d'entrée, avec QPDF_BINAIRE à écrire, à la construction d'un modèle de démonstration, au semis et à `caisse:diagnostiquer`), et ClamAV en production.
  - Poste de l'éditeur sous Windows (XAMPP) : aucun code ni aucune commande n'y exige un programme Unix (`cp`, `sh`) ; la recopie des fichiers d'un modèle se fait en PHP et seul le clone de fichiers de Linux est une optimisation ; la ligne de commande se lit comme Laravel la lit (`--env=demonstration` avant ou après le nom de la commande).
  - Sites : le réglage `PILIQI_SITE=reel|demonstration` choisit le site servi, et chaque site refuse au démarrage les réglages de l'autre.
  - Domaines réservés : en production, le site réel refuse les adresses sur un domaine réservé (`example.com`, `example.net`, `example.org`, `.example`, `.test`, `.invalid`, `.localhost`).
  - PHP 8.5 et PostgreSQL 18 en production, en développement et pour les tests, aucun autre moteur ni aucune autre version ; la CI passe la suite complète sur PHP 8.5 et PostgreSQL 18, et seulement sur eux.
  - Collation : la base PostgreSQL est en UTF8 avec la collation déterministe C.UTF-8, en production comme en test et en CI ; l'ordre binaire est stable et un contenu signé ne change jamais d'ordre ; les tris d'affichage restent ceux du code.
  - Instants et jours :
    - les instants (horodatages) s'enregistrent, se comparent et se calculent en UTC, fuseau de l'application et de la session PostgreSQL, sans aucune heure par défaut en base ;
    - un jour (échéance, journée de caisse, validité, date d'un règlement, clôture) est une date « AAAA-MM-JJ » de son calendrier, et il s'affiche tel quel, sans fuseau ;
    - seule la classe Calendrier connaît un fuseau : chaque calendrier porte le sien et donne le jour, l'année, minuit, les décalages en jours (la même heure murale n jours plus tard) et l'affichage dans ce fuseau.
  - Heure des territoires :
    - chaque magasin suit l'heure locale de son territoire (journée de caisse et clôture à minuit local, date de ses documents, année de ses numéros, échéances) : la métropole et la Corse suivent l'heure de Paris, et chaque territoire d'outre-mer accepté (aujourd'hui la Guadeloupe, la Martinique et La Réunion) la sienne ;
    - la société, ses courriers et ses e-mails, le journal d'audit, l'éditeur et les tâches techniques suivent l'heure de Paris ;
    - une page qui montre des heures de plusieurs calendriers prend Paris pour référence et nomme toute autre heure (« 20:00 (heure de la Martinique) »).
  - Heure répétée : le journal des événements et le journal d'audit ajoutent « (heure d'été) » ou « (heure d'hiver) » à une heure répétée au passage à l'heure d'hiver (à Paris, de 02:00 à 02:59 le dernier dimanche d'octobre), et aucun autre affichage ne le fait.
  - Planificateur : il suit l'heure de Paris, sans tâche quotidienne entre 2 h et 3 h ; les tâches du calendrier des magasins (clôture du jour et caisses personnelles, passage en retard, expiration des devis, relances) passent toutes les heures et ne traitent que ce que le calendrier de chaque magasin rend dû.
  - Le contenu signé garde ses dates avec le décalage de leur calendrier et son horodatage en UTC.
  - Tests sans hasard ni heure réelle :
    - aucun test ne dépend du hasard ni de la date ou de l'heure réelles : Faker est semé par test, toute heure écrite dans un test porte son fuseau, toute attente liée au calendrier fige le temps à un instant écrit avec son fuseau, aucun voyage dans le temps ne part de l'heure réelle (sauf pour suivre l'horloge du serveur de base que lit un déclencheur) ;
    - la suite passe aussi, sur PostgreSQL, sous faketime au changement d'année, aux changements d'heure et la nuit, quand le jour de Paris ou d'un territoire d'outre-mer n'est pas celui de l'UTC (README).
  - Horloge des serveurs : chaque serveur qui écrit au registre fiscal est à l'heure exacte (NTP), contrôlée par `caisse:diagnostiquer` ; une opération horodatée avant le dernier verrou de son magasin est refusée, et une horloge partie en avance ne se corrige jamais en réécrivant l'heure du registre.
  - Paquets : pendant le développement, aucune mise à jour, sauf à la demande de l'éditeur ; seul `composer install` sert, jamais `composer update`, et un `composer.lock` ou des fichiers publiés de Filament changés par l'environnement se remettent tels qu'ils sont commités.
  - Une CI rouge ne se répare que si elle vient du code de PILIQI : la faille d'un paquet laisse « Audit des dépendances » rouge, comme alerte, sans réparation ni blocage, et chaque compte rendu la signale en une ligne.
  - Dependabot est arrêté (`open-pull-requests-limit: 0`). À la mise en production, chaque paquet passe à sa dernière version, version majeure comprise, après l'analyse de ce qui change, et la CI passe tout ; ensuite, les paquets restent toujours à jour : faille corrigée aussitôt, Dependabot remis en route.
  - La CI tourne une seule fois par envoi (`push`, jamais `pull_request`).
  - Le Journal officiel (décrets des mentions des factures et des taux de la Corse) se relit à chaque relance de la campagne de tests et avant la mise en production ; un lot du 01/01/2027 relit sur Légifrance les articles cités dans les mentions, et un lot de décembre 2027 livre la table des mentions datée du 01/01/2028 (articles du CIBS).
