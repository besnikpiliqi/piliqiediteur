---
paths:
  - "app/Filament/Editeur/Pages/JournauxDuSysteme*"
  - "tests/Feature/Editeur/JournauxDuSysteme*"
  - "tests/Browser/Editeur/JournauxDuSysteme*"
  - "**/*{JournalSysteme,JournauxSysteme,JournauxDuSysteme}*"
  - "**/*{JournalSysteme,JournauxSysteme,JournauxDuSysteme}*/**"
  - "database/migrations/*_create_journaux_systeme_table.php"
---

# Journaux du système

Journaux du système, sans donnée personnelle, effacés un an après leur écriture ; page refusée à un opérateur simple (N25.13). Table : journaux_systeme. Ses règles (bloc « Statistiques et journaux du système », administration-de-l-editeur.md:68-71) sont dans commun/espace-de-l-editeur.

## Boutons qui l’ouvrent

- « Journaux du système » (entrée de menu) : administrateur de l’éditeur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Marquer comme lu | N25.13 | Note la ligne lue, avec son instant et l’administrateur. | `journaux_systeme` | administration-de-l-editeur.md:68, administration-de-l-editeur.md:71 |

## Tâches

- `journaux_systeme` : les tâches, les files et les services écrivent chaque ligne par la fonction de la base `ecrire_au_journal_du_systeme`.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N25.13 | `images-module-25/N25.13-journaux-liste`, `images-module-25/N25.13-journaux-operateur-simple`, `images-module-25/N25.13-journaux-tout-lu` | Journaux du système ; Tableau de bord |

## Boutons qui ouvrent


## Mène à

- `editeur/connexion` : « Déconnexion »

## Tables

- `journaux_systeme` : une ligne des journaux du système (vérification de la nuit, courriers, chaînes, tâches), écrite de partout par la seule fonction de la base faite pour elle, et lue par les administrateurs de l'éditeur.

## Lot

- L84

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/conservation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
