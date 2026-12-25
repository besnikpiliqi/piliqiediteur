---
paths:
  - "app/Filament/Editeur/Pages/TableauDeBord*"
  - "tests/Feature/Editeur/TableauDeBord*"
  - "tests/Browser/Editeur/TableauDeBord*"
---

# Tableau de bord de l’éditeur

Page d’arrivée de l’espace de l’éditeur : ce qui attend (gestes à approuver, procédures, récupérations, ouvertures demandées, alertes), vue selon le rôle (N25.2). Aucune table à elle : elle lit les tables des autres parties de l’éditeur, par la lecture permise de ADM91 ; les règles de tout l’espace (ADM14, ADM18, ADM75, et la loi S167, LOI185, 187) sont dans commun/espace-de-l-editeur.

## Boutons qui l’ouvrent

- « Tableau de bord » (entrée de menu) : administrateur de l’éditeur, opérateur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N25.2 | `images-module-25/N25.2-tableau-de-bord-administrateur`, `images-module-25/N25.2-tableau-de-bord-operateur`, `images-module-25/N25.2-tableau-de-bord-rien-a-traiter` | Tableau de bord ; À traiter ; Alertes ; Aujourd’hui |

## Mène à

- `editeur/a-traiter` : « Ouvrir « À traiter » »
- `editeur/connexion` : « Déconnexion »
- `editeur/journal-de-l-editeur` : « Ouvrir le journal »
- `editeur/societes` : « Ouvrir la société »
- `editeur/statistiques` : « Ouvrir les statistiques »

## Tables

- Aucune à elle.

## Lot

- L84

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/fichiers-recus-et-place`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
