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
# Développement

Décisions de l'éditeur sur l'écriture du code : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change, sans la discussion qui l'a amenée.

## Développement : toujours repartir de zéro

- Le logiciel est encore en développement et aucune donnée réelle n'existe : on ne garde aucune trace d'un état antérieur, mais on code tout comme pour la production.
- Chaque table est définie par UNE seule migration de création qui contient directement son schéma final. Pour changer une table, on modifie sa migration de création (jamais de migration `add_x_to_y`, de renommage de colonne ni de reprise de données), puis on recrée la base avec `php artisan migrate:fresh`.
- Il n'y a qu'une version du logiciel ; avant la mise en production, elle ne tourne que sur le poste de l'éditeur. Sa démonstration est la maquette, une page à part, sans base, qui ne touche à aucun serveur (`demonstration.md`).
- Aucun code, cast, règle de validation, commentaire ou test qui n'existe que pour gérer des données enregistrées avant un changement.
- À chaque modification ou ajout, si le code touché peut être réduit ou rendu plus lisible, on le réécrit proprement, même si cela supprime ou change ce qui existait déjà. On ne crée jamais une fonction, une classe, une table, une colonne ou quoi que ce soit d'autre uniquement pour éviter de supprimer ou de modifier l'existant : si réécrire donne un code plus simple, on réécrit. Les fonctions, colonnes, tests et commentaires devenus inutiles sont supprimés.
- Seulement une fois le logiciel en production, on écrira le code de façon à ne rien casser ni entrer en conflit avec ce qui existe déjà.

## Détail des points 6 et 7 du protocole de rigueur

Ces règles ont la priorité du protocole de rigueur.

- Semis : le premier lot du code retire tout le semis (`database/seeders/`, `SemisComplet`, ses tests du groupe `semis`, la tâche « Semis complet » de la CI) ; aucun lot n'en recrée. Les fabriques des modèles (`database/factories/`) restent, pour les tests.
- La vérification de l'isolation de toute la base (`php artisan app:verifier-isolation`), par Laravel et par SQL, reste : chaque lot qui crée ou change une table la tient à jour ; elle tourne chaque nuit, en production comme en développement, et prévient l'éditeur au moindre problème.
  - « Prévenir l'éditeur » veut dire : une alerte dans l'espace de l'éditeur, aux opérateurs de garde, et un e-mail à l'adresse d'alerte de l'éditeur (variable d'environnement), sans aucune donnée d'une personne, seulement la nature du contrôle, l'identifiant interne de la société touchée et l'instant (voir « Administration de l'éditeur ») (décision de Claude, option recommandée).
- Types : un type se donne par le PHPDoc de la méthode, de la propriété ou de la constante (`@param`, `@return`, formes de tableau, `@phpstan-type` sur la classe), ou se vérifie dans le code (`instanceof`, `is_string`, une exception) ; une variable locale initialisée à `[]` n'a pas besoin de commentaire, PHPStan déduit son type de ce qu'on y met. Avant l'envoi, Larastan se lance (point 3) ; `php tests/Qualite/qualite.php seuils` est laissé à la CI.

## Vitesse

- Vitesse, tables de totaux et index : voir « Vitesse et tables de totaux » (`vitesse-et-tables-de-totaux.md`) ; création, clés, unicités, contraintes, index, sécurité au niveau des lignes et droits de chaque table : « Tables de la base » (`tables-de-la-base.md`) ; secrets, textes affichés, fichiers et témoins de session : « Sécurité du code » (`securite-du-code.md`).

## Sécurité

- Principes de sécurité, que suivent chaque lot et chaque relecture de sécurité :
  - aucune clé, aucun secret, aucun mot de passe ni aucun jeton dans le code ou dans le dépôt ;
  - aucun mot de passe, jeton, secret, donnée bancaire sensible ni information personnelle inutile dans les journaux ;
  - le cache respecte toujours la société et l'établissement de ses données, et une tâche de fond d'une société ou d'un établissement ne touche jamais les données d'un autre ;
  - aucun fichier ne s'ouvre au seul fait de connaître son chemin ;
    - un fichier reçu se range sous une clé tirée au hasard, dans un espace propre à sa société, jamais sous un chemin qui dirait sa société, son établissement ou son document, et ne se sert que par PILIQI, qui le désigne par son uuid et relit les droits à chaque téléchargement (BOI-CF-COM-10-10-30, § 260) ; un IBAN se garde chiffré, avec ses quatre derniers caractères et une empreinte dont la clé est propre à la société, qui seule sert à le comparer, jamais d'une société à l'autre ; la base contrôle la forme de ce qu'elle peut lire, l'application contrôle la clé de l'IBAN avant de le chiffrer, et une tâche de nuit, filtrée par société, relit chaque clé et signale à l'éditeur toute ligne fausse, sans l'écrire dans un journal (décision de Claude) ;
  - l'absence de doublon ne repose jamais sur le seul PHP, ni l'intégrité des données sur le seul Laravel ;
  - l'éditeur n'accède aux données métier d'une société que par un moyen explicite et audité ;
    - ce moyen est l'ouverture de l'éditeur, inscrite page par page ; ses statistiques ne comptent que des nombres, sans société (voir « Administration de l'éditeur ») (décision de Claude) ;
  - les documents soumis à une obligation légale de conservation se traitent à part des données qui peuvent s'effacer aussitôt (`conservation-et-effacements.md`).
- Versions des règles fiscales (décision de Claude) : une version (numéro, date de mise en ligne, date d'effet, textes publiés avec leur date au Journal officiel, résumé) réunit des changements datés (taux, taux de la TGCA, seuils, motifs, mentions), chacun avec sa date de début, son ancienne et sa nouvelle valeur et son article ; elle entre dans PILIQI à la publication du texte, après validation par l'éditeur, et chaque changement s'applique de lui-même à sa date.
  - Une valeur se lit au jour de l'opération, dans la liste telle qu'elle est connue à l'émission ; une version programmée se montre « À venir » et s'annule ou se remplace avant sa date ; en vigueur, elle ne change que par une nouvelle version.
  - Une version entre par une livraison du code : ses lignes, gardées dans le dépôt avec leurs textes, s'écrivent par une migration (avant la mise en production, celle de création de sa table), avec ses tests, relue et passée par la CI, puis validée par l'éditeur avant sa mise en ligne, `validee_par_editeur_le` en gardant la date ; aucun écran ne saisit une version (décision de Claude, option recommandée).
  - Trente jours avant sa date d'effet, ou dès sa mise en ligne si elle est plus proche, un changement qui touche la société (territoire d'un de ses établissements, régime, motifs) fait une entrée « Pour information » de l'« À faire » de l'espace de la société, pour le propriétaire et qui modifie les réglages fiscaux, chacun ne lisant que les territoires des établissements de sa portée : « Le 01/01/2028, les règles fiscales 2028.1 changent le taux de … Voir ce qui change. » (décision de Claude, option recommandée).
  - Un changement qui rétroagit ne recalcule rien : les documents émis avant sa mise en ligne gardent l'ancienne valeur, et ceux émis entre sa date d'effet et sa mise en ligne qui portent la valeur changée se listent dans l'« À faire » de l'espace de chaque société concernée, pour vérification, jusqu'à « C'est vérifié » (voir « TVA exigible et régimes »).
- Seuils datés (décision de Claude) : les seuils et montants fixés par les textes (plafonds de la franchise, plafonds du régime micro, seuils du rythme de la CA3, cadeaux dont la TVA se déduit, regroupement du livre des recettes, ventes à distance dans l'Union, seuils agricoles, état trimestriel de la TGCA) sont dans une liste datée, comme les taux, chacun avec son texte, jamais écrits dans le code ; un seuil annuel se lit pour l'année qu'il juge, et une version qui le change ajoute une ligne datée (régime micro : décision de Claude, option recommandée).
- Violation de données (décision de Claude ; RGPD, art. 33 et 34) : une procédure de l'éditeur, écrite et testée avant la mise en production, tient le registre de chaque violation, prévient la CNIL en 72 heures pour les données dont l'éditeur est responsable, chaque société touchée par un e-mail à son propriétaire et dans son « À faire » pour les données qu'il traite pour elle, dans les 24 heures (voir « Données personnelles », « Violation, du côté de la société » ; décision de Claude), et les personnes en cas de risque élevé ; elle impose un nouveau mot de passe aux comptes qu'elle désigne (`connexion-et-securite.md`), et chacun de ses gestes s'inscrit au journal d'audit.
  - Quand elle touche une clé de la plateforme Stripe ou le secret de ses notifications, l'éditeur suit « Administration de l'éditeur », « Compte Stripe de la plateforme » (décision de Claude, option recommandée).
