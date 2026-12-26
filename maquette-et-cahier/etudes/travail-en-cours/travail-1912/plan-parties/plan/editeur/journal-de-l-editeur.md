---
paths:
  - "app/Filament/Editeur/Pages/Journal*"
  - "tests/Feature/Editeur/Journal/**"
  - "tests/Browser/Editeur/Journal/**"
  - "**/*{JournalEditeur,TeteJournalEditeur,TetesJournalEditeur}*"
  - "**/*{JournalEditeur,TeteJournalEditeur,TetesJournalEditeur}*/**"
  - "database/migrations/*_create_journal_editeur_table.php"
  - "database/migrations/*_create_tetes_journal_editeur_table.php"
---

# Journal de l’éditeur

Journal chaîné de chaque acte, durées de conservation, vérification de chaque nuit (N25.12). Tables : journal_editeur, tetes_journal_editeur. Les tables du site et les tâches de la nuit de l’éditeur (l. 92, 94) sont dans commun/espace-de-l-editeur.

## Boutons qui l’ouvrent

- « Journal de l’éditeur » (entrée de menu) : administrateur de l’éditeur, opérateur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Tâches

- `journal_editeur`, `tetes_journal_editeur` : chaque geste d’un opérateur, chaque essai de connexion, les tâches de la nuit et la commande du serveur y ajoutent leur ligne par la fonction de la base `ecrire_au_journal_de_l_editeur`.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N25.12 | `images-module-25/N25.12-journal-aucun-resultat`, `images-module-25/N25.12-journal-chaine-rompue`, `images-module-25/N25.12-journal-ligne`, `images-module-25/N25.12-journal-ligne-connexion`, `images-module-25/N25.12-journal-liste` | Journal de l’éditeur ; Acte du 02/12/2027 à 11:05 ; Acte ; Justification et pièce ; Ce qui a changé ; Avant ; Après ; Chaîne |

## Boutons qui ouvrent


## Mène à

- `editeur/connexion` : « Déconnexion »

## Tables

- `journal_editeur` : une ligne du journal de l'éditeur, chaînée par durée de conservation ; hors de l'espace de l'éditeur (essai de connexion, code saisi, opposition, tâche de la nuit, commande du serveur), la fonction de la base faite pour lui l'écrit.
- `tetes_journal_editeur` : la dernière ligne de chacune des deux chaînes du journal de l'éditeur, que verrouille le geste qui en ajoute une ; ses deux lignes naissent dans la migration qui crée la table.

## Lot

- L84

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/conservation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
administration-de-l-editeur.md:36
administration-de-l-editeur.md:37
administration-de-l-editeur.md:38
administration-de-l-editeur.md:39
