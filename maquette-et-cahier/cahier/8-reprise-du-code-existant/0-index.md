# Reprise du code existant

8 décembre 2026

PILIQI part de son code existant, là où il s'est arrêté, et s'adapte à la maquette (décision de l'éditeur du 08/12/2026) : ce qui est fait et suit la maquette se garde, avec ses tests ; ce qui diffère s'adapte ; ce qui manque s'ajoute ; seuls l'ancien site de démonstration, remplacé par la maquette, et le semis, supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6), se retirent. Ce cahier dit, fichier par fichier, ce que devient le code existant, et le lot de `cahier/5` qui le fait.

## Méthode

- **Liste de référence** : figée dans `0-liste-de-reference.txt` (ce dossier) : les 2109 fichiers que git suivait à la racine du dépôt, hors `maquette-et-cahier/`, `.claude/`, `notes/` et `CLAUDE.md`, triés, un par ligne, sous un en-tête qui dit le commit du code d'où ils viennent (`860014ae` de la branche `claude/saas-invoice-editor-architecture-q6eizh`, dont les fichiers de code sont identiques à ceux de la branche de ce cahier). Chaque chemin y a une ligne et une seule, dans une seule partie. Le contrôle C17 de `maquette/outils/verifier.py` vérifie à chaque construction de la maquette que chaque chemin de la liste figée a exactement une ligne dans ce dossier, et que chaque chemin cité par ce dossier est dans la liste figée. Tant que le code n'a pas commencé (constante `LE_CODE_A_COMMENCE` de `verifier.py`, à `False`), C17 vérifie aussi que `git ls-files` (hors ces mêmes chemins) donne exactement la liste figée : une différence dit qu'un fichier du code a changé sans que ce dossier le suive. Au début du code, L01 passe la constante à `True` : cette dernière comparaison s'arrête, la liste figée reste la mémoire de ce que le code était, et chaque lot coche dans ce dossier les fichiers qu'il a traités.
- **Lecture** : chaque fichier a été lu (sa classe, son parent, ses traits, sa table, ses méthodes publiques, son premier commentaire, ses mentions de l'ancien mot « magasin », de l'ancien site de démonstration et des montants décimaux), puis le code lui-même quand ce résumé ne suffisait pas à décider. Les scripts de la lecture sont hors du dépôt.
- **Règles** : une règle de l'éditeur (`.claude/rules/`), la maquette ou le cahier qui contredit le code existant se lit dans la règle : le code s'adapte, jamais la règle. Le protocole de rigueur de `CLAUDE.md` prime sur tout.
- **Lots** : chaque changement se fait dans le lot qui le demande, et la CI de chaque lot reste verte (protocole, point 3). La reprise préalable se fait toute dans L01 : le renommage « magasin » → « établissement » (fichiers, classes, tables, colonnes, textes, commentaires), le contexte actif (`TenantContext` → `ContexteActif`), le retrait de l'ancien site de démonstration et de chaque renvoi à ses fichiers, le retrait du semis (`database/seeders/`, ses tests, sa tâche de CI et son groupe de tests, avec chaque renvoi à ses fichiers), dans un commit à part. Un fichier retiré dans un autre lot perd ses renvois dans ce même lot. La colonne « Lot » dit le lot principal ; quand plusieurs lots touchent un fichier, la ligne dit ce que fait chacun (« L01 : … · L21 : … »), et « rien d'autre » marque le lot qui s'en sert ensuite tel quel.
- **Tables** : une migration cite le fichier de sa table dans `cahier/2-base-de-donnees/<table>.md`, sous le nom de la table dans le nouveau PILIQI ; ce qui change vient de l'index de `cahier/2`.
- **Tests** : chaque fichier de `tests/` a sa ligne, avec son sort, son lot et le renvoi à son fichier de `cahier/7-tests-de-piliqi/tests-existants/` (chemin miroir : `tests/Feature/Achats/XTest.php` → `tests-existants/Feature/Achats/XTest.md`), qui décrit chaque méthode et chaque assertion. Un test se garde avec toutes ses assertions ; un test d'une règle qui a changé s'adapte à la règle nouvelle, jamais en s'affaiblissant (protocole, points 3 et 4).
- **Écrans** : un fichier d'écran (`app/Filament`, `resources/views/filament`) se refait comme l'écran de la maquette qu'il sert (`ECRANS.md`, numéro ; `REPRODUIRE.md`), avec chaque geste de la maquette ; un écran que la maquette ne montre pas encore porte la marque « Attend l'écran de la maquette » de son lot.

## Les sorts

- **garder** : le fichier suit déjà la maquette et les règles ; il reste tel quel.
- **adapter** : le fichier reste, et change comme la ligne le dit : renommage (« magasin » → « établissement » dans la classe, la table, la colonne et le texte), colonnes et règles nouvelles, écran refait comme la maquette.
- **remplacer** : le fichier disparaît au profit d'un autre, nommé dans la ligne, qui tient un rôle nouveau (une connexion SUPER PDP par société au lieu d'un mandat par établissement, le dossier du cabinet au lieu du client lié).
- **retirer** : seulement l'ancien site de démonstration, remplacé par la maquette, le semis, supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6 : le premier lot du code retire `database/seeders/`, ses tests et sa tâche de CI ; les fabriques de `database/factories/` restent, pour les tests), ou ce qu'une règle écrite condamne ; la ligne cite la règle.

Ce qui manque au code existant s'ajoute dans le lot qui le décrit (`cahier/5`, partie « Code existant » de chaque lot, « Ce qu'il ajoute »).

## Totaux

2109 fichiers : 555 à garder, 1301 à adapter, 14 à remplacer, 239 à retirer.

### Par partie

| Partie | Fichiers | Garder | Adapter | Remplacer | Retirer |
| --- | --- | --- | --- | --- | --- |
| [`app-domain-tenancy.md`](app-domain-tenancy.md) | 212 | 81 | 127 | 4 | 0 |
| [`app-domain-facturation.md`](app-domain-facturation.md) | 161 | 43 | 118 | 0 | 0 |
| [`app-domain-caisse-charges-tableau.md`](app-domain-caisse-charges-tableau.md) | 118 | 45 | 73 | 0 | 0 |
| [`app-domain-cabinets.md`](app-domain-cabinets.md) | 57 | 39 | 16 | 2 | 0 |
| [`app-domain-demonstration.md`](app-domain-demonstration.md) | 89 | 0 | 1 | 0 | 88 |
| [`app-domain-autres.md`](app-domain-autres.md) | 114 | 38 | 76 | 0 | 0 |
| [`app-filament.md`](app-filament.md) | 173 | 16 | 148 | 5 | 4 |
| [`app-http-console-et-autres.md`](app-http-console-et-autres.md) | 179 | 61 | 86 | 1 | 31 |
| [`database.md`](database.md) | 138 | 18 | 83 | 1 | 36 |
| [`resources-public-lang.md`](resources-public-lang.md) | 175 | 58 | 95 | 1 | 21 |
| [`tests-feature-1.md`](tests-feature-1.md) | 191 | 15 | 131 | 0 | 45 |
| [`tests-feature-2.md`](tests-feature-2.md) | 254 | 24 | 228 | 0 | 2 |
| [`tests-browser.md`](tests-browser.md) | 87 | 11 | 70 | 0 | 6 |
| [`tests-unit-et-appuis.md`](tests-unit-et-appuis.md) | 103 | 71 | 29 | 0 | 3 |
| [`config-et-outillage.md`](config-et-outillage.md) | 58 | 35 | 20 | 0 | 3 |

### Par lot

Un fichier compte dans son lot principal (colonne « Lot » des lignes) ; la dernière colonne compte aussi les fichiers qu'un autre lot touche d'abord, puis que ce lot change ou garde.

| Lot | Fichiers | Garder | Adapter | Remplacer | Retirer | Lignes qui citent le lot |
| --- | --- | --- | --- | --- | --- | --- |
| L01 | 1297 | 98 | 966 | 0 | 233 | 1520 |
| L02 | 4 | 2 | 2 | 0 | 0 | 16 |
| L03 | 20 | 11 | 9 | 0 | 0 | 46 |
| L04 | 20 | 8 | 12 | 0 | 0 | 66 |
| L05 | 11 | 4 | 7 | 0 | 0 | 23 |
| L06 | 44 | 30 | 14 | 0 | 0 | 86 |
| L07 | 27 | 18 | 9 | 0 | 0 | 47 |
| L08 | 56 | 45 | 11 | 0 | 0 | 85 |
| L09 | 78 | 61 | 17 | 0 | 0 | 131 |
| L10 | 4 | 1 | 3 | 0 | 0 | 11 |
| L11 | 12 | 1 | 11 | 0 | 0 | 62 |
| L12 | 21 | 10 | 11 | 0 | 0 | 50 |
| L13 | 11 | 4 | 7 | 0 | 0 | 39 |
| L14 | 11 | 0 | 11 | 0 | 0 | 26 |
| L15 | 5 | 1 | 4 | 0 | 0 | 8 |
| L16 | 15 | 12 | 3 | 0 | 0 | 29 |
| L17 | 38 | 16 | 22 | 0 | 0 | 100 |
| L18 | 15 | 6 | 9 | 0 | 0 | 23 |
| L19 | 22 | 6 | 16 | 0 | 0 | 36 |
| L20 | 24 | 15 | 9 | 0 | 0 | 67 |
| L21 | 70 | 38 | 32 | 0 | 0 | 176 |
| L22 | 21 | 11 | 10 | 0 | 0 | 41 |
| L23 | 19 | 9 | 10 | 0 | 0 | 35 |
| L24 | 14 | 2 | 12 | 0 | 0 | 37 |
| L25 | 13 | 3 | 10 | 0 | 0 | 48 |
| L26 | 4 | 3 | 1 | 0 | 0 | 11 |
| L27 | 5 | 2 | 3 | 0 | 0 | 29 |
| L28 | 11 | 5 | 6 | 0 | 0 | 29 |
| L29 | 39 | 21 | 16 | 0 | 2 | 87 |
| L34 | 28 | 20 | 8 | 0 | 0 | 64 |
| L35 | 18 | 17 | 1 | 0 | 0 | 28 |
| L36 | 2 | 0 | 2 | 0 | 0 | 7 |
| L38 | 9 | 1 | 2 | 6 | 0 | 11 |
| L39 | 4 | 3 | 1 | 0 | 0 | 13 |
| L41 | 6 | 3 | 3 | 0 | 0 | 9 |
| L46 | 26 | 23 | 3 | 0 | 0 | 29 |
| L47 | 8 | 0 | 6 | 2 | 0 | 9 |
| L48 | 39 | 25 | 9 | 5 | 0 | 59 |
| L49 | 5 | 0 | 5 | 0 | 0 | 14 |
| L50 | 27 | 17 | 5 | 1 | 4 | 73 |
| L51 | 3 | 0 | 3 | 0 | 0 | 5 |
| L53 | 0 | 0 | 0 | 0 | 0 | 2 |
| L70 | 0 | 0 | 0 | 0 | 0 | 2 |
| L80 | 1 | 1 | 0 | 0 | 0 | 1 |
| L84 | 0 | 0 | 0 | 0 | 0 | 4 |
| L86 | 2 | 2 | 0 | 0 | 0 | 10 |

Les lots absents de ce tableau n'ont aucun code existant : ils écrivent tout ce que `cahier/5` décrit.

## Les autres fichiers

- [`0-liste-de-reference.txt`](0-liste-de-reference.txt) : la liste de référence figée de C17 : les 2109 chemins du code existant, triés, sous l'en-tête qui dit leur commit.
- [`app-domain-tenancy.md`](app-domain-tenancy.md) : code existant : `app/Domain/Tenancy` (sociétés, établissements, comptes, isolation).
- [`app-domain-facturation.md`](app-domain-facturation.md) : code existant : `app/Domain/Facturation` (ventes, paiements, avoirs, devis, envois).
- [`app-domain-caisse-charges-tableau.md`](app-domain-caisse-charges-tableau.md) : code existant : caisse sécurisée, charges et TVA, tableau de bord.
- [`app-domain-cabinets.md`](app-domain-cabinets.md) : code existant : `app/Domain/Cabinets`.
- [`app-domain-demonstration.md`](app-domain-demonstration.md) : code existant : `app/Domain/Demonstration` (ancien site de démonstration).
- [`app-domain-autres.md`](app-domain-autres.md) : code existant : autorisations, calendrier, fichiers, fiches, catalogue, achats et stock.
- [`app-filament.md`](app-filament.md) : code existant : `app/Filament` (écrans des trois panneaux).
- [`app-http-console-et-autres.md`](app-http-console-et-autres.md) : code existant : `app/Http`, `app/Console`, `app/Providers`, `app/Policies`, `app/Integrations`, `app/Models`.
- [`database.md`](database.md) : code existant : `database` (migrations, fabriques).
- [`resources-public-lang.md`](resources-public-lang.md) : code existant : `resources`, `public`, `lang`.
- [`tests-feature-1.md`](tests-feature-1.md) : tests existants : `tests/Feature`, de `A` à `E`.
- [`tests-feature-2.md`](tests-feature-2.md) : tests existants : `tests/Feature`, de `F` à `Z`.
- [`tests-browser.md`](tests-browser.md) : tests existants : `tests/Browser`.
- [`tests-unit-et-appuis.md`](tests-unit-et-appuis.md) : tests existants : `tests/Unit`, `tests/Fixtures`, `tests/Qualite` et les fichiers de `tests/`.
- [`config-et-outillage.md`](config-et-outillage.md) : code existant : configuration, routes, amorçage et outillage.
