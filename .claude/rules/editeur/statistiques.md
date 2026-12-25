---
paths:
  - "app/Filament/Editeur/Pages/Statistiques*"
  - "tests/Feature/Editeur/Statistiques*"
  - "tests/Browser/Editeur/Statistiques*"
  - "**/*Statistique*"
  - "**/*Statistique*/**"
---

# Statistiques de l’éditeur

Nombres des jours affichés, lus sur totaux_ventes_jour et l’index des états, jamais par société ni un montant, « moins de 10 » sous 10 ; page refusée à un opérateur simple (N25.18). Tient la lecture permise de ADM93 ; le bloc « Statistiques et journaux du système » (ADM68-71) est dans commun/espace-de-l-editeur.

## Boutons qui l’ouvrent

- « Statistiques » (entrée de menu) : administrateur de l’éditeur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N25.18 | `images-module-25/N25.18-statistiques-jour`, `images-module-25/N25.18-statistiques-refus-operateur`, `images-module-25/N25.18-statistiques-territoires` | Statistiques ; Tickets par jour ; Factures par jour ; Fonctions prises ; Place et commissions ; Tableau de bord ; Établissements par territoire et par activité ; Comptes |

## Mène à

- `editeur/connexion` : « Déconnexion »

## Tables

- Aucune à elle.

## Lot

- L84, L91

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/fichiers-recus-et-place`

## Règles

### Administration de l'éditeur · Lectures permises hors portée

- [ADM93] La page des statistiques lit les seuls nombres de « Statistiques et journaux du système », jamais par société.
