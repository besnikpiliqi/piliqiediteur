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

Journal chaîné de chaque acte, durées de conservation, vérification de chaque nuit (N25.12). Tables : journal_editeur, tetes_journal_editeur. Les tables du site et les tâches de la nuit de l’éditeur (ADM92, ADM94) sont dans commun/espace-de-l-editeur.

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

### Administration de l'éditeur

- [ADM36] Journal de l'éditeur (décision de Claude) : c'est le journal que nomment « Données personnelles », « Paiements et avoirs, demandes répétées » et « Outillage » (« son journal d'audit »).
  - [ADM37] Chaque acte de l'éditeur s'y inscrit, en ajout seul, chaîné (HMAC-SHA256), une chaîne par durée de conservation, vérifiée chaque nuit, une rupture alertant chaque administrateur de l'éditeur : instant, opérateurs, action, société et établissement par uuid, justification, pièce chiffrée, résultat (« fait », ou « refusé » avec son motif).
  - [ADM38] Dix ans pour les actes sur une société, une personne ou un référentiel ; un an pour les connexions, les échecs et les sessions des opérateurs, seules lignes qui gardent l'adresse IP ; les pages lues pendant une ouverture se gardent trois ans dans la liste de cette ouverture ; chaque ligne se vide à son terme, gardant son rang et ses empreintes, avec le geste, l'ouverture ou la procédure dont elle inscrit la fin, par la fonction unique des effacements (décision de Claude, option recommandée).
  - [ADM39] Chaque acte sur une société s'inscrit aussi à son journal d'audit, auteur « L'éditeur », avec sa nature, sa date, la catégorie de son motif (« À la demande de votre société », « Erreur à corriger », « Sécurité », « Réquisition d'une autorité », « Décision de justice », « Impayé », « Fraude ou usage contraire aux conditions ») et ce qui change, jamais le nom de l'opérateur, la justification entière ni la pièce ; la société qui veut la justification la demande à l'éditeur, qui la donne si aucune loi ne l'interdit ; un acte qui touche deux sociétés s'inscrit à chacune sans rien de l'autre.
