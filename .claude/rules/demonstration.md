---
paths:
  - "**/*{Demonstration,Demo}*"
  - "**/*{Demonstration,Demo}*/**"
---
# Démonstration publique : la maquette

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Façon de travailler

- Montrer PILIQI qui tourne : seulement à la demande de l'éditeur.
- La maquette de travail (branche `claude/sauvegarde-maquette-cahier`, publiée à un lien privé) n'est montrée qu'à l'éditeur.

## Décisions de l'éditeur

- La démonstration de PILIQI est sa maquette, pour toujours (décision du 07/12/2026) :
  - elle remplace le site de démonstration (copies, bases modèles, lien de chaque société, registre, messages signés, mode d'entraînement de la caisse), qui n'existe plus ;
  - le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions.
- Elle est ouverte à tout visiteur, sans inscription, sans compte et sans formulaire : un simple lien y mène, depuis les pages publiques du site de PILIQI comme depuis l'espace d'une société.
- Elle ne montre que ce que PILIQI fait en production :
  - elle se construit depuis la version de la maquette que réalise entièrement le code mis en production, notée dans le plan de construction, et se remplace à chaque mise en production ;
  - la maquette de travail, plus avancée, reste privée ; avant la mise en production, il n'y a pas de démonstration publique ;
  - elle n'a ni les annotations de travail (menus « Proposé · cahier des charges », encadré « Écran proposé »), ni l'administration de l'éditeur ;
  - elle garde ce qui n'existe que pour la démonstration, que PILIQI ne reproduit pas (`ecrans.md`) : bandeau « Démonstration », sélecteur « Qui regarde » (tous les comptes de ses sociétés fictives, des deux types, avec des établissements de chaque activité, dont une personne seule qui vend elle-même dans son établissement ; il ne lit de chaque compte que ce qu'il affiche, jamais son identifiant ni l'état de son mot de passe), « Parcours guidé » et « Réinitialiser ».
- Ses règles sont celles de PILIQI : chaque geste s'y permet ou s'y refuse comme dans le logiciel, pour chaque rôle, avec ses calculs, ses mentions, ses numéros et ses documents, le propriétaire ne vendant que dans les établissements où il a coché « Je vends moi-même ici ».
- Sa base est dans le navigateur (décision du 08/12/2026) : la maquette se comporte comme PILIQI en production, isolation, autorisations, refus et messages compris.
  - Ses tables sont celles de la base de données du cahier (dossier `cahier/2-base-de-donnees/`, un fichier par table), mêmes noms et mêmes colonnes, montants en centimes entiers ; chaque construction de la maquette compare son schéma aux tables du cahier et échoue au moindre écart.
  - Aucun écran ne lit une table directement : toute lecture passe par la session (compte connecté, établissement ou société actifs), comme `EtablissementScope` et `SocieteScope` ; une donnée hors de cette portée reçoit la même réponse qu'une donnée qui n'existe pas, et les seules lectures au-delà sont celles de `isolation-et-lectures.md`, une fonction pour chacune.
  - Les règles de la base (clés composées, unicités limitées à l'établissement ou à la société, contrôles, tables en ajout seul, documents qui ne changent plus, jetons de demande répétée) se déclarent une seule fois, et un seul moteur les applique ; chaque refus donne le message d'un seul catalogue, que PILIQI reprend mot pour mot.
  - Les autorisations sont celles de PILIQI, compte par compte : le sélecteur « Qui regarde » connecte le compte choisi, qui ne voit et ne fait que ce que ce compte verrait et ferait dans PILIQI. Tout changement de compte (« Qui regarde », une étape du parcours guidé, « Réinitialiser ») efface les messages du compte d'avant ; seule la confirmation du changement reste.
  - Chaque geste qui enregistre passe par une seule fonction, qui joue le serveur ; un geste qui ne change que l'affichage ne l'appelle jamais, ce que comptent les tests de la maquette.
  - Les tables vivent en mémoire et s'enregistrent dans IndexedDB ; deux onglets ouverts peuvent jouer deux postes, pour montrer la concurrence (jetons, caisse).
  - Ce que la maquette ne prouve pas (le refus de PostgreSQL lui-même, la sécurité du serveur, la concurrence entre de vrais postes, la vraie signature de la caisse) se vérifie par les tests de PILIQI que nomme le tableau de correspondance (`cahier/6-correspondance-base-maquette.md`).
- Tout se passe dans le navigateur du visiteur :
  - après le chargement de la page, rien ne part vers un serveur : ni saisie, ni e-mail, ni appel à SUPER PDP, à l'INSEE, à l'INPI, à l'envoi recommandé, à l'annuaire de l'Ordre ou à une banque. Ces services y sont simulés avec leurs vrais statuts et leurs vrais délais, et les e-mails qui seraient partis s'y affichent ;
  - sa base reste dans le stockage du navigateur (IndexedDB), seulement pour le service que le visiteur demande, sans bandeau de consentement, et « Réinitialiser » le remet à zéro ;
  - aucune mesure d'audience, aucun traceur, aucune ressource d'un autre site : polices, images et scripts sont dans la page.
- Elle est servie comme un fichier statique, sur son propre domaine, jamais celui du site réel ni l'un de ses sous-domaines, avec une politique de contenu qui interdit toute connexion et tout envoi de formulaire (`connect-src 'none'`, `form-action 'none'`).
- Données :
  - sociétés, personnes, clients et fournisseurs entièrement fictifs, aux formats réels (SIREN et SIRET avec leur clé, numéro de TVA intracommunautaire, IBAN, code NAF, adresses de vraies communes), et adresses e-mail sur le domaine réservé `.example` ;
  - aucun numéro n'appartient à une vraie entreprise ni à un vrai compte : chaque SIREN, SIRET et IBAN se vérifie quand il entre dans la maquette ;
  - les données se datent par rapport au jour du visiteur, au calendrier de chaque établissement fictif, et les lois s'appliquent à ce jour-là ; les tests de la maquette fixent le jour.
- Chaque document qu'elle produit (PDF, Factur-X, export, archive) porte « Démonstration — sans valeur » ; aucune clé de PILIQI n'y est présente et les signatures qu'elle montre sont fictives.
- Ses calculs écrivent les cas de référence que les tests de PILIQI rejouent au centime près (CLAUDE.md, « Le nouveau PILIQI »).
