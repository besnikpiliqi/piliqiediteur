---
paths:
  - ".claude/feuille-de-route.md"
  - ".github/**"
  - "notes/**"
---
# Organisation du travail

Décisions de l'éditeur sur la façon de mener le projet : ce fichier se lit en entier au début de chaque session et de chaque lot (`CLAUDE.md`, « Où sont les règles ») ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change, sans la discussion qui l'a amenée.

## Détail des points 3, 8 et 9 du protocole de rigueur

Ces règles ont la priorité du protocole de rigueur.

- Avant le commit, seuls Pint (`vendor/bin/pint --dirty --format agent`) et Larastan (`vendor/bin/phpstan analyse --no-progress --memory-limit=3G`) se lancent.
- Chaque lot relit la CI de la tête poussée (toutes ses courses) à son début et avant son commit ; rouge à cause du code de PILIQI, il corrige la cause de chaque échec d'après le rapport de la CI (jamais un test affaibli, sauté ni supprimé), dans un commit à part, « Réparation de la CI rouge de <commit> », envoyé avec le lot.
- Avant la mise en production, l'échec de la tâche « Audit des dépendances » ne se répare pas et ne bloque rien : le compte rendu le signale en une ligne.
- Psalm au niveau 1, la couverture et les tests de mutation passent une seule fois, à l'étape 15.
- Quand un geste demande une action sur le poste de l'éditeur (`git pull`, une commande), Claude demande la sortie de `git log -1 --format=%h` avant de conclure que cela marche.
- Modèles des agents (paramètres `model` et `effort` de chaque agent) : planification et architecture de chaque nouveau travail, de A à Z : Opus, dans la version que l'éditeur choisit pour la séance, xhigh ; développement : Sonnet 5.6, high ; revue indépendante : Opus, xhigh ; corrections simples : Sonnet 5.6, high ; corrections critiques (argent, TVA, caisse sécurisée, isolation) : Opus, xhigh ; relecteur TVA et caisse, relecteur sécurité de l'isolation et second contrôle après la correction d'une faille : Opus, xhigh ; tout le reste : Sonnet 5.6, high.
- Le plan couvre tout, de la façon la plus performante, assez précis pour que Sonnet le code sans erreur, et strict sur l'isolation de chaque donnée et de chaque saisie.
- Démonstrations (montrer PILIQI qui tourne) : seulement à la demande de l'éditeur.
- Ultracode et l'outil Workflow : activés ; chaque agent garde le modèle et l'effort de son travail, ci-dessus.

## Lots

- Claude fait mieux que ce qui lui est demandé, parfaitement, et dit à l'éditeur quand il se trompe, en droit comme en technique.
- Un ordre d'arrêt de l'éditeur tient jusqu'à son ordre de reprise : aucun lot, aucun agent ni aucune course ne se relance entre les deux.
- Le travail d'une autre session s'annule par `git revert`, jamais par une poussée forcée.
- Avant de dire qu'une fonctionnalité est finie, Claude répond à ces douze questions, que posent aussi les relectures adversariales : à quelle société ou à quel établissement appartient-elle ? ses données sont-elles isolées ? un compte d'une autre société ou d'un autre établissement pourrait-il y accéder ? les autorisations sont-elles vérifiées ? les données sensibles sont-elles protégées ? faut-il une transaction ? y a-t-il un risque de concurrence ? les index suffisent-ils ? faut-il une file d'attente ? faut-il une ligne au journal d'audit ? les tests couvrent-ils plusieurs sociétés et plusieurs établissements ? cette architecture pourra-t-elle évoluer ? (décision de Claude, option recommandée)
- Une explication ne remplace jamais un test : Claude cherche le chemin testable (concurrence sous PostgreSQL, appel direct de l'action, faux service) et n'écrit jamais « difficile à tester » à la place d'un test.
- Un défaut se corrige à sa source, pour toujours et partout où il existe (tous les calculs, toutes les pages, tous les clients), et le compte rendu dit où.
- Un lot fait le moins de commits possible : en général un commit pour son travail, puis celui de la correction des relectures s'il y a des défauts ; un commit de plus seulement quand une règle l'exige : un défaut réel trouvé en route (commit à part, avec son test), la réparation d'une CI rouge (protocole, point 3), un ordre imposé par le cahier du lot, ou un diff trop gros pour être relu d'un bloc.
- Les archives d'audits externes que remet l'éditeur se lisent en entier ; chaque constat se vérifie sur le code, et chaque constat encore présent se corrige.
- Après chaque lot, un agent neuf relit à froid la note de reprise, pour y trouver ce qui manque ou ce qui est faux.

## Décisions de l'éditeur

- Règles légales et réglementaires : chaque point reçoit une décision de Claude, que PILIQI applique sans attendre.
  - La décision s'écrit dans l'onglet « À faire vérifier par un professionnel » du document de pilotage.
  - Aucun code, écran, mention ni règle n'attend l'avis d'un expert-comptable ou d'un professionnel.
  - Une réponse d'un professionnel écrite dans cet onglet, même après la mise en production, prime et se reporte dans le code.

## Notes de pilotage, reprise et sauvegardes

- Les notes de pilotage (reprise, cahiers des lots, installation de la machine) sont sur la branche `claude/pilotage-reprise`, dossier `notes/`, hors du code : une session lit d'abord `notes/REPRISE-2026-11-23.md`, puis seulement le dossier ou le cahier du lot en cours (`git show origin/claude/pilotage-reprise:notes/<chemin>`), jamais tout le dossier.
- Rien ne reste seulement sur la machine : à la fin de chaque tour, après chaque cahier, chaque étape d'un lot et chaque décision de l'éditeur, et au moins toutes les heures pendant qu'un lot tourne, `notes/installation/sauvegarder.sh` pousse tout le dossier des notes, sans liste, et le travail en cours de chaque copie de travail `lot/<nom>`, non commité compris, sur `claude/sauvegarde-<nom>` (« [skip ci] »), supprimée quand le lot est fusionné.
- La note de reprise dit l'état actuel : pour chaque lot en cours, sa branche de sauvegarde et son étape, les lots en attente, les questions ouvertes à l'éditeur et les consignes de travail en cours ; elle se réécrit à chaque changement, jamais allongée d'un journal. Chaque reprise compare la note aux branches de GitHub et dit aussitôt ce qui manque.

## Plan de PILIQI par partie

- Avant le code, PILIQI a son plan de A à Z, une partie par bouton : chaque entrée de menu et chaque onglet d'un espace (par exemple chaque onglet du dossier dans l'espace du cabinet) est une partie, avec son fichier, que le code suit comme sa fiche.
- Le fichier d'une partie mène à tout ce qu'il faut pour la coder : ses règles, écrites une seule fois, qui portent les droits de chaque rôle, les refus et les cas à tester ; ses écrans acceptés, chacun avec tous ses boutons et ce que fait chacun (l'écran ou la fenêtre qu'il ouvre, ce qu'il affiche sur place, la partie où il mène, ou ce qu'il enregistre, avec les tables qu'il écrit et la ligne de sa règle) ; les tables de la partie, chacune décrite dans sa fiche de `cahier/2-base-de-donnees/` (colonnes, clés vers la société et l'établissement ou vers le cabinet et son client, unicités, contraintes, index) ; son lot, dont le code existant à reprendre est dans `cahier/8` ; et la liste des fichiers communs qu'elle suit (précisée par Claude).
- Les tables sont strictement séparées : chacune appartient à une seule partie, ou à un fichier commun pour une table de tous (journal d'audit, jetons, notifications), qui seule l'écrit, par ses actions ou par le déclencheur que sa fiche déclare (une table de totaux, dans la transaction de l'opération) ; chaque ligne porte sa société, et son établissement si c'est une donnée d'un établissement, ou, pour le travail d'un cabinet sur un client, la société du cabinet et son dossier, avec les clés composées du point 2 du protocole. Une autre partie n'écrit une table que par une action de sa partie propriétaire et ne la lit que par une lecture permise des fichiers d'isolation, qu'elle cite ; le contrôle du plan refuse une partie qui lit ou écrit la table d'une autre sans cela. Une règle qui vaut pour plusieurs parties (isolation, calcul des ventes, demandes répétées, conservation, écrans…) reste dans un fichier commun. `CLAUDE.md` ne garde que le protocole de rigueur et le sommaire des fichiers (précisée par Claude).
- Tant que le plan n'est pas fini et contrôlé, les fichiers par thème font foi et toute décision nouvelle s'y écrit ; le plan les remplace en une fois, quand un contrôle prouve que chaque ligne de règle, chaque écran, chaque bouton, chaque table et chaque lot y a sa place, une seule (décision de Claude).

## Fichiers sans historique

- Chaque fichier (règles, `CLAUDE.md`, feuille de route, note de reprise, notes, études et documents de travail) dit seulement l'état actuel. Une règle ou une décision nouvelle s'écrit à la place de celle qu'elle change, qui s'efface : ni ancienne version à côté, ni « remplace… », « n'est plus… » ou « retiré ensuite », ni phrase de l'éditeur, ni règle qui dit seulement qu'une chose enlevée n'existe pas, ni date, séance ou numéro de la question qui l'a amenée ; Git garde les versions passées. Restent les dates qui font la règle : celles des lois, de leur effet et des lois à venir.
- Marques : une décision de l'éditeur porte « (décision de l'éditeur) », qui dit à tous qu'elle est la dernière ; une règle sans marque est aussi la sienne. Une décision de Claude porte « (décision de Claude) » ; celle qui applique la recommandation d'une question restée sans réponse, « (décision de Claude, option recommandée) », qu'une réponse de l'éditeur remplace ; « (précisée par Claude) » marque une décision de l'éditeur dont Claude a réglé le détail. Un renvoi à une question reste tant qu'elle est ouverte et qu'une règle attend sa réponse ; close, il s'efface.

## Questions et comptes rendus

- Une question à l'éditeur ne bloque jamais le travail : Claude la pose dans son message, sans fenêtre qui attend la réponse, lance d'abord tout ce qui n'en dépend pas et continue ce travail jusqu'à la réponse.
- L'éditeur n'est jamais obligé de répondre : chaque question porte la recommandation de Claude, l'option a ; sans réponse, elle s'applique aussitôt et s'écrit dans les règles, marquée « décision de Claude (option recommandée) », et une réponse de l'éditeur, quand elle vient, la remplace. Claude ne lui demande pas de répondre et ne s'arrête jamais : il enchaîne le travail suivant de la feuille de route. Il relit les réponses des pages de revue (bases `questions`, `reponses`, `remarques`) au début de chaque tour et à la fin de chaque partie ; quand l'éditeur a répondu, il reprend chaque point répondu et applique sa réponse là où elle diffère de la recommandation, dans les règles, `cahier/4` et les écrans. Une recommandation ne remplace jamais une décision de l'éditeur déjà écrite : la question qui la contredit reste ouverte, dite en une ligne.
- Une question à l'éditeur n'emploie aucune formulation ambiguë : elle nomme la situation exacte qu'elle vise (un compte créé mais jamais activé n'est pas un compte qui ne s'est jamais connecté).
- Chaque compte rendu d'un lot poussé, et chaque message qui annonce un changement que l'éditeur peut essayer, se termine par « À faire sur votre PC » : les commandes dans l'ordre et chaque réglage du fichier `.env` à ajouter, changer ou retirer (son nom, sa valeur quand elle n'est pas secrète, sinon où l'obtenir ; jamais une valeur secrète dans la conversation, le dépôt ou les notes), ou « rien ».
  - Tant que le code n'a pas commencé, un changement de la maquette, republié au même lien, n'y demande « rien ». Ce que l'éditeur change, Claude le met à jour lui-même, sans qu'on le lui demande, partout où il se voit : règles, tables et plan, écrans, dossiers d'écrans, site public et ses images, maquette cliquable ; puis il lui dit à chaque fois ce qui a changé et à quels endroits, avec le numéro des écrans (décision de l'éditeur).
