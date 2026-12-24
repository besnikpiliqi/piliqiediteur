---
paths:
  - "**/*{Demonstration,Demo}*"
  - "**/*{Demonstration,Demo}*/**"
---
# Démonstration publique : la maquette

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change, sans la discussion qui l'a amenée.

## Façon de travailler

- Montrer PILIQI qui tourne : seulement à la demande de l'éditeur.
- La maquette de travail (branche `claude/sauvegarde-maquette-cahier`, publiée à un lien privé) n'est montrée qu'à l'éditeur.

## Décisions de l'éditeur

- La démonstration de PILIQI est sa maquette, pour toujours, sans base dans le navigateur : des écrans où l'on clique, avec des données fictives fixes, sans vrais calculs, sauf autre décision de l'éditeur à la mise en production (étape 15) :
  - elle remplace le site de démonstration (copies, bases modèles, lien de chaque société, registre, messages signés, mode d'entraînement de la caisse), qui n'existe plus ;
  - le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions.
- Elle est ouverte à tout visiteur, sans inscription, sans compte et sans formulaire : un simple lien y mène, depuis les pages publiques du site de PILIQI comme depuis l'espace d'une société.
- Elle ne montre que ce que PILIQI fait en production :
  - elle se construit depuis la version de la maquette que réalise entièrement le code mis en production, notée dans la note de reprise et dans le compte rendu de chaque mise en production, et se remplace à chaque mise en production (décision de Claude, option recommandée) ;
  - la maquette de travail, plus avancée, reste privée ; avant la mise en production, il n'y a pas de démonstration publique ;
  - elle n'a ni les annotations de travail (menus « Proposé · cahier des charges », encadré « Écran proposé »), ni l'administration de l'éditeur ;
  - elle garde ce qui n'existe que pour la démonstration, que PILIQI ne reproduit pas (`ecrans.md`) : bandeau « Démonstration », sélecteur « Qui regarde » (tous les comptes de ses sociétés fictives, des deux types, avec des établissements de chaque activité, dont une personne seule qui vend elle-même dans son établissement ; il ne lit de chaque compte que ce qu'il affiche, jamais son identifiant ni l'état de son mot de passe), « Parcours guidé » et « Réinitialiser ».
- Ce qu'elle montre suit les règles de PILIQI : chaque compte du sélecteur n'y voit que ce que son rôle voit dans le logiciel, le propriétaire vendant dans chaque établissement de sa société, ou y facturant dans un cabinet, et ses montants, mentions, numéros et documents, fixes, sont justes ; aucun geste n'y calcule ni n'y enregistre rien.
- Tout se passe dans le navigateur du visiteur :
  - après le chargement de la page, rien ne part vers un serveur : ni saisie, ni e-mail, ni appel à SUPER PDP, à l'INSEE, à l'INPI, à l'envoi recommandé, à l'annuaire de l'Ordre ou à une banque. Ces services n'y sont que montrés, avec leurs vrais statuts, et les e-mails qui seraient partis s'y affichent ;
  - elle n'écrit rien dans le navigateur, ni témoin, ni stockage, ni base : son état ne vit que dans la page, un rechargement la remet à son départ, et son thème suit celui de l'appareil, « Thème clair ou sombre » ne valant que jusqu'au rechargement (décision de Claude, option recommandée) ;
  - aucune mesure d'audience, aucun traceur, aucune ressource d'un autre site : polices, images et scripts sont dans la page.
- Elle est servie comme un fichier statique, sur son propre domaine, jamais celui du site réel ni l'un de ses sous-domaines, avec une politique de contenu qui interdit toute connexion et tout envoi de formulaire (`connect-src 'none'`, `form-action 'none'`).
- Données :
  - sociétés, personnes, clients et fournisseurs entièrement fictifs, aux formats réels (SIREN et SIRET avec leur clé, numéro de TVA intracommunautaire, IBAN, code NAF, adresses de vraies communes), et adresses e-mail sur le domaine réservé `.example` ;
  - aucun numéro n'appartient à une vraie entreprise ni à un vrai compte : chaque SIREN, SIRET, IBAN et EAN se vérifie quand il entre dans la maquette ;
    - aucun numéro ne se tire au hasard : chaque SIREN, SIRET, numéro de TVA, IBAN et EAN s'écrit une fois dans les données, avec sa clé juste (décision de Claude) ;
    - un EAN de la démonstration est un numéro à circulation restreinte de GS1 (premier chiffre 2, préfixes 20 à 29), qu'aucun produit du commerce ne porte, avec sa clé de contrôle (chiffres pesés de gauche à droite par 1 et 3, la clé complétant leur somme à la dizaine) (décision de Claude, option recommandée) ;
    - un code d'activité de la démonstration est un code de la NAF 2025 avec son libellé officiel exact, choisi parmi ceux dont le libellé n'a aucun mot que le vocabulaire de PILIQI écarte (voir « Inscription et vérification de la société », « Code d'activité ») (décision de Claude) ;
  - ses données sont fixes et datées, au calendrier de chaque établissement fictif ; chacune suit les lois en vigueur à sa date.
- Chaque document qu'elle produit (PDF, Factur-X, export, archive) porte « Démonstration — sans valeur » ; aucune clé de PILIQI n'y est présente et les signatures qu'elle montre sont fictives.
- La démonstration montre la carte : une société au forfait seul, une société avec le forfait et les huit fonctions, ramenés au plafond de 79 € HT, sa facture de PILIQI avec la ligne du plafond, une fonction absente avec son message et « Ajouter cette fonction », la bulle « i » de « Paiement par lien », qui dit la commission de chaque paiement en ligne au prix de ses données fixes (voir « Commission du paiement en ligne »), et la page publique des abonnements (voir « Abonnements · forfait et fonctions ») (décision de Claude, option recommandée).
