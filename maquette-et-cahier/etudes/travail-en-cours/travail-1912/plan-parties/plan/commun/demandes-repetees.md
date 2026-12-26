---
paths:
  - "app/Domain/Facturation/**"
  - "tests/Feature/Facturation/**"
  - "**/*{Jeton,Repet,Idempotence}*"
  - "**/*{Jeton,Repet,Idempotence}*/**"
  - "app/Domain/Editeur/**"
  - "app/Domain/**/*ActionTraitee*"
  - "database/migrations/*_create_actions_traitees_table.php"
  - "database/migrations/*_create_actions_traitees_editeur_table.php"
  - "database/migrations/*_create_actions_traitees_societe_table.php"
---

# Jeton unique lié au contenu de la demande et gestes qui le portent

Fichier commun des demandes répétées (demandes-repetees.md:14-37) : jeton unique lié au contenu de la demande, gestes qui le portent, réponse déjà enregistrée rendue sans doublon. Il tient les tables de tous des jetons (organisation-du-travail.md:54) : actions_traitees (jetons des établissements, L08), actions_traitees_societe (jetons de la société, du cabinet et du comptable) et actions_traitees_editeur (jetons de l’espace de l’éditeur, L84) ; chaque partie qui porte un geste de la liste les lit et les écrit par les actions de ce fichier. Sans bouton.

## Boutons qui l’ouvrent

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Tâches

- `actions_traitees` : chaque geste de la liste fait dans un établissement, dans sa transaction (`demandes-repetees.md:14`) ; la tâche des effacements la supprime après trente jours (`conservation-et-effacements.md:25`).
- `actions_traitees_societe` : chaque geste de la liste fait dans l’espace de la société, dans celui du cabinet ou par le comptable (`demandes-repetees.md:14`, `tables-de-la-base.md:65`) ; même délai.
- `actions_traitees_editeur` : chaque geste d’un opérateur de l’éditeur (`demandes-repetees.md:34`, `administration-de-l-editeur.md:35`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |

## Boutons qui ouvrent


## Mène à


## Tables

- `actions_traitees` : le jeton de chaque demande déjà enregistrée dans un établissement, pour rendre le même résultat quand elle se répète.
- `actions_traitees_editeur` : le jeton de chaque geste d'un opérateur de l'éditeur déjà enregistré, pour rendre le même résultat quand il se répète.
- `actions_traitees_societe` : le jeton de chaque demande déjà enregistrée dans l'espace de la société, dans celui du cabinet ou par son comptable, pour rendre le même résultat quand elle se répète.

## Lot

- L08, L84

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
demandes-repetees.md:14
demandes-repetees.md:15
demandes-repetees.md:16
demandes-repetees.md:17
demandes-repetees.md:18
demandes-repetees.md:19
demandes-repetees.md:20
demandes-repetees.md:21
demandes-repetees.md:22
demandes-repetees.md:23
demandes-repetees.md:24
demandes-repetees.md:25
demandes-repetees.md:26
demandes-repetees.md:27
demandes-repetees.md:28
demandes-repetees.md:29
demandes-repetees.md:30
demandes-repetees.md:31
demandes-repetees.md:32
demandes-repetees.md:33
demandes-repetees.md:34
demandes-repetees.md:35
demandes-repetees.md:36
demandes-repetees.md:37
paiements-et-avoirs.md:91
