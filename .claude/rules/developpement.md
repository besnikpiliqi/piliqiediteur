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

Décisions de l'éditeur sur l'écriture du code : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Développement : toujours repartir de zéro

- Le logiciel est encore en développement et aucune donnée réelle n'existe : on ne garde aucune trace d'un état antérieur, mais on code tout comme pour la production.
- Chaque table est définie par UNE seule migration de création qui contient directement son schéma final. Pour changer une table, on modifie sa migration de création (jamais de migration `add_x_to_y`, de renommage de colonne ni de reprise de données), puis on recrée la base avec `php artisan migrate:fresh`.
- Il n'y a qu'une version du logiciel ; avant la mise en production, elle ne tourne que sur le poste de l'éditeur. Sa démonstration est la maquette, une page à part qui ne touche à aucune base sur un serveur : sa base vit dans le navigateur de chaque visiteur (`demonstration.md`).
- Aucun code, cast, règle de validation, commentaire ou test qui n'existe que pour gérer des données enregistrées avant un changement.
- À chaque modification ou ajout, si le code touché peut être réduit ou rendu plus lisible, on le réécrit proprement, même si cela supprime ou change ce qui existait déjà. On ne crée jamais une fonction, une classe, une table, une colonne ou quoi que ce soit d'autre uniquement pour éviter de supprimer ou de modifier l'existant : si réécrire donne un code plus simple, on réécrit. Les fonctions, colonnes, tests et commentaires devenus inutiles sont supprimés.
- Seulement une fois le logiciel en production, on écrira le code de façon à ne rien casser ni entrer en conflit avec ce qui existe déjà.

## Détail des points 6 et 7 du protocole de rigueur

Ces règles ont la priorité du protocole de rigueur.

- Semis : le premier lot du code retire tout le semis (`database/seeders/`, `SemisComplet`, ses tests du groupe `semis`, la tâche « Semis complet » de la CI) ; aucun lot n'en recrée. Les fabriques des modèles (`database/factories/`) restent, pour les tests.
- La vérification de l'isolation de toute la base (`php artisan app:verifier-isolation`), par Laravel et par SQL, reste : chaque lot qui crée ou change une table la tient à jour ; elle tourne chaque nuit, en production comme en développement, et prévient l'éditeur au moindre problème.
- Types : un type se donne par le PHPDoc de la méthode, de la propriété ou de la constante (`@param`, `@return`, formes de tableau, `@phpstan-type` sur la classe), ou se vérifie dans le code (`instanceof`, `is_string`, une exception) ; une variable locale initialisée à `[]` n'a pas besoin de commentaire, PHPStan déduit son type de ce qu'on y met. Avant l'envoi, Larastan se lance (point 3) ; `php tests/Qualite/qualite.php seuils` est laissé à la CI.

## Écrans et données dans le navigateur (décision de l'éditeur du 09/12/2026)

- Les écrans s'écrivent en Vue, servis par Laravel avec Inertia ; Filament n'est plus utilisé.
- Le navigateur garde une copie des données de travail de la personne connectée, pour que chaque écran réponde aussitôt :
  - elle ne contient que ce que la personne a le droit de voir, filtré par le serveur avec les mêmes règles que tout écran (société, établissements de sa portée, autorisations, colonnes permises, lectures de `isolation-et-lectures.md`) : toute la société pour le propriétaire, son établissement pour un responsable, et ainsi de suite ;
  - jamais toute l'histoire : la période de travail (le catalogue, les clients, les documents récents, la caisse du jour, les totaux des graphiques) ; l'ancien se lit au serveur, à la demande, pour la seule période demandée ;
  - les nouveautés arrivent en arrière-plan (Laravel Reverb), sur un canal privé de la personne, autorisé par le serveur, qui ne porte que ce qu'elle peut voir ; seule la partie de l'écran concernée se met à jour, sans recharger ;
  - elle vit en mémoire, jamais sur le disque, hors le catalogue, qui n'a aucune donnée personnelle ; elle s'efface à la déconnexion, à la fin de la session et dès qu'un droit est retiré ;
  - des tests prouvent, rôle par rôle, que ce qui est envoyé et poussé ne contient rien de plus que ce que la personne peut voir.
- Tout geste qui ne change que l'affichage (graphique, tri, filtre, onglet, recherche dans la copie) se fait dans le navigateur, sans appel au serveur (protocole, point 8).
- Toute écriture (vente, facture, avoir, paiement, clôture, achat, stock, TVA, réglage, compte) passe par le serveur, qui contrôle tout et enregistre en base : le navigateur n'est jamais cru. Un montant montré avant l'enregistrement (le total de la caisse en cours) se recalcule au serveur, qui seul l'enregistre, et les deux calculs sont prouvés identiques par les mêmes cas de tests.

## Vitesse (décision de l'éditeur du 09/12/2026)

- Chaque geste de PILIQI est très rapide : aucun écran ne lit plus que ce qu'il montre.
  - Aucune lecture ne charge toutes les lignes d'une table ni toute l'histoire d'une société : une liste se lit par pages, triée et filtrée par la base avec ses index ; une recherche, par un index ; un historique, pour la seule période demandée (l'année, le mois, le jour).
  - Graphiques, chiffres clés et résumés lisent des tables de totaux, jamais tous les documents : des totaux en centimes entiers, par établissement et par jour, et par ce que chaque graphique sépare (taux, mode de paiement, produit, client, fournisseur…), écrits par la base dans la même transaction que l'opération qui les change, depuis les montants enregistrés, sans jamais recalculer une TVA ; un graphique d'une année additionne les totaux de ses jours, mois par mois, et une période déclarée reprend sa CA3.
  - Les clôtures (ticket Z, clôtures du mois et de l'exercice) gardent leurs propres totaux ; une table de totaux ne les remplace jamais et ne sert qu'à l'affichage.
  - Chaque table de totaux est une table d'établissement (`BelongsToEtablissement`, clés composées) ; la vue de la société n'additionne que les établissements où la personne voit tous les documents.
  - La vérification d'intégrité de chaque nuit compare chaque total à ses documents ; un écart prévient l'éditeur.
  - Le plan de chaque module dit les index de ses listes et de ses recherches, et ses tables de totaux (décision de Claude pour leur forme).

## Sécurité

- Principes de sécurité (décision du 02/10/2026), que suivent chaque lot et chaque relecture de sécurité :
  - aucune clé, aucun secret, aucun mot de passe ni aucun jeton dans le code ou dans le dépôt ;
  - aucun mot de passe, jeton, secret, donnée bancaire sensible ni information personnelle inutile dans les journaux ;
  - le cache respecte toujours la société et l'établissement de ses données, et une tâche de fond d'une société ou d'un établissement ne touche jamais les données d'un autre ;
  - aucun fichier ne s'ouvre au seul fait de connaître son chemin ;
  - l'absence de doublon ne repose jamais sur le seul PHP, ni l'intégrité des données sur le seul Laravel ;
  - l'éditeur n'accède aux données métier d'une société que par un moyen explicite et audité ;
  - les documents soumis à une obligation légale de conservation se traitent à part des données qui peuvent s'effacer aussitôt (`caisse-et-clotures.md`).
