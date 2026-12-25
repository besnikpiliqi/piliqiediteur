---
paths:
  - "**/*{Demonstration,Demo}*"
  - "**/*{Demonstration,Demo}*/**"
  - "tests/Feature/Demonstration/**"
  - "tests/Browser/Demonstration/**"
---

# Démonstration

La maquette, réservée aux comptes connectés d’une société inscrite, pendant l’essai gratuit comme après, chacune celle de son type (« Entreprise » ou « Cabinet d’expertise comptable ») : fichiers statiques d’un stockage privé, sur leur propre domaine, ouverts par une adresse signée de deux heures ; données fictives fixes, rien envoyé ni gardé, sans l’espace de l’éditeur ; aucune page du site public n’y mène ; L01 retire l’ancien site de démonstration (DEM19).

## Boutons qui l’ouvrent

- « Voir la démonstration (premières étapes et accueil du cabinet) » (page hors menu) : chaque compte connecté d’une société inscrite dont l’espace n’est ni bloqué, ni fermé, ni suspendu

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |

## Tables

- Aucune à elle.

## Lot

- L88, L80, L01, L84

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/organisation`, `commun/outillage`, `commun/ecrans-et-gestes`

## Règles

### Démonstration : la maquette, réservée aux sociétés inscrites

- [DEM17] La démonstration de PILIQI est sa maquette, pour toujours, sans base dans le navigateur : des écrans où l'on clique, avec des données fictives fixes, sans vrais calculs, sauf autre décision de l'éditeur à la mise en production (étape 15) :
  - [DEM18] le premier lot du code supprime du code existant le site de démonstration : copies, bases modèles, lien de chaque société, registre, messages signés, mode d'entraînement de la caisse ;
  - [DEM19] avec lui partent son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions.
- [DEM20] Elle n'est jamais publique (décision de l'éditeur) : seul un compte connecté d'une société inscrite l'ouvre, pendant l'essai gratuit comme après, depuis l'espace de sa société, par « Voir la démonstration », dans les premières étapes d'une entreprise tant qu'elles s'affichent, ou dans « Vos étapes » de l'accueil d'un cabinet, même toutes faites (décision de Claude, option recommandée), et chaque société n'ouvre que celle de son type, « Entreprise » ou « Cabinet d'expertise comptable ». Aucune page du site public, aucun e-mail ni aucun moteur de recherche n'y mène directement : le lien d'un e-mail passe par la connexion. Un compte dont l'espace est bloqué, fermé ou suspendu ne l'ouvre pas (décision de Claude, option recommandée).
- [DEM21] Elle ne montre que ce que PILIQI fait en production :
  - [DEM22] elle se construit depuis la version de la maquette que réalise entièrement le code mis en production, notée dans la note de reprise et dans le compte rendu de chaque mise en production, et se remplace à chaque mise en production (décision de Claude, option recommandée) ;
  - [DEM23] la maquette de travail, plus avancée, reste privée ; avant la mise en production, il n'y a pas de démonstration ;
  - [DEM24] elle n'a ni les annotations de travail (menus « Proposé · cahier des charges », encadré « Écran proposé »), ni l'administration de l'éditeur ;
  - [DEM25] elle garde ce qui n'existe que pour la démonstration, que PILIQI ne reproduit pas (« Écrans ») : bandeau « Démonstration », toutes les cartes des graphiques ouvertes (TDB97), sélecteur « Qui regarde » (dans celle d'une entreprise, les comptes de ses sociétés fictives de ce type, avec des établissements de chaque activité, dont une personne seule qui vend elle-même dans son établissement ; dans celle d'un cabinet, les comptes de son cabinet fictif, chacun avec ses clients liés, aussi fictifs ; il ne lit de chaque compte que ce qu'il affiche, jamais son identifiant ni l'état de son mot de passe), « Parcours guidé » et « Réinitialiser ».
- [DEM26] Ce qu'elle montre suit les règles de PILIQI : chaque compte du sélecteur n'y voit que ce que son rôle voit dans le logiciel, le propriétaire vendant dans chaque établissement de sa société, ou y facturant dans un cabinet, et ses montants, mentions, numéros et documents, fixes, sont justes ; aucun geste n'y calcule ni n'y enregistre rien.
- [DEM27] Tout se passe dans le navigateur de celui qui la regarde :
  - [DEM28] après le chargement de la page, rien ne part vers un serveur : ni saisie, ni e-mail, ni appel à SUPER PDP, à l'INSEE, à l'INPI, à l'envoi recommandé, à l'annuaire de l'Ordre ou à une banque. Ces services n'y sont que montrés, avec leurs vrais statuts, et les e-mails qui seraient partis s'y affichent ;
  - [DEM29] elle n'écrit rien dans le navigateur, ni témoin, ni stockage, ni base : son état ne vit que dans la page, un rechargement la remet à son départ, et son thème suit celui de l'appareil, « Thème clair ou sombre » ne valant que jusqu'au rechargement (décision de Claude, option recommandée) ;
  - [DEM30] aucune mesure d'audience, aucun traceur, aucune ressource d'un autre site : polices, images et scripts sont dans la page.
- [DEM31] Elle est servie comme des fichiers statiques, sur son propre domaine, jamais celui du site réel ni l'un de ses sous-domaines, avec une politique de contenu qui interdit toute connexion et tout envoi de formulaire (`connect-src 'none'`, `form-action 'none'`) et l'en-tête `X-Robots-Tag: noindex`. Ses fichiers restent dans un stockage privé (décision de Claude, option recommandée) : à « Voir la démonstration », PILIQI vérifie la session, l'état de l'espace et le type de la société, puis ouvre une adresse signée, valable deux heures, dont le jeton, dans le chemin, ne porte que le type et la fin de validité, jamais la société ni le compte ; sans jeton juste, périmé ou d'un autre type, le domaine répond « page introuvable ».
- [DEM32] Données :
  - [DEM33] sociétés, personnes, clients et fournisseurs entièrement fictifs, aux formats réels (SIREN et SIRET avec leur clé, numéro de TVA intracommunautaire, IBAN, code NAF, adresses de vraies communes), et adresses e-mail sur le domaine réservé `.example` ;
  - [DEM34] aucun numéro n'appartient à une vraie entreprise ni à un vrai compte : chaque SIREN, SIRET, IBAN et EAN se vérifie quand il entre dans la maquette ;
    - [DEM35] aucun numéro ne se tire au hasard : chaque SIREN, SIRET, numéro de TVA, IBAN et EAN s'écrit une fois dans les données, avec sa clé juste (décision de Claude) ;
    - [DEM36] un EAN de la démonstration est un numéro à circulation restreinte de GS1 (premier chiffre 2, préfixes 20 à 29), qu'aucun produit du commerce ne porte, avec sa clé de contrôle (chiffres pesés de gauche à droite par 1 et 3, la clé complétant leur somme à la dizaine) (décision de Claude, option recommandée) ;
    - [DEM37] un code d'activité de la démonstration est un code de la NAF 2025 avec son libellé officiel exact, choisi parmi ceux dont le libellé n'a aucun mot que le vocabulaire de PILIQI écarte (voir « Inscription et vérification de la société », « Code d'activité ») (décision de Claude) ;
  - [DEM38] ses données sont fixes et datées, au calendrier de chaque établissement fictif ; chacune suit les lois en vigueur à sa date.
- [DEM39] Chaque document qu'elle produit (PDF, Factur-X, export, archive) porte « Démonstration — sans valeur » ; aucune clé de PILIQI n'y est présente et les signatures qu'elle montre sont fictives.
- [DEM40] La démonstration montre la carte : une société au forfait seul, une société avec le forfait et les huit fonctions, ramenés au plafond de 79 € HT, sa facture de PILIQI avec la ligne du plafond, une fonction absente avec son message et « Ajouter cette fonction », la bulle « i » de « Paiement par lien », qui dit la commission de chaque paiement en ligne au prix de ses données fixes (voir « Commission du paiement en ligne »). Celle d'un cabinet montre PILIQI gratuit pour lui, sans carte ni prix, avec la même bulle « i » (décision de Claude, option recommandée).

### Administration de l'éditeur

- [ADM74] L'espace de l'éditeur n'entre jamais dans la démonstration (voir « Démonstration : la maquette, réservée aux sociétés inscrites »).

### Le nouveau PILIQI : la maquette et le cahier · La maquette, le cahier et le code

- [NOU28] La maquette est aussi la démonstration de PILIQI, réservée aux sociétés inscrites, chacune celle de son type (« Démonstration : la maquette, réservée aux sociétés inscrites »).
