# Tests existants : état des lieux, test par test et assertion par assertion

Décision de l'éditeur du 08/12/2026 : PILIQI ne repart pas de zéro ; une fois la maquette finie, le code part du PILIQI existant et s'adapte à la maquette. Tout ce qui existe est repris, chaque test avec ses assertions. Ce dossier est l'état des lieux des tests de `tests/` (copie de travail à c3aaca6b) : un fichier par fichier de `tests/`, au chemin miroir (`tests/Feature/Achats/XTest.php` → `Feature/Achats/XTest.md` ; un fichier qui n'est pas du PHP garde son extension : `tests/Fixtures/SuperPdp/openapi.json` → `Fixtures/SuperPdp/openapi.json.md`). Aucune assertion de l'ancien PILIQI ne s'y perd : si le nouveau PILIQI garde un comportement, l'assertion se garde ; s'il le change, l'entrée dit la règle qui le change.

## Ce que contient chaque fichier

- En tête : `# `tests/…``, puis « **Sort du fichier** », le ou les modules de ses tests, son objet et ses totaux. Une classe de base, une aide, une fixture ou un outil (`TestCase.php`, `Pest.php`, `SemeSansTransaction.php`, `tests/Browser/Support/…`, `tests/Fixtures/…`, `tests/Qualite/…`) a un sort et aucune entrée de test.
- Une entrée par test, dans l'ordre du fichier : `## `nom`` pour une méthode PHPUnit (`function test…` ou `#[Test]`), `## « description »` pour un test Pest (`test(` ou `it(`, ses jeux `->with(...)` compris). Ses champs :
  - **Ligne** : la ligne de sa déclaration ;
  - **Sort** : `garder`, `adapter`, `remplacer` ou `retirer` (ci-dessous) ;
  - **Module** : le module de la maquette (1 à 19, `PLAN-BASE-DANS-LE-NAVIGATEUR.md`), ou « tests généraux » ;
  - **Clé** : l'entrée de `cahier/7` qui le reprend (`` `tests/…Test` · `test_…` ``), quand le fichier de son module est écrit (aujourd'hui `module-01-socle.md` et `tests-generaux.md`), et qui le cite en retour dans son champ « Tests existants repris » ; sinon « à reprendre par le module N » ; « — » pour un test retiré ;
  - **Données de départ** : résumé relevé par script dans le test, son `setUp`, ses fournisseurs de données, ses jeux `->with(...)` et ses `beforeEach` : fabriques et leurs états, aides de préparation, horloge, comptes connectés, constantes de la classe lues ;
  - **Geste** : les appels d'action du corps du test, dans l'ordre (page Livewire et ses actions, requête HTTP, action appelée, commande, geste dans le navigateur, écriture directe en base) ;
  - **Ce qui change** (adapter), **Raison du retrait** et **Ce que les assertions deviennent** (retirer), **Reprise** (remplacer) ;
  - **Assertions** : toutes, dans l'ordre où elles jouent, avec leurs arguments tels qu'écrits (espaces repliés, commentaires ôtés), entre deux lignes `~~~~~`. Celles d'une aide (même fichier, classe de base, trait, classe d'aide de `tests/`) suivent le chemin qui y mène (`⟵ TestCase::ouvrirUneSociete()`) ; celles du `setUp` viennent d'abord, celles du `tearDown` (gardes différées de la base, écritures sans base de test, journal du navigateur) à la fin.

## Les sorts

- **garder** : le nouveau PILIQI garde ce comportement tel quel ; les assertions se gardent telles quelles. Pour le module 1 et les tests généraux, la clé dit l'entrée sous laquelle le test continue.
- **adapter** : le test reste et change ; « Ce qui change » dit quoi, par un code ci-dessous, et la règle de `.claude/rules/`, de `CLAUDE.md` ou l'écran ou le message de la maquette qui le change. Chaque assertion se garde, réécrite selon ces codes (par exemple « magasin » → « établissement », un refus qui devient « Page introuvable »).
- **remplacer** : une entrée de `cahier/7` reprend le test et le fait disparaître comme test à part ; la clé la nomme. Ses assertions y sont portées, ou listées au compte rendu de l'état des lieux pour y être écrites.
- **retirer** : seulement ce que le site de démonstration était, le semis, supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6), ou ce qu'une règle ou la maquette condamne ; l'entrée cite la règle et dit ce que l'assertion devient dans le nouveau PILIQI.

Les sorts se décident en lisant chaque fichier (son commentaire de classe, ses noms de tests, ses assertions), puis chaque test : un script relève dans le corps du test, son `setUp`, ses fournisseurs, les constantes de classe qu'il lit et ses assertions développées les marques de chaque code (`Magasin`, une page Livewire ou Filament, `assertForbidden()` ou « Accès refusé », `Collaborateur`, `TypeDActivite`, la démonstration…), et chaque test condamné ou partiellement touché par une règle a été lu et tranché à la main (vente du propriétaire, cabinet sans établissement, cabinet dans le panneau de son client, site de démonstration). Un test sans aucune de ces marques est « garder ».

## Codes de « Ce qui change »

- **A1** : « magasin » devient « établissement » partout : noms des modèles, des tables, des colonnes, des routes, des classes et des textes (`Magasin` → `Etablissement`, `magasin_id` → `etablissement_id`, `BelongsToMagasin` → `BelongsToEtablissement`). Règle : `CLAUDE.md`, « Vocabulaire (décision du 07/12/2026) » ; `societe-et-etablissements.md`.
- **A2** : l'écran se code comme celui de la maquette unique (229 écrans acceptés) ou comme les images acceptées du module 1 : la page, ses libellés, ses sélecteurs et ses gestes sont ceux de l'écran nouveau ; le test Livewire de la page Filament devient le test de l'écran nouveau, et la règle qu'il protège reste. Règle : `ecrans.md`, « Façon de travailler » (écrans de la maquette unique, écrans nouveaux du 08/12/2026).
- **A3** : un refus de page n'est plus « Accès refusé » : une fiche ou un panneau d'un autre établissement ou d'une autre société, ou qui n'existe pas, rend `page.introuvable` (« Page introuvable. », HTTP 404) ; un écran de l'espace courant que le compte n'a pas rend `page.pas_ouverte` (« Cette page n'est pas ouverte à votre compte. », HTTP 403) ; un geste refusé dit quelle autorisation manque (`refus.autorisation`). Règle : `ecrans.md`, « Décisions de l'éditeur » (pages refusées).
- **A4** : le rôle « collaborateur » d'un cabinet devient « membre du cabinet » (`membre_cabinet`), qui travaille dans l'espace du cabinet selon ses rôles dans chaque dossier. Règle : `cabinets.md`, « Équipe du cabinet (décision du 07/12/2026) ».
- **A5** : le type d'activité (`TypeDActivite` : commerce, services, cabinet) disparaît : la société a un type, « Entreprise » ou « Cabinet d'expertise comptable », choisi à l'inscription, et chaque établissement coche ses activités (« Revente d'articles », « Objets d'occasion », « Restauration », « Hébergement », « Chantiers », « Location ») ; un écran ou une autorisation qui dépendait du type dépend de l'activité cochée. Règle : `CLAUDE.md`, « Produit » ; `societe-et-etablissements.md` (activités des établissements) ; `ecrans.md` (menu selon les activités cochées).
- **A6** : le propriétaire vend dans les établissements où il a coché « Je vends moi-même ici », et là seulement ; le refus de la vente du propriétaire reste dans un établissement où la case n'est pas cochée. Règle : `comptes-et-equipe.md`, « Je vends moi-même ici » ; `CLAUDE.md`, rappels qui valent partout.
- **A7** : un cabinet d'expertise comptable a ses propres établissements (au moins un), où il facture ses honoraires ; il ne suit ses clients que depuis l'espace du cabinet. Règle : `CLAUDE.md`, « Produit » ; `cabinets.md`.
- **A8** : aucun compte d'un cabinet ni de l'expert-comptable déclaré n'ouvre le panneau d'un établissement d'un client : le serveur le refuse (`page.introuvable`) ; le cabinet lit les pièces des établissements de son client dans le dossier de ce client (« Ventes et achats »), selon les huit cases que le client coche. Règle : `cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) ».
- **A9** : la part du site de démonstration (étape « Ma démonstration », réglage `PILIQI_SITE`, bandeau, filigrane, tables et tâches du site) sort de l'assertion ; le reste de l'assertion se garde. Règle : `demonstration.md` (« le premier lot du code supprime ce site »).
- **A10** : un texte vérifié devient le message du catalogue de la maquette (`maquette/demo/messages-fr.json`, sa clé `refus.…`, `confirmation.…` ou `page.…`) ; le message nouveau est celui de l'entrée du cahier. Règle : `CLAUDE.md`, « Le nouveau PILIQI » (les mêmes messages que la maquette) ; `ecrans.md`.
- **A11** : ce que le test permet au cabinet ou à l'expert-comptable déclaré dans un établissement de son client, hors des huit cases (voir une fiche de client, de fournisseur ou de produit, écrire une fiche, un achat, une pièce, un inventaire, lire le journal des événements de la caisse, les chiffres clés ou les graphiques), devient refusé : la base refuse l'écriture, le panneau rend `page.introuvable` ; les refus du test restent, sans condition de case. Règle : `cabinets.md`, « Le cabinet hors des établissements de son client » (« Ils ne voient ni les fiches… », « Ils ne saisissent rien dans un établissement… et la base le refuse », « Ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques… »).
- **A12** : la part du test qui part d'une société sans aucun établissement sort de l'assertion : une société naît avec au moins un établissement ; le reste de l'assertion se garde. Règle : `societe-et-etablissements.md`, « Société et établissements » (décision du 08/12/2026).
- **A13** : la Guyane et Mayotte entrent dans PILIQI, sans TVA, et la création de leur établissement dit que PILIQI ne calcule pas l'octroi de mer ; Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon y entrent aussi, hors de la TVA : un test qui comptait la Guyane et Mayotte parmi les territoires que PILIQI ne prend pas en charge relève les cinq territoires hors de la TVA, et `estPrisEnCharge()` n'existe plus après L11 ; un test qui compare `Territoire::cases()` à une liste de sept territoires (fuseaux, libellés de l'heure) en attend dix. Règle : `societe-et-etablissements.md`, « Territoires » ; `territoires-et-ventes-hors-de-france.md`, « Territoires » ; `outillage.md`, « Heure des territoires ».
- **A14** : la donnée de départ « Carte cadeau » d'un test prend un autre nom (par exemple « Emballage cadeau »), dans le lot qui reprend ce test, sans toucher à une assertion : PILIQI ne vend ni carte cadeau ni bon d'achat, et les données d'exemple n'en montrent aucun. Règle : `catalogue.md` (décision du 12/10/2026, reportée dans la maquette par la correction 7 du 09/12/2026).

## Raisons des retraits

- **R1** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions ». Règle : `demonstration.md`. Ce que l'assertion devient : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **R2** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, ouvre le panneau d'un établissement de son client : c'est désormais interdit. Règle : `cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) ». Ce que l'assertion devient : le même compte qui tape l'adresse du panneau d'un établissement de son client reçoit `page.introuvable` (« Page introuvable. », HTTP 404) ; ce qu'il lisait se lit dans le dossier du client, espace du cabinet (« Ventes et achats »), au module 14.
- **R3** : le test vérifie qu'un cabinet d'expertise comptable n'a jamais de magasin : un cabinet a désormais ses propres établissements. Règle : `CLAUDE.md`, « Produit » (« qui a, comme toute société, au moins un établissement, où il facture ses honoraires ») ; `cabinets.md`. Ce que l'assertion devient : un cabinet crée son établissement comme toute société (module 1, `Feature/Tenancy/CreerUnEtablissementTest`, variante du cabinet) ; la base n'a plus de garde qui refuse un établissement dans un cabinet.
- **R4** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, écrit ou lit dans un établissement de son client ce que la règle lui interdit : une fiche de fournisseur, un achat, une pièce, un inventaire, les fiches des fournisseurs, les chiffres clés ou les graphiques du client. Règle : `cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) » : « Ils ne voient ni les fiches des clients, des fournisseurs, des produits ou des services… », « Ils ne saisissent rien dans un établissement (ni vente, ni achat, ni fournisseur, ni inventaire, ni produit, ni réglage), et la base le refuse », « Ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques du tableau de bord de leur client ». Ce que l'assertion devient : le même geste est refusé : la base refuse l'écriture au nom d'un compte d'un cabinet ou de l'expert-comptable déclaré, et le panneau de l'établissement du client rend `page.introuvable` ; le cabinet ne lit que les pièces des huit cases, dans le dossier du client (« Ventes et achats »), au module 14.
- **R5** : le test part d'une société inscrite sans aucun établissement : cet état n'existe plus. Règle : `societe-et-etablissements.md`, « Société et établissements » : « naît avec au moins un établissement (décision du 08/12/2026) » ; module 1, `tests/Feature/Inscription/PremierEtablissementTest` · `test_etablissements_choisis_a_l_inscription` (« au moins un »). Ce que l'assertion devient : l'inscription crée le ou les établissements cochés (module 1, `PremierEtablissementTest`) ; aucun écran ni aucune redirection « aucun établissement » ne sert à une société ; le cas réel qui reste, un compte sans établissement actif (tous fermés, ou aucun dans sa portée), est celui des tests « sans établissement actif ».
- **R6** : le test vérifie le semis (`php artisan db:seed`, `SemisComplet`, ses états et ses comptes, son refus hors du développement, son mot de passe, `SemisEnCours`) : le semis est supprimé. Règle : `CLAUDE.md`, point 6, décision de l'éditeur du 08/12/2026 : « Le premier lot du code retire tout le semis (`database/seeders/`, `SemisComplet`, ses tests du groupe `semis`, la tâche « Semis complet » de la CI) ; aucun lot n'en recrée. » Ce que l'assertion devient : rien : le semis n'existe plus ; une table se remplit par les gestes de l'écran, ou par les fabriques dans les tests ; l'absence du semis est vérifiée par `tests/Unit/Qualite/SemisAbsentTest` · `test_aucun_semis` (tests généraux). Un test retiré n'a pas de clé de module (« — »).

## Comment le fichier d'un module reprend les tests existants qui lui reviennent

1. Le module N lit ici chaque entrée « Module : N » (un fichier de `tests/` peut avoir des tests de plusieurs modules ; `grep -rl '^- \*\*Module\*\* : N$' tests-existants/` les trouve).
2. Pour chaque test « garder » ou « adapter », son fichier de `cahier/7` (`module-NN-….md`) écrit une entrée qui porte chacune de ses assertions : telle quelle (garder), ou réécrite selon ses codes (adapter), dans « Résultat attendu » ou « Variantes d'isolation ». Un test « remplacer » est porté par l'entrée qu'il nomme. Un test « retirer » n'a pas d'entrée.
3. Puis il remplace ici « à reprendre par le module N » par la clé de cette entrée, et l'entrée cite le test en retour dans son champ « Tests existants repris » (`0-lire-ce-cahier.md`, « Une entrée »), une ligne par test : `` `tests/X.php` · `méthode` `` pour PHPUnit, `` `tests/X.php` · « description » `` pour Pest. Les assertions restent ici : l'entrée ne les recopie pas. C18 vérifie le lien dans les deux sens ; tant que le fichier du module n'est pas écrit, il exige « à reprendre par le module N ».
4. Un test qu'aucune entrée écrite ne porte vraiment reçoit sa propre entrée, au nom du test nouveau, avant que sa clé ne la nomme : jamais une clé vers l'entrée la plus proche.
5. Le module garde le sort, ou le change en disant pourquoi (une règle nouvelle, une décision de l'éditeur) : le contrôle C18 ne laisse aucun test sans entrée ni aucune entrée sans test.

Pour le module 1 et les tests généraux, déjà écrits, chaque test « garder », « adapter » ou « remplacer » (1244 tests : 913 du module 1, 331 des tests généraux) nomme dans sa clé l'entrée qui le reprend, et cette entrée le cite en retour dans « Tests existants repris ». Les 255 tests qui n'avaient pas encore d'entrée qui les porte vraiment ont reçu la leur : 248 entrées nouvelles, 107 dans `module-01-socle.md` et 141 dans `tests-generaux.md` ; les 7 autres, les tests « remplacer » de `tests/Unit/MatriceDesDecisionsTest.php`, restent portés par les entrées de `tests/Unit/Qualite/CahierDesTestsTest` que leur clé nomme.

## Le contrôle C18

`maquette/outils/verifier.py`, C18, relit `tests/` avec la même analyse (PHPUnit : classe concrète qui descend de `TestCase`, méthode publique `test…` ou `#[Test]`, comme `phpunit.xml` la lance dans `tests/Unit`, `tests/Feature` et `tests/Browser` ; Pest : chaque `test(` et `it(` au nom littéral) et vérifie : chaque fichier de `tests/` a son fichier ici, avec son titre et son sort ; chaque test a exactement une entrée, au bon titre, et chaque entrée désigne un test qui existe ; chaque entrée a un sort, un module et une clé ; pour le module 1 et les tests généraux, la clé d'une entrée « garder », « adapter » ou « remplacer » est une entrée de leur fichier ; pour un autre module, elle est « à reprendre par le module N » tant que son fichier n'est pas écrit. Dans l'autre sens, il lit le champ « Tests existants repris » de chaque entrée des fichiers de `cahier/7` écrits : chaque test « garder », « adapter » ou « remplacer » d'un module écrit est cité par exactement une entrée, celle que nomme sa clé ; chaque citation a sa forme (une par ligne, « description » pour Pest, `méthode` pour PHPUnit), désigne un test de `tests/`, une seule fois dans son entrée, jamais un test « retirer », et l'état des lieux de ce test nomme en retour l'entrée qui le cite. Son test est dans `maquette/tests/base/verifier.test.js`, qui fait échouer chacune de ces vérifications une fois, sur un faux `tests/` et son faux cahier.

## Totaux

- Fichiers de `tests/` : 635 (600 en PHP), dont 557 avec des tests ; sorts des fichiers : garder 122, adapter 452, remplacer 2, retirer 59.
- Tests : 5626 (5269 méthodes PHPUnit, 357 tests Pest).
- Appels d'assertion écrits dans le code de `tests/` : 22057 ; développés test par test (chaque test reçoit aussi ceux des aides qu'il appelle, de son `setUp` et de son `tearDown`) : 52436 assertions dans les entrées.

### Par sort

| Sort | Tests | Assertions |
|---|---:|---:|
| garder | 881 | 4966 |
| adapter | 4448 | 43960 |
| remplacer | 8 | 34 |
| retirer | 289 | 3476 |
| **Total** | **5626** | **52436** |

### Par module

| Module | garder | adapter | remplacer | retirer | Tests | Assertions |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 138 | 775 | 0 | 3 | 916 | 7763 |
| 2 | 62 | 112 | 0 | 0 | 174 | 1649 |
| 3 | 11 | 52 | 0 | 0 | 63 | 584 |
| 4 | 11 | 297 | 0 | 2 | 310 | 2910 |
| 5 | 68 | 512 | 0 | 0 | 580 | 4995 |
| 6 | 178 | 1157 | 0 | 0 | 1335 | 9418 |
| 7 | 8 | 423 | 0 | 0 | 431 | 4343 |
| 9 | 0 | 70 | 0 | 0 | 70 | 527 |
| 10 | 12 | 145 | 0 | 0 | 157 | 2491 |
| 11 | 81 | 255 | 0 | 0 | 336 | 4331 |
| 13 | 73 | 146 | 0 | 5 | 224 | 2427 |
| 14 | 11 | 213 | 0 | 35 | 259 | 3149 |
| 15 | 0 | 11 | 0 | 0 | 11 | 91 |
| 19 | 19 | 166 | 0 | 233 | 418 | 5189 |
| tests généraux | 209 | 114 | 8 | 11 | 342 | 2569 |
| **Total** | 881 | 4448 | 8 | 289 | **5626** | **52436** |

### Par dossier de tests

| Dossier | Fichiers | garder | adapter | remplacer | retirer | Tests | Assertions |
|---|---:|---:|---:|---:|---:|---:|---:|
| `(racine)` | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Browser` | 8 | 0 | 30 | 0 | 0 | 30 | 410 |
| `Browser/Balayage` | 7 | 0 | 20 | 0 | 3 | 23 | 1128 |
| `Browser/Demonstration` | 3 | 0 | 0 | 0 | 8 | 8 | 278 |
| `Browser/Parcours` | 52 | 0 | 282 | 0 | 14 | 296 | 11994 |
| `Browser/Support` | 17 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Feature` | 9 | 25 | 4 | 0 | 9 | 38 | 450 |
| `Feature/Achats` | 16 | 5 | 181 | 0 | 0 | 186 | 1215 |
| `Feature/Authorization` | 31 | 33 | 195 | 0 | 1 | 229 | 1775 |
| `Feature/Cabinets` | 24 | 63 | 315 | 0 | 25 | 403 | 4065 |
| `Feature/CaisseSecurisee` | 16 | 38 | 205 | 0 | 0 | 243 | 1318 |
| `Feature/Calendrier` | 10 | 38 | 58 | 0 | 1 | 97 | 624 |
| `Feature/Catalogue` | 6 | 3 | 30 | 0 | 0 | 33 | 154 |
| `Feature/Charges` | 12 | 4 | 117 | 0 | 0 | 121 | 1167 |
| `Feature/Contacts` | 11 | 5 | 97 | 0 | 2 | 104 | 874 |
| `Feature/Courriels` | 6 | 20 | 6 | 0 | 0 | 26 | 163 |
| `Feature/Demonstration` | 46 | 0 | 0 | 0 | 217 | 217 | 1771 |
| `Feature/Ecrans` | 1 | 5 | 0 | 0 | 0 | 5 | 16 |
| `Feature/Editeur` | 8 | 19 | 66 | 0 | 0 | 85 | 1063 |
| `Feature/Facturation` | 77 | 28 | 952 | 0 | 0 | 980 | 6421 |
| `Feature/Fichiers` | 6 | 32 | 14 | 0 | 0 | 46 | 409 |
| `Feature/Filament` | 57 | 0 | 968 | 0 | 1 | 969 | 6807 |
| `Feature/Integrations` | 4 | 22 | 2 | 0 | 0 | 24 | 134 |
| `Feature/Proprietes` | 6 | 4 | 4 | 0 | 0 | 8 | 114 |
| `Feature/Providers` | 2 | 5 | 0 | 0 | 0 | 5 | 26 |
| `Feature/Qualite` | 4 | 34 | 7 | 0 | 0 | 41 | 202 |
| `Feature/Recherche` | 1 | 0 | 7 | 0 | 0 | 7 | 27 |
| `Feature/Societe` | 48 | 79 | 579 | 0 | 3 | 661 | 5767 |
| `Feature/Stock` | 9 | 12 | 66 | 0 | 0 | 78 | 576 |
| `Feature/TableauDeBord` | 8 | 16 | 72 | 0 | 1 | 89 | 755 |
| `Feature/Tenancy` | 27 | 38 | 153 | 0 | 2 | 193 | 1297 |
| `Fixtures` | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Fixtures/CaisseSecurisee` | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Fixtures/Courriels` | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Fixtures/EcartDesPrixDAchat` | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Fixtures/SuperPdp` | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Fixtures/contenu-signe` | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Fixtures/empreinte-de-la-caisse` | 16 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Qualite` | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Qualite/Psalm` | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Unit` | 50 | 353 | 18 | 8 | 2 | 381 | 1436 |

### Codes et retraits

| Code | Tests |
|---|---:|
| A1 | 3961 |
| A2 | 1869 |
| A3 | 261 |
| A4 | 520 |
| A5 | 263 |
| A6 | 30 |
| A7 | 7 |
| A8 | 123 |
| A9 | 10 |
| A10 | 77 |
| A11 | 39 |
| A12 | 3 |
| A13 | 3 |
| A14 | 2 |
| R1 (retirer) | 233 |
| R2 (retirer) | 18 |
| R3 (retirer) | 4 |
| R4 (retirer) | 15 |
| R5 (retirer) | 8 |
| R6 (retirer) | 11 |

## La preuve que l'extraction n'a rien perdu

Un analyseur lit chaque fichier PHP de `tests/` (commentaires et textes masqués, accolades appariées) : classes, méthodes, fonctions, tests Pest, crochets (`beforeEach`, `afterEach`), jeux de données, et chaque appel d'assertion (`assert…`, `expect(…)`, `->assert…`, `$this->expectException…`, `fail(…)`, `markTestSkipped`, `markTestIncomplete`, `shouldReceive` et ses pareils de Mockery, `->throws(…)` de Pest, `throw new AssertionFailedError(…)`). Un second script développe, pour chaque test, les aides qu'il appelle (même fichier, classe de base, traits, classes d'aide de `tests/`, fermetures, `setUp`, `tearDown`, fournisseurs de données). Puis un `grep` brut, volontairement bête, se rapproche appel par appel :

~~~~~
grep -rboE 'assert[A-Z][A-Za-z]*\(|expect[A-Za-z]*\(|->fail\(|::fail\(|->throws\(|AssertionFailedError\(|ExpectationFailedException\(|shouldReceive\(|shouldNotReceive\(|shouldHaveReceived\(|shouldNotHaveReceived\(|markTestSkipped\(|markTestIncomplete\(' tests --include=*.php
~~~~~

| Ce que le grep trouve | Appels |
|---|---:|
| assertion relevée | 22057 |
| définition d'une aide (function assert…) | 81 |
| fin d'un autre nom (UnexpectedResponseException…) | 10 |
| commentaire | 4 |
| chaîne | 3 |
| **Total du grep** | **22155** |

- Chaque appel que le grep trouve est expliqué : 22057 sont les assertions relevées par l'analyse ; le reste est dans un commentaire, dans un texte (un test qui cherche ces mots dans un fichier), dans la déclaration d'une aide (`function assert…`), ou est la fin d'un autre nom (`UnexpectedResponseException(`). Aucun appel inexpliqué ; aucune assertion de l'analyse que le grep ne voie pas (0).
- Chacun des 22057 appels relevés est dans un test, une aide atteinte par au moins un test, un crochet ou un jeu de données : aucun hors de toute fonction, aucune aide à assertions qu'aucun test n'atteigne (0).
- Les tests sont ceux que lit C18 (5626), et le générateur de ce dossier refuse d'écrire si les deux listes diffèrent.

