---
paths:
  - "app/Filament/Editeur/Pages/Profil*"
  - "tests/Feature/Editeur/Profil*"
  - "tests/Browser/Editeur/Profil*"
---

# Votre profil (opérateur de l’éditeur)

Le profil du compte connecté d’un opérateur ou d’un administrateur de l’éditeur (N26.21-profil), sous l’en-tête et le menu de l’espace de l’éditeur. Aucune table à elle : il lit operateurs_editeur (editeur/operateurs) et cles_securite_editeur (editeur/connexion) ; ses règles sont dans commun/espace-de-l-editeur.

## Boutons qui l’ouvrent

- « Votre profil (menu du compte de l’opérateur) » (entrée de menu) : administrateur de l’éditeur, opérateur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer | N26.21 | Enregistre le nom et l’adresse e-mail du compte d’opérateur. | `operateurs_editeur` | ADM21 |
| Changer le mot de passe | N26.21 | La fenêtre enregistre le nouveau mot de passe. | `operateurs_editeur` | ADM27 |
| Changer d’application | N26.21 | La fenêtre remplace l’application d’authentification de secours. | `operateurs_editeur` | ADM24, ADM25 |
| Déconnecter | N26.21 | Ferme la session d’un des appareils connectés. | `sessions_editeur` | ADM26 |
| Déconnecter tous les autres appareils | N26.21 | Ferme toutes les autres sessions de l’opérateur. | `sessions_editeur` | ADM26 |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N26.21 | `images-module-26/N26.21-profil-operateur-editeur` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail ; Mot de passe ; Double authentification ; Vos appareils et connexions ; Connectés maintenant |

## Mène à

- `editeur/connexion` : « Changer d’application », « Déconnexion »

## Tables

- Aucune à elle.

## Lot

- L84

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/conservation`, `commun/fichiers-recus-et-place`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
