# Vérification 1 des finitions du plan (N1 à N7) et du rangement des pages W26

## Verdict

**OK : aucun défaut bloquant.**

- Chaque défaut N1 à N7 est corrigé à sa cause. Aucune correction n'apporte un défaut nouveau qui bloque.
- Les 96 pages de `travail/pages-nouvelles-hors-releve.txt` sont rangées une seule fois, ou dites hors avec une raison vraie : 61 rangées et 35 `index.html` hors.
- Aucune page déjà rangée n'a bougé.
- Rien n'est écrit hors de `plan-parties` et de `retires/plan-finitions/`.
- Les trois parties d'essai n'ont pas changé.
- Sept défauts non bloquants restent (dernière section).

Règles au commit 84734c3d, qui est encore la tête de `/home/user/piliqiediteur` pour `.claude/rules`. Maquette lue au commit 9e5a6807 par `git show`, jamais dans son arbre de travail : depuis 05:52, une autre tâche y récrit des pages (`images-module-1d`, `2`, `2b`, `2c`, `remises-p1-p2`).

## Méthode

- Toutes les sorties de la vérification sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-plan-finitions-1/`.
- Copie du plan dans `racine/`, prise à 05:53:00 (`racine-copiee-a.txt`). Les copies d'essai en dérivent : `fusion/racine-a` à `racine-d`, `n3/racine-e`, `fiches/racine`.
- Chaque outil est lancé avec `--racine` sur une copie. Les outils qui n'acceptent pas `--racine` sont lancés par une copie modifiée seulement dans ses chemins (`scripts/*_copie.py`) :
  - `donnees_ecrans.py` ;
  - `fiche_ecrans.py` ;
  - `ranger.py` ;
  - `travail/plan-socle/outils/essai_annexes.py`.
- Pour `donnees_ecrans.py`, les 6 002 pages html de 9e5a6807 sont extraites par `git archive` dans `donnees-ecrans/maquette/`. Cet extrait de 3,1 Go est effacé après l'essai, le disque étant plein à 98 %.
- Essais SQL : grappes PostgreSQL 18 jetables dans `/dev/shm`, sous `postgres` par `runuser`, ports 55311 à 55314. Le lanceur `scripts/lancer_sql.sh` dit chaque code de sortie et l'effacement. Aucune grappe ne reste.
- `python3 -I` partout. Aucun test de PILIQI n'est lancé.

## 1. N1 à N7

### N1 : la ligne C21 de factures dans `a-realigner.md`

**Corrigé.**

- La ligne est à `travail/plan-socle/a-realigner.md:265` et `:266`. Elle compte, dans la section 9 :
  - 24 points sans règle citée ;
  - 24 points sans « Recommandation : » ;
  - 21 points sans « Option (a), appliquée en attendant » (tous sauf 12, 14 et 22).
- La porte de factures, relancée sur la copie, donne exactement ces trois lignes C21 (`n3/porte-etablissement-factures.txt`), les mêmes que `porte-essais-2.txt:59` à `:61`.

### N2 : tableau de bord, points (a), (b), (c) et squelette `dossiers`

**Corrigé.**

- `a-realigner.md:378` et `:388` à `:398` citent les bonnes lignes de `travail/tableau-de-bord-verif-2/verification.md` : `:96` pour (a), `:102` pour (b) et `:129` pour (c).
- `tableau-de-bord.tables-proposees.json` vise `dossiers_cabinet (societe_id, id)`. La table existe dans `cahier/2/dossiers_cabinet.md` (niveau Cabinet).
- `tour2/faire_essai.py` et `tour2/essai.sql` créent le squelette `dossiers_cabinet` et l'unicité `dossiers_cabinet_societe_id_id_unique`. Le différentiel avec la copie d'avant ne porte que sur ces noms.
- Essai relancé depuis une copie de `tour2/essai.sql` (port 55314, sortie dans `tdb/essai.sortie.txt`) :
  - tous les codes de sortie sont à 0 ;
  - 30 `ERROR`, les mêmes 30 refus attendus que la sortie gardée, dont `reprises_totaux_societe_dossier_fk` vers `dossiers_cabinet` ;
  - 81 blocs, aucun `Seq Scan` ;
  - B21 et F07 seuls sans plan.

### N3 : une seule forme de citation, `fichier.md:N` sans accents graves

**Corrigé.**

- `CONSIGNES.md:63`, `:65`, `:114`, `:140`, `:203` et `:237` disent la forme sans accents graves.
  - `:114` cite `organisation-du-travail.md:54`. Au commit 84734c3d, c'est bien la règle « Les tables sont strictement séparées ».
- `outils/assembler.py` : C11 refuse un identifiant entre accents graves ; `reecrire_citations` ne le réécrit plus.
- Porte des communs relancée sur la copie (`porte-communs.txt`) :
  - 2 parties, 0 problème, 0 avis ;
  - `tables-de-la-base` : 29 260 caractères et 104 citations ;
  - `securite-de-la-base` : 20 594 caractères ;
  - annexes : 33 859, 32 633 et 29 798 caractères ;
  - les cinq fichiers assemblés et `porte-assemblage.txt` sont identiques aux réels.
- Portes des trois parties d'essai relancées sur la copie : factures 101 problèmes, tableau de bord 68, charges 74.
  - L'assembleur d'avant (copie de `retires/plan-finitions/outils/assembler.py`) donne 100, 67 et 73.
  - Le seul écart dans chaque partie est la nouvelle ligne C11, avec 159, 178 et 196 citations entre accents graves (`n3/porte-*.txt`, `n3/porte-ancien-*.txt`).
  - `a-realigner.md:110` à `:115` le dit.
- Altérations faites à la main sur une copie de `sortie/commun/tables-de-la-base.md`, la copie étant remise à son état de départ après chacune (`n3/m*.txt`) :
  - un identifiant entre accents graves : C11 le trouve (rc 1) ;
  - deux identifiants sur une ligne : 2 citations trouvées ;
  - un identifiant entre accents graves placé après un code `Calendrier` sur la même ligne : C11 le trouve ;
  - **double accent grave** (deux accents graves de chaque côté de l'identifiant) : **C11 ne le voit pas** (rc 0). Défaut non bloquant 2.
  - un accent grave isolé plus tôt sur la ligne : les 3 citations de la ligne sont signalées à tort. Défaut non bloquant 2.

### N4 : la forme des tables techniques de Laravel

**Corrigé.**

- Section « Tables techniques de Laravel » à `sortie/commun/tables-de-la-base.donnees.md:302` : six tables, `jobs`, `failed_jobs`, `job_batches`, `cache`, `cache_locks` et `sessions`.
- Écart aux règles inscrit en section 9, point 17 (`tables-de-la-base.md:109`).
- La nouvelle liste d'exception de V01 (`travail/plan-socle/extraits/V01.sql`) nomme les six tables.
- Les formes suivent ce que Laravel 11 et 12 écrivent :
  - `user_agent` coupé à 500 ;
  - `upsert` du cache, qui demande INSERT et UPDATE ;
  - `FOR UPDATE SKIP LOCKED` ;
  - purges par DELETE.
- Les lignes de règles citées sont justes au commit 84734c3d : `tables-de-la-base.md:32`, `:44`, `:78`, `:80` et `:162`.
- Essai du socle relancé depuis une copie (port 55311, `essai/essai-socle.sortie.txt`) :
  - tous les codes à 0, aucun `ERROR` au journal du serveur ;
  - 238 contrôles OK, 0 ÉCHEC ;
  - les 23 contrôles T21 OK, dont TRUNCATE refusé ;
  - V01 à V14 : « zéro faute » ; « chaque contrôle trouve sa faute (muets : aucun) » ; « zéro faute une fois les fautes retirées » ;
  - la sortie ne diffère de la sortie gardée que par le chemin du fichier et les durées.
- `essai-annexes.sql` régénéré dans une copie par `essai_annexes.py` (22 blocs, 786 morceaux) : il est identique octet pour octet au fichier gardé.
  - Lancé sur une grappe (port 55313) : 0 `ERROR`, V01 à V14 à 0 ligne.
  - La sortie est identique à `essai-annexes.sortie.txt`, hors chemins et durées.
- Essai ajouté : les deux tables laissées à leur partie, créées dans leur forme par défaut de Laravel (`essai/essai-socle-plus-deux-tables.sql`, port 55312).
  - `migrations` lève V01 (sécurité des lignes non activée).
  - `password_reset_tokens` lève V01 et V08 (`created_at` nul, instant sans fuseau).
  - L'essai finit « TOUT EST PASSÉ » une fois les deux tables retirées.
  - Le `ReglesDIsolation` du code existant (`app/Domain/Tenancy/Isolation/ReglesDIsolation.php:143` et `:149`, lu sans rien changer) range déjà ces deux tables en « technique ». Repris tel quel à L03, il les excepte de V01.
  - V08 reste levé par la forme par défaut de `password_reset_tokens`.
  - Le point est déjà déclaré par les finitions. Défaut non bloquant 4.

### N5 : W30, place des documents

**Corrigé.**

- `donnees/decisions-annoncees.tsv`, ligne W30 :
  - ce que dépose le cabinet lié : décision de l'éditeur ;
  - ce que dépose l'expert-comptable déclaré : décision de Claude, option recommandée.
- La séparation de qui décide quoi suit la proposition W30 en cours (`etude-w20/travail/W30-cabinet-gratuit-commission/propositions-lot1/proposition.md:558` et `:560`).
- Les déclencheurs (colonne 3) n'ont pas changé.
- La ligne n'est pas complète sur le fond. Elle omet l'exception des natures qui ne comptent jamais dans la place :
  - « ce qui ne compte jamais ne compte pas non plus déposé par le cabinet » (`proposition.md:13`) ;
  - « hors ce qui ne compte jamais » (`proposition.md:378`) ;
  - K8 de `decisions-de-claude.md:106` : déclarations et accusés, paie, décisions des associés, avec la marque « décision de Claude, option recommandée ».
- Défaut non bloquant 7.

### N6 : chercher les gardes que C16 ne voit pas

**Corrigé.**

- `CONSIGNES.md:256` demande à chaque relecture de chercher les gardes que les gestes doivent prendre :
  - propriétaire ;
  - fonction prise ce jour-là ;
  - lien du cabinet.
- Chaque garde trouvée s'ajoute avec son étape et son test de concurrence (C16).

### N7 : la fusion écrit les sources dès la première passe

**Corrigé.**

- `outils/fusionner_propositions.py:222` et `:223` sont la seule ligne changée.
- Fusion sur une copie (`fusion/racine-b`) :
  - les 29 noms que déclarent `commun/tables-de-la-base` et `societe/charges` sont ôtés du registre ;
  - `--ecrire` est lancé trois fois sur le sous-ensemble sans conflit ;
  - passe 1 : 1 fichier écrit ;
  - passe 2 et passe 3 : « 0 fichier(s) écrit(s) : registres déjà à jour » ;
  - le registre est identique après les trois passes.
- Outil d'avant sur la même copie de départ (`fusion/racine-c`) :
  - passe 1 : 4 sources ajoutées ;
  - passe 2 : encore 16 sources ;
  - passe 3 : 0 ;
  - son registre final a les mêmes 87 noms, dans le même ordre, avec les mêmes colonnes 1 à 6 et les mêmes sources prises comme ensemble que la passe 1 du nouvel outil ;
  - seul l'ordre des sources change pour `sans_casse_ni_accents` et `forme_compacte`.
- Fusion à blanc de la copie entière (5 parties) : 3 conflits, rien écrit (`fusion/a-blanc-tout.txt`). Sur les trois parties d'essai seules, ce sont les 3 mêmes conflits.
  - Les « 32 conflits » de la tâche viennent de `travail/plan-socle/essai-outils.txt:98`. C'est une fusion à blanc de 02:34 sur 3 parties, dont 21 refus de tables, faite avant les corrections du socle.
  - Ils ne viennent pas de `a-realigner.md:4`, comme le suppose `finitions-socle.md:227`. Défaut non bloquant 6.
- Cas d'une partie dont l'identifiant est une sous-chaîne d'un autre (`fusion/racine-d`) :
  - une partie `etablissement/caisse` déclare un nom dont la source cite `etablissement/caisse-securisee` ;
  - le registre n'inscrit pas `etablissement/caisse` comme source, ni à la passe 1, ni à la passe 2 ;
  - le test `d in src` de la nouvelle ligne reprend le test `d not in r[6]` déjà présent ;
  - sept paires de parties sont dans ce cas. Défaut non bloquant 1.

## 2. Pages W26

- Liste : 96 pages uniques (la dernière ligne du fichier n'a pas de fin de ligne, d'où 95 au compte de `wc -l`).
  - Chacune est une fois dans `pages-w26/rangement.tsv`.
  - Les 61 pages rangées sont chacune une seule fois dans `ecrans_hors_releve` (`decoupage/autres.json`) et nulle part ailleurs dans le découpage.
  - Les 35 pages hors n'y sont pas.
- Répartition :

  | Partie | Pages |
  |---|---|
  | cabinet/juridique | 23 |
  | cabinet/paie-et-dsn | 22 |
  | cabinet/conseil-et-is | 11 |
  | cabinet/ventes-et-achats | 2 |
  | societe/impots-et-taxes | 1 |
  | societe/charges | 1 |
  | acces/inscription | 1 |
  | hors (`index.html`) | 35 |

- Raison des 35 pages hors : ce sont des galeries d'images d'un dossier de la maquette. C'est vrai :
  - le pied du relevé (`historique/parties/ecrans-par-partie.tsv:3565`) dit « pages lues (écrans et copies, sans depart-* ni index) » ;
  - le relevé ne compte aucune `index.html` ;
  - chacune des 35 a un titre de galerie : « Module/Partie N · images », « propositions » ou « Défauts… ».
- Pages ouvertes : les 96, lues au commit 9e5a6807, plus 33 pages sœurs de leur partie (`examen-96.tsv`, `examen-soeurs.tsv`).
  - 56 pages R18.1-onglets : chacune a un seul onglet actif (`filtre--actif`), celui de sa partie. Les pages R18.1-onglets déjà rangées suivent la même convention :
    - `R18.1-onglets-lien-termine` est dans cabinet/juridique ;
    - `lettre-de-mission-sans-*` et `partage-ferme-*` sont dans la partie de leur onglet.
  - Deux fenêtres R14.1 : l'onglet « Ventes et achats » est actif, comme pour les 15 R14.1-fenetre déjà rangées dans cabinet/ventes-et-achats.
  - N17.12 (charge validée, collaboratrice) : l'onglet « Charges » est actif, comme pour les 9 pages N17.12 de charges déjà dans societe/charges.
  - N17.10 (dépôt noté, expert-comptable déclaré) : le h1 est « Impôts et taxes », comme pour les 5 N17.10 de societe/impots-et-taxes.
  - X1 (« Télécharger mes données » sur « Inscription close ») : ses deux sœurs X1 sont dans acces/inscription.
  - Aucune page n'est mal rangée.
- Aucune page déjà rangée n'a bougé :
  - l'ancien `donnees/ecrans-par-partie.tsv` est le début exact du nouveau, qui n'ajoute que 61 lignes ;
  - `regles-par-partie.tsv` et `tables-par-partie.tsv` n'ont pas changé ;
  - `parties.json` ne change que par `_ecrans` de 7 parties et une remarque ajoutée ;
  - `autres.json` ne change que par `ecrans_hors_releve` (les 17 entrées d'avant restent en tête, puis viennent les 61) et une remarque ajoutée.
- Complétude : W26 a ajouté exactement 61 pages html sous `en-cours`, toutes dans la liste.
  - 51 pages du commit 9e5a6807 n'ont aucune partie. Toutes sont antérieures à W26 et hors du champ de la liste : 44 originaux de `images-remises-p1-p2`, `essai-factures-recues`, `page-de-revue` et une page du site public.
- Sorties des outils, toutes à 0 erreur :
  - porte du découpage sur la copie : 151 parties, 48 fichiers communs, 4 451 lignes de règles, 3 641 écrans, 78 pages hors relevé, 0 problème ; ses cinq fichiers de sortie sont identiques aux réels ;
  - `ranger.py`, relancé par une copie modifiée seulement dans ses chemins, sur les 96 pages extraites de 9e5a6807 : « 61 rangées, 35 hors ; 0 erreur » ; `rangement.tsv` est identique au réel (`ranger/`) ;
  - `donnees_ecrans.py`, relancé par une copie modifiée seulement dans ses chemins sur les pages html de 9e5a6807 (`donnees-ecrans/`) :
    - 3 641 écrans relevés, 0 illisible ;
    - `donnees-par-ecran.jsonl` et son bilan sont identiques octet pour octet aux réels ;
    - par rapport à la copie d'avant, les 3 563 relevés restent en tête, sans retrait, et 78 pages hors relevé s'ajoutent, marquées `hors_releve` ;
    - 15 relevés changent ; chacune de ces pages a changé au commit W26 9e5a6807.
  - `fiche_ecrans.py`, relancé pour les 146 parties par une copie modifiée seulement dans ses chemins (`fiches/`) :
    - les 146 fiches sont identiques aux réelles, sauf `societe/charges.ecrans.json`, partie d'essai non refaite, à laquelle manque la page N17.12 rangée ;
    - les 23 fiches refaites contiennent les 15 relevés changés ;
    - `parties-taille.tsv` ne diffère que par charges (150 pages contre 151) et par trois `lignes_regles` anciennes : honoraires-a-facturer 4 contre 7, abonnement 74 contre 75, fonctions-et-options 39 contre 26 ;
    - ces deux écarts sont déclarés par `pages-w26.md` et par la fin de `a-realigner.md`.

## 3. Écritures

- `/home/user/piliqiediteur` : `git status` vide, aucun fichier plus récent que le début des finitions.
- Maquette et notes : aucune écriture entre 05:02 et 05:52.
  - Avant 05:02 : copie de sauvegarde et commit de notes 92eade59 (05:01:48, « Reprise : socle fini, finitions et pages W26 lancées »), par l'orchestrateur.
  - Après 05:52 : récriture de pages de la maquette par une autre tâche, après la dernière écriture des finitions (05:50:41).
- Les scripts des finitions ne visent que `plan-parties` et `retires` en écriture. `historique`, `maquette` et `maquette-cliquable` ne sont que lus, et aucun fichier n'y a changé depuis 05:02.
- Les 105 fichiers changés dans `plan-parties` hors `travail/plan-finitions` ont chacun leur copie d'avant dans `retires/plan-finitions/`, au même chemin relatif. Aucun fichier n'a disparu.
- Les 45 fichiers des trois parties d'essai passent `md5-essais-debut.txt` et sont identiques à la copie de la vérification 2 du socle.
- `/dev/shm` : aucune grappe des finitions ni de cette vérification ne reste.
- Le registre réel n'est pas fusionné.

## Défauts non bloquants

1. **Fusion, source par sous-chaîne** (`outils/fusionner_propositions.py:223` et `:240`).
   - `d in src` et `d not in r[6]` comparent des sous-chaînes. Une partie dont l'identifiant est contenu dans un autre ne s'inscrit pas comme source : sept paires, par exemple `etablissement/factures` et `etablissement/factures-d-achat`. L'essai `fusion/racine-d` le montre.
   - Seule la traçabilité de la colonne 7 en souffre. Aucun contrôle ne la lit : `assembler.py` ne lit du registre que les colonnes 2 à 6 (`:591`, `:631` à `:636`, `:642`, `:706`, `:794`, `:862`), et la fusion ne fait qu'y ajouter.
   - Correction : comparer à la liste des sources coupée sur « ; », ou par une expression bornée de part et d'autre de l'identifiant.
2. **C11, détection par parité des accents graves** (`outils/assembler.py`, `citations()`).
   - Un identifiant entouré de deux accents graves de chaque côté passe la porte.
   - Un accent grave isolé plus tôt sur une ligne fait signaler à tort chaque citation qui le suit.
   - Correction : repérer les segments de code inline comme CommonMark (suites d'accents graves de même longueur), ou refuser tout accent grave collé à un identifiant `fichier.md:N`.
3. **49 identifiants entre accents graves dans `decoupage/etablissement.json`**, recopiés dans `donnees/parties.json`.
   - La porte du découpage ne les contrôle pas. Le point est déjà déclaré par `finitions-socle.md:105`.
   - Correction : les retirer au réalignement, ou étendre C11 à la porte du découpage.
4. **`migrations` et `password_reset_tokens` sans forme commune.**
   - Dans leur forme par défaut de Laravel, ils lèvent V01, et V08 pour `password_reset_tokens` (`essai/essai-socle-plus-deux-tables.sortie.txt`).
   - Le `ReglesDIsolation` du code existant les range déjà en « technique » (`:143`, `:149`). Repris à L03, il les excepte de V01.
   - Le défaut ne bloque pas : `tables-de-la-base.donnees.md:402` oblige chaque lot qui crée une table à l'inscrire dans `ReglesDIsolation` et à garder `app:verifier-isolation` à zéro ligne.
   - L'annexe et l'essai du commun ne nomment pourtant que six tables techniques dans la liste de V01.
   - Correction :
     - nommer `migrations` et `password_reset_tokens` dans la liste « Technique » de V01 du commun ;
     - demander à acces/connexion la forme de `password_reset_tokens`, avec `created_at` en `timestamptz(0) NOT NULL` ;
     - demander à commun/outillage la forme de `migrations`.
   - Observation hors de N1 à N7 : V09 ne vérifie l'identité que pour un `id` en `bigint`, et un `id serial` (integer) lui échappe.
5. **Fiches non refaites et page au mauvais endroit possible.** Tout est déjà déclaré par `pages-w26.md` et `a-realigner.md`, pour le réalignement.
   - `societe/charges.ecrans.json` attend la page N17.12 rangée.
   - Trois `lignes_regles` de `parties-taille.tsv` sont anciennes.
   - Les 61 pages nouvelles n'ont pas de boutons dans `boutons-par-ecran.tsv`.
   - La page déjà rangée `N17.10-noter-un-depot-fenetre-expert-comptable-declare` est dans societe/tva, alors que son h1 dit « Impôts et taxes ». Elle n'est pas à déplacer ici, puisque aucune page rangée ne bouge.
   - Correction, au réalignement :
     - relancer `fiche_ecrans.py` pour societe/charges, cabinet/honoraires-a-facturer, societe/abonnement et societe/fonctions-et-options ;
     - compléter les boutons des 61 pages ;
     - décider de la partie de la page N17.10 aujourd'hui dans societe/tva.
6. **Origine des « 32 conflits ».**
   - `finitions-socle.md:227` suppose `a-realigner.md:4` ; la vraie origine est `travail/plan-socle/essai-outils.txt:98`, une mesure plus ancienne sur 3 parties.
   - La mesure actuelle, 3 conflits, est juste.
   - Correction : citer `essai-outils.txt:98` et la date de la mesure.
7. **W30, place des documents : l'exception manque** (`donnees/decisions-annoncees.tsv`, ligne W30).
   - L'effet dit sans réserve que ce que dépose le cabinet lié compte dans la place du client.
   - La proposition W30 en exclut les natures qui ne comptent jamais : `proposition.md:13` et `:378`, et K8 de `decisions-de-claude.md:106`, marqué « décision de Claude, option recommandée ».
   - Une partie qui suit C23 écrirait donc une règle trop large.
   - Correction : ajouter « hors les natures qui ne comptent jamais (place-des-documents.md:14), qui ne comptent pas non plus déposées par le cabinet lié ou l'expert-comptable déclaré (décision de Claude, option recommandée) ».
