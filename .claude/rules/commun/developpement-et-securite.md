---
paths:
  - "app/**"
  - "bootstrap/**"
  - "config/**"
  - "database/**"
  - "lang/**"
  - "resources/**"
  - "routes/**"
  - "tests/**"
---

# Développement et sécurité du code

Développement : repartir de zéro, semis, types, sécurité de la base.

## Règles

### Sécurité du code · Secrets, formulaires et connexions chiffrées

- [SEC17] Aucune protection n'est jamais coupée « pour tester ».
- [SEC18] La protection des formulaires (CSRF) n'est jamais coupée, sauf pour les adresses qui reçoivent les avis signés d'un prestataire (paiement en ligne, plateforme agréée de la facture électronique), dont la signature se vérifie à la place, et pour l'adresse des rapports de violation de la politique de contenu (« Écrans »), qui n'écrit qu'un journal du système, bornée en taille et en nombre (décision de Claude).
- [SEC19] La vérification des connexions chiffrées (TLS) n'est jamais coupée : la CI refuse `verify => false` et ses variantes.
- [SEC20] En production, la connexion à la base vérifie le certificat de l'hébergeur (`sslmode=verify-full` et `sslrootcert`, le certificat racine de l'hébergeur, ou `system` s'il vient d'une autorité publique) ; `config/database.php` impose ces deux valeurs quand l'environnement est la production, sans les lire d'une variable, et la CI vérifie ce fichier (décision de Claude).
- [SEC21] Le mode débogage est toujours éteint en production ; aucun fichier `.env` n'est dans le dépôt.
- [SEC22] À chaque envoi, la CI cherche les secrets oubliés (`gitleaks`) et les failles connues des paquets (`composer audit`, `npm audit`).
- [SEC23] En production, les secrets sont dans le coffre de l'hébergeur, jamais dans un fichier lisible par tous.

### Sécurité du code · Textes affichés

- [SEC27] Sur tout texte tapé par un utilisateur ou reçu de l'extérieur, sont interdits `->html()`, `{!! !!}`, `HtmlString`, `->markdown()`, `Str::markdown()`, `Str::inlineMarkdown()` et `x-html` d'Alpine : le HTML se fait dans une vue Blade avec `{{ }}`, qui neutralise tout ; un tel texte n'entre jamais dans le corps Markdown d'un e-mail (précisée par Claude).
- [SEC28] Les rares exceptions (un graphique dessiné par PILIQI lui-même) sont listées dans un fichier que la CI vérifie ; toute autre utilisation fait échouer la CI.
- [SEC29] PDF : le chargement de fichiers extérieurs et le PHP du moteur sont toujours coupés, et le moteur ne lit des fichiers locaux que dans le dossier des ressources du PDF (précisée par Claude).
- [SEC30] La politique de contenu des en-têtes de sécurité (« Écrans ») fait refuser au navigateur tout script imprévu, même si une injection passait.

### Sécurité du code · Fichiers

- [SEC34] PDF, logos, fichiers reçus et sauvegardes vont dans un stockage objet compatible S3, chez l'hébergeur de PILIQI, en France (« Outillage ») ; le disque du serveur ne garde que des fichiers temporaires.
- [SEC35] Les compartiments sont privés, sans adresse publique. Un fichier se télécharge seulement à travers PILIQI, qui vérifie les droits à chaque fois, au plus par un lien signé de quelques minutes créé après cette vérification.
- [SEC36] Chaque fichier se range sous `<préfixe tiré au hasard de sa société>/<uuid du fichier>`, jamais sous le nom du client, du document, de l'établissement ni de la société (« Développement ») ; une pièce de l'éditeur, sous le préfixe de l'éditeur (précisée par Claude).
- [SEC37] Les pièces à garder dix ans sont dans un compartiment verrouillé (Object Lock, mode conformité) : personne, pas même un pirate qui aurait les clés du serveur, ne peut les effacer avant leur terme (précisée par Claude) :
  - [SEC38] un fichier y entre quand sa pièce devient définitive : émission d'un document, validation d'un achat ou d'une charge, réception d'un fichier que « E-mails, journal d'audit, téléchargements, fichiers reçus » garde dix ans, remise d'un livrable ou d'un document établi après la clôture ; un fichier d'un brouillon ou d'une charge pas encore validée reste dans un compartiment sans verrou ;
  - [SEC39] son verrou court jusqu'au terme de « Conservation et effacements » : dix ans après la clôture de l'exercice qu'il concerne, ou après le jour où il est établi s'il l'est après elle ; posé à l'entrée pour dix ans, il est prolongé à la clôture ;
  - [SEC40] chaque fichier d'une société y est chiffré par une clé propre à sa société, gardée dans le coffre de l'hébergeur, hors du compartiment ; « Effacer maintenant » (« Données personnelles ») détruit cette clé, ce qui rend illisibles les fichiers de la société encore verrouillés, que le compartiment efface ensuite à leur terme ;
  - [SEC41] les pièces de l'éditeur (factures et avoirs de PILIQI, attestation de départ) y sont chiffrées par une clé de l'éditeur ; leur verrou court dix ans après la fin de l'exercice de l'éditeur où elles sont nées (« Abonnements »), et « Effacer maintenant » ne les touche pas.
- [SEC42] Les pièces de la vérification de la société et celles d'une demande de récupération ou de transfert forcé, chiffrées par une clé de l'éditeur, sont dans un compartiment à part, sans verrou, et s'effacent à leur terme (« Conservation et effacements », « Administration de l'éditeur »).
- [SEC43] Les sauvegardes sont dans un autre compartiment, dans une autre zone de disponibilité de la région de Paris (« Outillage »), versionné et verrouillé (Object Lock, mode conformité, 30 jours), avec des clés qui écrivent sans effacer ; chacune, avec ses versions anciennes, s'efface d'elle-même 30 jours après son écriture, par la règle de cycle de vie du compartiment, et une donnée effacée en disparaît à ce terme, ce que disent la liste fermée de « Conservation et effacements » et la politique de confidentialité (précisée par Claude).
- [SEC44] Tests : faux disque, aucun appel au réseau.

### Sécurité du code · Témoins de session

- [SEC48] Le témoin de session est réservé au site et invisible pour les scripts (`Secure`, `HttpOnly`, `SameSite=Lax`, `Path=/`, sans `Domain`, nom préfixé `__Host-`) ; le contenu de la session est chiffré en base ; `config/session.php` fixe ces valeurs et `encrypt` à `true` en production, sans les lire d'une variable, et la CI vérifie ce fichier (précisée par Claude). `Lax`, et non `Strict`, laisse arriver connecté le retour de Stripe Connect et les liens des e-mails.
- [SEC49] Le navigateur n'ouvre PILIQI qu'en HTTPS et refuse de l'afficher dans le cadre d'un autre site (« Écrans », « En-têtes de sécurité »).

### Développement · [DEV16] Développement : toujours repartir de zéro

- [DEV18] Le logiciel est encore en développement et aucune donnée réelle n'existe : on ne garde aucune trace d'un état antérieur, mais on code tout comme pour la production.
- [DEV19] Chaque table est définie par UNE seule migration de création qui contient directement son schéma final. Pour changer une table, on modifie sa migration de création (jamais de migration `add_x_to_y`, de renommage de colonne ni de reprise de données), puis on recrée la base avec `php artisan migrate:fresh`.
- [DEV20] Il n'y a qu'une version du logiciel ; avant la mise en production, elle ne tourne que sur le poste de l'éditeur. Sa démonstration est la maquette, une page à part, sans base, qui ne touche à aucun serveur (« Démonstration : la maquette, réservée aux sociétés inscrites »).
- [DEV21] Aucun code, cast, règle de validation, commentaire ou test qui n'existe que pour gérer des données enregistrées avant un changement.
- [DEV22] À chaque modification ou ajout, si le code touché peut être réduit ou rendu plus lisible, on le réécrit proprement, même si cela supprime ou change ce qui existait déjà. On ne crée jamais une fonction, une classe, une table, une colonne ou quoi que ce soit d'autre uniquement pour éviter de supprimer ou de modifier l'existant : si réécrire donne un code plus simple, on réécrit. Les fonctions, colonnes, tests et commentaires devenus inutiles sont supprimés.
- [DEV23] Seulement une fois le logiciel en production, on écrira le code de façon à ne rien casser ni entrer en conflit avec ce qui existe déjà.

### Développement · [DEV25] Détail des points 6 et 7 du protocole de rigueur

[DEV27] Ces règles ont la priorité du protocole de rigueur.
- [DEV29] Semis : le premier lot du code retire tout le semis (`database/seeders/`, `SemisComplet`, ses tests du groupe `semis`, la tâche « Semis complet » de la CI) ; aucun lot n'en recrée. Les fabriques des modèles (`database/factories/`) restent, pour les tests.
- [DEV32] Types : un type se donne par le PHPDoc de la méthode, de la propriété ou de la constante (`@param`, `@return`, formes de tableau, `@phpstan-type` sur la classe), ou se vérifie dans le code (`instanceof`, `is_string`, une exception) ; une variable locale initialisée à `[]` n'a pas besoin de commentaire, PHPStan déduit son type de ce qu'on y met. Avant l'envoi, Larastan se lance (point 3) ; `php tests/Qualite/qualite.php seuils` est laissé à la CI.

### Développement · [DEV38] Sécurité

- [DEV40] Principes de sécurité, que suivent chaque lot et chaque relecture de sécurité :
  - [DEV41] aucune clé, aucun secret, aucun mot de passe ni aucun jeton dans le code ou dans le dépôt ;
  - [DEV42] aucun mot de passe, jeton, secret, donnée bancaire sensible ni information personnelle inutile dans les journaux ;
  - [DEV43] le cache respecte toujours la société et l'établissement de ses données, et une tâche de fond d'une société ou d'un établissement ne touche jamais les données d'un autre ;
  - [DEV44] aucun fichier ne s'ouvre au seul fait de connaître son chemin ;
    - [DEV45] un fichier reçu se range sous une clé tirée au hasard, dans un espace propre à sa société, jamais sous un chemin qui dirait sa société, son établissement ou son document, et ne se sert que par PILIQI, qui le désigne par son uuid et relit les droits à chaque téléchargement (BOI-CF-COM-10-10-30, § 260) ; un IBAN se garde chiffré, avec ses quatre derniers caractères et une empreinte dont la clé est propre à la société, qui seule sert à le comparer, jamais d'une société à l'autre ; la base contrôle la forme de ce qu'elle peut lire, l'application contrôle la clé de l'IBAN avant de le chiffrer, et une tâche de nuit, filtrée par société, relit chaque clé et signale à l'éditeur toute ligne fausse, sans l'écrire dans un journal (décision de Claude) ;
  - [DEV46] l'absence de doublon ne repose jamais sur le seul PHP, ni l'intégrité des données sur le seul Laravel ;
  - [DEV47] l'éditeur n'accède aux données métier d'une société que par un moyen explicite et audité ;
    - [DEV48] ce moyen est l'ouverture de l'éditeur, inscrite page par page ; ses statistiques ne comptent que des nombres, sans société (voir « Administration de l'éditeur ») (décision de Claude) ;
  - [DEV49] les documents soumis à une obligation légale de conservation se traitent à part des données qui peuvent s'effacer aussitôt (« Conservation et effacements »).

### API et webhooks

- [API16] L'API publique, ses webhooks et OAuth 2.0 ne se font pas : aucune route `/api`, aucun jeton, aucune adresse de webhook, aucun écran ni aucune entrée de menu « API et webhooks », aucune ligne de journal ni de conservation propre à l'API, et rien dans la démonstration. Une écriture de PILIQI vient toujours d'un écran, de SUPER PDP, d'une notification de Stripe, du livre de police ou d'une tâche de PILIQI. Le retour de l'OAuth de Stripe et l'adresse des notifications de Stripe ne sont ni une API ni un webhook de PILIQI : PILIQI y est client de Stripe (voir « Intégrations et paiement en ligne »). Si l'éditeur revient sur sa décision, cette règle se réécrit depuis l'étude de la partie 22 (décision de Claude, option recommandée).
