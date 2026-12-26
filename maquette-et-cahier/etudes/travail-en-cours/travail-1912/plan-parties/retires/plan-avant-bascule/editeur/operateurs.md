---
paths:
  - "app/Filament/Editeur/Resources/Operateur*/**"
  - "config/editeur.php"
  - "tests/Feature/Editeur/Operateurs/**"
  - "tests/Browser/Editeur/Operateurs/**"
  - "**/*{OperateurEditeur,RegistreDesOperateurs,AdresseIp,RevueDesComptes}*"
  - "**/*{OperateurEditeur,RegistreDesOperateurs,AdresseIp,RevueDesComptes}*/**"
  - "database/migrations/*_create_operateurs_editeur_table.php"
---

# Opérateurs de l’éditeur

Comptes d’opérateurs et leurs rôles, invitation de 24 heures (e-mail EM25.12), changement de rôle, désactivation, revue trimestrielle, second facteur perdu, adresses IP autorisées, trop de gestes graves (N25.14). Table : operateurs_editeur. Les règles des opérateurs (bloc administration-de-l-editeur.md:20-29) et de la sécurité de l’espace (l. 72-73) sont dans commun/espace-de-l-editeur ; la connexion et la session de l’opérateur sont dans editeur/connexion, son profil dans editeur/profil.

## Boutons qui l’ouvrent

- « Opérateurs » (entrée de menu) : administrateur de l’éditeur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Préparer | N25.14 | Prépare l’ajout d’une adresse IP, une invitation, un changement de rôle ou une désactivation ; à l’approbation d’un second opérateur, il s’écrit, et une désactivation ferme les sessions du compte. | `gestes_a_deux`, `adresses_ip_editeur`, `operateurs_editeur`, `sessions_editeur` | administration-de-l-editeur.md:27, administration-de-l-editeur.md:30, administration-de-l-editeur.md:33, administration-de-l-editeur.md:72 |
| Retirer ma préparation | N25.14 | Retire le geste que l’opérateur a préparé et qui attend : rien ne se fait. | `gestes_a_deux` | administration-de-l-editeur.md:33 |
| Retirer | N25.14 | Prépare le retrait d’une adresse IP autorisée ; à l’approbation d’un second opérateur, elle est retirée. | `gestes_a_deux`, `adresses_ip_editeur` | administration-de-l-editeur.md:30, administration-de-l-editeur.md:72 |
| Revoir | N25.14 | Note la revue trimestrielle du compte : le compte et son rôle restent justifiés. | `operateurs_editeur` | administration-de-l-editeur.md:27 |

### Sans effet

- Ajouter une adresse
- Inviter un opérateur
- Changer le rôle
- Désactiver
- Inviter pour son remplacement
- Adresses IP autorisées
- Voir

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| EM25.12 | `images-module-25/EM25.12-email-votre-compte-d-operateur-de-l-editeur` |  |
| N25.14 | `images-module-25/N25.14-adresses-ip`, `images-module-25/N25.14-ajouter-adresse-ip-autorisee-formulaire-geste-de`, `images-module-25/N25.14-ajouter-adresse-ip-autorisee-formulaire-geste-de-apres`, `images-module-25/N25.14-changer-le-role`, `images-module-25/N25.14-desactiver`, `images-module-25/N25.14-desactiver-dernier-administrateur`, `images-module-25/N25.14-inviter`, `images-module-25/N25.14-operateurs-liste`, `images-module-25/N25.14-revue`, `images-module-25/N25.14-second-facteur-perdu`, `images-module-25/N25.14-trop-de-gestes-graves` | Adresses IP autorisées ; Ajouter une adresse IP autorisée ; Le geste ; Changer le rôle d’un opérateur ; Désactiver un opérateur ; Désactiver un opérateur : refus ; Inviter un opérateur ; Opérateurs |

## Boutons qui ouvrent

- « Adresses IP autorisées » (N25.14) : N25.14 · Adresses IP autorisées
- « Revoir » (N25.14) : N25.14 · Revue des comptes

## Mène à

- `editeur/connexion` : « Déconnexion », « Ouvrir mon compte »

## Tables

- `operateurs_editeur` : le compte d'une personne qui agit pour l'éditeur, à part des comptes des sociétés ; avant tout opérateur de session (connexion, lien d'une invitation, commande du serveur, tâches de la revue et des 90 jours), il se lit et s'écrit par les fonctions de la base faites pour cela.

## Lot

- L84, L87

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/demandes-repetees`, `commun/conservation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
